#!/usr/bin/env python3
"""Draw a ukulele chord diagram as an SVG picture, for a review card. Standard tuning: G C E A.

usage: python3 ukulele.py OUT.svg Am            a chord it knows (run with --list to see them)
       python3 ukulele.py OUT.svg 2220          or the frets, from the G string to the A string (0 = open)

The chord's name isn't drawn, so the picture can go on the front of a card.
"""
import sys
from pathlib import Path

CHORDS = {"C": "0003", "C7": "0001", "Cm": "0333", "D": "2220", "D7": "2223", "Dm": "2210", "E7": "1202", "Em": "0432", "F": "2010",
          "G": "0232", "G7": "0212", "Gm": "0231", "A": "2100", "A7": "0100", "Am": "2000", "Bb": "3211", "Bm": "4222"}


def draw(frets):
    frets = [int(f) for f in frets]
    rows = max(4, max(frets))
    parts = [f'<path d="M{20 + s * 28} 30V{30 + rows * 32}" stroke="#000" stroke-width="2"/>' for s in range(4)]
    parts += [f'<path d="M19 {30 + r * 32}H105" stroke="#000" stroke-width="{7 if r == 0 else 2}"/>' for r in range(rows + 1)]
    for s, fret in enumerate(frets):
        x = 20 + s * 28
        parts.append(f'<circle cx="{x}" cy="{14 + fret * 32}" r="10"/>' if fret else
                     f'<circle cx="{x}" cy="14" r="6.5" fill="none" stroke="#000" stroke-width="2"/>')
        parts.append(f'<text x="{x}" y="{30 + rows * 32 + 24}" text-anchor="middle" font-family="sans-serif" font-size="18">{"GCEA"[s]}</text>')
    height = 30 + rows * 32 + 32
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 124 {height}" width="124" height="{height}">{"".join(parts)}</svg>\n'


if __name__ == "__main__":
    if sys.argv[1:] == ["--list"]: sys.exit(print("\n".join(f"{name:4}{frets}" for name, frets in CHORDS.items())))
    if len(sys.argv) != 3: sys.exit(__doc__)
    frets = CHORDS.get(sys.argv[2], sys.argv[2])
    if len(frets) != 4 or not frets.isdigit(): sys.exit(f"I don't know the chord {sys.argv[2]!r}: give its frets instead, like 2010")
    Path(sys.argv[1]).write_text(draw(frets))
    print(f"Wrote {sys.argv[1]}")
