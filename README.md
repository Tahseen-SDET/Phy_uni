# LampLite

**Light up every why.** A school and university in one offline web app, from Nursery to PhD. Physics came first; other subjects are joining, one grade at a time, beginning with Grade 9 Chemistry. (Until December 2026 the app was called Pocket Uni, and before that Physics Universe Academy. Those names live on where changing them would lose something: the learner database, the backup format, the Python lab's notebook file and the site's address.)

## Quick start

```
npm install          # once
npm run check        # validate content, run unit tests, build
npm run e2e          # browser tests (needs Python + Playwright; the last one needs the Python lab, see below)
```

The build writes two things to `dist/`:

| Output | What it is |
| --- | --- |
| `dist/LampLite.html` | The whole app in one file. Open it in any modern browser, even from a USB stick. |
| `dist/site/` | The same app plus offline support (service worker, manifest, icons). Upload this folder to any static host (GitHub Pages, Netlify) and it installs on phones and works offline. |

**Live site.** Every push to `main` that passes the checks is published automatically to GitHub Pages at <https://tahseen-sdet.github.io/Phy_uni/> by `.github/workflows/ci.yml`. One-time setup: in the repository on GitHub, open **Settings → Pages** and set **Source** to **GitHub Actions**. To publish again without a new commit, open the **Actions** tab, pick **check and publish**, and click **Run workflow**.

## What's in v4

| Phase | Feature | Where |
| --- | --- | --- |
| 0 | Source project split out of the single file; legacy app rebuilt text-for-text identical to v3.6 (40 views checked at the time) | `src/legacy/`, `content/legacy/`, `tools/extract.mjs` |
| 0 | Versioned saves (legacy save v3, learner data v4 in IndexedDB), backup format v3 that also accepts v3.6 backups; an untouched safety copy is kept before any save is converted, downloadable from Settings | `src/app/core/migrate.js`, `store.js`, `features/settingsExtra.js` |
| 0 | KaTeX maths, including TeX for the app's existing formulas | `content/formula_tex.json` |
| 0 | Offline web app, content validator, unit tests, CI | `public/`, `tools/validate.mjs`, `tests/`, `.github/workflows/ci.yml` |
| 1A | All 36 Grade 9 week packs (586 checked problems), drafted and awaiting teacher review | `content/weeks/g9/`, sources in `tools/packs/` |
| C9 | Grade 9 in the CBSE order of the Syllabus plan: 36 main-path weeks in 9 units, each with its slot code and CBSE chapter; all 30 taught weeks are written (six are open weeks); 8 older lessons for higher classes in a list of their own, and 8 more deleted in December 2026 because newer lessons replaced them; saved progress, backups and synced copies move to the new week numbers once, with a safety copy kept | `content/years/g9-order.json`, `core/yearplan.js`, `core/migrate.js` |
| 1B | Problem engine: 7 problem types (deeper weeks add arrows, free-body diagrams, ray diagrams for mirrors, chemical equations, electron-shell diagrams and multi-part problems), unit-aware checking, 4-rung hint ladder, confidence, model answers after an attempt, attempt log | `src/app/engine/` |
| 1B | Locked-in predictions for all 98 animations (levers, pulleys, echoes and sunshine added in stage 4c, adding vectors, falling through air, springs, and moments in stage 4d; live motion graphs, a slope with friction, a ball on a string, a lift, pushing a box, a motor, gravity, Newton's cannon, a hanging sign and a ripple tank in Phase 5; km/h into m/s, plotting readings, a roller coaster, gears, timing a swing, heating, melting, expansion and mixing in the December 2026 picture review; stopping a ball, collisions, recoil, pressure under water, a hydraulic press, a barometer, weighing in water, a gas in a cylinder, water near freezing, a cloth drying, heat along a rod, a convection current, black and shiny cans, and the Earth's energy balance in Phase 7, and then an energy chain from fuel to light, a day on a power grid, a shaken spring, the electromagnetic spectrum, a plane mirror, two mirrors, an optics bench, charging by rubbing, electric field lines, a circuit builder, the resistance of a wire, an electromagnet, magnetic field lines, the seasons, the Moon's phases, planets' orbits, the life of a star and the red shift; the chemistry animations are listed with their batches below) | `src/app/engine/predict.js`, `features/predictLab.js`, `src/late/` |
| Phase 5 | Experiment tools under every animation: ½ and ¼ speed, single 0.1 s steps, more readings, a live graph against a slider or against time, "Record this reading" into the data notebook with a warning when two things were changed at once, a hand-operated stopwatch for swings and turns, and a sentence describing the animation's state for screen readers | `src/late/tools.js`, `stopwatch.js`, `traces.js`, `describe.js` |
| Phase 6 | A clear year. The menu has six items (Today, Course, Practice & Exams, Lab, Progress, Settings) with the other pages as tabs. Today shows the next class, minutes this week, the streak, 3–5 review questions with "sure but wrong" ones first, and the latest of 12 badges. The course map shows the 9 units, each with an opening page, a milestone and a test to pass over it; a short check suggests a starting week. Open weeks have a five-day plan, the year ends with a capstone (plan, data, report, rubric, recorded viva), and parents get a weekly summary with one question to ask. Every week and question carries its CBSE, ICSE and IGCSE place | `features/today.js`, `daily.js`, `studyClock.js`, `badges.js`, `course.js`, `courseMap.js`, `openWeek.js`, `capstone.js`, `parents.js`, `core/sections.js`, `boards.js`, `subjects.js`, `engine/study.js`, `path.js`, `parent.js`, `content/years/g9-units.json`, `content/boards.json`, `content/capstone.json` |
| Phase 7 | The board switch and 24 lessons for ICSE and IGCSE. A learner follows CBSE, ICSE or Cambridge IGCSE (first year): each board's path is a list of the same weeks in its own order, so the next class, dates, course map, unit pages, open weeks, exams, unit tests and tags follow it, and nothing already done is lost by changing. A parent can rearrange the ICSE and IGCSE paths, take weeks out and add others, with a warning when a week comes before one it needs. All 24 are written, so every week of all three paths has its own lessons: the fluids lessons X1 to X4, momentum X5 and X6, heat X7 to X12, energy X13 and X14 (stores, transfers and efficiency; energy resources), waves X15 and X16 (transverse and longitudinal waves; the electromagnetic spectrum), light X17 and X18 (plane and spherical mirrors), electricity and magnetism X19 to X22 (charge; current and voltage; resistance; magnets and electromagnets) and space X23 and X24 (the Earth, Moon and planets; stars and the Universe). On the CBSE path each is offered after the week it builds on. The ICSE path follows the syllabus for the 2028 examination. For mirrors there is a ray-diagram tool: the learner turns two reflected rays and puts the image in place, by mouse, finger or keyboard | `engine/boardpath.js`, `core/yearplan.js`, `features/board.js`, `course.js`, `content/years/g9-paths.json`, `tools/packs/g9x01.py` to `g9x24.py`, `engine/raydiag.js`, `rayTool.js`, `phys7.js`, `src/late/scenes8.js` to `scenes14.js` |
| Phase 8 | Subjects. A grade can have more than one: every year, pack, question and saved class carries its subject in its name (`g9` is physics, `chem-g9` chemistry), so progress keeps apart by itself. Today shows one class a day in each subject, to take in any order; one that isn't taken stays next, can be set aside for the day, and a subject can be switched off in Settings. A subject bar sits above every page about one subject (course, textbook, topics, resources, exams, lab, report card), and going back to a subject opens it where it was left. Review, streaks, badges, the parent's page and backups cover all subjects together, and the tutor speaks of the subject of the question. Each subject's lessons are files of their own on the hosted site, and one that is switched off is not downloaded. A trial lesson of Grade 9 Chemistry (Solutions, suspensions and colloids) shows it at work, with its own animation. Chemical equations are a problem type of their own (balance one, type a whole one, or write a formula), with 28 practice questions in the chemistry Lab. The app got its name, LampLite, its line and its icon | `core/subjects.js`, `features/timetable.js`, `features/today.js`, `content/years/chem-g9-*.json`, `tools/packs/chemg9w01.py`, `engine/chem.js`, `engine/equation.js`, `engine/equationTool.js`, `src/late/scenes15.js`, `src/late/eqdata.js`, `public/` |
| Chemistry, batch 1 | Grade 9 Chemistry on its 24-week CBSE path (outline approved on 25 December 2026): three trial lessons beside C1, which are C2 Solubility and crystals, C5 Electrons and the nucleus, and C12 Writing chemical formulae. Each has an animation of its own: crystals beside the solubility graph, alpha particles fired at a gold atom, and ions that build a formula. The other weeks stand in their places on the course map and say what they will cover | `content/years/chem-g9-*.json`, `tools/packs/chemg9c02.py`, `chemg9c05.py`, `chemg9c12.py`, `tools/packs/pictures_chem.py`, `engine/chem.js`, `src/late/scenes16.js` |
| Chemistry, batch 2 | Unit 1 finished: T1 Working safely and measuring in a chemistry lab, C3 Distillation and paper chromatography, C4 Separating what does not dissolve, and A1 Fractional distillation and column chromatography, with the unit's mixed set, which can also be taken as a test. Five animations: reading instruments, paper chromatography, distillation with or without a column, a silica column, and a bench where each mixture meets each method | `tools/packs/chemg9t01.py`, `chemg9c03.py`, `chemg9c04.py`, `chemg9a01.py`, `engine/chem2.js`, `src/late/scenes17.js` |
| Chemistry, batch 3 | Unit 2 finished: A2 How the electron, proton and neutron were found, C6 Bohr's atom, C7 Electron shells and valency, A3 Light from atoms, and C8 Isotopes and isobars, with the unit's mixed set. Six animations: rays in a tube, an atom to build, the first twenty elements, hydrogen's jumps, lamps through a prism, and two isotopes of one element. A new kind of question, the shell diagram: the learner puts the electrons on the shells of an atom or an ion, with taps, a mouse or the keyboard | `tools/packs/chemg9a02.py`, `chemg9c06.py`, `chemg9c07.py`, `chemg9a03.py`, `chemg9c08.py`, `engine/shells.js`, `shellTool.js`, `chem3.js`, `src/late/scenes18.js` |
| Labels | One list on the course map, "Optional lessons", holds every lesson that is not on the learner's path. Three labels on each say which class teaches it on CBSE, ICSE and Cambridge, the learner's own board first; a tap shows the chapter. "For higher classes" holds the lessons that wait for Class 10 to 12. The same map says what every class from 1 to 12 teaches, for planning the other grades | `content/syllabus.json`, `engine/syllabus.js`, `features/optional.js` |
| Pictures | Every Grade 9 class day has a picture: a scene beside Day 1's opening question, drawn worked examples, the investigation's equipment, and an exit or puzzle picture; the open weeks have one too. Real things (about 90 drawings) stand where plain boxes did, in figures and free-body diagrams. The older animations Grade 9 uses are two panels, stacked on a phone, and every animation follows the dark theme | `engine/icons.js`, `engine/figure.js`, `tools/packs/pictures.py`, `tools/packs/draw.py`, `src/late/scenes6.js`, `scenes7.js`, `dark.js` |
| 2 | Prerequisite map (155 topics, 239 links), mastery tracking, exit checks that gate week completion, adaptive placement test, gap-repair bridges, spaced review, term exams and year final | `content/graph.json`, `content/placement.json`, `features/` |
| 3 | Data notebook with linear, proportional and power-law fits; 7 phone-sensor labs; 8 historic experiments; weekly judge-the-explanation and open puzzle; research studio for BSc 3 to PhD | `features/notebook.js`, `sensors.js`, `labsView.js`, `research.js`, `content/labs.json`, `content/historic/` |
| 4 | Credits and printable transcript, electives (BSc 3 and MSc 2), thesis milestones with file attachments | `features/credits.js`, `content/electives.json` |
| 4.1 | AI tutor on practice problems, using the family's own Anthropic API key: guides without giving unsolved answers, child-safety rules, answer-leak guard, daily limit, every chat kept for the parent | `features/tutor.js`, `core/family.js` |
| 4.4 | Recorded viva: record answers to viva questions, play back, self-mark against a checklist, mark as reviewed | `features/research.js` |
| 4.5 | Google Drive sync (private app-data folder in the family's own Drive) and a parent view of every learner | `features/sync.js`, `engine/syncmerge.js` |
| 2.6 | Weekly marked problem sets for BSc and above, due Friday, late flagged, counted in the unit grade | `features/problemSets.js` |
| 0.3 | Hosted site loads each year's packs on first use and keeps them offline; Grade 9 loads a term at a time (the term holding this week first, then the rest in the background), each term's file at most 150 KB compressed, and the lessons off the main path eight to a file; the single file still has everything | `core/content.js`, `tools/build.mjs` |
| 3 | Python lab: JupyterLite built into the hosted site, with a starter notebook for fitting your own data; works offline after the first visit | `tools/build_lab.sh`, `tools/jupyterlite/` |
| — | Honest labelling: years without packs are marked "Syllabus preview" and their template text is folded away | `features/preview.js` |
| Audit 4 | Deeper weeks (pack version 2), piloted in Grade 9 weeks 1–4: a chapter with figures and sliders, worked examples that show the thinking with a "your turn" problem, about 20 problems a week by day plus a daily challenge, drag-the-arrow vector problems, multi-part questions, a Day 4 answer worked out from the learner's own data, and a mixed problem set for the unit | `engine/figure.js`, `features/figures.js`, `tools/packs/g9w01.py`–`g9w04.py`, `CONTENT_GUIDE.md` |

The tutor and sync need no server: see **`FAMILY_SETUP.md`** for the parent PIN, the tutor key and the one-time Google setup. Both are optional and off until a parent switches them on.

## Project layout

```
src/legacy/     v3.6 code, CSS and markup (edited only where v4 hooks in)
src/app/        v4 modules (ES modules, bundled by esbuild)
  core/         content access, learner store, migrations, DOM + KaTeX helpers
  engine/       pure logic: checkers, units, expressions, mastery, placement, fits, predictions, problem cards
  features/     views and page enhancements
src/late/       the later animations and the experiment tools (a separate bundle, loaded after start-up)
content/        all course content as JSON (validated)
schema/         JSON Schema for week packs
tools/          build, validate, extract, and pack-authoring scripts
tests/          Vitest unit tests (engine, migrations)
e2e/            Playwright browser tests
public/         offline files for the hosted build
```

## How the pieces fit

`src/app/main.js` loads the content and learner data and wraps the legacy `draw()`. Pages in `PU.views` (Today, the course map, unit pages, exams, badges, the parent summary, the capstone, the notebook and labs, the research studio and the transcript) are drawn by `src/app/features`; the legacy code still draws the others, which are enhanced after each render. `core/sections.js` says which menu item and tab each page belongs to; a new page needs an entry there and a `<section>` in `src/legacy/body.html`. `renderClass()` and `renderBook()` hand over to the week-pack pages whenever a pack exists for that week.

## Speed (hosted site)

The hosted site keeps start-up small. The single file still carries everything inline.

- **Template tables.** The 16 legacy tables that only template weeks, the lab and the atlas use are in `content/templates.<hash>.json`. They load in the background about a second after start; a page that needs them sooner shows "Opening this page…" and opens when they arrive. The list is `TEMPLATE_TABLES` in `tools/build.mjs`. Before adding a table to it, check that every page that does not need templates still works without it (`e2e/allviews.py dist/site`).
- **Later animations and tools.** `src/late/` is its own file, `assets/late.<hash>.js`, about 93 KB compressed. It loads about a second after start, or at once when an animation needs it (`PU.ensureLate()` in `src/app/main.js`), and the offline copy keeps it. New animations go there, so they don't count towards the start-up budget.
- **Storyboard drawings.** The topic drawings in the older weekly storyboards are `src/legacy/sketches.js`, served as `assets/sketches.<hash>.js` (about 95 KB). They load with the template tables, because only the same pages use them.
- **Maths.** KaTeX (`assets/katex.<hash>.js`) and its fonts (`assets/KaTeX_*.woff2`) are separate cached files. Until KaTeX arrives, about a third of a second after start, maths shows as its source text (`src/app/core/katex-lazy.js`). The main maths fonts are fetched a little later, so maths looks right offline after one visit.
- **Week packs.** A small script at the top of the page asks for the learner's own year at low priority before the app code runs.
- **Offline and slow networks.** The service worker serves the saved page if the network takes longer than 4 seconds.
- **Animations** pause while they are off screen or the tab is hidden.

Budgets: `npm run build` fails if the hosted page's start-up JavaScript is over 700 KB or the compressed page is over 400 KB. `python3 e2e/perf.py dist/site --budget` fails if, on a mid-range phone (4× slower CPU, fast 4G), a first visit is not ready within 3 s or has not loaded the Grade 9 weeks within 4 s, a returning visit is not ready within 1.5 s, or a class day takes over 1 s to open. Without `--budget` it prints the timings for a desktop, a mid-range phone and a slow phone (6× slower CPU, 3G).

## Tests

| Command | Checks |
| --- | --- |
| `npm run validate` | Schema, recomputes every numeric answer from its `check` expression, units, graph loops, ids, syllabus titles |
| `npm test` | 180 unit tests: subjects, chemical formulas and equations, electron shells, what a backup restores, checkers, study time and streaks, the next class, the starting-week check, the daily review, badges, the parent summary, how two devices' records merge, units, mastery, review intervals, placement walk, fits, migrations (each change to Grade 9's order included), figures, the arrow, free-body and ray-diagram checkers, day plans, every animation's model, dark colours |
| `python3 e2e/smoke.py dist/LampLite.html` | 34 end-to-end checks across every v4 feature, desktop and phone |
| `python3 e2e/migration.py dist/LampLite.html` | Upgrade safety: a save made by the real v3.6 app is kept as a safety copy before conversion and restores through Import; a backup exported by the real v3.6 app imports with nothing lost; Grade 9 progress moves with its weeks to the new order, with its own safety copy |
| `python3 e2e/phone.py dist/site` | Phone check of the hosted build, emulating an Android phone and an iPhone: fits the screen, installs to the home screen, starts offline with its later animations and tools, and records with the motion sensor (including the motion-permission prompt) |
| `python3 e2e/allproblems.py dist/LampLite.html` | Answers every Grade 9 problem through the UI (2,502, counting each part) (drawn arrows, multi-part questions, "your turn" problems and the unit set included) and confirms each is accepted |
| `python3 e2e/day.py dist/LampLite.html` | A class day is built from its week pack in four steps: hook, learn, practise, reflect; the finish box, Day 3 predictions for every week with a pack, the page of each week still being written or open, the textbook tabs |
| `python3 e2e/year.py dist/LampLite.html` | Phase 6 through the page: the starting-week check, the menu and its tabs, finishing a class, the daily review, unit pages and testing out, open weeks, the whole capstone, the parent summary, study time with a pretend clock, board tags on every question, a reload, and every new page on a 360-pixel phone |
| `python3 e2e/boards.py dist/LampLite.html` | Phase 7 through the page: choosing a board, progress and dates on the new path, what happens when a week has no lessons yet (tested by taking some lessons away), exams and unit tests that ask only what the path has taught, changing the order, every week and unit page of the ICSE and IGCSE paths, the optional lessons after the weeks they build on, one complete list of them for each board with its labels, the lessons for higher classes, links and saved places on deleted lessons, and phones |
| `python3 e2e/subjects.py dist` | Phase 8 through the page: a physics save from before opens unchanged; the day's two classes in any order; a chemistry class done from start to finish; each page in one subject; the way from one written lesson to the next while a subject is on trial; a backup that brings back every finished day; and on the hosted site, one download for each subject |
| `python3 e2e/equations.py dist/LampLite.html` | Balanced-equation answers: all 28 questions of the chemistry Lab answered with the buttons, the keyboard and by typing; the feedback that names an atom to count; what is solved kept after a reload; and the page on a phone |
| `python3 e2e/shells.py dist/LampLite.html` | The shell diagram: every one in the packs answered on the page, taps on the drawing, the feedback for too few electrons and for a shell that is too full, the keyboard, and a phone |
| `python3 e2e/rays.py dist/LampLite.html` | The ray-diagram tool: every ray problem in the packs drawn on the page with the mouse, the feedback that names a wrong ray, the keyboard, and a finger on a phone |
| `python3 e2e/tools.py dist/LampLite.html` | The experiment tools and descriptions: all 98 animations with their sliders at both ends (none of their labels may overlap or leave the picture, on a computer or a phone, in the usual font or a wide one), then recording, the fair-test warning, slow motion, steps, the live graph, the stopwatch and the "More to try" links, and the tools on a 360-pixel phone |
| `python3 e2e/flow.py dist/LampLite.html` | A whole week (week 2) walked through, Day 1 to Day 5, then every view |
| `python3 e2e/figures.py dist/LampLite.html` | Every figure in all 68 weeks of Grade 9 Physics (main path, optional lessons, lessons for higher classes and open weeks) and in every chemistry lesson: nothing cut off at the edge, no label on another or on a line; sliders of explorable figures checked at both ends |
| `python3 e2e/allviews.py dist/LampLite.html` | Every view in all 22 years renders without errors. With `dist/site`, also checks that a page needing the template tables waits for them and then opens |
| `python3 e2e/a11y.py dist/LampLite.html` | Accessibility (axe, WCAG 2.1 A and AA): 126 screens (the Today page with its review open, a unit page, open weeks, the capstone's five steps, the parent summary and a lesson for higher classes among them), including all five Grade 9 class days, the deeper weeks' chapter, drawn-arrow, picture-option, "your turn" and unit-set screens, and the book tabs, in light and dark themes, with every folded section opened |
| `python3 e2e/perf.py dist/site --budget` | Speed budgets on a mid-range phone (see Speed above) |
| `python3 e2e/tutor.py dist/LampLite.html` | AI tutor against a stand-in API: PIN and key, what the tutor is told, answer-leak guard, limits, errors, offline, parent view |
| `python3 e2e/sync.py dist/site` | Drive sync between two devices against a stand-in Google Drive: merging, the different-learner guard, parent view, expired sign-in |
| `python3 e2e/psets.py dist/LampLite.html` | BSc problem sets: due date, marking, late flag, transcript |
| `python3 e2e/viva.py dist/LampLite.html` | Recorded viva with a fake microphone: record, play back, self-mark, delete, refused microphone |
| `python3 e2e/lab.py dist/site` | Python lab: opens the starter notebook, works offline, leaves the app's offline support intact (`RUN_KERNEL=1` also runs the Python, as CI does) |

The Python lab is built separately: `pip install jupyterlite-core==0.8.8 jupyterlite-pyodide-kernel==0.8.8 jupyter-server`, then `npm run lab` (after `npm run build`). CI does this on every push.

On Windows, type `python` where these docs say `python3` (for example `python tools/packs/build_packs.py`).

See `CONTENT_GUIDE.md` for writing and reviewing week packs.
