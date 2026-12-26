---
name: class-page
description: Make a simple interactive web page for students (note reading, ear training, a beat grid, rhythm practice, matching, a sort, an explorable diagram, a timeline) as one HTML file that a teacher can put on GitHub Pages and post in Google Classroom. It can play sounds and draw music notation. Use when a teacher asks for an interactive activity, practice page, game, web page or website for a class.
---

# Class page

Makes **one HTML file** a teacher uploads to GitHub Pages and links in Google Classroom. The
teacher may never have made a web page: use plain words and don't show code unless asked.

## Steps

1. **Know the goal.** You need the grade or class, what students should be able to do after it, and
   the content. If something's missing, ask once, in one short message, and offer a suggestion.
2. **Suggest the activity** in a sentence or two if the teacher didn't name one. Choose what makes
   students listen, think or make something: hear it then name it, predict then check, build it and
   compare, change something and hear what happens. Not decoration.
3. **Build it** by the rules below. Start from the closest of these working pages in `assets/`, and change
   the activity to suit the goal:
   - `name-the-note.html`: questions with a drawn staff, treble or bass clef, then where the note is on a
     keyboard and a ukulele (middle school performance)
   - `hear-the-interval.html`: ear training with sound, then the notation (music theory)
   - `build-the-beat.html`: a 16-step drum grid that plays and checks a beat (music production)
4. **Check it** before handing it over: every answer is right, every button does something, it works at phone
   width, nothing from the "never" list is in it.
5. **Give the file** to download, then the "Put it online" steps with their file name filled in, and one or
   two sentences they can paste into Classroom as directions. If a due date comes up, write just
   the date, no time.

## Rules for the page

- **One file, nothing else to load.** CSS and JavaScript inside the HTML. No libraries, outside
  fonts, trackers or links to other sites' images: school filters block them. Draw pictures as SVG;
  put a photo from the teacher inside the file.
- **File name:** lowercase, hyphens, no spaces, ends in `.html`, like `name-the-note.html`. It
  becomes part of the web address.
- **Students need no directions from the teacher:** a title, one sentence saying what to do, and
  it starts.
- **Feedback right away, with the reason.** Not just "wrong". Let them try again; bring back what they missed.
- **A clear end:** a finish screen with the result, good for a screenshot.
- **Works for everyone:** phone, Chromebook and keyboard; text 18px or bigger; strong contrast;
  never color alone to show right or wrong; respects reduced motion; reading level of the class.
- **American spelling.**

## Music

- **Sound:** make it with the browser's Web Audio, as the sample pages do, so there's nothing to download.
  Nothing plays until the student clicks (browsers block it). Say "Put on headphones" when a class
  will be listening at once. Give a way to replay, and a way to stop anything that loops.
- **Notation:** draw it with the `staff()` code and symbols in the sample pages. Don't draw clefs by hand
  or use music characters as text: many Chromebooks and phones lack the font. `staff()` draws whole
  notes and accidentals; for rhythms, beams or bar lines, extend it, then check every position.
- **Spelling counts:** C up to E♭ is a minor third, C up to D♯ isn't. Use a name that fits the key or chord.
- **Not only by ear:** offer the notation or a description in words, for students who can't hear it.
- **Instruments:** show where things are on what students play: a keyboard, a ukulele (tuned G C E A) or another. Pages sound at piano pitch. For trumpet, clarinet, saxophone or horn, ask the
  teacher whether to play concert pitch or what the instrument sounds like, and say which on the page.
- **Match the class's words:** ask or look at the teacher's materials for counting (1 e & a, ta ti-ti), note
  names (letters, solfège), and the program used in production class.

## Never

- **Student names or any information about a student**, anywhere in the file. The page is public.
- **Collecting anything.** No forms that send, no logins, no asking for a name or email. A page like
  this can't save or send answers to the teacher. If the teacher wants a record: students turn in a
  screenshot, or answer a question in Classroom or a Google Form.
- **Answer keys to something graded.** Anyone can read the page's code. It's for practice.
- **Copied work:** recordings, samples, lyrics, sheet music or melodies from songs under copyright, method book
  pages, pictures from a search. Write original melodies and beats, use folk songs and old classical
  pieces, or use what the teacher made. Naming a song as an example is fine.

## Put it online (give these steps with the real file name)

1. Go to github.com and open your repository, `USERNAME.github.io`.
2. Click **Add file**, then **Upload files**. Drag in `FILENAME.html`.
3. Click **Commit changes**.
4. Wait a minute or two (sometimes up to 10), then open `https://USERNAME.github.io/FILENAME.html`.

To change a page later, upload the new file with **the same name**: the address stays the same.
