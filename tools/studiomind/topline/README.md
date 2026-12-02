# StudioMind topline rules

Key-independent rules for writing pop toplines (lead vocal melodies), with a
renderer, a rule checker, a composer that turns the rules into many
rule-checked melodies, and a dataset writer for training a melody model.
Standard library only.

| File | What it is |
| --- | --- |
| `rules.json` | Schema `studiomind.topline/0.1`: 40 rules with sources and provenance, section profiles, check thresholds, generator settings, the worked example's motifs, 57 sources, unreachable sources, YouTube lessons worth a transcript |
| `topline.py` | Renders the worked example in any key to MIDI and CSV, and checks a melody against the rules (`--check`, `--check-csv`) |
| `compose.py` | Procedural composer: builds songs from the generator block (chord loops, rhythm cells, phrase plans, ranges, chord-tone snapping) and keeps only songs that pass every check |
| `make_dataset.py` | Writes N composed songs as key-free JSON lines (`songs.jsonl`) and optionally as MIDI in random keys and registers |
| `test_topline.py` | 12 tests (`python3 -m unittest test_topline`) |
| `CHATGPT_HANDOFF.md` | One-file knowledge pack for ChatGPT or another model |
| `examples/` | Worked example in G and Bb (MIDI, CSV) and a note-by-note comparison |

## Conventions

- Pitch is a scale-degree token relative to the tonic: `1`..`7`, `+` per
  octave up, `-` per octave down (`5-` is the 5th below the tonic). The key and
  register are only applied at render time (`--key`, `--tonic-floor`).
- Chords are Roman numerals per bar in a major key. A note is labelled against
  the current chord as R, 3, 5 or a tension (7, 9, 11, 13).
- 16 steps per 4/4 bar. Beats 1 and 3 (steps 0 and 8) are strong. A note on the
  last 8th held over the barline is an anticipation of the next chord.
- `S` and `w` mark stressed and weak syllable slots for the lyric generator.
- Each rule has `provenance`: `source` (stated by the cited sources) or
  `idiom` (a working number chosen for StudioMind where sources give only the
  idea). All numeric thresholds and generator settings are idiom.

## Use

```
python3 topline.py --key Bb --out example_Bb.mid --csv example_Bb.csv --check
python3 compose.py --n 5 --key E --midi-dir composed/
python3 make_dataset.py --n 5000 --out dataset/ --midi
```

## Worked example

24 bars at 100 BPM: verse `I V vi IV` x2, pre-chorus `vi IV I V`, chorus
`IV I V vi` x2, post-chorus `IV I V vi` (the same chorus loop as the string
layering example, so the two packs can play together). It shows a call and
answer verse that starts after the downbeat, a rising pre-chorus sequence that
ends unresolved on 7 with a rest before the hook, a tresillo-rhythm hook that
starts high and steps down, a sequence of the hook a step lower, the hook
again, a climax that resolves to the tonic, and a one-bar post-chorus chop
moved down a step to fit the V chord. It passes every check with no notes
moved.

## Limits

- Major keys and diatonic notes only; no blue notes, minor keys or modal mixture yet.
- No bridge section, no lyrics (stress slots only), no melisma.
- Variation techniques implemented: repeat, sequence, re-ending, re-fitting to
  new chords, climax lift. Inversion, fragmentation and rhythmic displacement
  are described in the rules but not generated yet.
- Composed songs are rule-correct but generic; about 60% of drafts pass the checks.
- The model that will train on `songs.jsonl` is not chosen yet.
