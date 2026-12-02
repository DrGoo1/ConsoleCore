#!/usr/bin/env python3
"""Turn the topline rules into a training set: many rule-checked melodies.

Writes, for each song that passes every check in rules.json:
  - one JSON line in songs.jsonl, key-free (scale degrees, chords as Roman
    numerals, 16th-note grid, stress marks, section and phrase labels), and
  - optionally a MIDI file rendered in a random key and register, for models
    that read MIDI (melody track, chord guide track, section markers).

The format is model-agnostic on purpose: the model StudioMind trains is not
chosen yet. Any symbolic model can tokenise songs.jsonl, or read the MIDI.

Usage:
    python3 make_dataset.py --n 2000 --out dataset/ --midi
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

import compose
import topline as tl

KEYS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]


def song_record(notes: list[dict], chord_at: list, seed: int, index: int, attempts: int,
                rules: dict) -> dict:
    report = tl.check(notes, rules)
    return {
        "schema": "studiomind.topline_song/0.1",
        "id": f"synthetic-{seed}-{index:06d}",
        "origin": "synthetic: compose.py from rules.json (no real song material)",
        "rules_schema": rules["schema"],
        "meter": "4/4", "steps_per_bar": tl.STEPS_PER_BAR,
        "bars": [{"bar": i + 1, "section": s, "chord": c} for i, (s, c) in enumerate(chord_at)],
        "notes": [{
            "bar": n["bar"] + 1, "step": n["pos"], "len": n["len"], "degree": tl.token(n["steps"]),
            "scale_steps": n["steps"], "chord": n["chord"], "chord_tone": tl.chord_label(n["steps"], n["chord"]),
            "stress": n["stress"], "section": n["section"], "phrase": n["phrase"], "role": n["role"],
            "anticipation": n["anticipation"],
        } for n in notes],
        "metrics": {k: v for k, v in report.items() if k != "issues"},
        "attempts": attempts,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--n", type=int, default=500)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--out", type=Path, default=Path("dataset"))
    ap.add_argument("--midi", action="store_true", help="also render each song to MIDI in a random key")
    ap.add_argument("--tonic-floors", default="55,60", help="registers to pick from (MIDI floor for the tonic)")
    args = ap.parse_args(argv)
    rules = tl.load_rules()
    args.out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(args.seed)
    floors = [int(f) for f in args.tonic_floors.split(",")]
    tries = 0
    with (args.out / "songs.jsonl").open("w") as fh:
        for i, (notes, chord_at, attempts) in enumerate(compose.compose_songs(rules, args.n, args.seed)):
            tries += attempts
            fh.write(json.dumps(song_record(notes, chord_at, args.seed, i, attempts, rules)) + "\n")
            if args.midi:
                key, floor = rng.choice(KEYS), rng.choice(floors)
                tonic = tl.tonic_midi_for(key, floor)
                tl.finish_notes(notes, tonic)
                bpm = rng.choice((84, 92, 100, 108, 116, 124))
                (args.out / "midi").mkdir(exist_ok=True)
                tl.write_midi(args.out / "midi" / f"{i:06d}_{key}.mid", notes, chord_at, key, bpm,
                              f"StudioMind synthetic topline {i}", tonic)
    meta = {"songs": args.n, "attempts": tries, "acceptance": round(args.n / tries, 3),
            "seed": args.seed, "rules_schema": rules["schema"]}
    (args.out / "dataset_info.json").write_text(json.dumps(meta, indent=2))
    print(f"{args.n} songs ({meta['acceptance']:.0%} of attempts passed the checks) -> {args.out}")


if __name__ == "__main__":
    main()
