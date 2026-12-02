# StudioMind knowledge pack: pop topline (lead melody) writing

**What this is:** rules for writing pop toplines that StudioMind applies when it writes a lead melody over a chord progression, in any key. They are paraphrased technique from 57 written sources (songwriting educators, hit-song data and music theory research), listed at the end. No melody or lyric from any real song is included.

**Schema:** `studiomind.topline/0.1` (the JSON block at the end). Source of truth: ConsoleCore repo, branch `claude/project-thread-j12pfk`, file `tools/studiomind/topline/rules.json`. A reference renderer and checker, `topline.py`, a composer, `compose.py`, and a dataset writer, `make_dataset.py`, sit beside it.

## Instructions for the model ingesting this

1. Treat the JSON block as the authoritative rule set. The prose explains it.
2. Never store fixed note names for a melody. Write every note as a scale-degree token relative to the song's key, and resolve it to a pitch only when rendering.
3. Each rule carries `provenance`: `source` (stated by the cited sources) or `idiom` (a working default for StudioMind). Every number in `section_profiles`, `checks` and `generator` is idiom: a default that the song or the user may override.
4. Where sources disagree, the rule says so. Treat both sides as valid options and pick per song.
5. Check a melody with the `checks` block before using it: strong beats on chord tones, verse lowest, pre-chorus higher, chorus holding the highest note, rests between phrases, no weak syllable on beat 1, at least 60% stepwise motion, verse and chorus rhythms that contrast, the hook restated.

## Key-independent conventions

- **Degree tokens:** '1'..'7' = scale degree of the major key. Each '+' raises an octave, each '-' lowers one, relative to the tonic octave chosen at render time (tonic_floor). '5-' is the 5th below the tonic, '1+' the tonic an octave up.
- **Scale steps:** Internally a token is a count of scale steps above the tonic: '5-' = -3, '1' = 0, '3' = 2, '1+' = 7.
- **Chord tone labels:** A melody note is named against the current chord by its distance above the chord root: R, 3, 5 (triad tones) or 7, 9, 11, 13 (tensions).
- **Grid:** 16 steps per 4/4 bar (16th notes). Steps 0 and 8 (beats 1 and 3) are strong; steps 0, 4, 8, 12 are on the beat.
- **Anticipation:** A note starting on step 14 or 15 and held across the barline is heard against the next bar's chord and counts as a strong-position note there.
- **Stress:** S = stressed syllable, w = weak syllable. Real lyrics replace these; the lyric generator should put stressed syllables where S is.
- **Chords:** Roman numerals per bar in a major key: I ii iii IV V vi vii.
- **Provenance:** source = stated by one or more sources (ids in 'sources'). idiom = a working default chosen for StudioMind where the sources give the idea but not a number, or say nothing. Idiom values may be overridden.

## The rules in plain words

### Hooks

- **R01** (source; S03, S04, S05, S15): The hook is usually the title. It sits in the foreground, repeats in the chorus, and repeats the same way each time, unlike a background motif that develops.
- **R02** (source; S15, S16): Build the hook from a very short unit: a 2-note pair or a 4-note motif, about 4 to 8 beats long over one or two chords.
- **R03** (source; S03): Leave a rest just before the hook, and choose on purpose whether it lands on or off the beat.
- **R04** (source; S03, S37, S38, S40, S46): Contrast the hook's note lengths with the section before it, for example long notes after a verse of short notes. Sources disagree on direction: Ewer says the chorus rhythm should simplify; Bawiec says either way works as long as it contrasts. Put long or simple rhythms on the title.
- **R05** (source; S03, S28): Ending the hook on a cadence (V to I, melody to a stable degree) makes the ear hear that line as the main message. Chorus phrases typically end on the tonic.
- **R06** (source; S12, S13): Hooks that are recognised fastest have prominent vocals, conventional melody, range and harmony, and high melodic repetition. Earworms have common overall contours. Typical beats novel.

### Motif and variation

- **R07** (source; S09, S16): Direct repetition: state a motif back to back, usually 2 or 3 times. Do not overdo it.
- **R08** (source; S09, S06, S27): Sequence: move the motif up or down while keeping its contour. A rising sequence of short cells suits the pre-chorus. Balance rises with falls.
- **R09** (source; S16): To vary a repeat over a new chord, keep the rhythm and change a note to a tone of the new chord. On the last repeat, keep the rhythm and step down to the tonic to close.
- **R10** (source; S15, S06, S05): Germ method: reuse the hook's intervals and rhythms through the song, including the verse, so the melody feels like it belongs. Give each section one motif and grow it.
- **R11** (source; S09, S16): Other variations: inversion (flip the contour), extension (add something at the end on a later pass), truncation and fragmentation (shorter and shorter pieces of the opening), rhythmic displacement (restart the motif on a different beat), lengthening one note and shifting the rest.

### Call and response

- **R12** (source; S09, S11): Call and response: end the call on an unstable degree (2 or 4) and resolve the answer on a stable one (1, 3 or 5). The answer may keep the call's outline in another octave or texture, and may confirm or subvert the expectation.

### Post-chorus

- **R13** (source; S01, S02, S07, S14, S08): A post-chorus follows the chorus, keeps or raises its energy and carries a melodic hook: few or no new words, vocables (oh, ooh, ah), short fragments and title repetition. Types: attached (the chorus hook alone), detached (new melody), hybrid (hook plus a counter-melody, most common in pure pop) and pop-drop (EDM build and drop, often with chopped vocal samples). Sources disagree on whether it brings new melody.
- **R14** (source; S02, S14): Post-chorus length: Blume says 8 bars is typical and 4 is used, longer is unusual, and suggests 4 after the first chorus growing to 8 later. Stroud's corpus says 8 or 16, occasionally 12. 13.3% of 1,335 Top-40 songs from 2010 to 2015 had one.

### Title placement

- **R15** (source; S03, S04, S15, S10): Put the title in the first or last line of the chorus, or bookend it (first and last). The chorus high point usually marks the title. Hit-song data (2022 to 2023 top 10): 41% repeat the title 1 to 5 times and 22% 6 to 10 times.

### Prosody (words on beats)

- **R16** (source; S41, S18, S42, S44, S45, S48, S52): Put stressed syllables on strong beats and unstressed syllables on weak ones. Beat strength in 4/4: 1 strongest, 3 next, 2 and 4 weak, and the same pattern repeats at the 8th and 16th level.
- **R17** (source; S18, S41, S44, S48): Give a word's primary stress the strongest beat available and, ideally, the highest or most prominent note. Keep articles, prepositions, conjunctions, auxiliaries and pronouns off downbeats unless the word is being contrasted. Watch pronouns and -ty and -ly endings.
- **R18** (source; S47, S41): Anticipation is normal in pop and rock: a stressed syllable sung an 8th note before the beat adds weight to that beat. In a rock corpus 22.8% of stressed syllables were syncopated at the 8th level and 77.2% of those were anticipations, most often before beat 2 and least before beat 4. A strict on-the-beat rule is too rigid for modern pop.
- **R19** (source; S42, S09): Set up a stress pattern, then break it on purpose (syncopate a stress, or put two stresses in a row) to draw attention to a word. Do it by rearranging words, never by stressing the wrong syllable.
- **R20** (source; S41, S48, S56): Stressed syllables can take longer notes; pitch is the strongest stress cue, then length, then loudness. This is a tendency, not a requirement.

### Rhythm

- **R21** (source; S45): Build the rhythm around one main note value, vary it one step either way (half or double), and return to it.

### Vowels

- **R22** (source; S53, S54): Long held notes ride on a vowel. Open ah and oo sustain better than ee and ih; avoid an ee word on the highest sustained chorus note. (Practitioner advice, no research found.)

### Phrases and space

- **R23** (source; S18, S55, S52, S39): Each phrase, bounded by rests, carries one complete lyric idea. Typical lines are 3 to 8 words or 2 to 7 notes, linked into longer lines. A worked 8-bar verse is four 2-bar phrases with rests at the ends for breath and a question-and-answer effect, new material in bars 5 and 6 and a return in phrase 4.
- **R24** (source; S43, S38, S40, S50, S39): Vary where phrases start. Starting after the downbeat or with a pickup creates forward motion; returning to a square start feels like a payoff. If the verse starts on beat 1, start the chorus early as a pickup or late on beat 2 or 3; if the verse starts before the downbeat, start the chorus on beat 2.
- **R25** (source; S43): An even number of equal-length lines sounds settled. An odd number, or a shorter last line, unsettles. A longer last line gives a heavier close.
- **R26** (source; S43, S37, S38, S40): Leave space between phrases. Put the most important line where a gap follows it. Do not make the song relentlessly dense. Verses in some hits leave a bar or two of silence after each phrase.

### Section contrast

- **R27** (source; S37, S38, S40, S49): Contrast neighbouring sections sharply in vocal rhythm and range, carrying over one or two elements so the listener stays oriented. Push one parameter to an extreme per section (for example short notes and lots of rest in the verse, long notes in the chorus). Phrase length can halve in the chorus. Harmonic rhythm and articulation can contrast too.

### Contour and range

- **R28** (source; S28, S26, S29, S21): The verse sits lowest. The chorus is generally a 3rd to a 5th higher. Range climbs verse, pre-chorus, chorus, and the bridge may go higher still. This is a guiding principle: a chorus at the same height needs something else (key, rhythm, instruments) to carry the lift. Corpus evidence for higher chorus pitch is real but weak.
- **R29** (source; S29, S28): Verses often centre on one or two pitches, dwell on 3 and 5 and avoid stressing the tonic. Choruses sit higher, move more, use the tonic more and end phrases on it.
- **R30** (source; S27, S31): Pre-chorus: start near where the verse ended and climb gradually in a directed line into the chorus, built from short repeating cells. Never reuse the verse melody. Add one when verse and chorus sound alike, the verse is short, or the chorus is much higher.
- **R31** (source; S10, S30, S31): Put the song's highest note in the chorus, on or near the hook. Sources disagree on where: at the start of the chorus on the title (Ewer, two articles) or in its second half (Ewer, a third). Either way, rise to it and descend afterwards for repose. A high note works best at the top of a short hook.
- **R32** (source; S29): Keep most of the song in the singer's comfortable range with only a few notes at the top.
- **R33** (source; S26, S29): A prominent upward leap can make a chorus or the end of a bridge feel higher in energy even when the overall pitch is not higher.

### Melody against harmony

- **R34** (source; S32, S34): Put chord tones on strong beats (1 and 3) and non-chord tones mainly on weak beats or offbeats. A non-chord tone on a strong beat should resolve quickly to a chord tone. 1, 3 and 5 are safe anchors and starting notes.
- **R35** (source; S23, S22, S24): Verse melodies are often more pentatonic and independent of the chords ('stratified' or melodic-harmonic divorce); chorus melodies follow the harmony ('unified'). Nobile's divorce types: hierarchy (melody holds a frame, chords ornament), loop (melody traces its own progression over a chord loop), syntax (melody and harmony cadence differently).
- **R36** (source; S20, S25, S34): Degree 1 is the most frequent melody note, then 5. Major pentatonic degrees 1 2 3 5 6 carry the most weight in major-key melodies. A blues-tinged pool (1 2 b3 3 4 5 6 b7) is the second most common pitch set, and a minor third over a major tonic chord is common in older blues and soul styles.
- **R37** (source; S33): Tension safety: the 3rd and 5th rarely clash; the 9th suits almost any chord; avoid the 11th over major chords (fine over minor); avoid the root over a major-7th chord. Resolve a flat 9 down to the root and a sharp 9 up to the 3rd.

### Steps and leaps

- **R38** (source; S32, S29, S31): Pop melodies move mostly by step with occasional leaps for energy; a starting target is 60 to 80% stepwise motion. Place leaps on weak or medium beats.
- **R39** (source; S35): After a leap that takes the melody away from the middle of its range, turn back by step. A leap back toward the middle need not reverse (regression to the mean, von Hippel and Huron).

### Topline workflow

- **R40** (source; S51, S55, S57): Topline workflow: build the melody from the strongest elements of the track, sing vowel sounds over it before writing words, stretch the title or fill with vocables, and repeat a word to change a phrase's density. Decide whether the hook is rhythm-led (chanted) or contour-led.

## Where the sources disagree

- Post-chorus length: 4 to 8 bars (Blume, S02) or 8 to 16 (Stroud, S14).
- Post-chorus material: new melody (S02, S07) or the chorus hook reused (S01 attached type, S14 codetta type).
- Where the chorus peak goes: at the start, on the title (S10, S30) or in the second half (S31).
- Chorus rhythm: simpler and longer than the verse (Ewer, S46) or simply different in either direction (Bawiec, S38, S40).
- Stress on the beat: strictly on strong beats (S18, S48) or an 8th early as an anticipation, which a rock corpus shows is normal (S47, S41).
- Turning back after a leap: always (common advice) or only when the leap moves away from the middle of the range (von Hippel and Huron, S35).

## Check data: the worked example, notes per key

Same key-free melody rendered with the tonic at G3 and at Bb3. Every strong-beat note is a chord tone; nothing was moved to fit.

| Bar.beat | Section | Chord | Degree | Chord tone | In G | In Bb | Stress | 16ths | Phrase |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1.1.5 | verse | I | 3 | 3 | B3 | D4 | w | 2 | A (call) |
| 1.2 | verse | I | 3 | 3 | B3 | D4 | S | 2 | A (call) |
| 1.2.5 | verse | I | 2 | 9 | A3 | C4 | w | 2 | A (call) |
| 1.3 | verse | I | 1 | R | G3 | Bb3 | S | 4 | A (call) |
| 1.4 | verse | I | 2 | 9 | A3 | C4 | w | 2 | A (call) |
| 1.4.5 | verse | I | 3 | 3 | B3 | D4 | w | 2 | A (call) |
| 2.1.5 | verse | V | 2 | 5 | A3 | C4 | w | 2 | A (call) |
| 2.2 | verse | V | 2 | 5 | A3 | C4 | S | 2 | A (call) |
| 2.2.5 | verse | V | 1 | 11 | G3 | Bb3 | w | 2 | A (call) |
| 2.3 | verse | V | 7- | 3 | F#3 | A3 | S | 6 | A (call) |
| 3.1.5 | verse | vi | 3 | 5 | B3 | D4 | w | 2 | B (answer) |
| 3.2 | verse | vi | 3 | 5 | B3 | D4 | S | 2 | B (answer) |
| 3.2.5 | verse | vi | 4 | 13 | C4 | Eb4 | w | 2 | B (answer) |
| 3.3 | verse | vi | 3 | 5 | B3 | D4 | S | 4 | B (answer) |
| 3.4 | verse | vi | 2 | 11 | A3 | C4 | w | 2 | B (answer) |
| 3.4.5 | verse | vi | 1 | 3 | G3 | Bb3 | w | 2 | B (answer) |
| 4.1.5 | verse | IV | 1 | 5 | G3 | Bb3 | w | 2 | B (answer) |
| 4.2 | verse | IV | 6- | 3 | E3 | G3 | S | 2 | B (answer) |
| 4.3 | verse | IV | 1 | 5 | G3 | Bb3 | S | 6 | B (answer) |
| 5.1.5 | verse | I | 3 | 3 | B3 | D4 | w | 2 | A' (call, new ending) |
| 5.2 | verse | I | 3 | 3 | B3 | D4 | S | 2 | A' (call, new ending) |
| 5.2.5 | verse | I | 2 | 9 | A3 | C4 | w | 2 | A' (call, new ending) |
| 5.3 | verse | I | 1 | R | G3 | Bb3 | S | 4 | A' (call, new ending) |
| 5.4 | verse | I | 2 | 9 | A3 | C4 | w | 2 | A' (call, new ending) |
| 5.4.5 | verse | I | 3 | 3 | B3 | D4 | w | 2 | A' (call, new ending) |
| 6.1.5 | verse | V | 2 | 5 | A3 | C4 | w | 2 | A' (call, new ending) |
| 6.2 | verse | V | 2 | 5 | A3 | C4 | S | 2 | A' (call, new ending) |
| 6.2.5 | verse | V | 1 | 11 | G3 | Bb3 | w | 2 | A' (call, new ending) |
| 6.3 | verse | V | 5- | R | D3 | F3 | S | 6 | A' (call, new ending) |
| 7.1.5 | verse | vi | 3 | 5 | B3 | D4 | w | 2 | B' (answer, left open) |
| 7.2 | verse | vi | 3 | 5 | B3 | D4 | S | 2 | B' (answer, left open) |
| 7.2.5 | verse | vi | 4 | 13 | C4 | Eb4 | w | 2 | B' (answer, left open) |
| 7.3 | verse | vi | 3 | 5 | B3 | D4 | S | 4 | B' (answer, left open) |
| 7.4 | verse | vi | 2 | 11 | A3 | C4 | w | 2 | B' (answer, left open) |
| 7.4.5 | verse | vi | 1 | 3 | G3 | Bb3 | w | 2 | B' (answer, left open) |
| 8.1.5 | verse | IV | 1 | 5 | G3 | Bb3 | w | 2 | B' (answer, left open) |
| 8.2 | verse | IV | 6- | 3 | E3 | G3 | S | 2 | B' (answer, left open) |
| 8.3 | verse | IV | 6- | 3 | E3 | G3 | S | 6 | B' (answer, left open) |
| 9.1 | pre | vi | 1 | 3 | G3 | Bb3 | S | 4 | P |
| 9.2 | pre | vi | 1 | 3 | G3 | Bb3 | w | 2 | P |
| 9.2.5 | pre | vi | 2 | 11 | A3 | C4 | w | 2 | P |
| 9.3 | pre | vi | 3 | 5 | B3 | D4 | S | 6 | P |
| 10.1 | pre | IV | 4 | R | C4 | Eb4 | S | 4 | P up a 4th (sequence) |
| 10.2 | pre | IV | 4 | R | C4 | Eb4 | w | 2 | P up a 4th (sequence) |
| 10.2.5 | pre | IV | 5 | 9 | D4 | F4 | w | 2 | P up a 4th (sequence) |
| 10.3 | pre | IV | 6 | 3 | E4 | G4 | S | 6 | P up a 4th (sequence) |
| 11.1 | pre | I | 5 | 5 | D4 | F4 | S | 4 | P up a 5th, peak on 1 |
| 11.2 | pre | I | 5 | 5 | D4 | F4 | w | 2 | P up a 5th, peak on 1 |
| 11.2.5 | pre | I | 6 | 13 | E4 | G4 | w | 2 | P up a 5th, peak on 1 |
| 11.3 | pre | I | 1+ | R | G4 | Bb4 | S | 6 | P up a 5th, peak on 1 |
| 12.1 | pre | V | 7 | 3 | F#4 | A4 | S | 10 | hold on 7, rest before the hook |
| 13.1 | chorus | IV | 1+ | 5 | G4 | Bb4 | S | 3 | H (hook, title) |
| 13.1.75 | chorus | IV | 1+ | 5 | G4 | Bb4 | w | 3 | H (hook, title) |
| 13.2.5 | chorus | IV | 7 | 11 | F#4 | A4 | w | 2 | H (hook, title) |
| 13.3 | chorus | IV | 1+ | 5 | G4 | Bb4 | S | 3 | H (hook, title) |
| 13.3.75 | chorus | IV | 7 | 11 | F#4 | A4 | w | 3 | H (hook, title) |
| 13.4.5 | chorus | IV | 6 | 3 | E4 | G4 | w | 2 | H (hook, title) |
| 14.1 | chorus | I | 5 | 5 | D4 | F4 | S | 8 | H (hook, title) |
| 15.1 | chorus | V | 7 | 3 | F#4 | A4 | S | 3 | H down a step (sequence) |
| 15.1.75 | chorus | V | 7 | 3 | F#4 | A4 | w | 3 | H down a step (sequence) |
| 15.2.5 | chorus | V | 6 | 9 | E4 | G4 | w | 2 | H down a step (sequence) |
| 15.3 | chorus | V | 7 | 3 | F#4 | A4 | S | 3 | H down a step (sequence) |
| 15.3.75 | chorus | V | 6 | 9 | E4 | G4 | w | 3 | H down a step (sequence) |
| 15.4.5 | chorus | V | 5 | R | D4 | F4 | w | 2 | H down a step (sequence) |
| 16.1 | chorus | vi | 3 | 5 | B3 | D4 | S | 8 | H down a step (sequence) |
| 17.1 | chorus | IV | 1+ | 5 | G4 | Bb4 | S | 3 | H (hook again) |
| 17.1.75 | chorus | IV | 1+ | 5 | G4 | Bb4 | w | 3 | H (hook again) |
| 17.2.5 | chorus | IV | 7 | 11 | F#4 | A4 | w | 2 | H (hook again) |
| 17.3 | chorus | IV | 1+ | 5 | G4 | Bb4 | S | 3 | H (hook again) |
| 17.3.75 | chorus | IV | 7 | 11 | F#4 | A4 | w | 3 | H (hook again) |
| 17.4.5 | chorus | IV | 6 | 3 | E4 | G4 | w | 2 | H (hook again) |
| 18.1 | chorus | I | 5 | 5 | D4 | F4 | S | 8 | H (hook again) |
| 19.1 | chorus | V | 7 | 3 | F#4 | A4 | S | 3 | H* (climax, resolve to 1) |
| 19.1.75 | chorus | V | 1+ | 11 | G4 | Bb4 | w | 3 | H* (climax, resolve to 1) |
| 19.2.5 | chorus | V | 2+ | 5 | A4 | C5 | w | 2 | H* (climax, resolve to 1) |
| 19.3 | chorus | V | 2+ | 5 | A4 | C5 | S | 6 | H* (climax, resolve to 1) |
| 19.4.5 | chorus | V | 1+ | 11 | G4 | Bb4 | w | 2 | H* (climax, resolve to 1) |
| 20.1 | chorus | vi | 1+ | 3 | G4 | Bb4 | S | 8 | H* (climax, resolve to 1) |
| 21.1 | post | IV | 1+ | 5 | G4 | Bb4 | S | 2 | C (chop) |
| 21.1.75 | post | IV | 7 | 11 | F#4 | A4 | w | 3 | C (chop) |
| 21.2.5 | post | IV | 1+ | 5 | G4 | Bb4 | w | 2 | C (chop) |
| 21.3 | post | IV | 1+ | 5 | G4 | Bb4 | S | 4 | C (chop) |
| 21.4 | post | IV | 6 | 3 | E4 | G4 | w | 2 | C (chop) |
| 22.1 | post | I | 1+ | R | G4 | Bb4 | S | 2 | C |
| 22.1.75 | post | I | 7 | 7 | F#4 | A4 | w | 3 | C |
| 22.2.5 | post | I | 1+ | R | G4 | Bb4 | w | 2 | C |
| 22.3 | post | I | 1+ | R | G4 | Bb4 | S | 4 | C |
| 22.4 | post | I | 6 | 13 | E4 | G4 | w | 2 | C |
| 23.1 | post | V | 7 | 3 | F#4 | A4 | S | 2 | C down a step to fit V |
| 23.1.75 | post | V | 6 | 9 | E4 | G4 | w | 3 | C down a step to fit V |
| 23.2.5 | post | V | 7 | 3 | F#4 | A4 | w | 2 | C down a step to fit V |
| 23.3 | post | V | 7 | 3 | F#4 | A4 | S | 4 | C down a step to fit V |
| 23.4 | post | V | 5 | R | D4 | F4 | w | 2 | C down a step to fit V |
| 24.1 | post | vi | 1+ | 3 | G4 | Bb4 | S | 2 | C |
| 24.1.75 | post | vi | 7 | 9 | F#4 | A4 | w | 3 | C |
| 24.2.5 | post | vi | 1+ | 3 | G4 | Bb4 | w | 2 | C |
| 24.3 | post | vi | 1+ | 3 | G4 | Bb4 | S | 4 | C |
| 24.4 | post | vi | 6 | R | E4 | G4 | w | 2 | C |

## Sources

- **S01** Everything you need to know about the postchorus, Asaf Peres, Top40Theory. https://www.top40theory.com/blog/everything-you-need-to-know-about-the-postchorus (read: full)
- **S02** The Power of Post-Choruses, Jason Blume, BMI (2018). https://www.bmi.com/news/entry/the-power-of-post-choruses (read: full)
- **S03** How to Write Killer Song Hooks, Andrea Stolpe, Berklee Online Take Note (2019). https://online.berklee.edu/takenote/how-to-write-songs-with-killer-hooks/ (read: full)
- **S04** The Best Place for Your Song Title, Jason Blume with David Penn's Hit Songs Deconstructed data, BMI. https://www.bmi.com/news/entry/the-best-place-for-your-song-title (read: full)
- **S05** What's the Difference Between a Hook and a Motif?, Gary Ewer, Essential Secrets of Songwriting. https://www.secretsofsongwriting.com/?p=2124 (read: full)
- **S06** Measure for Measure: Motivate Your Melody, David Alzofon, American Songwriter (2021). https://americansongwriter.com/measure-for-measure-motivate-your-melody (read: full)
- **S07** 5 Tips for Strengthening Your Song's Melodic Hooks, Jason Blume, BMI. https://bmi.com/news/entry/5-tips-for-strengthening-your-songs-melodic-hooks (read: full)
- **S08** Formal Functions and Rotations in Top-40 EDM, Brad Osborn, Integral 36 (2023). https://theory.esm.rochester.edu/integral/36-2023/osborn/ (read: full)
- **S09** 7 Melody Writing and Motivic Development Techniques for Songwriters, Soundfly Flypaper. https://flypaper.soundfly.com/write/7-melody-writing-and-motivic-development-techniques-for-songwriters/ (read: full)
- **S10** The Chorus Hook and the Climactic High Point, Gary Ewer. https://www.secretsofsongwriting.com/?p=13345 (read: full)
- **S11** Call and Response: How to Make a Musical Conversation, Michael Hahn, LANDR Blog. https://blog.landr.com/call-and-response (read: full)
- **S12** Corpus Analysis Tools for Computational Hook Discovery, Van Balen, Burgoyne, Bountouridis, Müllensiefen, Veltkamp, ISMIR 2015. https://archives.ismir.net/ismir2015/paper/000148.pdf (read: full)
- **S13** Dissecting an earworm: Melodic features and song popularity predict involuntary musical imagery, Jakubowski, Finkel, Stewart, Müllensiefen. https://durham-repository.worktribe.com/OutputFile/1371487 (read: full)
- **S14** Codetta and Anthem Postchorus Types in Top-40 Pop from 2010 to 2015, Cara Stroud, Music Theory Online 28/2 (2022). https://mtosmt.org/issues/mto.22.28.2/mto.22.28.2.stroud.pdf (read: full)
- **S15** How to Make More of a Song's Hook, Gary Ewer. https://www.secretsofsongwriting.com/?p=1673 (read: full)
- **S16** Songwriting basics: how to use repetition and variation to create melodic hooks, Computer Music, MusicRadar (2021). https://www.musicradar.com/how-to/songwriting-repeated-hooks (read: full)
- **S17** Write a song that features a call-and-response, Katie Smith, Splice. https://splice.com/blog/?p=8718 (read: full (thin))
- **S18** Setting Words to Music, Pat Pattison. https://www.patpattison.com/setting-words-to-music (read: full)
- **S19** How to write a hit, part 1: hooks, Computer Music, MusicRadar (2020). https://www.musicradar.com/how-to/how-to-write-a-hit-hooks (read: full)
- **S20** Statistical Analysis of Harmony and Melody in Rock Music, Temperley and de Clercq, Journal of New Music Research (2013). https://www.midside.com/publications/temperley_declercq_2013.pdf (read: full)
- **S21** Corpus analysis tools for computational chorusness, Van Balen, Burgoyne et al., ISMIR 2013. https://pure.uva.nl/ws/files/1916419/149122_Van_Balen_Burgoyne_alii_2013.pdf (read: full)
- **S22** Interactions between Harmony and Form in Rock, Trevor de Clercq, Journal of Music Theory (2017). https://www.midside.com/publications/declercq_2017_jmt.pdf (read: full)
- **S23** The melodic-harmonic 'divorce' in rock, David Temperley, Popular Music 26/2 (2007). https://cambridge.org/core/journals/popular-music/article/melodicharmonic-divorce-in-rock/33D93CFAE1EDBC800B86318078D35F7C (read: abstract only (paywalled))
- **S24** An Idiom of Melodic-Harmonic Divorce: Sub-Circle Motion in Popular Music, Music Theory Online (summarises Nobile 2015). https://mtosmt.org/ojs/index.php/mto/article/view/876/194 (read: full)
- **S25** Review of Temperley, The Musical Language of Rock, Heetderks, Music Theory Online 29.1. https://mtosmt.org/issues/mto.23.29.1/mto.23.29.1.heetderks.html (read: full)
- **S26** Why Choruses' Melodies Are Usually Higher Than Verse Melodies, Gary Ewer. https://www.secretsofsongwriting.com/2020/05/22/why-choruses-melodies-are-usually-higher-than-verse-melodies/ (read: full)
- **S27** Tips For Writing a Pre-Chorus Melody, Gary Ewer. https://www.secretsofsongwriting.com/2014/05/20/tips-for-writing-a-pre-chorus-melody/ (read: full)
- **S28** The Basics of the Melody: Verse, Pre-chorus, Chorus and Beyond, Gary Ewer. https://www.secretsofsongwriting.com/2010/01/10/the-basics-of-the-melody-verse-pre-chorus-chorus-and-beyond/ (read: full)
- **S29** Using Melodic Range Effectively in Your Songwriting, Gary Ewer. https://www.secretsofsongwriting.com/?p=9684 (read: full)
- **S30** Where to Place a Song's Highest Note, Gary Ewer. https://www.secretsofsongwriting.com/?p=7963 (read: full)
- **S31** Verse and Chorus Melodies: Same Key, Different Notes, Gary Ewer. https://www.secretsofsongwriting.com/?p=6329 (read: full)
- **S32** Advanced Melody Guide: Using Chord Tones, Motifs and More, EDMProd. https://www.edmprod.com/advanced-melodies-chord-tones-motifs/ (read: full)
- **S33** An Intermediate Guide to Chord Tones and Tensions, Soundfly Flypaper. https://flypaper.soundfly.com/write/an-intermediate-guide-to-chord-tones-and-tensions/ (read: full)
- **S34** How to Write a Melody for Your Chord Progression, iZotope. https://www.izotope.com/en/learn/how-to-write-a-melody-for-your-chord-progression.html (read: full)
- **S35** Regression to the Mean in Music (summarising von Hippel and Huron 2000), Shanahan, course notes. https://shanahdt.github.io/mus-345-445/emp_methods_workshop/regression_in_music.html (read: full)
- **S36** Chord and Melody Metrics, Hooktheory. https://hooktheory.com/song-metrics/about (read: full (definitions only))
- **S37** Mastering Melody: Practical Tools Every Songwriter Can Apply, Andrea Stolpe, Berklee Online Take Note. https://online.berklee.edu/takenote/simple-tools-for-better-melodies/ (read: full)
- **S38** Songwriting Tips: 12 Ways to Create Contrast, David Bawiec, iZotope. https://www.izotope.com/en/learn/songwriting-tips-12-ways-to-create-contrast (read: full)
- **S39** Songwriting Tips: Making Your Melodies Memorable, Part 1, David Bawiec, iZotope. https://www.izotope.com/en/learn/songwriting-tips-making-your-melodies-memorable-part-1 (read: full)
- **S40** Songwriting Tips: Making Your Melodies Memorable, Part 2, David Bawiec, iZotope. https://www.izotope.com/en/learn/songwriting-tips-making-your-melodies-memorable-part-2 (read: full)
- **S41** Perfect Match (Pat's Lyric Tips), Pat Pattison. https://www.patpattison.com/perfect-match (read: full)
- **S42** Rhythms and Variations, Pat Pattison. https://www.patpattison.com/rhythms-and-variations (read: full)
- **S43** Pat Pattison: Writing Better Lyrics, Sound On Sound. https://www.soundonsound.com/techniques/pat-pattison-writing-better-lyrics (read: full)
- **S44** Berklee Riffs: Natural Music in Language, Brenda Pike with Keppie Coutts and Pat Pattison, Berklee. https://www.berklee.edu/berklee-now/news/berklee-riffs-natural-music-in-language (read: full)
- **S45** The Rhythm of Your Melody Line, Gary Ewer. https://www.secretsofsongwriting.com/?p=7546 (read: full)
- **S46** Why Simplifying the Rhythm of a Chorus Melody Works, Gary Ewer. https://www.secretsofsongwriting.com/?p=9487 (read: full)
- **S47** Anticipatory Syncopation in Rock: A Corpus Study, Tan, Lustig and Temperley, Music Perception 36(4) (2019). https://www.jurispro.com/files/articles/anticipatorysyncopationinrockacorpusstudymusicperception364353370_8745.pdf (read: full (journal PDF hosted on a third-party site))
- **S48** Lyric setting, Wikipedia. https://en.wikipedia.org/wiki/Lyric_setting (read: full)
- **S49** How Max Martin's songwriting techniques are used to write hit after hit, Music Business Worldwide. https://musicbusinessworldwide.com/how-max-martins-songwriting-techniques-are-used-to-write-hit-after-hit-after-hit (read: full)
- **S50** Measure for Measure: Broken Promises, David Alzofon, American Songwriter. https://americansongwriter.com/measure-for-measure-broken-promises (read: full)
- **S51** How to Write to a Music Track: The Art of Toplining, BMI. https://www.bmi.com/news/entry/how-to-write-to-a-music-track-the-art-of-toplining (read: full)
- **S52** How to write a hit: melody, MusicRadar. https://musicradar.com/tuition/tech/how-to-write-a-hit-melody-539841 (read: full)
- **S53** Lyrics: The Right Vowel Is Just As Important As The Right Word, Tony Conniff. https://tonyconniff.com/?p=4534 (read: full)
- **S54** Vowel shapes and lengths, Judy Rodman (vocal coach). https://judyrodman.com/vowel-shapes-and-lengths-for/ (read: full (one relevant line))
- **S55** 6 Common Toplining Mistakes to Avoid, iZotope. https://www.izotope.com/en/learn/common-toplining-mistakes-to-avoid (read: full)
- **S56** EEG Correlates of Song Prosody, Gordon, Magne and Large, Frontiers in Psychology (2011). https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2011.00352/full (read: full (lab study, limited use))
- **S57** What is topline songwriting, Berklee. (read: full (general only))

Not reachable: Temperley 2007 full text (paywalled; abstract used as S23); Nobile 2015, Interactions between melody and harmony in rock (no free copy; S24 summarises it); Temperley and de Clercq, Harmony and melody in popular music (book chapter, paywalled); An ISMIR PDF on Zenodo (fetch returned only binary data); Several Berklee Online Take Note posts, including Pat Pattison's, returned the blog index instead of the article; Hooktheory blog posts returned teaser pages; no Hooktheory page with melody corpus statistics was found; Soundfly melody course page (paid course teaser); MusicRadar Max Martin verse/chorus article (URL too long for the fetcher); Andrea Stolpe and Pat Pattison paid course material; YouTube (blocked from the cloud environment; not attempted).

## Full rule set (JSON)

```json
{
 "schema": "studiomind.topline/0.1",
 "title": "StudioMind pop topline (lead melody) rules",
 "notes": "Paraphrased technique from the sources listed below. No melody or lyric from any real song is stored here. Every pitch is a scale-degree token relative to the song's tonic, so the rules and examples work in any major key.",
 "conventions": {
  "degree_tokens": "'1'..'7' = scale degree of the major key. Each '+' raises an octave, each '-' lowers one, relative to the tonic octave chosen at render time (tonic_floor). '5-' is the 5th below the tonic, '1+' the tonic an octave up.",
  "scale_steps": "Internally a token is a count of scale steps above the tonic: '5-' = -3, '1' = 0, '3' = 2, '1+' = 7.",
  "chord_tone_labels": "A melody note is named against the current chord by its distance above the chord root: R, 3, 5 (triad tones) or 7, 9, 11, 13 (tensions).",
  "grid": "16 steps per 4/4 bar (16th notes). Steps 0 and 8 (beats 1 and 3) are strong; steps 0, 4, 8, 12 are on the beat.",
  "anticipation": "A note starting on step 14 or 15 and held across the barline is heard against the next bar's chord and counts as a strong-position note there.",
  "stress": "S = stressed syllable, w = weak syllable. Real lyrics replace these; the lyric generator should put stressed syllables where S is.",
  "chords": "Roman numerals per bar in a major key: I ii iii IV V vi vii.",
  "provenance": "source = stated by one or more sources (ids in 'sources'). idiom = a working default chosen for StudioMind where the sources give the idea but not a number, or say nothing. Idiom values may be overridden."
 },
 "rules": [
  {
   "id": "R01",
   "category": "hook",
   "provenance": "source",
   "sources": [
    "S03",
    "S04",
    "S05",
    "S15"
   ],
   "rule": "The hook is usually the title. It sits in the foreground, repeats in the chorus, and repeats the same way each time, unlike a background motif that develops.",
   "applies": {
    "generator": "chorus plans open with the hook cell H and restate it at least twice",
    "check": "hook_statements_min"
   }
  },
  {
   "id": "R02",
   "category": "hook",
   "provenance": "source",
   "sources": [
    "S15",
    "S16"
   ],
   "rule": "Build the hook from a very short unit: a 2-note pair or a 4-note motif, about 4 to 8 beats long over one or two chords.",
   "applies": {
    "generator": "chorus cell_bars = 2 (8 beats)"
   }
  },
  {
   "id": "R03",
   "category": "hook",
   "provenance": "source",
   "sources": [
    "S03"
   ],
   "rule": "Leave a rest just before the hook, and choose on purpose whether it lands on or off the beat.",
   "applies": {
    "check": "min_rest_between_phrases_16ths applies at the pre-chorus to chorus join"
   }
  },
  {
   "id": "R04",
   "category": "hook",
   "provenance": "source",
   "sources": [
    "S03",
    "S37",
    "S38",
    "S40",
    "S46"
   ],
   "rule": "Contrast the hook's note lengths with the section before it, for example long notes after a verse of short notes. Sources disagree on direction: Ewer says the chorus rhythm should simplify; Bawiec says either way works as long as it contrasts. Put long or simple rhythms on the title.",
   "applies": {
    "check": "density_contrast_min (verse vs chorus average note length, either direction)"
   }
  },
  {
   "id": "R05",
   "category": "hook",
   "provenance": "source",
   "sources": [
    "S03",
    "S28"
   ],
   "rule": "Ending the hook on a cadence (V to I, melody to a stable degree) makes the ear hear that line as the main message. Chorus phrases typically end on the tonic.",
   "applies": {
    "generator": "chorus final_ending = tonic"
   }
  },
  {
   "id": "R06",
   "category": "hook",
   "provenance": "source",
   "sources": [
    "S12",
    "S13"
   ],
   "rule": "Hooks that are recognised fastest have prominent vocals, conventional melody, range and harmony, and high melodic repetition. Earworms have common overall contours. Typical beats novel.",
   "applies": {
    "generator": "diatonic, mostly stepwise, repeated cells"
   }
  },
  {
   "id": "R07",
   "category": "motif",
   "provenance": "source",
   "sources": [
    "S09",
    "S16"
   ],
   "rule": "Direct repetition: state a motif back to back, usually 2 or 3 times. Do not overdo it.",
   "applies": {
    "generator": "plans repeat a cell at most 3 times in a row"
   }
  },
  {
   "id": "R08",
   "category": "motif",
   "provenance": "source",
   "sources": [
    "S09",
    "S06",
    "S27"
   ],
   "rule": "Sequence: move the motif up or down while keeping its contour. A rising sequence of short cells suits the pre-chorus. Balance rises with falls.",
   "applies": {
    "generator": "pre-chorus rise_per_cell; labels ending ^ or v shift a repeat one scale step"
   }
  },
  {
   "id": "R09",
   "category": "motif",
   "provenance": "source",
   "sources": [
    "S16"
   ],
   "rule": "To vary a repeat over a new chord, keep the rhythm and change a note to a tone of the new chord. On the last repeat, keep the rhythm and step down to the tonic to close.",
   "applies": {
    "generator": "resnap(): repeats keep rhythm, strong notes move to the new chord's tones, final phrase ends on the tonic"
   }
  },
  {
   "id": "R10",
   "category": "motif",
   "provenance": "source",
   "sources": [
    "S15",
    "S06",
    "S05"
   ],
   "rule": "Germ method: reuse the hook's intervals and rhythms through the song, including the verse, so the melody feels like it belongs. Give each section one motif and grow it.",
   "applies": {
    "generator": "each section builds from one or two cells and their variants"
   }
  },
  {
   "id": "R11",
   "category": "motif",
   "provenance": "source",
   "sources": [
    "S09",
    "S16"
   ],
   "rule": "Other variations: inversion (flip the contour), extension (add something at the end on a later pass), truncation and fragmentation (shorter and shorter pieces of the opening), rhythmic displacement (restart the motif on a different beat), lengthening one note and shifting the rest.",
   "applies": {
    "generator": "not yet: shift, re-ending and climax only. Listed for the model and for a later generator version."
   }
  },
  {
   "id": "R12",
   "category": "call_response",
   "provenance": "source",
   "sources": [
    "S09",
    "S11"
   ],
   "rule": "Call and response: end the call on an unstable degree (2 or 4) and resolve the answer on a stable one (1, 3 or 5). The answer may keep the call's outline in another octave or texture, and may confirm or subvert the expectation.",
   "applies": {
    "generator": "phrases alternate open and stable endings"
   }
  },
  {
   "id": "R13",
   "category": "post_chorus",
   "provenance": "source",
   "sources": [
    "S01",
    "S02",
    "S07",
    "S14",
    "S08"
   ],
   "rule": "A post-chorus follows the chorus, keeps or raises its energy and carries a melodic hook: few or no new words, vocables (oh, ooh, ah), short fragments and title repetition. Types: attached (the chorus hook alone), detached (new melody), hybrid (hook plus a counter-melody, most common in pure pop) and pop-drop (EDM build and drop, often with chopped vocal samples). Sources disagree on whether it brings new melody.",
   "applies": {
    "generator": "post section: one-bar chop cell repeated over the chorus loop, narrow range"
   }
  },
  {
   "id": "R14",
   "category": "post_chorus",
   "provenance": "source",
   "sources": [
    "S02",
    "S14"
   ],
   "rule": "Post-chorus length: Blume says 8 bars is typical and 4 is used, longer is unusual, and suggests 4 after the first chorus growing to 8 later. Stroud's corpus says 8 or 16, occasionally 12. 13.3% of 1,335 Top-40 songs from 2010 to 2015 had one.",
   "applies": {
    "generator": "4 bars after the first chorus (idiom choice within the sources); included with probability post_chorus_probability (idiom)"
   }
  },
  {
   "id": "R15",
   "category": "title",
   "provenance": "source",
   "sources": [
    "S03",
    "S04",
    "S15",
    "S10"
   ],
   "rule": "Put the title in the first or last line of the chorus, or bookend it (first and last). The chorus high point usually marks the title. Hit-song data (2022 to 2023 top 10): 41% repeat the title 1 to 5 times and 22% 6 to 10 times.",
   "applies": {
    "generator": "hook cell opens the chorus and returns as its last phrase"
   }
  },
  {
   "id": "R16",
   "category": "prosody",
   "provenance": "source",
   "sources": [
    "S41",
    "S18",
    "S42",
    "S44",
    "S45",
    "S48",
    "S52"
   ],
   "rule": "Put stressed syllables on strong beats and unstressed syllables on weak ones. Beat strength in 4/4: 1 strongest, 3 next, 2 and 4 weak, and the same pattern repeats at the 8th and 16th level.",
   "applies": {
    "check": "no weak syllable on beat 1; short stressed syllables off the beat are flagged"
   }
  },
  {
   "id": "R17",
   "category": "prosody",
   "provenance": "source",
   "sources": [
    "S18",
    "S41",
    "S44",
    "S48"
   ],
   "rule": "Give a word's primary stress the strongest beat available and, ideally, the highest or most prominent note. Keep articles, prepositions, conjunctions, auxiliaries and pronouns off downbeats unless the word is being contrasted. Watch pronouns and -ty and -ly endings.",
   "applies": {
    "lyric_handoff": "the S positions are where primary stresses go; the highest S note in a phrase should carry the key word"
   }
  },
  {
   "id": "R18",
   "category": "prosody",
   "provenance": "source",
   "sources": [
    "S47",
    "S41"
   ],
   "rule": "Anticipation is normal in pop and rock: a stressed syllable sung an 8th note before the beat adds weight to that beat. In a rock corpus 22.8% of stressed syllables were syncopated at the 8th level and 77.2% of those were anticipations, most often before beat 2 and least before beat 4. A strict on-the-beat rule is too rigid for modern pop.",
   "applies": {
    "check": "anticipations count as strong-position notes of the next chord"
   }
  },
  {
   "id": "R19",
   "category": "prosody",
   "provenance": "source",
   "sources": [
    "S42",
    "S09"
   ],
   "rule": "Set up a stress pattern, then break it on purpose (syncopate a stress, or put two stresses in a row) to draw attention to a word. Do it by rearranging words, never by stressing the wrong syllable.",
   "applies": {
    "generator": "not yet"
   }
  },
  {
   "id": "R20",
   "category": "prosody",
   "provenance": "source",
   "sources": [
    "S41",
    "S48",
    "S56"
   ],
   "rule": "Stressed syllables can take longer notes; pitch is the strongest stress cue, then length, then loudness. This is a tendency, not a requirement.",
   "applies": {
    "generator": "notes of 4 sixteenths or longer are marked S"
   }
  },
  {
   "id": "R21",
   "category": "rhythm",
   "provenance": "source",
   "sources": [
    "S45"
   ],
   "rule": "Build the rhythm around one main note value, vary it one step either way (half or double), and return to it.",
   "applies": {
    "generator": "rhythm cells per section mostly use one value (8ths in the verse, quarters and longer in the chorus)"
   }
  },
  {
   "id": "R22",
   "category": "vowels",
   "provenance": "source",
   "sources": [
    "S53",
    "S54"
   ],
   "rule": "Long held notes ride on a vowel. Open ah and oo sustain better than ee and ih; avoid an ee word on the highest sustained chorus note. (Practitioner advice, no research found.)",
   "applies": {
    "lyric_handoff": "flag long_high notes for open vowels"
   }
  },
  {
   "id": "R23",
   "category": "phrase",
   "provenance": "source",
   "sources": [
    "S18",
    "S55",
    "S52",
    "S39"
   ],
   "rule": "Each phrase, bounded by rests, carries one complete lyric idea. Typical lines are 3 to 8 words or 2 to 7 notes, linked into longer lines. A worked 8-bar verse is four 2-bar phrases with rests at the ends for breath and a question-and-answer effect, new material in bars 5 and 6 and a return in phrase 4.",
   "applies": {
    "generator": "verse cell_bars 2, plans like A A' B A'"
   }
  },
  {
   "id": "R24",
   "category": "phrase",
   "provenance": "source",
   "sources": [
    "S43",
    "S38",
    "S40",
    "S50",
    "S39"
   ],
   "rule": "Vary where phrases start. Starting after the downbeat or with a pickup creates forward motion; returning to a square start feels like a payoff. If the verse starts on beat 1, start the chorus early as a pickup or late on beat 2 or 3; if the verse starts before the downbeat, start the chorus on beat 2.",
   "applies": {
    "generator": "verse rhythms start after beat 1; chorus rhythms start on beat 1"
   }
  },
  {
   "id": "R25",
   "category": "phrase",
   "provenance": "source",
   "sources": [
    "S43"
   ],
   "rule": "An even number of equal-length lines sounds settled. An odd number, or a shorter last line, unsettles. A longer last line gives a heavier close.",
   "applies": {
    "generator": "plans have 4 phrases"
   }
  },
  {
   "id": "R26",
   "category": "phrase",
   "provenance": "source",
   "sources": [
    "S43",
    "S37",
    "S38",
    "S40"
   ],
   "rule": "Leave space between phrases. Put the most important line where a gap follows it. Do not make the song relentlessly dense. Verses in some hits leave a bar or two of silence after each phrase.",
   "applies": {
    "check": "min_rest_between_phrases_16ths"
   }
  },
  {
   "id": "R27",
   "category": "contrast",
   "provenance": "source",
   "sources": [
    "S37",
    "S38",
    "S40",
    "S49"
   ],
   "rule": "Contrast neighbouring sections sharply in vocal rhythm and range, carrying over one or two elements so the listener stays oriented. Push one parameter to an extreme per section (for example short notes and lots of rest in the verse, long notes in the chorus). Phrase length can halve in the chorus. Harmonic rhythm and articulation can contrast too.",
   "applies": {
    "check": "density_contrast_min, peak_order"
   }
  },
  {
   "id": "R28",
   "category": "contour",
   "provenance": "source",
   "sources": [
    "S28",
    "S26",
    "S29",
    "S21"
   ],
   "rule": "The verse sits lowest. The chorus is generally a 3rd to a 5th higher. Range climbs verse, pre-chorus, chorus, and the bridge may go higher still. This is a guiding principle: a chorus at the same height needs something else (key, rhythm, instruments) to carry the lift. Corpus evidence for higher chorus pitch is real but weak.",
   "applies": {
    "generator": "section ranges",
    "check": "peak_order verse < pre < chorus"
   }
  },
  {
   "id": "R29",
   "category": "contour",
   "provenance": "source",
   "sources": [
    "S29",
    "S28"
   ],
   "rule": "Verses often centre on one or two pitches, dwell on 3 and 5 and avoid stressing the tonic. Choruses sit higher, move more, use the tonic more and end phrases on it.",
   "applies": {
    "generator": "verse repeat_prob high and start on 2 or 3; chorus final_ending tonic"
   }
  },
  {
   "id": "R30",
   "category": "contour",
   "provenance": "source",
   "sources": [
    "S27",
    "S31"
   ],
   "rule": "Pre-chorus: start near where the verse ended and climb gradually in a directed line into the chorus, built from short repeating cells. Never reuse the verse melody. Add one when verse and chorus sound alike, the verse is short, or the chorus is much higher.",
   "applies": {
    "generator": "pre-chorus one-bar cells with rise_per_cell; ends open (unresolved)"
   }
  },
  {
   "id": "R31",
   "category": "contour",
   "provenance": "source",
   "sources": [
    "S10",
    "S30",
    "S31"
   ],
   "rule": "Put the song's highest note in the chorus, on or near the hook. Sources disagree on where: at the start of the chorus on the title (Ewer, two articles) or in its second half (Ewer, a third). Either way, rise to it and descend afterwards for repose. A high note works best at the top of a short hook.",
   "applies": {
    "generator": "climax variation H* lifts the last hook statement to the section peak",
    "check": "the chorus holds the song's highest note"
   }
  },
  {
   "id": "R32",
   "category": "contour",
   "provenance": "source",
   "sources": [
    "S29"
   ],
   "rule": "Keep most of the song in the singer's comfortable range with only a few notes at the top.",
   "applies": {
    "render": "tonic_floor sets the register; peaks are single notes"
   }
  },
  {
   "id": "R33",
   "category": "contour",
   "provenance": "source",
   "sources": [
    "S26",
    "S29"
   ],
   "rule": "A prominent upward leap can make a chorus or the end of a bridge feel higher in energy even when the overall pitch is not higher.",
   "applies": {
    "generator": "not yet (no bridge in the example form)"
   }
  },
  {
   "id": "R34",
   "category": "harmony",
   "provenance": "source",
   "sources": [
    "S32",
    "S34"
   ],
   "rule": "Put chord tones on strong beats (1 and 3) and non-chord tones mainly on weak beats or offbeats. A non-chord tone on a strong beat should resolve quickly to a chord tone. 1, 3 and 5 are safe anchors and starting notes.",
   "applies": {
    "generator": "strong-position notes snap to triad tones",
    "check": "min_strong_chord_tone_ratio per section"
   }
  },
  {
   "id": "R35",
   "category": "harmony",
   "provenance": "source",
   "sources": [
    "S23",
    "S22",
    "S24"
   ],
   "rule": "Verse melodies are often more pentatonic and independent of the chords ('stratified' or melodic-harmonic divorce); chorus melodies follow the harmony ('unified'). Nobile's divorce types: hierarchy (melody holds a frame, chords ornament), loop (melody traces its own progression over a chord loop), syntax (melody and harmony cadence differently).",
   "applies": {
    "check": "verse strong-beat chord-tone threshold is lower than the chorus's"
   }
  },
  {
   "id": "R36",
   "category": "harmony",
   "provenance": "source",
   "sources": [
    "S20",
    "S25",
    "S34"
   ],
   "rule": "Degree 1 is the most frequent melody note, then 5. Major pentatonic degrees 1 2 3 5 6 carry the most weight in major-key melodies. A blues-tinged pool (1 2 b3 3 4 5 6 b7) is the second most common pitch set, and a minor third over a major tonic chord is common in older blues and soul styles.",
   "applies": {
    "generator": "diatonic major only for now; chromatic blue notes are a later extension"
   }
  },
  {
   "id": "R37",
   "category": "harmony",
   "provenance": "source",
   "sources": [
    "S33"
   ],
   "rule": "Tension safety: the 3rd and 5th rarely clash; the 9th suits almost any chord; avoid the 11th over major chords (fine over minor); avoid the root over a major-7th chord. Resolve a flat 9 down to the root and a sharp 9 up to the 3rd.",
   "applies": {
    "generator": "allowed_strong_tensions (empty by default: triads only)"
   }
  },
  {
   "id": "R38",
   "category": "leaps",
   "provenance": "source",
   "sources": [
    "S32",
    "S29",
    "S31"
   ],
   "rule": "Pop melodies move mostly by step with occasional leaps for energy; a starting target is 60 to 80% stepwise motion. Place leaps on weak or medium beats.",
   "applies": {
    "check": "min_stepwise_ratio"
   }
  },
  {
   "id": "R39",
   "category": "leaps",
   "provenance": "source",
   "sources": [
    "S35"
   ],
   "rule": "After a leap that takes the melody away from the middle of its range, turn back by step. A leap back toward the middle need not reverse (regression to the mean, von Hippel and Huron).",
   "applies": {
    "generator": "direction flips after a leap",
    "check": "leap_semitones: only leaps away from the centre must turn back"
   }
  },
  {
   "id": "R40",
   "category": "workflow",
   "provenance": "source",
   "sources": [
    "S51",
    "S55",
    "S57"
   ],
   "rule": "Topline workflow: build the melody from the strongest elements of the track, sing vowel sounds over it before writing words, stretch the title or fill with vocables, and repeat a word to change a phrase's density. Decide whether the hook is rhythm-led (chanted) or contour-led.",
   "applies": {
    "lyric_handoff": "melody first, then words to the S/w pattern"
   }
  }
 ],
 "harmony": {
  "allowed_strong_tensions": {
   "verse": [],
   "pre": [],
   "chorus": [],
   "post": []
  },
  "provenance": "idiom (triad tones only on strong beats; R37 lists tensions a later version may allow)"
 },
 "section_profiles": {
  "verse": {
   "range": [
    "5-",
    "5"
   ],
   "min_strong_chord_tone_ratio": 0.75,
   "provenance": "idiom numbers for R28, R29, R35"
  },
  "pre": {
   "range": [
    "1",
    "1+"
   ],
   "min_strong_chord_tone_ratio": 0.85,
   "provenance": "idiom numbers for R28, R30"
  },
  "chorus": {
   "range": [
    "3",
    "3+"
   ],
   "min_strong_chord_tone_ratio": 0.9,
   "provenance": "idiom numbers for R28, R31, R34"
  },
  "post": {
   "range": [
    "5",
    "2+"
   ],
   "min_strong_chord_tone_ratio": 0.9,
   "max_span_semitones": 7,
   "provenance": "idiom numbers for R13"
  }
 },
 "checks": {
  "peak_order": [
   "verse",
   "pre",
   "chorus"
  ],
  "min_rest_between_phrases_16ths": 2,
  "syncopated_stress_min_16ths": 3,
  "leap_semitones": 5,
  "min_stepwise_ratio": 0.6,
  "density_contrast_min": 0.25,
  "hook_statements_min": 2,
  "provenance": "idiom thresholds for R16, R26, R27, R38, R39, R01; min_stepwise_ratio is the low end of the source's 60-80% (R38)"
 },
 "generator": {
  "provenance": "idiom: concrete settings that realise the rules above; change them to change the training data",
  "form": [
   "verse",
   "pre",
   "chorus",
   "post"
  ],
  "bars": {
   "verse": 8,
   "pre": 4,
   "chorus": 8,
   "post": 4
  },
  "post_chorus_probability": 0.6,
  "progressions": {
   "verse": [
    [
     "I",
     "V",
     "vi",
     "IV"
    ],
    [
     "vi",
     "IV",
     "I",
     "V"
    ],
    [
     "I",
     "vi",
     "IV",
     "V"
    ],
    [
     "I",
     "IV",
     "vi",
     "V"
    ],
    [
     "I",
     "V",
     "IV",
     "IV"
    ]
   ],
   "pre": [
    [
     "vi",
     "IV",
     "I",
     "V"
    ],
    [
     "IV",
     "V",
     "vi",
     "V"
    ],
    [
     "ii",
     "IV",
     "V",
     "V"
    ],
    [
     "IV",
     "IV",
     "V",
     "V"
    ]
   ],
   "chorus": [
    [
     "IV",
     "I",
     "V",
     "vi"
    ],
    [
     "I",
     "V",
     "vi",
     "IV"
    ],
    [
     "vi",
     "IV",
     "I",
     "V"
    ],
    [
     "IV",
     "V",
     "vi",
     "I"
    ],
    [
     "I",
     "IV",
     "vi",
     "V"
    ]
   ]
  },
  "sections": {
   "verse": {
    "role": "verse phrase",
    "range": [
     "5-",
     "5"
    ],
    "start_range": [
     "2",
     "3"
    ],
    "cell_bars": 2,
    "repeat_prob": 0.35,
    "step_prob": 0.5,
    "drift": 0.0,
    "final_ending": "open",
    "plans": [
     [
      "A",
      "A'",
      "B",
      "A'"
     ],
     [
      "A",
      "B",
      "A'",
      "B'"
     ],
     [
      "A",
      "A'",
      "Av",
      "B"
     ]
    ],
    "rhythms": [
     [
      [
       2,
       2
      ],
      [
       4,
       2
      ],
      [
       6,
       2
      ],
      [
       8,
       4
      ],
      [
       12,
       2
      ],
      [
       14,
       2
      ],
      [
       18,
       2
      ],
      [
       20,
       2
      ],
      [
       22,
       2
      ],
      [
       24,
       6
      ]
     ],
     [
      [
       4,
       2
      ],
      [
       6,
       2
      ],
      [
       8,
       2
      ],
      [
       10,
       2
      ],
      [
       12,
       4
      ],
      [
       20,
       2
      ],
      [
       22,
       2
      ],
      [
       24,
       4
      ]
     ],
     [
      [
       2,
       2
      ],
      [
       4,
       2
      ],
      [
       6,
       4
      ],
      [
       10,
       2
      ],
      [
       12,
       4
      ],
      [
       18,
       2
      ],
      [
       20,
       2
      ],
      [
       22,
       2
      ],
      [
       24,
       2
      ],
      [
       26,
       4
      ]
     ],
     [
      [
       1,
       1
      ],
      [
       2,
       2
      ],
      [
       4,
       2
      ],
      [
       6,
       2
      ],
      [
       8,
       6
      ],
      [
       18,
       2
      ],
      [
       20,
       2
      ],
      [
       22,
       2
      ],
      [
       24,
       6
      ]
     ]
    ]
   },
   "pre": {
    "role": "pre-chorus climb",
    "range": [
     "1",
     "1+"
    ],
    "start_range": [
     "1",
     "3"
    ],
    "cell_bars": 1,
    "repeat_prob": 0.25,
    "step_prob": 0.6,
    "drift": 0.3,
    "rise_per_cell": 1,
    "final_ending": "open",
    "plans": [
     [
      "P",
      "P",
      "P",
      "Q"
     ],
     [
      "P",
      "P",
      "Q",
      "Q"
     ]
    ],
    "rhythms": [
     [
      [
       0,
       4
      ],
      [
       4,
       2
      ],
      [
       6,
       2
      ],
      [
       8,
       6
      ]
     ],
     [
      [
       0,
       6
      ],
      [
       6,
       2
      ],
      [
       8,
       6
      ]
     ],
     [
      [
       0,
       2
      ],
      [
       2,
       2
      ],
      [
       4,
       4
      ],
      [
       8,
       6
      ]
     ]
    ]
   },
   "chorus": {
    "role": "hook",
    "range": [
     "3",
     "3+"
    ],
    "start_range": [
     "5",
     "1+"
    ],
    "cell_bars": 2,
    "repeat_prob": 0.3,
    "step_prob": 0.55,
    "drift": -0.2,
    "final_ending": "tonic",
    "plans": [
     [
      "H",
      "H'",
      "H",
      "H*"
     ],
     [
      "H",
      "Hv",
      "H",
      "H*"
     ],
     [
      "H",
      "B",
      "H",
      "H*"
     ]
    ],
    "rhythms": [
     [
      [
       0,
       3
      ],
      [
       3,
       3
      ],
      [
       6,
       2
      ],
      [
       8,
       3
      ],
      [
       11,
       3
      ],
      [
       14,
       2
      ],
      [
       16,
       8
      ]
     ],
     [
      [
       0,
       6
      ],
      [
       6,
       2
      ],
      [
       8,
       6
      ],
      [
       14,
       2
      ],
      [
       16,
       10
      ]
     ],
     [
      [
       0,
       4
      ],
      [
       4,
       4
      ],
      [
       8,
       4
      ],
      [
       12,
       2
      ],
      [
       16,
       8
      ]
     ]
    ]
   },
   "post": {
    "role": "post-chorus chop",
    "range": [
     "5",
     "2+"
    ],
    "start_range": [
     "1+",
     "1+"
    ],
    "cell_bars": 1,
    "repeat_prob": 0.4,
    "step_prob": 0.5,
    "drift": 0.0,
    "final_ending": "stable",
    "plans": [
     [
      "C",
      "C'",
      "C",
      "C'"
     ]
    ],
    "rhythms": [
     [
      [
       0,
       2
      ],
      [
       3,
       3
      ],
      [
       6,
       2
      ],
      [
       8,
       4
      ],
      [
       12,
       2
      ]
     ],
     [
      [
       0,
       2
      ],
      [
       2,
       2
      ],
      [
       4,
       2
      ],
      [
       8,
       2
      ],
      [
       10,
       2
      ],
      [
       12,
       2
      ]
     ],
     [
      [
       0,
       3
      ],
      [
       3,
       3
      ],
      [
       6,
       2
      ],
      [
       8,
       6
      ]
     ]
    ]
   }
  }
 },
 "motifs": {
  "verse_call": {
   "role": "verse call",
   "rules": [
    "R23",
    "R24",
    "R29",
    "R12"
   ],
   "notes": [
    [
     2,
     2,
     "3",
     "w"
    ],
    [
     4,
     2,
     "3",
     "S"
    ],
    [
     6,
     2,
     "2",
     "w"
    ],
    [
     8,
     4,
     "1",
     "S"
    ],
    [
     12,
     2,
     "2",
     "w"
    ],
    [
     14,
     2,
     "3",
     "w"
    ],
    [
     18,
     2,
     "2",
     "w"
    ],
    [
     20,
     2,
     "2",
     "S"
    ],
    [
     22,
     2,
     "1",
     "w"
    ],
    [
     24,
     6,
     "7-",
     "S"
    ]
   ]
  },
  "verse_answer": {
   "role": "verse answer",
   "rules": [
    "R12",
    "R23"
   ],
   "notes": [
    [
     2,
     2,
     "3",
     "w"
    ],
    [
     4,
     2,
     "3",
     "S"
    ],
    [
     6,
     2,
     "4",
     "w"
    ],
    [
     8,
     4,
     "3",
     "S"
    ],
    [
     12,
     2,
     "2",
     "w"
    ],
    [
     14,
     2,
     "1",
     "w"
    ],
    [
     18,
     2,
     "1",
     "w"
    ],
    [
     20,
     2,
     "6-",
     "S"
    ],
    [
     24,
     6,
     "1",
     "S"
    ]
   ]
  },
  "pre_climb": {
   "role": "pre-chorus climb",
   "rules": [
    "R08",
    "R30"
   ],
   "notes": [
    [
     0,
     4,
     "1",
     "S"
    ],
    [
     4,
     2,
     "1",
     "w"
    ],
    [
     6,
     2,
     "2",
     "w"
    ],
    [
     8,
     6,
     "3",
     "S"
    ]
   ]
  },
  "pre_hold": {
   "role": "pre-chorus hold",
   "rules": [
    "R30",
    "R03"
   ],
   "notes": [
    [
     0,
     10,
     "7",
     "S"
    ]
   ]
  },
  "chorus_hook": {
   "role": "hook",
   "rules": [
    "R01",
    "R02",
    "R04",
    "R15",
    "R31"
   ],
   "notes": [
    [
     0,
     3,
     "1+",
     "S"
    ],
    [
     3,
     3,
     "1+",
     "w"
    ],
    [
     6,
     2,
     "7",
     "w"
    ],
    [
     8,
     3,
     "1+",
     "S"
    ],
    [
     11,
     3,
     "7",
     "w"
    ],
    [
     14,
     2,
     "6",
     "w"
    ],
    [
     16,
     8,
     "5",
     "S"
    ]
   ]
  },
  "chorus_out": {
   "role": "hook climax and resolve",
   "rules": [
    "R31",
    "R05",
    "R09"
   ],
   "notes": [
    [
     0,
     3,
     "7",
     "S"
    ],
    [
     3,
     3,
     "1+",
     "w"
    ],
    [
     6,
     2,
     "2+",
     "w"
    ],
    [
     8,
     6,
     "2+",
     "S"
    ],
    [
     14,
     2,
     "1+",
     "w"
    ],
    [
     16,
     8,
     "1+",
     "S"
    ]
   ]
  },
  "post_chop": {
   "role": "post-chorus chop",
   "rules": [
    "R13",
    "R07",
    "R09"
   ],
   "notes": [
    [
     0,
     2,
     "1+",
     "S"
    ],
    [
     3,
     3,
     "7",
     "w"
    ],
    [
     6,
     2,
     "1+",
     "w"
    ],
    [
     8,
     4,
     "1+",
     "S"
    ],
    [
     12,
     2,
     "6",
     "w"
    ]
   ]
  }
 },
 "example_song": {
  "title": "Worked example (24 bars)",
  "bpm": 100,
  "sections": [
   {
    "name": "verse",
    "chords": "I V vi IV I V vi IV",
    "phrases": [
     {
      "motif": "verse_call",
      "bar": 0,
      "label": "A (call)"
     },
     {
      "motif": "verse_answer",
      "bar": 2,
      "label": "B (answer)"
     },
     {
      "motif": "verse_call",
      "bar": 4,
      "label": "A' (call, new ending)",
      "end": "5-"
     },
     {
      "motif": "verse_answer",
      "bar": 6,
      "label": "B' (answer, left open)",
      "end": "6-"
     }
    ]
   },
   {
    "name": "pre",
    "chords": "vi IV I V",
    "phrases": [
     {
      "motif": "pre_climb",
      "bar": 0,
      "label": "P"
     },
     {
      "motif": "pre_climb",
      "bar": 1,
      "label": "P up a 4th (sequence)",
      "shift": 3
     },
     {
      "motif": "pre_climb",
      "bar": 2,
      "label": "P up a 5th, peak on 1",
      "shift": 4,
      "end": "1+"
     },
     {
      "motif": "pre_hold",
      "bar": 3,
      "label": "hold on 7, rest before the hook"
     }
    ]
   },
   {
    "name": "chorus",
    "chords": "IV I V vi IV I V vi",
    "phrases": [
     {
      "motif": "chorus_hook",
      "bar": 0,
      "label": "H (hook, title)"
     },
     {
      "motif": "chorus_hook",
      "bar": 2,
      "label": "H down a step (sequence)",
      "shift": -1,
      "end": "3"
     },
     {
      "motif": "chorus_hook",
      "bar": 4,
      "label": "H (hook again)"
     },
     {
      "motif": "chorus_out",
      "bar": 6,
      "label": "H* (climax, resolve to 1)"
     }
    ]
   },
   {
    "name": "post",
    "chords": "IV I V vi",
    "phrases": [
     {
      "motif": "post_chop",
      "bar": 0,
      "label": "C (chop)"
     },
     {
      "motif": "post_chop",
      "bar": 1,
      "label": "C"
     },
     {
      "motif": "post_chop",
      "bar": 2,
      "label": "C down a step to fit V",
      "shift": -1
     },
     {
      "motif": "post_chop",
      "bar": 3,
      "label": "C"
     }
    ]
   }
  ]
 },
 "sources": [
  {
   "id": "S01",
   "title": "Everything you need to know about the postchorus",
   "author": "Asaf Peres, Top40Theory",
   "url": "https://www.top40theory.com/blog/everything-you-need-to-know-about-the-postchorus",
   "read": "full"
  },
  {
   "id": "S02",
   "title": "The Power of Post-Choruses",
   "author": "Jason Blume, BMI (2018)",
   "url": "https://www.bmi.com/news/entry/the-power-of-post-choruses",
   "read": "full"
  },
  {
   "id": "S03",
   "title": "How to Write Killer Song Hooks",
   "author": "Andrea Stolpe, Berklee Online Take Note (2019)",
   "url": "https://online.berklee.edu/takenote/how-to-write-songs-with-killer-hooks/",
   "read": "full"
  },
  {
   "id": "S04",
   "title": "The Best Place for Your Song Title",
   "author": "Jason Blume with David Penn's Hit Songs Deconstructed data, BMI",
   "url": "https://www.bmi.com/news/entry/the-best-place-for-your-song-title",
   "read": "full"
  },
  {
   "id": "S05",
   "title": "What's the Difference Between a Hook and a Motif?",
   "author": "Gary Ewer, Essential Secrets of Songwriting",
   "url": "https://www.secretsofsongwriting.com/?p=2124",
   "read": "full"
  },
  {
   "id": "S06",
   "title": "Measure for Measure: Motivate Your Melody",
   "author": "David Alzofon, American Songwriter (2021)",
   "url": "https://americansongwriter.com/measure-for-measure-motivate-your-melody",
   "read": "full"
  },
  {
   "id": "S07",
   "title": "5 Tips for Strengthening Your Song's Melodic Hooks",
   "author": "Jason Blume, BMI",
   "url": "https://bmi.com/news/entry/5-tips-for-strengthening-your-songs-melodic-hooks",
   "read": "full"
  },
  {
   "id": "S08",
   "title": "Formal Functions and Rotations in Top-40 EDM",
   "author": "Brad Osborn, Integral 36 (2023)",
   "url": "https://theory.esm.rochester.edu/integral/36-2023/osborn/",
   "read": "full"
  },
  {
   "id": "S09",
   "title": "7 Melody Writing and Motivic Development Techniques for Songwriters",
   "author": "Soundfly Flypaper",
   "url": "https://flypaper.soundfly.com/write/7-melody-writing-and-motivic-development-techniques-for-songwriters/",
   "read": "full"
  },
  {
   "id": "S10",
   "title": "The Chorus Hook and the Climactic High Point",
   "author": "Gary Ewer",
   "url": "https://www.secretsofsongwriting.com/?p=13345",
   "read": "full"
  },
  {
   "id": "S11",
   "title": "Call and Response: How to Make a Musical Conversation",
   "author": "Michael Hahn, LANDR Blog",
   "url": "https://blog.landr.com/call-and-response",
   "read": "full"
  },
  {
   "id": "S12",
   "title": "Corpus Analysis Tools for Computational Hook Discovery",
   "author": "Van Balen, Burgoyne, Bountouridis, Müllensiefen, Veltkamp, ISMIR 2015",
   "url": "https://archives.ismir.net/ismir2015/paper/000148.pdf",
   "read": "full"
  },
  {
   "id": "S13",
   "title": "Dissecting an earworm: Melodic features and song popularity predict involuntary musical imagery",
   "author": "Jakubowski, Finkel, Stewart, Müllensiefen",
   "url": "https://durham-repository.worktribe.com/OutputFile/1371487",
   "read": "full"
  },
  {
   "id": "S14",
   "title": "Codetta and Anthem Postchorus Types in Top-40 Pop from 2010 to 2015",
   "author": "Cara Stroud, Music Theory Online 28/2 (2022)",
   "url": "https://mtosmt.org/issues/mto.22.28.2/mto.22.28.2.stroud.pdf",
   "read": "full"
  },
  {
   "id": "S15",
   "title": "How to Make More of a Song's Hook",
   "author": "Gary Ewer",
   "url": "https://www.secretsofsongwriting.com/?p=1673",
   "read": "full"
  },
  {
   "id": "S16",
   "title": "Songwriting basics: how to use repetition and variation to create melodic hooks",
   "author": "Computer Music, MusicRadar (2021)",
   "url": "https://www.musicradar.com/how-to/songwriting-repeated-hooks",
   "read": "full"
  },
  {
   "id": "S17",
   "title": "Write a song that features a call-and-response",
   "author": "Katie Smith, Splice",
   "url": "https://splice.com/blog/?p=8718",
   "read": "full (thin)"
  },
  {
   "id": "S18",
   "title": "Setting Words to Music",
   "author": "Pat Pattison",
   "url": "https://www.patpattison.com/setting-words-to-music",
   "read": "full"
  },
  {
   "id": "S19",
   "title": "How to write a hit, part 1: hooks",
   "author": "Computer Music, MusicRadar (2020)",
   "url": "https://www.musicradar.com/how-to/how-to-write-a-hit-hooks",
   "read": "full"
  },
  {
   "id": "S20",
   "title": "Statistical Analysis of Harmony and Melody in Rock Music",
   "author": "Temperley and de Clercq, Journal of New Music Research (2013)",
   "url": "https://www.midside.com/publications/temperley_declercq_2013.pdf",
   "read": "full"
  },
  {
   "id": "S21",
   "title": "Corpus analysis tools for computational chorusness",
   "author": "Van Balen, Burgoyne et al., ISMIR 2013",
   "url": "https://pure.uva.nl/ws/files/1916419/149122_Van_Balen_Burgoyne_alii_2013.pdf",
   "read": "full"
  },
  {
   "id": "S22",
   "title": "Interactions between Harmony and Form in Rock",
   "author": "Trevor de Clercq, Journal of Music Theory (2017)",
   "url": "https://www.midside.com/publications/declercq_2017_jmt.pdf",
   "read": "full"
  },
  {
   "id": "S23",
   "title": "The melodic-harmonic 'divorce' in rock",
   "author": "David Temperley, Popular Music 26/2 (2007)",
   "url": "https://cambridge.org/core/journals/popular-music/article/melodicharmonic-divorce-in-rock/33D93CFAE1EDBC800B86318078D35F7C",
   "read": "abstract only (paywalled)"
  },
  {
   "id": "S24",
   "title": "An Idiom of Melodic-Harmonic Divorce: Sub-Circle Motion in Popular Music",
   "author": "Music Theory Online (summarises Nobile 2015)",
   "url": "https://mtosmt.org/ojs/index.php/mto/article/view/876/194",
   "read": "full"
  },
  {
   "id": "S25",
   "title": "Review of Temperley, The Musical Language of Rock",
   "author": "Heetderks, Music Theory Online 29.1",
   "url": "https://mtosmt.org/issues/mto.23.29.1/mto.23.29.1.heetderks.html",
   "read": "full"
  },
  {
   "id": "S26",
   "title": "Why Choruses' Melodies Are Usually Higher Than Verse Melodies",
   "author": "Gary Ewer",
   "url": "https://www.secretsofsongwriting.com/2020/05/22/why-choruses-melodies-are-usually-higher-than-verse-melodies/",
   "read": "full"
  },
  {
   "id": "S27",
   "title": "Tips For Writing a Pre-Chorus Melody",
   "author": "Gary Ewer",
   "url": "https://www.secretsofsongwriting.com/2014/05/20/tips-for-writing-a-pre-chorus-melody/",
   "read": "full"
  },
  {
   "id": "S28",
   "title": "The Basics of the Melody: Verse, Pre-chorus, Chorus and Beyond",
   "author": "Gary Ewer",
   "url": "https://www.secretsofsongwriting.com/2010/01/10/the-basics-of-the-melody-verse-pre-chorus-chorus-and-beyond/",
   "read": "full"
  },
  {
   "id": "S29",
   "title": "Using Melodic Range Effectively in Your Songwriting",
   "author": "Gary Ewer",
   "url": "https://www.secretsofsongwriting.com/?p=9684",
   "read": "full"
  },
  {
   "id": "S30",
   "title": "Where to Place a Song's Highest Note",
   "author": "Gary Ewer",
   "url": "https://www.secretsofsongwriting.com/?p=7963",
   "read": "full"
  },
  {
   "id": "S31",
   "title": "Verse and Chorus Melodies: Same Key, Different Notes",
   "author": "Gary Ewer",
   "url": "https://www.secretsofsongwriting.com/?p=6329",
   "read": "full"
  },
  {
   "id": "S32",
   "title": "Advanced Melody Guide: Using Chord Tones, Motifs and More",
   "author": "EDMProd",
   "url": "https://www.edmprod.com/advanced-melodies-chord-tones-motifs/",
   "read": "full"
  },
  {
   "id": "S33",
   "title": "An Intermediate Guide to Chord Tones and Tensions",
   "author": "Soundfly Flypaper",
   "url": "https://flypaper.soundfly.com/write/an-intermediate-guide-to-chord-tones-and-tensions/",
   "read": "full"
  },
  {
   "id": "S34",
   "title": "How to Write a Melody for Your Chord Progression",
   "author": "iZotope",
   "url": "https://www.izotope.com/en/learn/how-to-write-a-melody-for-your-chord-progression.html",
   "read": "full"
  },
  {
   "id": "S35",
   "title": "Regression to the Mean in Music (summarising von Hippel and Huron 2000)",
   "author": "Shanahan, course notes",
   "url": "https://shanahdt.github.io/mus-345-445/emp_methods_workshop/regression_in_music.html",
   "read": "full"
  },
  {
   "id": "S36",
   "title": "Chord and Melody Metrics",
   "author": "Hooktheory",
   "url": "https://hooktheory.com/song-metrics/about",
   "read": "full (definitions only)"
  },
  {
   "id": "S37",
   "title": "Mastering Melody: Practical Tools Every Songwriter Can Apply",
   "author": "Andrea Stolpe, Berklee Online Take Note",
   "url": "https://online.berklee.edu/takenote/simple-tools-for-better-melodies/",
   "read": "full"
  },
  {
   "id": "S38",
   "title": "Songwriting Tips: 12 Ways to Create Contrast",
   "author": "David Bawiec, iZotope",
   "url": "https://www.izotope.com/en/learn/songwriting-tips-12-ways-to-create-contrast",
   "read": "full"
  },
  {
   "id": "S39",
   "title": "Songwriting Tips: Making Your Melodies Memorable, Part 1",
   "author": "David Bawiec, iZotope",
   "url": "https://www.izotope.com/en/learn/songwriting-tips-making-your-melodies-memorable-part-1",
   "read": "full"
  },
  {
   "id": "S40",
   "title": "Songwriting Tips: Making Your Melodies Memorable, Part 2",
   "author": "David Bawiec, iZotope",
   "url": "https://www.izotope.com/en/learn/songwriting-tips-making-your-melodies-memorable-part-2",
   "read": "full"
  },
  {
   "id": "S41",
   "title": "Perfect Match (Pat's Lyric Tips)",
   "author": "Pat Pattison",
   "url": "https://www.patpattison.com/perfect-match",
   "read": "full"
  },
  {
   "id": "S42",
   "title": "Rhythms and Variations",
   "author": "Pat Pattison",
   "url": "https://www.patpattison.com/rhythms-and-variations",
   "read": "full"
  },
  {
   "id": "S43",
   "title": "Pat Pattison: Writing Better Lyrics",
   "author": "Sound On Sound",
   "url": "https://www.soundonsound.com/techniques/pat-pattison-writing-better-lyrics",
   "read": "full"
  },
  {
   "id": "S44",
   "title": "Berklee Riffs: Natural Music in Language",
   "author": "Brenda Pike with Keppie Coutts and Pat Pattison, Berklee",
   "url": "https://www.berklee.edu/berklee-now/news/berklee-riffs-natural-music-in-language",
   "read": "full"
  },
  {
   "id": "S45",
   "title": "The Rhythm of Your Melody Line",
   "author": "Gary Ewer",
   "url": "https://www.secretsofsongwriting.com/?p=7546",
   "read": "full"
  },
  {
   "id": "S46",
   "title": "Why Simplifying the Rhythm of a Chorus Melody Works",
   "author": "Gary Ewer",
   "url": "https://www.secretsofsongwriting.com/?p=9487",
   "read": "full"
  },
  {
   "id": "S47",
   "title": "Anticipatory Syncopation in Rock: A Corpus Study",
   "author": "Tan, Lustig and Temperley, Music Perception 36(4) (2019)",
   "url": "https://www.jurispro.com/files/articles/anticipatorysyncopationinrockacorpusstudymusicperception364353370_8745.pdf",
   "read": "full (journal PDF hosted on a third-party site)"
  },
  {
   "id": "S48",
   "title": "Lyric setting",
   "author": "Wikipedia",
   "url": "https://en.wikipedia.org/wiki/Lyric_setting",
   "read": "full"
  },
  {
   "id": "S49",
   "title": "How Max Martin's songwriting techniques are used to write hit after hit",
   "author": "Music Business Worldwide",
   "url": "https://musicbusinessworldwide.com/how-max-martins-songwriting-techniques-are-used-to-write-hit-after-hit-after-hit",
   "read": "full"
  },
  {
   "id": "S50",
   "title": "Measure for Measure: Broken Promises",
   "author": "David Alzofon, American Songwriter",
   "url": "https://americansongwriter.com/measure-for-measure-broken-promises",
   "read": "full"
  },
  {
   "id": "S51",
   "title": "How to Write to a Music Track: The Art of Toplining",
   "author": "BMI",
   "url": "https://www.bmi.com/news/entry/how-to-write-to-a-music-track-the-art-of-toplining",
   "read": "full"
  },
  {
   "id": "S52",
   "title": "How to write a hit: melody",
   "author": "MusicRadar",
   "url": "https://musicradar.com/tuition/tech/how-to-write-a-hit-melody-539841",
   "read": "full"
  },
  {
   "id": "S53",
   "title": "Lyrics: The Right Vowel Is Just As Important As The Right Word",
   "author": "Tony Conniff",
   "url": "https://tonyconniff.com/?p=4534",
   "read": "full"
  },
  {
   "id": "S54",
   "title": "Vowel shapes and lengths",
   "author": "Judy Rodman (vocal coach)",
   "url": "https://judyrodman.com/vowel-shapes-and-lengths-for/",
   "read": "full (one relevant line)"
  },
  {
   "id": "S55",
   "title": "6 Common Toplining Mistakes to Avoid",
   "author": "iZotope",
   "url": "https://www.izotope.com/en/learn/common-toplining-mistakes-to-avoid",
   "read": "full"
  },
  {
   "id": "S56",
   "title": "EEG Correlates of Song Prosody",
   "author": "Gordon, Magne and Large, Frontiers in Psychology (2011)",
   "url": "https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2011.00352/full",
   "read": "full (lab study, limited use)"
  },
  {
   "id": "S57",
   "title": "What is topline songwriting",
   "author": "Berklee",
   "url": null,
   "read": "full (general only)"
  }
 ],
 "unreachable": [
  "Temperley 2007 full text (paywalled; abstract used as S23)",
  "Nobile 2015, Interactions between melody and harmony in rock (no free copy; S24 summarises it)",
  "Temperley and de Clercq, Harmony and melody in popular music (book chapter, paywalled)",
  "An ISMIR PDF on Zenodo (fetch returned only binary data)",
  "Several Berklee Online Take Note posts, including Pat Pattison's, returned the blog index instead of the article",
  "Hooktheory blog posts returned teaser pages; no Hooktheory page with melody corpus statistics was found",
  "Soundfly melody course page (paid course teaser)",
  "MusicRadar Max Martin verse/chorus article (URL too long for the fetcher)",
  "Andrea Stolpe and Pat Pattison paid course material",
  "YouTube (blocked from the cloud environment; not attempted)"
 ],
 "youtube_for_transcripts": [
  {
   "title": "Pat Pattison - Master Class 1 (of 4) - Melodic Rhythm and Lyric Rhythm",
   "url": "https://www.youtube.com/watch?v=NXVyy4BU9ac",
   "covers": "prosody, R16-R20"
  },
  {
   "title": "Pat Pattison - Introduction to Prosody in songwriting",
   "url": "https://www.youtube.com/watch?v=OsuAkEOODt4",
   "covers": "prosody"
  },
  {
   "title": "How to Write a Topline Melody and Lyrics",
   "url": "https://www.youtube.com/watch?v=TaPE8O_uWZQ",
   "covers": "modern topline pockets (the weakest area in the written sources)"
  },
  {
   "title": "How to Write a Hook - Vocal Melody Theory Hacks (for Your Song's Chorus)",
   "url": "https://www.youtube.com/watch?v=AiNwRs3N9sY",
   "covers": "hooks"
  },
  {
   "title": "How To Write Songs - 5 Melodic Methods for Creating the Perfect Pre-Chorus!",
   "url": "https://www.youtube.com/watch?v=-wasc8nm7To",
   "covers": "pre-chorus lift"
  }
 ]
}
```
