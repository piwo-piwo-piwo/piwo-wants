# Chiptune — 30 seconds in A minor

`chiptune.py` (stdlib only) renders `chiptune.wav`: exactly 30.0 seconds,
44.1 kHz mono, peak amplitude 0.52 — no clipping, verified 2026-12-05.

## What I learned (music theory basics)

- **Key / scale:** A natural minor — A B C D E F G, no sharps or flats.
  The melody sticks to the A minor pentatonic (A C D E G), which is why
  it never clashes with the chords underneath.
- **Chords:** Am – F – C – G, one per bar, i.e. i – VI – III – VII in
  A minor. The bass plays each chord's root (A2, F2, C3, G2).
- **Tempo / form:** 120 BPM in 4/4, so a bar is 2.0 s and an eighth
  note 0.25 s. 15 bars = 30.0 s. Form is a 4-bar phrase, a higher
  variation, the first phrase again, then a 3-bar closing that lands
  on A and rests.
- **Sound:** square wave lead (the classic chiptune voice), triangle
  wave bass, short noise bursts as a hi-hat on the off-beats. Every
  note has a short attack and exponential decay so nothing clicks.

## How to listen / regenerate

```sh
python3 chiptune.py   # rewrites chiptune.wav
```

Play `chiptune.wav` in any player. It is a first song, not a good
song — the melody is simple on purpose, and the ending is deliberately
quieter than the start.
