---
name: review-cards
description: Make printable two-sided review cards (flashcards) for a Leitner box, nine to a letter sheet, from a topic, a lesson, notes, slides or a vocabulary list. Can draw music notation (notes, chords, key signatures, rhythms with counting, ukulele chord diagrams) on the cards. Use when a teacher asks for review cards, Leitner cards, flashcards, study cards or vocabulary cards to print and cut.
---

# Review cards

Makes one HTML file that prints as review cards: a sheet of 9 fronts, then a sheet of their 9 backs,
in mirrored order so each back lands behind its front. Landscape letter, 3 × 3, each card about
3.67 × 2.83 inches (1/9 of a page). This size fits the class's Leitner boxes, so don't change it.

## Steps

1. **Get the content.** Work from what the teacher gave you (lesson, slides, notes, word list). If they gave
   only a topic, ask for the grade and what students must remember, in one message. Otherwise don't
   ask: draft the cards.
2. **Write the cards** in a Markdown file, in the format below. Aim for a multiple of 9, so no
   paper is wasted.
3. **Show the teacher the list** in chat (front, then back) and ask what to change. A wrong fact on a printed
   card gets memorized, so point out any card you aren't sure of.
4. **Build** once they're happy:
   `python3 scripts/build_cards.py cards.md -o TOPIC-review-cards.html`
   (the script is in this skill's folder). Fix any card it says is long, and build again.
5. **Give them the HTML file** to download, with these printing steps:
   - Open the file in **Chrome** and click **Print**.
   - Turn on **two-sided** printing, and choose **flip on short edge**.
   - Print one sheet first and check that the backs match the fronts. Then print the rest.
   - Cut along the lines on the front.

## Card format

```
# Title of the set

## What [interval] is this? ![Two notes on a treble staff](fifth.svg)

A **perfect fifth** (C up to G)
Count the letters: C D E F G = **5**
Count the half steps: **7**
```

- `## ` starts a card: the rest of that line is the front. The lines under it are the back, one
  paragraph per line.
- `[word]` is bold and underlined: mark the key word or two on each front.
- `**bold**`, `*italic*` and `` `code` `` work on both sides.
- `![description](picture.svg)` adds a picture (PNG, JPG or SVG, next to the Markdown file): at the end of the
  `## ` line for the front, or on its own line for the back. Don't give the answer away in the description.

## Music notation

`scripts/staff.py` draws a staff to use as a picture:

```
python3 scripts/staff.py fifth.svg --notes "C4 G4"                  # two notes; middle C is C4
python3 scripts/staff.py d-minor.svg --notes "D4 F4 A4" --chord     # stacked
python3 scripts/staff.py e-flat.svg --clef bass --key Eb            # a key signature
python3 scripts/staff.py line.svg --notes "F#4 G4 Bb4" --quarter    # quarter notes with stems
```

Clefs: treble, bass, alto.

`scripts/rhythm.py` draws a rhythm on one line, with beams, rests, dots and bar lines:

```
python3 scripts/rhythm.py r1.svg "q e e q q" --time 4/4             # for the front
python3 scripts/rhythm.py r1-count.svg "q e e q q" --time 4/4 --count   # the same with 1 2 & 3 4, for the back
python3 scripts/rhythm.py dotted-half.svg "h."                      # one symbol alone
```

`w h q e s` are whole to sixteenth; add `r` for a rest, then `.` for a dot; `|` is a bar line. With `--time` (2/4, 3/4,
4/4, 6/8) it stops if a measure doesn't add up, so always give it for a full measure. Put one measure on a card, two at
most, or it prints too small. No triplets or ties.

`scripts/ukulele.py` draws a chord diagram: `python3 scripts/ukulele.py am.svg Am`, or with frets from the G string
to the A string: `python3 scripts/ukulele.py d.svg 2220`. `--list` shows the chords it knows.

Look at each picture before building, and check that it matches the answer on the back. Write ♯ and ♭ in text, not # and b.

## What makes a good card

- **One idea per card.** If the back needs "and also", make two cards.
- **The front is a question** the student can answer aloud before turning the card over. Not just a word.
- **The back is short:** the answer first, then an example or a memory hook. At most 5 short lines,
  about 45 words.
- Use the words the class uses. For vocabulary, give a student-friendly meaning, not a dictionary's.
- Mix kinds: what is it, name what you see, why, how do you, what's the difference, spot the mistake.
- **Production class:** what a tool does and how it sounds ("What does a [compressor] do to a vocal?"), in the
  words of the program the class uses. **Performance class:** counting
  rhythms, note names, ukulele chords, where a note is on the keyboard, terms like *piano* and *ritardando*.
- Never put a student's name or anything about a student on a card.
