#!/usr/bin/env python3
"""Procedurally compose rule-conforming pop toplines from rules.json.

This is the bridge from rules to training data. Each song is built from the
generator block in rules.json: a chord loop per section, rhythm cells per
section, a phrase plan (hook, repeat, answer, sequence), a range per section,
and the rule that strong beats land on chord tones. Every song is then run
through topline.check() and only songs with no issues are kept.

Everything is in scale steps relative to the tonic, so a song is key-free
until it is rendered.

Usage:
    python3 compose.py --n 5 --seed 1 --midi-dir out/ --key G   # listen to a few
Standard library only.
"""
from __future__ import annotations

import argparse
import random
from pathlib import Path

import topline as tl


def chord_tones(roman: str) -> set[int]:
    r = tl.ROMAN[roman]
    return {r % 7, (r + 2) % 7, (r + 4) % 7}


def snap(steps: int, roman: str, lo: int, hi: int, prefer: int = -1) -> int:
    """Nearest triad tone of roman to steps, inside lo..hi."""
    tones = chord_tones(roman)
    for d in (0, prefer, -prefer, 2 * prefer, -2 * prefer, 3 * prefer, -3 * prefer):
        s = steps + d
        if lo <= s <= hi and s % 7 in tones:
            return s
    cands = [s for s in range(lo, hi + 1) if s % 7 in tones]
    return min(cands, key=lambda s: abs(s - steps)) if cands else steps


class Composer:
    def __init__(self, rules: dict, rng: random.Random):
        self.rules, self.rng = rules, rng
        self.gen = rules["generator"]

    # ------------------------------------------------------------ one cell
    def make_cell(self, sec: str, chords: list[str], start_pitch: int, ending: str,
                  rhythm: list | None = None) -> list[list]:
        """A phrase cell: [[start16, len16, steps, stress], ...] over len(chords) bars."""
        g = self.gen["sections"][sec]
        lo, hi = (tl.parse_token(t) for t in g["range"])
        rng = self.rng
        rhythm = rhythm or rng.choice(g["rhythms"])
        notes, prev, direction = [], start_pitch, rng.choice((-1, 1))
        drift = g.get("drift", 0.0)
        for i, (start, length) in enumerate(rhythm):
            bar, pos = divmod(start, 16)
            roman = chords[min(bar, len(chords) - 1)]
            if i == 0:
                p = start_pitch
            else:
                r = rng.random()
                if r < g["repeat_prob"]:
                    p = prev
                elif r < g["repeat_prob"] + g["step_prob"]:
                    if rng.random() < 0.5 + drift:
                        direction = 1 if drift > 0 else direction
                    elif rng.random() < 0.5 - drift:
                        direction = -1 if drift < 0 else direction
                    p = prev + direction
                else:
                    p = prev + direction * rng.choice((2, 3))
            if p > hi or p < lo:
                direction = -direction
                p = max(lo, min(hi, prev + direction))
            last = i == len(rhythm) - 1
            if pos in tl.STRONG_STEPS or length >= 6 or last:
                p = snap(p, roman, lo, hi, prefer=-1 if p > prev else 1)
            if last:
                p = self.end_pitch(p, roman, ending, lo, hi)
            if abs(p - prev) >= 3:
                direction = -1 if p > prev else 1  # turn back after a leap
            stress = "S" if pos in tl.BEAT_STEPS or length >= 4 else "w"
            notes.append([start, length, p, stress])
            prev = p
        return notes

    def end_pitch(self, p: int, roman: str, ending: str, lo: int, hi: int) -> int:
        tones = chord_tones(roman)
        want = {"stable": (0, 2, 4), "open": (1, 3, 4, 6), "tonic": (0,)}[ending]
        cands = [s for s in range(lo, hi + 1) if s % 7 in tones and s % 7 in want]
        if not cands:
            cands = [s for s in range(lo, hi + 1) if s % 7 in tones]
        return min(cands, key=lambda s: (abs(s - p), s))

    def resnap(self, cell: list[list], chords: list[str], sec: str, shift: int = 0,
               ending: str | None = None) -> list[list]:
        """Repeat a cell over new chords: keep the rhythm, move strong notes to chord tones."""
        g = self.gen["sections"][sec]
        lo, hi = (tl.parse_token(t) for t in g["range"])
        out = []
        for i, (start, length, p, stress) in enumerate(cell):
            bar, pos = divmod(start, 16)
            roman = chords[min(bar, len(chords) - 1)]
            q = max(lo, min(hi, p + shift))
            if pos in tl.STRONG_STEPS or length >= 6:
                q = snap(q, roman, lo, hi)
            if ending and i == len(cell) - 1:
                q = self.end_pitch(q, roman, ending, lo, hi)
            out.append([start, length, q, stress])
        return out

    # ------------------------------------------------------------ one section
    def section(self, sec: str, chords: list[str], plan: list[str], peak_floor: int | None) -> list[dict]:
        g = self.gen["sections"][sec]
        lo, hi = (tl.parse_token(t) for t in g["range"])
        cb = g["cell_bars"]
        rng = self.rng
        cells: dict[str, list] = {}
        out = []
        start_lo, start_hi = (tl.parse_token(t) for t in g["start_range"])
        for i, label in enumerate(plan):
            bar0 = i * cb
            ch = chords[bar0:bar0 + cb]
            base = label.rstrip("'*^v")
            last_phrase = i == len(plan) - 1
            ending = g["final_ending"] if last_phrase else ("open" if i % 2 == 0 else "stable")
            if base not in cells:
                sp = rng.randint(start_lo, start_hi)
                if g.get("rise_per_cell"):
                    sp = min(hi, sp + i * g["rise_per_cell"])
                cell = self.make_cell(sec, ch, sp, ending)
                cells[base] = cell
                role = "hook" if sec == "chorus" and base == plan[0] else g.get("role", "phrase")
            else:
                shift = 0
                if label.endswith("^"):
                    shift = 1
                elif label.endswith("v"):
                    shift = -1
                if g.get("rise_per_cell"):
                    shift += g["rise_per_cell"] * (i - plan.index(base))
                cell = self.resnap(cells[base], ch, sec, shift,
                                   ending if label.endswith(("'", "*")) or last_phrase else None)
                role = "hook repeat" if sec == "chorus" else "repeat"
            if label.endswith("*") and peak_floor is not None:
                # climax variation: lift the longest early note to the section peak
                k = max(range(len(cell) - 1), key=lambda j: (cell[j][1], -j))
                roman = ch[min(cell[k][0] // 16, len(ch) - 1)]
                cell[k][2] = snap(hi, roman, peak_floor, hi)
            for j, (start, length, p, stress) in enumerate(cell):
                out.append({"abs_step": bar0 * 16 + start, "len": length, "steps": p,
                            "stress": stress, "phrase": f"{label}@{i + 1}", "motif": base,
                            "role": role, "transform": label, "phrase_last": j == len(cell) - 1})
        return out

    # ------------------------------------------------------------ one song
    def song(self) -> tuple[list[dict], list[tuple[str, str]]]:
        g, rng = self.gen, self.rng
        order = [s for s in g["form"] if s != "post" or rng.random() < g["post_chorus_probability"]]
        notes, chord_at, bar = [], [], 0
        chorus_loop = rng.choice(g["progressions"]["chorus"])
        for sec in order:
            loop = chorus_loop if sec in ("chorus", "post") else rng.choice(g["progressions"][sec])
            n_bars = g["bars"][sec]
            chords = (loop * (n_bars // len(loop) + 1))[:n_bars]
            plan = rng.choice(g["sections"][sec]["plans"])
            sec_hi = tl.parse_token(g["sections"][sec]["range"][1])
            peak_floor = sec_hi - 1 if sec == "chorus" else None
            for n in self.section(sec, chords, plan, peak_floor):
                n["abs_step"] += bar * 16
                n["section"] = sec
                notes.append(n)
            chord_at += [(sec, c) for c in chords]
            bar += n_bars
        for n in notes:
            b, pos = divmod(n["abs_step"], 16)
            n["bar"], n["pos"] = b, pos
            anticip = pos >= 14 and pos + n["len"] > 16 and b + 1 < len(chord_at)
            n["anticipation"] = anticip
            n["chord"] = chord_at[b + 1 if anticip else b][1]
            n["strong"] = pos in tl.STRONG_STEPS or anticip
            if pos == 0:
                n["stress"] = "S"
        notes.sort(key=lambda n: n["abs_step"])
        return notes, chord_at


def compose_songs(rules: dict, n: int, seed: int = 0, max_tries: int = 50):
    """Yield (notes, chord_at, attempts) for n songs that pass every check."""
    rng = random.Random(seed)
    comp = Composer(rules, rng)
    made = 0
    while made < n:
        for attempt in range(1, max_tries + 1):
            notes, chord_at = comp.song()
            if not tl.check(notes, rules)["issues"]:
                made += 1
                yield notes, chord_at, attempt
                break
        else:
            raise RuntimeError("generator could not satisfy the checks; loosen rules.json")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--key", default="G", choices=sorted(tl.KEY_PC))
    ap.add_argument("--tonic-floor", type=int, default=55)
    ap.add_argument("--midi-dir", type=Path, default=Path("composed"))
    args = ap.parse_args(argv)
    rules = tl.load_rules()
    args.midi_dir.mkdir(parents=True, exist_ok=True)
    tonic = tl.tonic_midi_for(args.key, args.tonic_floor)
    tries = 0
    for i, (notes, chord_at, attempts) in enumerate(compose_songs(rules, args.n, args.seed)):
        tries += attempts
        tl.finish_notes(notes, tonic)
        path = args.midi_dir / f"composed_{i + 1:03d}_{args.key}.mid"
        tl.write_midi(path, notes, chord_at, args.key, rules["example_song"]["bpm"],
                      f"StudioMind composed topline {i + 1}", tonic)
        tl.write_csv(path.with_suffix(".csv"), notes)
    print(f"{args.n} songs passed the checks in {tries} attempts -> {args.midi_dir}")


if __name__ == "__main__":
    main()
