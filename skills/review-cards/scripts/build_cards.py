#!/usr/bin/env python3
"""Review cards (Markdown) -> one HTML file that prints 9 cards to a letter sheet, two-sided.

usage: python3 build_cards.py CARDS.md [-o OUT.html]

Each card is `## front`, then the back, one paragraph per line. The sheets are landscape letter, 3 x 3:
fronts, then their backs mirrored left to right, so two-sided printing flipped on the SHORT edge puts
each back behind its front. The page shrinks long text to fit its card, and shows a warning for a card
that still doesn't fit. Needs only Python: the font is inside the file, so it prints the same anywhere.
"""
import base64, html, mimetypes, re, sys
from pathlib import Path

FONT = Path(__file__).resolve().parent.parent / "assets" / "lexend.woff2"
LONG = 330   # characters on a back; past this the text gets small


def read_cards(path):
    title, cards = "Review cards", []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            cards.append((line[3:].strip(), []))
        elif cards:
            if line.strip(): cards[-1][1].append(line.strip())
        elif line.startswith("# "):
            title = line[2:].strip()
    return title, cards


def inline(text):
    text = html.escape(text, quote=False)
    codes = []
    def keep(m):
        codes.append(f"<code>{m.group(1)}</code>")
        return f"\0{len(codes) - 1}\0"
    text = re.sub(r"`([^`]+)`", keep, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", text)
    text = re.sub(r"\[([^\]]+)\]", r"<b><u>\1</u></b>", text)
    return re.sub("\0(\\d+)\0", lambda m: codes[int(m.group(1))], text)


PICTURE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")


def image(match, folder):
    file = folder / match.group(2)
    if not file.is_file(): sys.exit(f"Can't find the picture {file}")
    kind = mimetypes.guess_type(file.name)[0] or "image/png"
    data = base64.b64encode(file.read_bytes()).decode()
    box = re.search(rb'viewBox="\S+ \S+ (\S+) (\S+)"', file.read_bytes()[:500]) if kind == "image/svg+xml" else None
    wide = ' class="wide"' if box and float(box[1]) > 1.5 * float(box[2]) else ""      # a rhythm gets its own line
    return f'<img{wide} alt="{html.escape(match.group(1))}" src="data:{kind};base64,{data}">'


def front_html(text, folder):
    pictures = "".join(image(m, folder) for m in PICTURE.finditer(text))
    return f"<p>{inline(PICTURE.sub('', text).strip())}</p>{pictures}"


def back_html(lines, folder):
    out = []
    for line in lines:
        picture = PICTURE.fullmatch(line)
        out.append(image(picture, folder) if picture else f"<p>{inline(line)}</p>")
    return "".join(out)


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>@TITLE@</title>
<style>
@font-face { font-family: Lexend; src: url(data:font/woff2;base64,@FONT@) format("woff2"); font-weight: 100 900; }
@page { size: 11in 8.5in; margin: 0.15in; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: Lexend, sans-serif; color: #000; background: #e6e9ed; }
.help { max-width: 10.7in; margin: 0 auto; padding: 24px 16px 8px; line-height: 1.5; }
.help h1 { font-size: 26px; }
.help button { font: 600 17px Lexend, sans-serif; margin: 12px 0; padding: 10px 28px; border: 0; border-radius: 99px;
               background: #0a5cff; color: #fff; cursor: pointer; }
.help .warn { background: #e6261f; color: #fff; border-radius: 8px; padding: 10px 14px; margin-top: 8px; }
.label { width: 10.7in; margin: 20px auto 6px; font-size: 14px; color: #444; }
.sheet { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-template-rows: repeat(3, minmax(0, 1fr));
         width: 10.7in; height: 8.1in; margin: 0 auto; background: #fff; overflow: hidden; }
.card { border-right: 1px solid #000; border-bottom: 1px solid #000; overflow: hidden; display: flex;
        flex-direction: column; justify-content: center; }
.card:nth-child(3n) { border-right: 0; }      /* cut lines between cards only */
.card:nth-child(n+7) { border-bottom: 0; }
.backs .card { border: 0; }                   /* cut along the fronts; wide side margins forgive a printer's shift */
.front { text-align: center; padding: 0.2in 0.25in; font-size: 17pt; line-height: 1.3; }
.front img { display: block; margin: 0.1in auto 0; max-width: 3in; height: 1.15in; object-fit: contain; }
.back { padding: 0.12in 0.3in; font-size: 11pt; line-height: 1.28; }
.back p { margin-bottom: 0.35em; }
.back p:last-child { margin-bottom: 0; }
.back img { float: right; max-width: 1.4in; max-height: 1.5in; margin: 0 0 0.05in 0.1in; }
.back img.wide { float: none; display: block; max-width: 100%; max-height: 1in; margin: 0.04in 0 0.08in; }
code { font-family: Menlo, Consolas, monospace; font-size: 0.9em; }
.over { outline: 3px solid #e6261f; outline-offset: -3px; }
@media print {
  body { background: none; }
  .help, .label { display: none; }
  .sheet { break-after: page; break-inside: avoid; }
  .sheet:last-of-type { break-after: auto; }
}
</style></head><body>
<div class="help">
  <h1>@TITLE@</h1>
  <p>@COUNT@. In the print window, turn on <b>two-sided</b> and choose <b>flip on short edge</b>.
     Try one sheet first, then cut along the lines on the front.</p>
  <button onclick="print()">Print</button>
  <p class="warn" id="warn" hidden></p>
</div>
@SHEETS@
<script>
document.fonts.ready.then(() => {
  const over = [];
  document.querySelectorAll('.card[data-card]').forEach(card => {
    const inner = card.firstElementChild, front = card.classList.contains('front');
    let size = front ? 17 : 11;
    const smallest = front ? 11 : 7.5;
    const style = getComputedStyle(card);
    const room = card.clientHeight - parseFloat(style.paddingTop) - parseFloat(style.paddingBottom);
    const tooBig = () => inner.getBoundingClientRect().height > room || inner.scrollWidth > inner.clientWidth + 1;
    while (tooBig() && size > smallest) { size -= 0.25; card.style.fontSize = size + 'pt'; }
    if (tooBig()) { card.classList.add('over'); over.push(card.dataset.card); }
  });
  if (over.length) {
    const warn = document.getElementById('warn');
    warn.hidden = false;
    warn.textContent = 'Too much text (outlined in red): ' + over.join(', ') + '. Ask Claude to shorten it.';
  }
});
</script></body></html>
"""


def build(source, out):
    title, cards = read_cards(source)
    if not cards: sys.exit(f"No cards in {source}: each card starts with a line like '## What is a [noun]?'")
    folder, sheets, empty = Path(source).resolve().parent, [], '<div class="card"></div>'
    for start in range(0, len(cards), 9):
        fronts, backs = [], []
        for n, (front, back) in enumerate(cards[start:start + 9], start + 1):
            fronts.append(f'<div class="card front" data-card="front of card {n}"><div>{front_html(front, folder)}</div></div>')
            # flow-root: the text box grows around a floated picture, so the fit check counts it
            backs.append(f'<div class="card back" data-card="back of card {n}"><div style="display:flow-root">{back_html(back, folder)}</div></div>')
        fronts += [empty] * (9 - len(fronts))
        backs += [empty] * (9 - len(backs))
        mirrored = [card for row in range(0, 9, 3) for card in reversed(backs[row:row + 3])]
        number = start // 9 + 1
        sheets.append(f'<p class="label">Sheet {number}, fronts</p><section class="sheet">{"".join(fronts)}</section>')
        sheets.append(f'<p class="label">Sheet {number}, backs (mirrored on purpose, so they line up)</p>'
                      f'<section class="sheet backs">{"".join(mirrored)}</section>')
    count = len(cards)
    paper = (count + 8) // 9
    words = f"{count} card{'s' * (count != 1)} on {paper} sheet{'s' * (paper != 1)} of paper"
    font = base64.b64encode(FONT.read_bytes()).decode()
    page = PAGE.replace("@TITLE@", html.escape(title)).replace("@COUNT@", words).replace("@FONT@", font)
    Path(out).write_text(page.replace("@SHEETS@", "\n".join(sheets)), encoding="utf-8")
    print(f"Wrote {out}: {words}")
    for n, (front, back) in enumerate(cards, 1):
        if not back: print(f"  card {n} has no back: {front}")
        length = sum(len(line) for line in back if not line.startswith("!["))
        if length > LONG: print(f"  card {n} is long ({length} characters; {LONG} is the most that stays easy to read): {front}")


if __name__ == "__main__":
    args = sys.argv[1:]
    out = None
    if "-o" in args:
        at = args.index("-o")
        out = args[at + 1]
        del args[at:at + 2]
    if len(args) != 1: sys.exit(__doc__)
    build(args[0], out or str(Path(args[0]).with_suffix(".html")))
