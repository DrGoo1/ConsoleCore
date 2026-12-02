#!/usr/bin/env python3
"""Render and check StudioMind pop topline (lead melody) rules in any key.

Every melody note in rules.json is key-independent: a scale-degree token
("1".."7", with "+" for each octave up and "-" for each octave down, relative
to the song's tonic) placed on a 16th-note grid. Phrases reuse motifs with
transforms (shift by scale steps, change the ending, displace in time), the
same way the rules describe hooks, sequences and answer phrases. The checker
measures the result against the rules (strong-beat chord tones, range and peak
by section, space between phrases, stress on beats, leaps).

Usage:
    python3 topline.py --key Bb --out example_Bb.mid --csv example_Bb.csv
    python3 topline.py --key E --tonic-floor 60 --check
    python3 topline.py --check-csv some_melody.csv --key G

Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
PPQ = 480
STEP = PPQ // 4  # one 16th note
STEPS_PER_BAR = 16
BAR = STEP * STEPS_PER_BAR

NOTE_NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
KEY_PC = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
          "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
MAJOR = [0, 2, 4, 5, 7, 9, 11]
ROMAN = {"I": 0, "ii": 1, "iii": 2, "IV": 3, "V": 4, "vi": 5, "vii": 6}
# chord-tone labels by scale-step distance above the chord root (stacked thirds)
TONE_LABEL = {0: "R", 2: "3", 4: "5", 6: "7", 1: "9", 3: "11", 5: "13"}
STRONG_STEPS = (0, 8)      # beats 1 and 3 of a 4/4 bar
BEAT_STEPS = (0, 4, 8, 12)  # every quarter-note beat


# ---------------------------------------------------------------- pitch helpers
def parse_token(tok: str) -> int:
    """'5-' -> -3, '1' -> 0, '3' -> 2, '1+' -> 7: scale steps above the tonic."""
    deg = int(tok[0])
    if not 1 <= deg <= 7 or set(tok[1:]) - {"+", "-"}:
        raise ValueError(f"bad degree token {tok!r}")
    return deg - 1 + 7 * (tok.count("+") - tok.count("-"))


def token(steps: int) -> str:
    octave, deg = divmod(steps, 7)
    return f"{deg + 1}" + ("+" * octave if octave > 0 else "-" * -octave)


def step_to_midi(steps: int, tonic_midi: int) -> int:
    octave, deg = divmod(steps, 7)
    return tonic_midi + 12 * octave + MAJOR[deg]


def chord_label(steps: int, roman: str) -> str:
    """Name a melody note relative to the current chord: R 3 5 7 9 11 13."""
    return TONE_LABEL[(steps - ROMAN[roman]) % 7]


def is_triad_tone(steps: int, roman: str) -> bool:
    return chord_label(steps, roman) in ("R", "3", "5")


def name(midi: int) -> str:
    return f"{NOTE_NAMES[midi % 12]}{midi // 12 - 1}"


def tonic_midi_for(key: str, floor: int) -> int:
    pc = KEY_PC[key]
    return floor + (pc - floor) % 12


def load_rules(path: Path = HERE / "rules.json") -> dict:
    return json.loads(path.read_text())


# ---------------------------------------------------------------- composition
def expand_song(rules: dict, song: dict | None = None) -> list[dict]:
    """Turn the key-independent song plan into note events (scale steps, 16ths)."""
    song = song or rules["example_song"]
    motifs = rules["motifs"]
    notes, bar0 = [], 0
    for sec in song["sections"]:
        chords = sec["chords"].split()
        for ph in sec["phrases"]:
            motif = motifs[ph["motif"]]
            seq = [list(n) for n in motif["notes"]]
            shift = ph.get("shift", 0)
            for n in seq:
                n[2] = parse_token(n[2]) + shift
            if "end" in ph:
                seq[-1][2] = parse_token(ph["end"])
            for pos, tok in ph.get("set", {}).items():
                seq[int(pos)][2] = parse_token(tok)
            offset = ph.get("offset", 0)
            for i, (start, length, steps, stress) in enumerate(seq):
                abs_step = (bar0 + ph["bar"]) * STEPS_PER_BAR + start + offset
                notes.append({
                    "abs_step": abs_step, "len": length, "steps": steps, "stress": stress,
                    "section": sec["name"], "phrase": ph.get("label", ph["motif"]),
                    "motif": ph["motif"], "role": motif.get("role", ""),
                    "transform": _describe(ph), "index_in_phrase": i,
                    "phrase_last": i == len(seq) - 1,
                })
        sec["_bar0"] = bar0
        sec["_chords"] = chords
        bar0 += len(chords)
    chord_at = []
    for sec in song["sections"]:
        chord_at += [(sec["name"], c) for c in sec["_chords"]]
    for n in notes:
        bar, pos = divmod(n["abs_step"], STEPS_PER_BAR)
        n["bar"], n["pos"] = bar, pos
        # a note pushed ahead of the barline (on the last 8th) and held across it
        # is heard against the next bar's chord: an anticipation
        anticip = pos >= 14 and pos + n["len"] > STEPS_PER_BAR and bar + 1 < len(chord_at)
        n["chord"] = chord_at[bar + 1 if anticip else bar][1]
        n["anticipation"] = anticip
        n["strong"] = pos in STRONG_STEPS or anticip
    notes.sort(key=lambda n: n["abs_step"])
    return notes, chord_at


def _describe(ph: dict) -> str:
    bits = []
    if ph.get("shift"):
        bits.append(f"shift {ph['shift']:+d}")
    if "end" in ph:
        bits.append(f"end {ph['end']}")
    if ph.get("set"):
        bits.append("alter " + ",".join(f"{k}:{v}" for k, v in ph["set"].items()))
    if ph.get("offset"):
        bits.append(f"displace {ph['offset']:+d}/16")
    return "; ".join(bits) or "as written"


def fit_harmony(notes: list[dict], rules: dict) -> int:
    """Safety net: move a strong-position non-chord tone to the nearest triad tone.

    Tensions listed in rules['harmony']['allowed_strong_tensions'] for a section
    are kept. Returns the number of notes moved (the example song moves none).
    """
    allowed = rules["harmony"]["allowed_strong_tensions"]
    moved = 0
    for n in notes:
        n["adjusted_from"] = ""
        if not n["strong"] or is_triad_tone(n["steps"], n["chord"]):
            continue
        if chord_label(n["steps"], n["chord"]) in allowed.get(n["section"], []):
            continue
        for d in (-1, 1, -2, 2):  # nearest chord tone, prefer down
            if is_triad_tone(n["steps"] + d, n["chord"]):
                n["adjusted_from"] = token(n["steps"])
                n["steps"] += d
                moved += 1
                break
    return moved


# ---------------------------------------------------------------- checking
def check(notes: list[dict], rules: dict, tonic_midi: int = 60) -> dict:
    """Measure a melody against the rules. Returns metrics and a list of issues."""
    prof = rules["section_profiles"]
    th = rules["checks"]
    out = {"sections": {}, "issues": []}
    by_sec: dict[str, list[dict]] = {}
    for n in notes:
        by_sec.setdefault(n["section"], []).append(n)
    peaks = {}
    for sec, ns in by_sec.items():
        p = prof.get(sec.rstrip("0123456789"), {})
        strong = [n for n in ns if n["strong"]]
        ct = sum(is_triad_tone(n["steps"], n["chord"]) for n in strong)
        lo, hi = min(n["steps"] for n in ns), max(n["steps"] for n in ns)
        semis = step_to_midi(hi, tonic_midi) - step_to_midi(lo, tonic_midi)
        bars = {n["bar"] for n in ns}
        dens = len(ns) / max(1, len(bars))
        avg_len = sum(n["len"] for n in ns) / len(ns)
        peaks[sec] = hi
        out["sections"][sec] = {
            "low": token(lo), "high": token(hi), "span_semitones": semis,
            "strong_chord_tone_ratio": round(ct / len(strong), 2) if strong else None,
            "notes_per_bar": round(dens, 1), "avg_note_16ths": round(avg_len, 1),
        }
        if p.get("range"):
            plo, phi = (parse_token(t) for t in p["range"])
            if lo < plo or hi > phi:
                out["issues"].append(f"{sec}: range {token(lo)}..{token(hi)} outside {p['range']}")
        need = p.get("min_strong_chord_tone_ratio")
        if need and strong and ct / len(strong) < need:
            out["issues"].append(f"{sec}: strong-beat chord tones {ct}/{len(strong)} below {need}")
        if p.get("max_span_semitones") and semis > p["max_span_semitones"]:
            out["issues"].append(f"{sec}: span {semis} semitones over {p['max_span_semitones']}")
    # the chorus holds the song's highest note
    order = rules["checks"]["peak_order"]
    present = [s for s in order if s in peaks]
    for a, b in zip(present, present[1:]):
        if not peaks[a] < peaks[b] and not (b == present[-1] and peaks[a] <= peaks[b]):
            out["issues"].append(f"peak of {a} ({token(peaks[a])}) not below {b} ({token(peaks[b])})")
    if "chorus" in peaks and max(peaks.values()) > peaks["chorus"]:
        out["issues"].append("the chorus does not hold the song's highest note")
    # space between phrases, stress on beats, leaps
    ends = [n for n in notes if n["phrase_last"]]
    for n in ends:
        nxt = [m for m in notes if m["abs_step"] > n["abs_step"]]
        if nxt:
            gap = nxt[0]["abs_step"] - (n["abs_step"] + n["len"])
            if gap < th["min_rest_between_phrases_16ths"]:
                out["issues"].append(f"bar {n['bar'] + 1}: only {gap}/16 rest after phrase {n['phrase']}")
    for n in notes:
        if n["stress"] == "w" and n["pos"] == 0:
            out["issues"].append(f"bar {n['bar'] + 1}: weak syllable on beat 1")
        if n["stress"] == "S" and n["pos"] not in BEAT_STEPS and not n["anticipation"] \
                and n["len"] < th["syncopated_stress_min_16ths"]:
            out["issues"].append(f"bar {n['bar'] + 1} step {n['pos'] + 1}: short stressed syllable off the beat")
    # steps vs leaps (R38) and turning back after a leap away from the centre (R39)
    pitches = [step_to_midi(n["steps"], tonic_midi) for n in notes]
    centre = sorted(pitches)[len(pitches) // 2]
    moves = [b - a for a, b, x, y in zip(pitches, pitches[1:], notes, notes[1:])
             if x["phrase"] == y["phrase"] and b != a]
    stepwise = sum(abs(m) <= 2 for m in moves) / len(moves) if moves else 1.0
    out["stepwise_ratio"] = round(stepwise, 2)
    if stepwise < th["min_stepwise_ratio"]:
        out["issues"].append(f"stepwise motion {stepwise:.0%} below {th['min_stepwise_ratio']:.0%}")
    big = th["leap_semitones"]
    for (a, b, c), (ma, mb, mc) in zip(zip(notes, notes[1:], notes[2:]),
                                       zip(pitches, pitches[1:], pitches[2:])):
        if b["phrase"] != a["phrase"] or c["phrase"] != b["phrase"]:
            continue
        away = abs(mb - centre) > abs(ma - centre)
        if abs(mb - ma) >= big and away and (mc - mb) * (mb - ma) > 0:
            out["issues"].append(f"bar {b['bar'] + 1}: leap of {abs(mb - ma)} away from the centre not followed by a turn back")
    # rhythmic contrast verse vs chorus (R04, R27), either direction
    secs = out["sections"]
    if "verse" in secs and "chorus" in secs:
        v, c = secs["verse"]["avg_note_16ths"], secs["chorus"]["avg_note_16ths"]
        contrast = abs(c - v) / max(v, c)
        out["density_contrast"] = round(contrast, 2)
        if contrast < th["density_contrast_min"]:
            out["issues"].append(f"verse and chorus note lengths too alike ({v} vs {c} sixteenths)")
    # hook restated (R01)
    chorus_motifs = [n["motif"] for n in notes if n["section"] == "chorus" and n["phrase_last"]]
    if chorus_motifs:
        top = max(chorus_motifs.count(m) for m in set(chorus_motifs))
        if top < th["hook_statements_min"]:
            out["issues"].append("the chorus never restates its hook")
    return out


# ---------------------------------------------------------------- MIDI out
def _vlq(n: int) -> bytes:
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(out))


def _track(name_: str, events: list[tuple[int, int, bytes]], program: int, ch: int) -> bytes:
    evs = [(0, -2, b"\xff\x03" + _vlq(len(name_)) + name_.encode()),
           (0, -1, bytes([0xC0 | ch, program]))] + events
    body, last = bytearray(), 0
    for tick, _, data in sorted(evs, key=lambda e: (e[0], e[1])):
        body += _vlq(tick - last) + data
        last = tick
    body += b"\x00\xff\x2f\x00"
    return b"MTrk" + struct.pack(">I", len(body)) + bytes(body)


def render(rules: dict, key: str, tonic_floor: int = 55, song: dict | None = None):
    tonic = tonic_midi_for(key, tonic_floor)
    notes, chord_at = expand_song(rules, song)
    moved = fit_harmony(notes, rules)
    finish_notes(notes, tonic)
    return notes, chord_at, moved, tonic


def finish_notes(notes: list[dict], tonic: int) -> list[dict]:
    """Add pitch, timing and velocity to key-free note events."""
    for n in notes:
        n["midi"] = step_to_midi(n["steps"], tonic)
        n["note"] = name(n["midi"])
        n["degree"] = token(n["steps"])
        n["chord_tone"] = chord_label(n["steps"], n["chord"])
        n["tick"] = n["abs_step"] * STEP
        n["dur"] = n["len"] * STEP - 20
        n["vel"] = (96 if n["stress"] == "S" else 80) + (4 if n["len"] >= 6 else 0)
        n.setdefault("adjusted_from", "")
    return notes


def write_midi(path: Path, notes: list[dict], chord_at: list, key: str, bpm: float,
               title: str, tonic: int):
    mel, lyr = [], []
    for n in notes:
        mel.append((n["tick"], 1, bytes([0x90, n["midi"], n["vel"]])))
        mel.append((n["tick"] + n["dur"], 0, bytes([0x80, n["midi"], 0])))
        syl = b"DA" if n["stress"] == "S" else b"da"
        mel.append((n["tick"], 0, b"\xff\x05" + _vlq(len(syl)) + syl))
    marks, last_sec = [], None
    key_pc = KEY_PC[key]
    chords = []
    for bar, (sec, roman) in enumerate(chord_at):
        t = bar * BAR
        if sec != last_sec:
            marks.append((t, 0, b"\xff\x06" + _vlq(len(sec)) + sec.encode()))
            last_sec = sec
        txt = roman.encode()
        chords.append((t, 0, b"\xff\x01" + _vlq(len(txt)) + txt))
        root_pc = (key_pc + MAJOR[ROMAN[roman]]) % 12
        low = 48 + (root_pc - 48) % 12  # chord guide from C3 up
        for k in (0, 2, 4):
            deg = (ROMAN[roman] + k) % 7
            pc = (key_pc + MAJOR[deg]) % 12
            p = low + (pc - low) % 12 if k else low
            chords.append((t, 1, bytes([0x91, p, 60])))
            chords.append((t + BAR - 30, 0, bytes([0x81, p, 0])))
    tempo = round(60_000_000 / bpm)
    meta = bytearray(b"\x00\xff\x03" + _vlq(len(title)) + title.encode())
    meta += b"\x00\xff\x51\x03" + tempo.to_bytes(3, "big")
    meta += b"\x00\xff\x58\x04\x04\x02\x18\x08"
    sf = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6, "C#": 7, "F": -1, "Bb": -2,
          "Eb": -3, "Ab": -4, "Db": -5, "Gb": -6}.get(key, 0)
    meta += b"\x00\xff\x59\x02" + bytes([sf & 0xFF, 0])
    last = 0
    for t, _, d in sorted(marks):
        meta += _vlq(t - last) + d
        last = t
    meta += b"\x00\xff\x2f\x00"
    data = b"MThd" + struct.pack(">IHHH", 6, 1, 3, PPQ)
    data += b"MTrk" + struct.pack(">I", len(meta)) + bytes(meta)
    data += _track("Topline (lead vocal guide)", mel, 53, 0)  # GM Voice Oohs
    data += _track("Chord guide", chords, 0, 1)
    path.write_bytes(data)


CSV_FIELDS = ["bar", "beat", "step", "section", "chord", "phrase", "motif", "role", "transform",
              "degree", "chord_tone", "strong", "anticipation", "stress", "note", "midi", "vel",
              "tick", "dur", "len_16ths", "adjusted_from"]


def write_csv(path: Path, notes: list[dict]):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CSV_FIELDS)
        w.writeheader()
        for n in notes:
            w.writerow({
                "bar": n["bar"] + 1, "beat": f"{n['pos'] / 4 + 1:g}", "step": n["pos"] + 1,
                "section": n["section"], "chord": n["chord"], "phrase": n["phrase"],
                "motif": n["motif"], "role": n["role"], "transform": n["transform"],
                "degree": n["degree"], "chord_tone": n["chord_tone"],
                "strong": "Y" if n["strong"] else "", "anticipation": "Y" if n["anticipation"] else "",
                "stress": n["stress"], "note": n["note"], "midi": n["midi"], "vel": n["vel"],
                "tick": n["tick"], "dur": n["dur"], "len_16ths": n["len"],
                "adjusted_from": n["adjusted_from"],
            })


def read_csv_notes(path: Path) -> list[dict]:
    """Read a melody CSV in this tool's format back into note dicts for --check-csv."""
    notes = []
    with path.open() as fh:
        for r in csv.DictReader(fh):
            bar, step = int(r["bar"]) - 1, int(r["step"]) - 1
            notes.append({
                "abs_step": bar * STEPS_PER_BAR + step, "bar": bar, "pos": step,
                "len": int(r["len_16ths"]), "steps": parse_token(r["degree"]),
                "stress": r.get("stress") or "S", "section": r["section"], "chord": r["chord"],
                "phrase": r.get("phrase", ""), "motif": r.get("motif", ""), "phrase_last": False,
                "anticipation": r.get("anticipation") == "Y",
                "strong": step in STRONG_STEPS or r.get("anticipation") == "Y",
            })
    for a, b in zip(notes, notes[1:]):
        a["phrase_last"] = a["phrase"] != b["phrase"]
    if notes:
        notes[-1]["phrase_last"] = True
    return notes


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--key", default="G", choices=sorted(KEY_PC))
    ap.add_argument("--bpm", type=float, default=None)
    ap.add_argument("--tonic-floor", type=int, default=55,
                    help="lowest MIDI note the tonic may sit on (55 = G3, lower voice; 60 = C4 higher voice)")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--csv", type=Path)
    ap.add_argument("--check", action="store_true", help="print the rule check")
    ap.add_argument("--check-csv", type=Path, help="check an existing melody CSV instead of rendering")
    ap.add_argument("--rules", type=Path, default=HERE / "rules.json")
    args = ap.parse_args(argv)
    rules = load_rules(args.rules)
    if args.check_csv:
        notes = read_csv_notes(args.check_csv)
        print(json.dumps(check(notes, rules, tonic_midi_for(args.key, args.tonic_floor)), indent=2))
        return
    notes, chord_at, moved, tonic = render(rules, args.key, args.tonic_floor)
    bpm = args.bpm or rules["example_song"]["bpm"]
    out = args.out or Path(f"topline_{args.key}.mid")
    write_midi(out, notes, chord_at, args.key, bpm, f"StudioMind topline example in {args.key}", tonic)
    print(f"key {args.key}: tonic {name(tonic)}, {len(chord_at)} bars, {len(notes)} notes, "
          f"{moved} moved to fit the chords -> {out}")
    if args.csv:
        write_csv(args.csv, notes)
    if args.check:
        print(json.dumps(check(notes, rules, tonic), indent=2))


if __name__ == "__main__":
    main()
