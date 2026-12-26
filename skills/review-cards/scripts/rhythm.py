#!/usr/bin/env python3
"""Draw a rhythm on one line as an SVG picture, for a review card.

usage: python3 rhythm.py OUT.svg "q e e | h qr" [--time 4/4] [--count]

Notes:  w whole   h half   q quarter   e eighth   s sixteenth
Add r for a rest (qr), and a dot for a dotted note or rest (h. or qr.). | is a bar line.
--time   2/4 3/4 4/4 or 6/8. Draws the time signature, and stops if a measure doesn't add up.
--count  writes the counting underneath (1 & 2 e & a). Rests and held beats are in parentheses.

Leave --time out to show one symbol alone. Eighths and sixteenths in the same beat are beamed. It doesn't
draw triplets or ties. Symbols: Noto Music; numbers: Lexend (both SIL Open Font License).
"""
import argparse, json, re
from fractions import Fraction as F
from pathlib import Path

GLYPHS = json.loads((Path(__file__).resolve().parent.parent / "assets" / "music-glyphs.json").read_text())
LENGTH = {"w": F(4), "h": F(2), "q": F(1), "e": F(1, 2), "s": F(1, 4)}      # in quarter notes
WIDTH = {"w": 132, "h": 84, "q": 60, "e": 44, "s": 38}
SCALE, STEM = 0.08, 68


def read(text):
    measures = [[]]
    for token in text.replace("|", " | ").split():
        if token == "|":
            measures.append([])
            continue
        m = re.fullmatch(r"([whqes])(r?)(\.?)", token)
        if not m: raise SystemExit(f"Can't read {token!r}: use w h q e s, then r for a rest, then . for a dot (like qr or h.)")
        measures[-1].append({"kind": m[1], "rest": bool(m[2]), "dot": bool(m[3]), "length": LENGTH[m[1]] * (F(3, 2) if m[3] else 1)})
    return [m for m in measures if m]


def draw(measures, time, count):
    top, bottom = map(int, (time or "4/4").split("/"))
    full, counted = F(top * 4, bottom), F(4, bottom)          # a measure and a counted beat, in quarter notes
    beam_beat = F(3, 2) if bottom == 8 else F(1)
    parts, x = [], 12

    def glyph(name, at_x, at_y, scale=SCALE):
        parts.append(f'<path transform="translate({at_x:g} {at_y:g}) scale({scale} {-scale})" d="{GLYPHS[name]}"/>')

    def bar(at_x, wide=1.8): parts.append(f'<path d="M{at_x:g} -24V24" stroke="#000" stroke-width="{wide}"/>')

    def word(at_x, text): parts.append(f'<text x="{at_x:g}" y="62" text-anchor="middle" font-family="sans-serif" font-size="21">{text}</text>')

    if time:
        glyph(f"digit{top}", x, -2, 0.048)
        glyph(f"digit{bottom}", x, 37, 0.048)
        x += 56
    for number, measure in enumerate(measures, 1):
        total = sum(n["length"] for n in measure)
        if time and total != full:
            raise SystemExit(f"Measure {number} has {float(total / counted):g} beats, but {time} needs {top}")
        at = F(0)
        for note in measure:
            note["x"], note["at"], note["beat"] = x, at, at // beam_beat
            note["wide"] = WIDTH[note["kind"]] * (1.5 if note["dot"] else 1)
            kind, center = note["kind"], x + 12.8
            if note["rest"]:
                if kind in "wh": glyph("rest_" + kind, x - 8, 512 * SCALE if kind == "w" else 244 * SCALE)
                else: glyph("rest_" + kind, x - 2, 500 * SCALE)
            else:
                glyph({"w": "whole", "h": "half"}.get(kind, "black"), x - 3, 10.7)
                if kind != "w": parts.append(f'<path d="M{x + 23.2:g} -2V{-STEM}" stroke="#000" stroke-width="2.4"/>')
            if note["dot"]: parts.append(f'<circle cx="{x + (50 if note["rest"] and kind in "wh" else 33):g}" cy="-9" r="3.6"/>')
            if count:
                inside = at % counted / counted                 # how far into the counted beat this starts
                names = {F(0): str(int(at // counted) + 1), F(1, 2): "&amp;", F(1, 4): "e", F(3, 4): "a"}
                word(center, f"({names[inside]})" if note["rest"] else names[inside])
                held = (at // counted + 1) * counted
                while held < at + note["length"]:
                    word(center + note["wide"] * float((held - at) / note["length"]), f"({int(held // counted) + 1})")
                    held += counted
            x += note["wide"]
            at += note["length"]
        # beams: neighbors shorter than a quarter, in the same beat, with no rest between them
        groups = []
        for before, note in zip([None] + measure, measure):
            short = lambda n: n and not n["rest"] and n["kind"] in "es"
            if not short(note): continue
            if short(before) and before["beat"] == note["beat"]: groups[-1].append(note)
            else: groups.append([note])
        for group in groups:
            stems = [n["x"] + 23.2 for n in group]
            if len(group) == 1:
                glyph("flag" if group[0]["kind"] == "e" else "flag2", stems[0] - 1, -STEM + 1009 * SCALE)
                if group[0] is measure[-1]: x += 14        # keep its flag off the bar line
                continue
            beam = lambda a, b, level: parts.append(f'<path d="M{a - 1.2:g} {-STEM + 4 + level * 12}H{b + 1.2:g}" stroke="#000" stroke-width="8"/>')
            beam(stems[0], stems[-1], 0)
            for i, note in enumerate(group):
                if note["kind"] != "s": continue
                if i + 1 < len(group) and group[i + 1]["kind"] == "s": beam(stems[i], stems[i + 1], 1)
                elif i == 0: beam(stems[i], stems[i] + 14, 1)
                elif group[i - 1]["kind"] != "s": beam(stems[i] - 14, stems[i], 1)
        if number < len(measures):
            bar(x)
            x += 22
        elif time:
            bar(x); bar(x + 7, 5)
            x += 10
    low = 74 if count else 44
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -80 {x:g} {low + 80}" width="{x:g}" height="{low + 80}">'
            f'<path d="M0 0H{x:g}" stroke="#000" stroke-width="1.6"/>{"".join(parts)}</svg>\n')


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("out")
    p.add_argument("rhythm")
    p.add_argument("--time", choices=["2/4", "3/4", "4/4", "6/8"])
    p.add_argument("--count", action="store_true")
    a = p.parse_args()
    Path(a.out).write_text(draw(read(a.rhythm), a.time, a.count))
    print(f"Wrote {a.out}")
