"""Tests for the StudioMind topline rules, renderer, composer and dataset writer.

Run: python3 -m unittest test_topline
"""
import json
import tempfile
import unittest
from pathlib import Path

import compose
import make_dataset
import topline as tl

RULES = tl.load_rules()
KEYS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]


class RulesFile(unittest.TestCase):
    def test_every_rule_cites_known_sources_and_has_provenance(self):
        ids = {s["id"] for s in RULES["sources"]}
        for r in RULES["rules"]:
            self.assertIn(r["provenance"], ("source", "idiom"), r["id"])
            for s in r["sources"]:
                self.assertIn(s, ids, r["id"])
            if r["provenance"] == "source":
                self.assertTrue(r["sources"], r["id"])

    def test_tokens_round_trip(self):
        for steps in range(-7, 15):
            self.assertEqual(tl.parse_token(tl.token(steps)), steps)
        self.assertEqual(tl.parse_token("5-"), -3)
        self.assertEqual(tl.parse_token("1+"), 7)


class WorkedExample(unittest.TestCase):
    def test_passes_every_check_and_moves_nothing(self):
        notes, _, moved, tonic = tl.render(RULES, "G")
        self.assertEqual(moved, 0)
        self.assertEqual(tl.check(notes, RULES, tonic)["issues"], [])

    def test_same_degrees_in_every_key_and_transposes_exactly(self):
        base, _, _, tonic_g = tl.render(RULES, "G")
        for key in KEYS:
            notes, _, _, tonic = tl.render(RULES, key)
            self.assertEqual([n["degree"] for n in notes], [n["degree"] for n in base])
            shift = tonic - tonic_g
            self.assertEqual([n["midi"] - shift for n in notes], [n["midi"] for n in base], key)
            for n in notes:
                self.assertEqual((n["midi"] - tl.KEY_PC[key]) % 12, tl.MAJOR[n["steps"] % 7], key)

    def test_chorus_holds_the_highest_note_and_verse_the_lowest(self):
        notes, _, _, _ = tl.render(RULES, "Bb")
        top = max(n["midi"] for n in notes)
        low = min(n["midi"] for n in notes)
        self.assertIn("chorus", {n["section"] for n in notes if n["midi"] == top})
        self.assertIn("verse", {n["section"] for n in notes if n["midi"] == low})

    def test_strong_beats_are_chord_tones(self):
        notes, _, _, _ = tl.render(RULES, "E")
        for n in notes:
            if n["strong"]:
                self.assertIn(n["chord_tone"], ("R", "3", "5"), n)

    def test_midi_and_csv_round_trip(self):
        notes, chord_at, _, tonic = tl.render(RULES, "Bb")
        with tempfile.TemporaryDirectory() as d:
            mid, csvp = Path(d) / "x.mid", Path(d) / "x.csv"
            tl.write_midi(mid, notes, chord_at, "Bb", 100, "t", tonic)
            tl.write_csv(csvp, notes)
            data = mid.read_bytes()
            self.assertEqual(data[:4], b"MThd")
            self.assertEqual(data.count(b"MTrk"), 3)
            back = tl.read_csv_notes(csvp)
            self.assertEqual(len(back), len(notes))
            self.assertEqual(tl.check(back, RULES, tonic)["issues"], [])


class Checker(unittest.TestCase):
    def test_flags_a_verse_that_peaks_above_the_chorus(self):
        notes, _, _, tonic = tl.render(RULES, "G")
        bad = [dict(n) for n in notes]
        for n in bad:
            if n["section"] == "verse":
                n["steps"] += 7
        issues = tl.check(bad, RULES, tonic)["issues"]
        self.assertTrue(any("peak" in i or "highest" in i or "range" in i for i in issues))

    def test_flags_weak_syllable_on_beat_one(self):
        notes, _, _, tonic = tl.render(RULES, "G")
        bad = [dict(n) for n in notes]
        first = next(n for n in bad if n["pos"] == 0)
        first["stress"] = "w"
        self.assertTrue(any("weak syllable on beat 1" in i for i in tl.check(bad, RULES, tonic)["issues"]))


class Composer(unittest.TestCase):
    def test_composed_songs_pass_checks_and_differ(self):
        songs = list(compose.compose_songs(RULES, 20, seed=11))
        sigs = {tuple((n["abs_step"], n["steps"]) for n in notes) for notes, _, _ in songs}
        self.assertEqual(len(sigs), 20)
        for notes, chord_at, _ in songs:
            self.assertEqual(tl.check(notes, RULES)["issues"], [])
            self.assertEqual(notes[-1]["abs_step"] // 16 < len(chord_at), True)

    def test_deterministic_for_a_seed(self):
        a = [n["steps"] for n in next(compose.compose_songs(RULES, 1, seed=3))[0]]
        b = [n["steps"] for n in next(compose.compose_songs(RULES, 1, seed=3))[0]]
        self.assertEqual(a, b)


class Dataset(unittest.TestCase):
    def test_writes_jsonl_and_midi(self):
        with tempfile.TemporaryDirectory() as d:
            make_dataset.main(["--n", "5", "--out", d, "--midi"])
            lines = Path(d, "songs.jsonl").read_text().splitlines()
            self.assertEqual(len(lines), 5)
            rec = json.loads(lines[0])
            self.assertEqual(rec["schema"], "studiomind.topline_song/0.1")
            self.assertTrue(all("degree" in n and "chord" in n for n in rec["notes"]))
            self.assertEqual(len(list(Path(d, "midi").glob("*.mid"))), 5)


if __name__ == "__main__":
    unittest.main()
