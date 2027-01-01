# Writing and reviewing week packs

Every week of the syllabus can have a **week pack**: its own lesson, problems, investigation and exit check. Grade 9 follows the 36-week CBSE main path of the Syllabus plan: 30 of its weeks have packs, and 6 are open weeks with a five-day plan of their own. Another 24 lessons (X1–X24) cover what ICSE or IGCSE teaches and CBSE Class 9 doesn't. Whatever a learner's own path leaves out is in one list of optional lessons on the course map. Eight older lessons that belong to Class 10 or later wait in a list of their own, "For higher classes". Every other year shows a labelled "Syllabus preview" until packs are written.

## Status of the Grade 9 packs

All 62 Grade 9 packs (30 on the main path, 24 for ICSE and IGCSE, 8 for higher classes) are **drafts**, written with AI help. Every main-path week except the six open ones is written, and all thirty meet the deeper standard: C1–C16, A1–A8 and T1–T6. T1–T3, A1, A6–A8, C12, C13 and C16 are the weeks written for new slots, with the lever, pulley, Sunshine and winds, Stretching a spring, and Moments and balance animations made for them; C15 has a new echo and sonar animation, A2 a new Adding vectors animation, and A5 a new Falling through air animation; A1, T3, C10, A8, T4 and the old heat lessons got an animation each in December 2026; X1 to X24 meet the deeper standard too, with the Pressure under water, Hydraulic press, Barometer, Weighing in water, Stopping a ball, Collisions, Recoil, Gas in a cylinder, Water near freezing, Drying in the wind, Heat along a rod, Convection current, Black and shiny cans and Earth's energy balance animations made for the first twelve, and 18 more for X13 to X24 (`phys7.js`, `scenes11.js` to `scenes14.js`). Nobody has checked them yet. Learners see them by default with a "Draft · awaiting teacher review" badge; Settings can hide drafts.

The validator already checks structure, recomputes every numeric answer, and checks units and links. It cannot judge whether the physics is explained well or suits the age group, so a physics teacher must review each pack.

## Review checklist (one pack, about 60–90 minutes)

- [ ] The physics in the core idea, steps and key equations is correct and stated precisely.
- [ ] Language suits 14–15-year-olds; no undefined jargon.
- [ ] The three misconceptions are real, common ones, and each correction is convincing.
- [ ] Worked examples are correct and the "common slip" is realistic.
- [ ] Problems vary in type and difficulty, and cover every outcome.
- [ ] Hints nudge without giving the answer away until the last rung.
- [ ] Distractors in choice questions are plausible, and their feedback is helpful. The right option is not clearly the longest: in deeper weeks the validator warns when it is 1.3 times the length of every other option.
- [ ] The investigation is safe for home or school, with the safety note adequate.
- [ ] The exit check fairly tests the week's outcomes.
- [ ] Numbers, units and significant figures are sensible.

When a pack passes, set its review block and rebuild:

```json
"review": { "status": "published", "reviewer": "Name, qualification", "date": "2027-01-15", "note": "Reviewed against the checklist." }
```

The validator refuses `published` without a reviewer and a date.

## Editing

The Grade 9 packs are generated from compact Python files in `tools/packs/g9_u1.py` to `g9_u9.py`. Weeks rewritten to the deeper standard have a file of their own, such as `tools/packs/g9w01.py` to `g9w04.py`, which the unit file imports. Every week, week 2 included, is generated this way, so never edit the JSON in `content/weeks/g9/` by hand. Edit the Python, then:

```
python3 tools/packs/build_packs.py   # writes content/weeks/g9/wNN.json
npm run check                         # validate, test, build
```

You can also edit the JSON files directly; if you do, stop using `build_packs.py` for that unit, or your edits will be overwritten.

### Grade 9's order

`content/years/g9-order.json` is the one place the order lives: its 36 `slots` (code such as C1, A3 or T2, track, CBSE source, and what a new week will cover), its 9 `units`, its 4 `terms`, its `extras` (lessons for higher classes), its `retired` lessons and a `map` from the week number each pack was first written as to its slot. `build_packs.py` writes the year's outline into `content/legacy/SCHOOL_YEARS.json` from it and names each pack file by its current week (`w03.json` for C1, `w116.json` for a lesson for higher classes).

- A pack keeps its id for ever, so learners' answers stay with it: C1 is still `g9-w01`, because it was first written as week 1. The unit files still use those first week numbers.
- A lesson for a higher class (`extras`) is numbered 100 + its first week number, and marked `"extra": true`. It moves to its own grade when that grade is built.
- `retired` lists the old lessons that were deleted because newer ones replaced them. Their numbers stay in the `map`, so finished work on them keeps its place in the record. `to` names the newer lessons, which an old link or a saved place opens; `counts` names the one that a learner who had finished the old lesson has covered. The lessons themselves are in the git history before 25 December 2026.
- A pack written for a new slot (stages 4c–4e: T1, A1, T2, T3, A6, C12, C13, A7, A8, C16) takes the slot's code as its id, such as `g9-c12`: its unit file passes the code instead of a week number (`pack2("C12", ...)`), and its problems are `g9-c12-p1` and so on. The validator checks the code names a slot that reuses no older pack.
- Saved progress keyed by week number moves with the order (`reorderLegacy` and `reorderV4` in `src/app/core/migrate.js`). Each change of order is a step in the file's `steps` list, with a map from old week to new; a save is stamped with the order it was written in (`g9Order`) and moved through every later step. The order is now 3: stage 4b brought in the new 36 weeks, and stage 4c moved A3 to after C6, so that frames and pseudo force build on Newton's second law. A further change only needs one more step.

### Board paths, optional lessons and the syllabus map

`content/years/g9-paths.json` holds the paths and the lessons written for ICSE and IGCSE; `content/syllabus.json` says which class teaches every lesson.

- **The lessons for ICSE and IGCSE** (`additional`): 24 of them, X1 to X24. Lesson Xn is week 200 + n for good. Each has a `title`, a `theme` (its unit name off the path), what it `covers`, its `source` (the boards that teach it) and the week it comes `after`. To write one, pass its code (`pack2("X5", ...)`), add the pack to `g9_unew.py`, its pictures to `pictures.py`, its parents' prompt to `parents.py` its topics to `graph.json` and `boards.json`, and its line to `content/syllabus.json`. It meets the deeper standard, with a Toolkit skill and two model problems, but has no Advanced tier and no `unitSet`. Once it has a pack it is offered after the week it follows, and it is in every path that lists it and among the optional lessons of every other.
- **Paths** (`boards`): CBSE's path is `g9-order.json` itself. Another board's path is its `units`, each a `key`, a `title`, its opening page and its `weeks` by code, with `O16` for open week 16 and `O301` and up for open weeks that only a path has. In physics always 36 weeks. A unit page can borrow a CBSE unit's (`page`) and change parts of it. `after` is the week or lesson that one of the 24 builds on. The class page offers it there, and two can hang on one week (after C16 come X7 and X16). `rearrange` lets a parent change the order.
- **Chemistry's own** are in `chem-g9-paths.json` (X1 to X17, weeks 201 to 217) and `chem-g9-syllabus.json`; the packs go into `chem_g9_uopt.py` and their pictures into `pictures_chem.py`. The ICSE path has 31 weeks and the Cambridge path 32: a subject's paths may have any length up to 36 weeks, and terms, open weeks and exams follow it. In `chem-g9-units.json`, `everywhere` names the open weeks that every board shares.
- **Optional lessons** are worked out, not listed: every written lesson that is not on the learner's path (`optionalOf` in `src/app/core/yearplan.js`), by subject. So a new lesson, or a path with a changed order, needs nothing more.
- **The syllabus map** (`content/syllabus.json`): `lessons` has a line for each lesson, by its code (or its week number for higher classes), with the places where CBSE, ICSE and Cambridge teach it. A place is a class and the chapter or unit: `"10 Electricity"`; `"9/ free fall"` when that class teaches only a part; `"8~ air pressure"` when it has only the basics; an empty list when the board leaves the lesson out. Cambridge classes are `S1` to `S9` (Primary and Lower Secondary stages), `Y1` and `Y2` (the two IGCSE years), `AS` and `AL`. The label shows the first class that teaches the lesson or a part of it, and the last class with its basics if there is none (`src/app/engine/syllabus.js`). `classes` says what each class from 1 to 12 teaches in physics on each board: start there when you plan another grade. The `note` gives the sources, their dates and what to check again.
- A week keeps its number whatever the board, so progress never moves. "Week 12" on a page is the week's place on the learner's path (`posOf` in `src/app/core/yearplan.js`). So lesson text must not name weeks by number: write "the lever rule (C12)", not "week 22's lever rule".
- The learner's board is `settings.board`; a changed order is `course.g9.orders[board]`.
- The validator checks that each path has different weeks (36 in physics), that no week comes before one that teaches what it needs, that unit pages are complete, that every lesson has a line in the syllabus map for all three boards, that the map agrees with the ICSE and IGCSE paths, and that deleted lessons lead to written ones.

### Units, open weeks, parent prompts and board tags (Phase 6)

| What | Where | Notes |
| --- | --- | --- |
| A unit's opening page | `units` in `content/years/g9-units.json`, in the order of `g9-order.json` | `question`, `intro`, three or four goals (`can`), the topics to know first (`needs`, ids from `graph.json` that an earlier week teaches) and where it leads (`leads`) |
| An open week's five days | `open` in the same file | On another board's path the last three open weeks keep these plans with that path's units, and the others get a plan from their place in the year (`openPlan` in `course.js`). Each day has a `title` and a `kind`: `catchup` (unfinished classes), `weak` (the learner's three weakest topics), `sets` (`units`), `extras` (`weeks`: optional lessons; those on the learner's own path are left out), `exam` (`term`; 5 is the final), `equations` (`tip`; opens the Lab's page of equations to balance, chemistry only), `capstone` (`step`: plan, data, report, mark or viva) or `look` (`ask`). `purpose` heads the page and `talk` is the week's prompt for parents |
| A week's prompt for parents | `tools/packs/parents.py`, by pack id | Something to ask at dinner, and what a good answer sounds like. Write it for a parent with no physics, without equations |
| Board tags | `content/boards.json`, by topic | The CBSE chapter, ICSE unit and IGCSE topic number of every topic. A question takes its topic's tags; a week takes those of the topics it covers, with its CBSE chapter from `g9-order.json`; a question in an Additional section takes that section's own (`from` in the pack). `packs` holds the few exceptions |
| The capstone | `content/capstone.json` | Ideas, the plan's and report's parts, the rubric (four levels each, 0 to 3) and the viva questions |

A unit's mixed set doubles as its test: a learner who gets 80% passes over the unit. The test leaves out written explanations, so a set needs at least five questions that can be marked automatically. The validator checks all of the above, and that every topic a question uses has its tags.

## Another subject

Physics years have plain names (`g9`). Another subject's year has its prefix in front: `chem-g9`, `bio-g9`, `math-g9`, and `sci-g3` for the one Science subject of Classes 1 to 5 (`src/app/core/subjects.js`). Its packs are `chem-g9-w01`, its questions `chem-g9-w01-p1`, and everything a learner does is saved under those names, so no subject can touch another's progress. To add a year of a subject:

1. **Order**: `content/years/chem-g9-order.json`, like `g9-order.json`, with `subject`, `grade`, `minutes` and a `sim` for each unit. `build_packs.py` writes it into `content/legacy/SUBJECT_YEARS.json`; the subject then appears in that grade by itself. The path may be shorter than 36 weeks: terms and exams follow its length (`termRanges`). `"trial": true` marks a subject whose path is only partly written: it stays out of the weekly goal, needs no exams or terms, and its open weeks wait with the lessons that are still to come. A unit needs its mixed set (`unit_set` in its last pack) as soon as all its lessons are written; an open week in it doesn't count. The next class passes over all of them. Take the line out when the last lesson is written, and give each open week its plan (`open` in the units file) and its picture (`OPEN`). Grade 9 Chemistry is whole since 28 December 2026: 20 lessons, four open weeks, four terms of six weeks. Grade 9 Biology is on trial since January 2027, with C2, C3 and C10 of its 26 lessons.
2. **Unit pages**: `chem-g9-units.json`. **Which class teaches it, on each board**: `chem-g9-syllabus.json`, read like `content/syllabus.json`. **Board paths**, when it has them: `chem-g9-paths.json`.
3. **Topics**: nodes in `content/graph.json` with `"subject": "chemistry"` and ids that start `chem.`, with their tags in `content/boards.json`. A link may cross subjects: solutions build on the particle model from physics.
4. **Lessons**: `tools/packs/chem_g9_u1.py` lists them; pass `year="chem-g9"` to `pack2(...)`. A new lesson takes its slot's code as its id: `pack2("C5", year="chem-g9", …)` makes `chem-g9-c5` (only C1 has an older id, `chem-g9-w01`). The standard is the same as for Grade 9 physics, and the validator checks it the same way. Pictures go in `tools/packs/pictures_chem.py`, the prompt for parents in `parents.py`.
5. **Animations**: as below, and add the animation to `content/legacy/SIM_SUBJECTS.json` with the subjects whose lab shows it. A slider that chooses between named stops ends in `"steps"` and the list of names, like the size slider of `solution`.

## Writing a new year

1. Copy the pattern of `tools/packs/g9_u1.py` into a new file such as `g10_u1.py`, and pass `year="g10"` to `pack(...)`.
2. Titles and units come from the syllabus automatically; `covers` and `prerequisites` must be ids in `content/graph.json` (add nodes and links there first).
3. Each pack needs 3–5 outcomes ("I can…"), 4–6 explanation steps, 3 misconceptions, 3 worked examples, at least 8 practice problems (3+ types), 4–5 exit problems, a prediction whose `control` is one of the animation's sliders, an investigation, 6–8 vocabulary terms, a judge-the-explanation and an open puzzle.

## The Day 3 prediction

Day 3 is one prediction card followed by the week's animation. Write it with `PRED(...)` in the unit file:

| Field | What it is |
| --- | --- |
| `control` | The slider the learner moves (one of the animation's controls in `content/legacy/SIM_CONTROLS.json`) |
| `setup` | One or two sentences: what stays fixed and what the learner will change |
| `explain` | What the physics says. It is shown only after the learner has tested the prediction |
| `look` | What the animation shows, written for the learner's age. It is read before predicting, so describe the two panels as they are, and read it again if the drawing changes |
| `output` | Optional: which quantity to predict, from `OUTPUTS` in `src/app/engine/predict.js` (for example `net`, `speed4` or `friction` for the cart). Without it, the animation's main result is used |
| `frm`, `to` | The slider's starting value and the value to move it to (both inside the slider's range). Sliders are in real units (newtons, metres, centimetres, percent) or, where the animation is a model, in multiples of a starting size (`×`), so the setup text should name the same values |
| `set` | Optional: starting values for the animation's other sliders, when its own don't suit the week, for example `set=dict(a=0)` for a cart at a steady velocity. Reset values goes back to these |
| `show` | Optional: the sliders this week needs, for example `show=["u"]`. The others are hidden. Default: all of them |
| `caption` | One plain-text line (no TeX, at most 110 characters) drawn under the week's animation. The animation's own warnings, such as "no image forms", still show when they apply |
| `more` | Optional: links under the animation to others in the Animation Lab, as `more=[("orbit", "Swap the string for gravity: a planet going round a star.")]`. Use it for an animation that suits the week but isn't its prediction |

Give each week its own question: the validator warns when two weeks of a year use the same animation, control and quantity. The reading under the animation shows the predicted quantity live, so the learner can watch it change.

### Adding an animation

New animations live in `src/late/`, which loads after start-up. For an animation called `name`:

1. **Tables** in `content/legacy/` (one line each, no spaces): `SIM_CONTROLS` (each slider: id, label, lowest, highest, starting value, step, unit; for a switch add `"switch"` and the words for on and off), `SIM_NAMES`, `SIM_STEPS`, `SCIENCE_GUIDE`, `DEEP_LIBRARY` and `EXTRA_EXAMPLES`. Give a week the animation in `WEEK_SIM` and `WEEK_COLOR`.
2. **Physics** in `src/app/engine/predict.js`: the main result in `MODELS`, any others in `OUTPUTS`. The models of X13 to X24 are in `src/app/engine/phys7.js`, which the drawings use as well. Add their values to `tests/dayplan.test.js`.
3. **Drawing** in `src/late/scenes14.js` (the newest group), with `twoPanels(name, {chips, a, b, msg})`: two panels of 440 × 296 units, side by side on a computer and stacked on a phone, usually the scene and a graph or bars that explain it. `kit.js` has the shared colours and shapes (`say`, `span`, `key`, `bars`, `thermo`, `person`). At time 0 draw a frame that already shows the idea, because that is what a learner sees first and what prints. Every number in the picture must be the one `predict.js` works out. Register it in `src/late/index.js`, and add its name to `LATE_SIMS` and its emoji to `simEmoji` in `src/legacy/04-app.js`.
4. **Words** in `src/late/describe.js`: one or two sentences saying what the animation shows for the sliders' settings, with the numbers. Screen readers read it.
5. **Time** in `src/late/traces.js`: one quantity to plot against time, worked out as the drawing does it. If the picture doesn't move, add its name to `STILL` instead.

`python3 e2e/tools.py dist/LampLite.html` then checks its words, readings and trace with every slider at both ends, on a computer and a phone.

**Dark theme.** Draw in light colours; `src/late/dark.js` turns them round when the dark theme is on (pale surfaces become dark blue, dark ink becomes light, strong colours stay). Two cases need a hand: use `tone('#light', '#dark')` for something whose brightness means something, such as a shadow or a lit screen, and start a colour with `!` to leave it alone. Look at a new animation in both themes, and at the lowest and highest setting of each slider.

## How a pack day is laid out

Each class day has four steps, shown in a bar at the top: **Hook → Learn → Practise → Reflect**. A finished step folds away as soon as the learner starts a later step (and is already folded when they come back to the day); they can open it again from its heading or the bar. "Mark class complete" appears only when all four are done; on Day 5 the exit check must also be passed (80%).

| Day | Hook | Learn | Practise |
| --- | --- | --- | --- |
| 1 | Lock in a first idea (`hook`) | Outcomes, explanation, the three claims to vote on, vocabulary | Problems 1–2 |
| 2 | Write the key idea from memory, then compare with `coreIdea` | The three worked examples, step by step | Problems 3–5 |
| 3 | The prediction (`prediction`) | Test it in the animation | Problems 6–7 |
| 4 | A hypothesis for the `investigation` | The investigation and the judge-the-explanation | Problem 8 onwards |
| 5 | Recall the week, then compare with the outcomes | The exit check | The open puzzle (and the problem set, from BSc) |

Reflect is the same every day: one written reflection (the day's only Save button) and a confidence rating. The textbook's six tabs (chapter, audio, animation, worked examples, study companion and slides) are all built from the same pack, so there is nothing extra to write for them.
4. Numeric problems need a `check` expression that recomputes the answer. Use `delta=True` for temperature changes, so °C and K are treated alike.
5. Run `npm run check` until there are no errors, then have a teacher review the packs.

## Problem types

| Type | Learner does | Needs |
| --- | --- | --- |
| numeric | types a number and unit | `answer {value, unit, tolerance}`, `check` |
| estimate | types a rough value | `answer {value, unit, factor}` |
| choice | picks an option | `options` (one `correct`; wrong ones may carry `misconception`) |
| order | puts steps in order | `items` in the correct order |
| spot | taps the faulty line | `lines`, `wrong`, `feedback` |
| sketch | picks a graph shape | `shapes`, `answer`, `axes` |
| explain | writes, then self-marks against a rubric | `model`, `rubric` |

All problems take 2–4 `hints`; the last rung should be the full solution. Version-2 packs need exactly four. Version 2 adds `vector` (draw an arrow), `fbd` (draw a free-body diagram), `ray` (draw a ray diagram for a mirror), `equation` (balance or write a chemical equation, or write a formula), `shells` (put the electrons on the shells of an atom or an ion), `dots` (put the shared and lone pairs into a molecule), `label` (name the numbered parts of a picture) and `multi` (a context with parts): see Deeper weeks below.

## Deeper weeks (pack version 2)

Phase 4 of the Grade 9 audit rewrites weeks to a deeper standard. A pack with `"version": 2` is checked against it by the validator; weeks 1–4 of Grade 9 are the pilot. Write them with `pack2(...)` and the helpers at the end of `tools/packs/lib.py` (see `tools/packs/g9w01.py` for a complete week). Everything here is subject-neutral, so other subjects can use the same parts.

| Part | Standard |
| --- | --- |
| Chapter | `chapter`: 4–7 sections (`SEC(heading, text, figure=…, explore=…)`), 400–700 words in all, with 3–5 figures. It opens once the learner has locked in the hook. `coreIdea` (two or three sentences) and 3–6 `points` (the "In short" list) remain the summary used by the audio lesson, the slides and Day 2's recall |
| Worked examples | Three examples that think aloud: each step is `STEP(kind, text, figure=…)` with kind `plan`, `draw`, `choose`, `solve` or `check`, starting with a plan and ending with a check of units, size and significant figures. A fourth stops part-way: `your_turn=(after, problem)` shows the first `after` steps, asks the learner to finish, then shows the rest |
| Practice | About 20 problems (18–24), 5–6 a day on Days 1–4, each placed with `D(day, problem)`; plus one optional challenge a day, `D(day, problem, ch=True)`, which is not needed to finish the day |
| Mix | (A week that is mostly graphs or practical judgement sets `focus`, which turns this check off: C3 and the Toolkit weeks.) About 30% one-step calculations, 20% multi-step, 15% graphs and data, 15% concept questions, 10% explanations, 10% estimates, spot-the-error and ordering. Difficulty about 40% level 1, 40% level 2, 20% level 3. The validator reports the mix and warns when a share is more than 12 points off |
| Hints | Exactly four on every problem; the fourth is the full solution |
| Day 4 | The investigation has `sample` rows for learners who could not measure. 1–2 problems use `DATA(...)`: their answer is worked out from the learner's own table (mean, ratio, slope, slope through the origin or intercept), or from the sample until they have entered two rows. Give the sample's value as `value`; the validator recomputes it, and `{value}` in the solution shows the learner's own result |
| Exit check | 4–6 questions; every outcome is tested at least once, and none is a practice problem with new numbers |
| Unit set | Each unit ends in a mixed set, carried by its last week that is neither Toolkit nor open (the validator names the week): `unit_set=dict(title=…, intro=…, problems=[…])`, 6–8 mixed problems that connect the unit's weeks, shown on Day 5 as optional |
| Maths | No trigonometry up to Grade 9 (NCERT teaches it in Class 10): perpendicular vectors by Pythagoras, other angles by scale drawing. The validator rejects sin, cos and tan in Grade 9 text |

### The extras (stage 4b, from the Syllabus plan)

Every deeper week on Grade 9's main path also has these. The validator checks them.

| Extra | Which weeks | How |
| --- | --- | --- |
| Advanced tier | Core weeks (C codes): at least 3 problems | `ADV(day, problem)`: a problem at CBSE Science Advanced level, part of that day's practice, labelled "Advanced tier". Mark the whole of a multi-part problem. Advanced and Toolkit weeks have none, being at that level already |
| Two Day 3 problems that use the model | Every deeper main-path week | `MODEL(problem)`: the prompt says which sliders to set and what to read from the animation (the motion model shows the net force and the acceleration). Not challenges. Labelled "🔬 Uses the model" |
| A named Toolkit skill on Day 4 | Every deeper main-path week | `toolkit=(skill, text)`: one of the skills in `content/toolkit.json`, with 2–4 sentences on how to use it this week, shown as a card above Day 4's problems. Mark at least one Day 4 problem with `TOOL(problem)`. The skills rotate: the validator warns when the next week repeats one |
| Additional sections | Where the Syllabus plan lists them (C2, T2, A2, C5, A4, A5, C10, A6, C12–C13, A7, C14–C16) | `additional=[ADD(title, source, body, figure=…, problems=[…])]`: an ICSE or IGCSE topic CBSE leaves out, folded under the chapter and marked optional. Its problems have no day, never block finishing a day, and get ids ending `-aN` |

### Figures

Figures are drawn by the app from a small spec (`src/app/engine/figure.js`), so they suit light and dark themes, scale to phones and read out to screen readers. Make them with `PLOT(x, y, items, alt, caption=…)` for graphs (axes `(min, max, label[, step])`) or `DIAG(view, items, alt, caption=…)` for diagrams (`view = (xmin, ymin, xmax, ymax)`, y up, the same scale both ways). Every figure needs `alt` text that says what it shows.

A diagram along a road, a track or a row of bars is not to scale up the page: give it `stretch=True`, so across and up each fill the box. Then x is in metres along the strip and y counts rows: in a box 110 px high with 5 units of view, one unit is about 18 px, enough for a label between two rows. Without `stretch`, a view 200 m wide gives each unit up the page less than 2 px, and everything ends up on one line.

A label near the edge of a figure widens the view so it is not cut off, which makes the whole drawing a little smaller; better to put the label inside (`at=[x, y]` with `anchor="start"` or `"end"`). Explorable figures and arrow grids keep a fixed view, so that they don't change size under the learner's hand: their labels must stay inside at every slider setting.

To preview a figure while writing, open the app, press F12 and run `document.body.insertAdjacentHTML('beforeend', PU.figure(spec))` with the figure's JSON from the built pack. `python3 e2e/figures.py dist/LampLite.html` checks every figure in every Grade 9 week (nothing cut off, no label on another or on a line) with explorable sliders at both ends; CI runs it.

| Item | Draws |
| --- | --- |
| `line`, `curve` | a polyline, or a curve from an expression in `x` (`from`, `to`) |
| `points`, `dot` | data points, or one marked point |
| `area` | a shaded polygon, such as the area under a graph |
| `arrow` | a vector or force arrow |
| `rise` | a gradient triangle with `run` and `riseLabel` |
| `text`, `box`, `circle`, `ellipse`, `arc` | labels (`big` sets a larger size, for a formula), objects, angle marks (`head` gives an arc an arrowhead; `dash` dashes an outline) |
| `icon` | a drawing of a real thing, by name, standing on `at` and `w` wide: `dict(icon="car", at=[80, 10], w=60)`. The names are in `src/app/engine/icons.js` (car, horse, girl, shoe, rocket, ball, thermometer…); `flip` turns it to face left, `rot` tilts it |
| `gear`, `coil`, `swatch` | a gear with a true number of teeth (`[x, y, radius, teeth, angle]`), a spring between two points, a patch of a given colour (`area` takes a `color` too: use it only where the colour means something, such as the lit side of the Moon) |
| `blob`, `lead`, `pin` | a rounded shape through points, with `color`, `edge` and `w`, or a curve with `open` (cells, petals, a bee: `tools/packs/bio.py`); the pointer of a name, which shows on any colour by day and by night (`name()` in `bio.py` adds the word); a numbered pin, which the labelled picture adds by itself |

`show="=…"` draws an item only while that expression is above zero, for marks that come into view as a slider moves. `tools/packs/gauges.py` uses it for readable instruments: `vernier(cm)` and `screw(mm)` draw a scale at a reading, and `vernier_explore(...)` and `screw_explore(...)` add a slider.

Draw real things as themselves, not as boxes with a name. `tools/packs/draw.py` makes that short: `P(height, items, alt, caption)` is a drawing 340 pixels wide, and `ic`, `gl`, `tx`, `ar`, `dim`, `stand`, `water`, `bench`, `wheel` and others place drawings, ground, words, arrows and equipment in it. For circuits there are `wired`, `loop`, `part` and `beside` (the standard symbols on a wire, on a rectangle, alone, and a voltmeter beside a part), for light `mir` (a plane mirror) and `ray` (a ray with arrowheads). An arrow for a force starts where the force acts: friction at the sole of the shoe, weight at the middle.

Each item takes a colour `c` (1–4), and lines and arrows take `label`, placed beside them on their left (or `side="right"`), at `at="mid"`, `"end"`, `"start"` or a point; `dx`, `dy` nudge it in pixels. `cls="grid"` turns a line into a faint grid line. Labels can use `^2` and `_1` for superscripts and subscripts.

An **explorable figure**, `EXPLORE(params, figure, readout=…)`, adds sliders: any number in its figure may be an expression of the parameters written `"=3+4*cos(a)"`, and labels may contain `{expression}`. The code may use any maths; the learner only moves the slider and watches. When a slider chooses between things, give their names in place of a unit (`names`, such as ["the platform", "the train"]).

### A picture for every class day

Pictures that open, equip and close a week live in `tools/packs/pictures.py`, apart from the lessons, one `pic(id, …)` for each pack:

| Part | Where it shows |
| --- | --- |
| `scene` | beside Day 1's opening question. It sets the scene and must not give the answer away |
| `idea` | under "The idea" of a lesson for higher classes (a version 1 pack) |
| `worked` | in a worked example that has no drawing of its own (Day 2) |
| `setup` | the equipment of Day 4's investigation, labelled |
| `exit`, `puzzle` | an exit question's situation, or the open puzzle (Day 5) |

`OPEN` in the same file has the picture for each open week, by its number, or by year and number for another subject (`('chem-g9', 13)`). These pictures load after start-up. The validator reports a Grade 9 class day, or an open week, that has no picture, a drawing's name it doesn't know, and TeX left in a figure or a slider, which would show as raw text.

### New problem features

| Feature | How |
| --- | --- |
| A figure or a data table in a problem | `D(day, problem, figure=PLOT(…))`, `table=TABLE(columns, rows)` |
| Choice options with pictures | give an option a `figure` (for example "match the motion to the graph") |
| Multi-part problems | `M(context, [part, part, …], figure=…, table=…)`: 2–4 parts, each an ordinary problem with its own hints; ids end `-p12a`, `-p12b` |
| Reading a scale | `READ(problem)`: wraps a numeric problem whose answer is read from an instrument, so that every digit counts and a rounded value is sent back |
| Drawing an arrow | `V(diff, outcome, prompt, grid, x, y, hints, solution, given=…, wrongs=…)`: the learner drags the arrow's tip (or uses the arrow keys); `x`, `y` are its parts in grid squares; `wrongs` give feedback for expected mistakes |
| Answers from the learner's data | `DATA(...)`, above |
| Free-body diagrams | `FBD(diff, outcome, prompt, object, forces, distractors, hints, solution, sizes=…, surface=…)`: the learner adds each force acting on the object, picks its direction and a size from 1 to 5, and leaves out the distractors. `forces` are `(id, label, dir, size)` with `dir` up, down, left or right; `distractors` are `(id, label, why[, misconception])`, such as a third-law partner that acts on something else or a “force of motion”; `sizes` are relations the learner's sizes must keep, such as `("normal", "=", "weight")` or `("pull", ">", "friction")`; `surface` draws a `"floor"` or a `"rope"`. Feedback names the first problem: a distractor, a missing force, a wrong direction, then the sizes |
| Chemical equations | `EQN(diff, outcome, prompt, left, right, answer, hints, solution)`: the learner sets the number in front of each formula. `left` and `right` are formulas in plain text (`"Ca(OH)2"`, `"SO4^2-"`, `"CuSO4·5H2O"`), `answer` the smallest whole numbers, left then right; the validator works them out and compares. With `ask="write"` the learner types the whole equation: name the substances in the prompt and in `names={"CO": "carbon monoxide"}`, so that the feedback doesn't give a formula away. `FORMULA(diff, outcome, prompt, formula, hints, solution)` asks for one formula. The Lab's own practice questions are in `src/late/eqdata.js` |
| Shell diagrams | `SHELLS(diff, outcome, prompt, z, hints, solution, charge=0)`: the learner puts the electrons of element number `z` (1 to 20) on its shells; with `charge` it is an ion, such as `charge=-1` for Cl⁻. The app works out the right arrangement itself, 2, 8, 8, 2, and says whether there are too few or too many electrons, which shell is too full, or which one was started too early. In pictures, `shells(x, y, [2, 8, 1], "Na")` from `draw.py` draws one |
| Dot structures | `DOTS(diff, outcome, prompt, mol, hints, solution)`: the learner puts the outer electrons of a molecule in place, shared pairs between the atoms and lone pairs on them. `mol` is a formula from the table in `src/app/engine/lewis.js` (`"CO2"`, `"PCl3"`, `"C2H4"` …); a new molecule needs one line there, with its atoms, their places and its bonds, and the app works out the lone pairs. In pictures, `dots(x, y, "H2O")` from `draw.py` draws one, and takes `(atoms, links)` for a molecule of your own |
| Labelled pictures | `LABEL(diff, outcome, prompt, figure, pins, hints, solution, ask="choose", extra=(), given=None)`: the parts of a picture have numbers. With `ask="choose"` the learner puts names from a list on them (`extra` names are left over), with `"write"` types them from memory (a small slip of the pen is accepted, the name of another part never is), and with `"wrong"` finds the labels that are wrong among the `given` ones. `pins` are `(name, (x, y) of the number, (x, y) it points to, where it is in words, hint[, other names])`. Neither the hint nor the words may contain the name: a screen reader says the words, and the hint comes when that label is wrong. Numbers need 26 units between them, so that a finger can tell them apart. Each label is marked by itself. The drawings in `tools/packs/bio.py` return their items and the spots to point at |
| Ray diagrams for mirrors | `RAY(diff, outcome, prompt, mirror, d, h, rays, view, hints, solution, f=…)`: the learner turns two reflected rays, then puts the tip of the image where they meet. `mirror` is `"plane"`, `"concave"` or `"convex"`, with the focal length `f` (above 0) for a curved one; the object stands `d` cm in front and is `h` cm tall. `rays` are two of `"parallel"`, `"focus"`, `"centre"` and `"pole"`, or for a plane mirror the heights at which they meet the glass. `view` is `(left, right, up, down, step, vstep)` in cm: the drawing's edges and its squares. The validator checks that both rays hit the mirror and the image is in the picture. Feedback names the ray that is wrong and its rule, then the image. It counts as a question with a drawing |

## Problem sets (BSc and above)

From BSc Year 1, Day 5 of each pack week has a marked **problem set**, due that Friday in the learner's calendar. By default it is built from the week's harder practice problems plus two from the week before. To write a dedicated set, add a `problemSet` array to the pack, using the same problem format, with ids ending `-s1`, `-s2`, … (for example `ug1-w03-s2`). The validator checks them like any other problem.

## Adding a theme or a colour set

- A **colour set** is one row in `ROWS` of `tools/themes.mjs`: background, card, ink, muted text, lines, accent, the text on the accent, tint, stage and glow. `node tools/themes.mjs` works out the rest and says which pairs can't be read. A set belongs to day (`light`) or night (`dark`).
- A **theme** is a row in `STYLES` (name, a line about it, its own day and night colours from `OWN`, what it calls the next class), a file `src/themes/<id>.css` that changes the values listed at the top of `src/app/look.css` (corners, outlines, lettering, paper, stage, lamps), and a picture in `src/app/features/scenes.js`.
- Rules for the small drawing in the picker have `.tp-` in their selector; the build keeps all the others to the page itself.
- New lettering goes in `src/fonts` as a Latin woff2, with a row in `tools/fonts.mjs` and its licence in `public/fonts-licence.txt`.
- Check with `npm test`, `python3 e2e/look.py dist/site` and `python3 e2e/a11y.py dist/LampLite.html`.
