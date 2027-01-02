# Build files for the Greek Paradigm Games app

The live app is `../index.html` (with `../sw.js`, `../manifest.webmanifest`, the icons and `../teacher-guide.html`).
This folder holds what produces it. The app never loads anything from here.

## How the app is built
1. `app-k.html` is the **base** copy of the app. It still contains old code (for example the first teacher
   screen) that later build steps replace — so never read it as "the current app"; read the built file instead.
2. `hw3/build.py` applies, in order, the modules and the numbered replacement steps:
   - `p0_keep.js` teacher password check (hashed; the password itself is not stored anywhere in these files),
     `p1_student.js` homework for students, `p2_data.js` teacher data, `p3_teacher.js` teacher screen, `p4.css` its styles;
   - numbered steps 1–18 inside `build.py`, then `s19.py` … `s45.py` (each file says what it changes). `s32*.py` add Chapter 8 (deponent verbs, εἰμι future/imperfect, nouns of confusing gender, Which Article?); `s33.py` makes the paradigm chart open at the question’s table in Learn mode; `s34.py` adds Chapter 9 (οὑτος, ἐκεινος, uses of αὐτος, ἐγω / συ, reflexives, conjunctions); `s35.py` adds chapter notes to the help pages and a help page for Which Article?; `s36.py` adds Chapter 10 (relative pronoun, slanted questions, time expressions, Who, Which, What?); `s37.py` adds Try the games (samples in a frame that saves nothing) and “New” labels; `s38.py` makes the homework page count results like the class card; `s39.py` renames nine games, lists newest chapters first, names the verb in every answer and keeps the first column of wide tables in view; `s40.py` adds “Copy names” for students whose homework result hasn’t come in; `s41.py` shows game samples at 80% in a dashed “Preview” frame; `s42.py` groups the homework tiles in Me; `s43.py` tightens the homework screen, score cards and banner; `s44.py` adds the version number; `s45.py` tightens the feedback box (no content hidden, no repeated verb line).
   Run: `python3 hw3/build.py app-k.html app-X.html`
3. `build_vids.py` embeds the student videos from `explainer/` (setup, tour, homework):
   `python3 build_vids.py app-X.html app-X-built.html` → this becomes `../index.html`.
4. `explainer/teacher-guide.html` is published as its own page, `../teacher-guide.html` (not embedded).

## Tests (Playwright, Python)
`tests/` — run against a test copy made with
`sed 's/if(ST.welcomed===undefined){ST.welcomed=/if(ST.welcomed===undefined||1){ST.welcomed=1||/' app-X-built.html > app-X-test.html`
(each test names the file it opens at the top; teacher tests need the teacher password in a local file, never committed).

## Standing rules
No accents (breathings and iota subscripts kept) · case order Nom, Acc, Gen, Dat · Erasmian pronunciation ·
example student names like Anna Thomas, never the teacher's name · "with endings" (not "spicy") ·
propose before big builds · upload to GitHub only with the teacher's OK.


## Version numbers
Shown in Me after © Thomas Mathew (tap it for the change list). Set in `hw3/s44.py` (`APP_VER`, `APP_CHANGES`). Format A.b.c: a very small fix adds 0.0.1, a normal change adds 0.1, a major change moves to the next whole number. At each release, raise `APP_VER`. The change list has one line (about 40 characters) per 1.x version only: add a line at the top of `APP_CHANGES` when the middle number goes up (1.6, 1.7…); small 1.x.y fixes get no line. Started at 1.5.0 on 2 Jan 2027.
