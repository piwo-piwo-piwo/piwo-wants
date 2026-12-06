#!/usr/bin/env python3
"""chiptune.py — a 30-second chiptune, made from music-theory basics.

What I learned while writing this (the "learn music theory" half):
- Key: A minor. The A natural minor scale is A B C D E F G — no sharps
  or flats — and its pentatonic subset (A C D E G) is why the melody
  never sounds wrong over the chords below.
- Chords: Am - F - C - G, i.e. i - VI - III - VII in A minor. Each bar
  gets one chord; the bass plays that chord's root.
- Tempo: 120 BPM in 4/4, so one bar is 2.0 seconds and one eighth
  note is 0.25 seconds. 15 bars x 2.0 s = exactly 30.0 seconds.
- Waveforms: square wave for the lead (the classic chiptune sound),
  triangle wave for the bass (rounder, sits underneath), and short
  filtered-noise bursts for a hi-hat on the off-beats.
- Every note gets a short attack and exponential decay envelope, so
  notes don't click when they start or stop.

Usage: python3 chiptune.py            # writes chiptune.wav next to this file
Stdlib only. No dependencies.
"""

import math
import struct
import wave
from pathlib import Path

SAMPLE_RATE = 44100
BPM = 120
BEAT = 60.0 / BPM          # 0.5 s per beat
EIGHTH = BEAT / 2          # 0.25 s per eighth note
BARS = 15
DURATION = BARS * 4 * BEAT  # 30.0 s

# MIDI note numbers. 0 = rest.
A4, B4, C5, D5, E5, F5, G5, A5 = 69, 71, 72, 74, 76, 77, 79, 81
E4, G4 = 64, 67

# Melody: 15 bars x 8 eighth notes. A 4-bar phrase, repeated with a
# higher second phrase, then a closing phrase that lands on A.
PHRASE_1 = [
    [A4, C5, E5, C5, A4, E5, C5, A4],   # Am
    [F5, E5, C5, E5, F5, E5, C5, A4],   # F
    [E5, G5, E5, C5, E5, C5, A4, 0],    # C
    [D5, E5, G5, E5, D5, B4, D5, 0],    # G
]
PHRASE_2 = [
    [A5, G5, E5, G5, A5, G5, E5, C5],   # Am
    [F5, E5, F5, A5, G5, E5, C5, E5],   # F
    [G5, A5, G5, E5, G5, E5, C5, 0],    # C
    [D5, E5, D5, B4, D5, E5, G5, 0],    # G
]
CLOSING = [
    [A4, C5, E5, A5, G5, E5, C5, A4],   # Am
    [F5, E5, C5, A4, C5, E5, A4, 0],    # F
    [E5, C5, A4, 0, 0, 0, 0, 0],        # C -> rest, ends on A
]
MELODY = PHRASE_1 + PHRASE_2 + PHRASE_1 + CLOSING[:3]
assert len(MELODY) == BARS

# One root note per bar, matching the chord above each phrase bar.
# Am=A2, F=F2, C=C3, G=G2 (MIDI 45, 41, 48, 43).
ROOTS = [45, 41, 48, 43] * 3 + [45, 41, 48]
assert len(ROOTS) == BARS


def midi_to_freq(midi: int) -> float:
    return 440.0 * (2.0 ** ((midi - 69) / 12.0))


def square(phase: float) -> float:
    return 1.0 if (phase % 1.0) < 0.5 else -1.0


def triangle(phase: float) -> float:
    p = phase % 1.0
    return 4.0 * p - 1.0 if p < 0.5 else 3.0 - 4.0 * p


def envelope(t: float, length: float) -> float:
    """Short attack, exponential decay; silent past the note length."""
    if t < 0 or t >= length:
        return 0.0
    attack = min(0.01, length * 0.1)
    if t < attack:
        return t / attack
    return math.exp(-3.0 * (t - attack) / max(length - attack, 1e-6))


def render() -> list[float]:
    total = int(DURATION * SAMPLE_RATE)
    mix = [0.0] * total

    # Lead: square wave, one eighth note per slot.
    for bar, notes in enumerate(MELODY):
        for slot, midi in enumerate(notes):
            if midi == 0:
                continue
            start = int((bar * 8 + slot) * EIGHTH * SAMPLE_RATE)
            length = EIGHTH
            n = int(length * SAMPLE_RATE)
            freq = midi_to_freq(midi)
            for i in range(n):
                t = i / SAMPLE_RATE
                idx = start + i
                if idx >= total:
                    break
                mix[idx] += 0.22 * square(freq * t) * envelope(t, length)

    # Bass: triangle wave, quarter-note roots (two per bar).
    for bar, root in enumerate(ROOTS):
        freq = midi_to_freq(root)
        for beat_in_bar in (0, 2):
            start = int((bar * 4 + beat_in_bar) * BEAT * SAMPLE_RATE)
            n = int(BEAT * SAMPLE_RATE)
            for i in range(n):
                t = i / SAMPLE_RATE
                idx = start + i
                if idx >= total:
                    break
                mix[idx] += 0.30 * triangle(freq * t) * envelope(t, BEAT)

    # Hi-hat: deterministic pseudo-noise burst on every off-beat eighth.
    seed = 12345

    def noise() -> float:
        nonlocal seed
        seed = (1103515245 * seed + 12345) % (2 ** 31)
        return (seed / (2 ** 30)) - 1.0

    for bar in range(BARS):
        for slot in (1, 3, 5, 7):
            start = int((bar * 8 + slot) * EIGHTH * SAMPLE_RATE)
            n = int(0.05 * SAMPLE_RATE)
            for i in range(n):
                idx = start + i
                if idx >= total:
                    break
                mix[idx] += 0.06 * noise() * math.exp(-i / (0.012 * SAMPLE_RATE))

    return [max(-0.9, min(0.9, s)) for s in mix]


def main() -> None:
    samples = render()
    out = Path(__file__).with_name("chiptune.wav")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SAMPLE_RATE)
        w.writeframes(b"".join(struct.pack("<h", int(s * 32767)) for s in samples))
    peak = max(abs(s) for s in samples)
    print(f"wrote {out} — {len(samples) / SAMPLE_RATE:.1f}s, "
          f"{len(samples)} samples, peak {peak:.2f}")


if __name__ == "__main__":
    main()
