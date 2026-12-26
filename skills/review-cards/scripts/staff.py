#!/usr/bin/env python3
"""Draw a music staff as an SVG picture, for a review card.

usage: python3 staff.py OUT.svg [--clef treble|bass|alto] [--key Eb] [--notes "C4 Eb4 G4"] [--chord] [--quarter]

--key    a major key: C G D A E B F# C# F Bb Eb Ab Db Gb Cb (for a minor key, give its relative major)
--notes  letter, optional # b or n, and octave: middle C is C4. Notes are drawn left to right.
--chord  stack the notes instead.   --quarter  quarter notes with stems (one at a time, not with --chord)

Accidentals are drawn exactly as typed, whatever the key signature says. It doesn't draw rhythms, beams,
rests or bar lines. The symbols are from Noto Music (SIL Open Font License).
"""
import argparse, json, re
from pathlib import Path

GLYPHS = json.loads((Path(__file__).resolve().parent.parent / "assets" / "music-glyphs.json").read_text())
SPACE, SCALE = 20, 0.08          # pixels between lines; font units to pixels
LETTERS = "CDEFGAB"
BOTTOM = {"treble": ("E", 4), "bass": ("G", 2), "alto": ("F", 3)}     # the note on the bottom line
SHARPS, FLATS = [8, 5, 9, 6, 3, 7, 4], [4, 7, 3, 6, 2, 5, 1]          # staff positions in treble, in order
SHIFT = {"treble": 0, "bass": -2, "alto": -1}
KEYS = {k: n for n, k in enumerate("C G D A E B F# C#".split())} | {k: -n for n, k in enumerate("C F Bb Eb Ab Db Gb Cb".split())}
ACCIDENTAL = {"#": "sharp", "b": "flat", "n": "natural"}


def step(letter, octave): return octave * 7 + LETTERS.index(letter)


def draw(clef, key, notes, chord, quarter):
    bottom_line = step(*BOTTOM[clef])
    parts, ys = [], [0, 4 * SPACE]
    y = lambda pos: 4 * SPACE - pos * SPACE / 2      # position 0 = bottom line, 8 = top line

    def glyph(name, x, at):
        parts.append(f'<path transform="translate({x:g} {at:g}) scale({SCALE} {-SCALE})" d="{GLYPHS[name]}"/>')

    def ledgers(x, pos):
        for line in [*range(-2, pos - 1, -2), *range(10, pos + 1, 2)]:
            parts.append(f'<path d="M{x - 3:g} {y(line):g}h40" stroke="#000" stroke-width="2"/>')

    glyph(clef, 4, 4 * SPACE)
    ys += [-28, 4 * SPACE + 32] if clef == "treble" else []
    x = 70
    count = KEYS[key]
    for pos in (SHARPS if count > 0 else FLATS)[:abs(count)]:
        glyph("sharp" if count > 0 else "flat", x, y(pos + SHIFT[clef]) + 10.5)
        x += 19
    x += 26

    parsed = []
    for text in notes:
        m = re.fullmatch(r"([A-Ga-g])([#bn]?)(-?\d)", text)
        if not m: raise SystemExit(f"Can't read the note {text!r}: write it like C4, F#5 or Bb3")
        parsed.append((step(m[1].upper(), int(m[3])) - bottom_line, m[2]))
    if chord:
        parsed.sort()
        marked = [i for i, (_, acc) in enumerate(parsed) if acc]
        columns = min(len(marked), 3)
        head = x + 22 * columns
        for n, i in enumerate(marked):
            glyph(ACCIDENTAL[parsed[i][1]], head - 22 - 22 * (n % 3), y(parsed[i][0]) + 10.5)
        previous, moved = None, False
        for pos, _ in parsed:
            moved = previous is not None and pos - previous == 1 and not moved      # a second sits beside its neighbor
            ledgers(head + 33 * moved, pos)
            glyph("whole", head + 33 * moved - 3, y(pos) + 10.7)
            previous = pos
            ys.append(y(pos))
        x = head + 80
    else:
        for pos, acc in parsed:
            if acc:
                glyph(ACCIDENTAL[acc], x - 8, y(pos) + 10.5)
                x += 22
            ledgers(x, pos)
            glyph("black" if quarter else "whole", x - 3, y(pos) + 10.7)
            ys.append(y(pos))
            if quarter:
                up = pos < 4
                stem_x, end = (x + 23.6, y(pos) - 68) if up else (x + 2.2, y(pos) + 68)
                parts.append(f'<path d="M{stem_x:g} {y(pos):g}V{end:g}" stroke="#000" stroke-width="2.4"/>')
                ys.append(end)
            x += 64
    width = max(x, 130)
    lines = "".join(f'<path d="M0 {n * SPACE}H{width:g}" stroke="#000" stroke-width="1.6"/>' for n in range(5))
    top, low = min(ys) - 14, max(ys) + 14
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {top:g} {width:g} {low - top:g}" '
            f'width="{width:g}" height="{low - top:g}">{lines}{"".join(parts)}</svg>\n')


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("out")
    p.add_argument("--clef", choices=BOTTOM, default="treble")
    p.add_argument("--key", choices=KEYS, default="C", metavar="KEY")
    p.add_argument("--notes", default="")
    p.add_argument("--chord", action="store_true")
    p.add_argument("--quarter", action="store_true")
    a = p.parse_args()
    if a.chord and a.quarter: p.error("--quarter draws single notes: leave it out with --chord")
    Path(a.out).write_text(draw(a.clef, a.key, a.notes.split(), a.chord, a.quarter))
    print(f"Wrote {a.out}")
