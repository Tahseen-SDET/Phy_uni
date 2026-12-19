# Writing and reviewing week packs

Every week of the syllabus can have a **week pack**: its own lesson, problems, investigation and exit check. Grade 9 has all 36. Every other year shows a labelled "Syllabus preview" until packs are written.

## Status of the Grade 9 packs

All 36 are **drafts**, written with AI help. Nobody has checked them yet. Learners see them by default with a "Draft · awaiting teacher review" badge; Family & Settings can hide drafts.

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

## Writing a new year

1. Copy the pattern of `tools/packs/g9_u1.py` into a new file such as `g10_u1.py`, and pass `year="g10"` to `pack(...)`.
2. Titles and units come from the syllabus automatically; `covers` and `prerequisites` must be ids in `content/graph.json` (add nodes and links there first).
3. Each pack needs 3–5 outcomes ("I can…"), 4–6 explanation steps, 3 misconceptions, 3 worked examples, at least 8 practice problems (3+ types), 4–5 exit problems, a prediction whose `control` is one of the animation's sliders, an investigation, 6 vocabulary terms, a judge-the-explanation and an open puzzle.

## The Day 3 prediction

Day 3 is one prediction card followed by the week's animation. Write it with `PRED(...)` in the unit file:

| Field | What it is |
| --- | --- |
| `control` | The slider the learner moves (one of the animation's controls in `content/legacy/SIM_CONTROLS.json`) |
| `setup` | One or two sentences: what stays fixed and what the learner will change |
| `explain` | What the physics says. It is shown only after the learner has tested the prediction |
| `look` | What the animation shows, written for the learner's age. It is read before predicting |
| `output` | Optional: which quantity to predict, from `OUTPUTS` in `src/app/engine/predict.js` (for example `net`, `speed4` or `friction` for the cart). Without it, the animation's main result is used |
| `frm`, `to` | The slider's starting value and the value to move it to (both inside the slider's range). Sliders are in real units (newtons, metres, centimetres, percent) or, where the animation is a model, in multiples of a starting size (`×`), so the setup text should name the same values |
| `caption` | One plain-text line (no TeX, at most 110 characters) drawn under the week's animation. The animation's own warnings, such as "no image forms", still show when they apply |

Give each week its own question: the validator warns when two weeks of a year use the same animation, control and quantity. The reading under the animation shows the predicted quantity live, so the learner can watch it change.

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

All problems take 2–4 `hints`; the last rung should be the full solution. Version-2 packs need exactly four. Version 2 adds `vector` (draw an arrow) and `multi` (a context with parts): see Deeper weeks below.

## Deeper weeks (pack version 2)

Phase 4 of the Grade 9 audit rewrites weeks to a deeper standard. A pack with `"version": 2` is checked against it by the validator; weeks 1–4 of Grade 9 are the pilot. Write them with `pack2(...)` and the helpers at the end of `tools/packs/lib.py` (see `tools/packs/g9w01.py` for a complete week). Everything here is subject-neutral, so other subjects can use the same parts.

| Part | Standard |
| --- | --- |
| Chapter | `chapter`: 4–7 sections (`SEC(heading, text, figure=…, explore=…)`), 400–700 words in all, with 3–5 figures. It opens once the learner has locked in the hook. `coreIdea` (two or three sentences) and 3–6 `points` (the "In short" list) remain the summary used by the audio lesson, the slides and Day 2's recall |
| Worked examples | Three examples that think aloud: each step is `STEP(kind, text, figure=…)` with kind `plan`, `draw`, `choose`, `solve` or `check`, starting with a plan and ending with a check of units, size and significant figures. A fourth stops part-way: `your_turn=(after, problem)` shows the first `after` steps, asks the learner to finish, then shows the rest |
| Practice | About 20 problems (18–24), 5–6 a day on Days 1–4, each placed with `D(day, problem)`; plus one optional challenge a day, `D(day, problem, ch=True)`, which is not needed to finish the day |
| Mix | About 30% one-step calculations, 20% multi-step, 15% graphs and data, 15% concept questions, 10% explanations, 10% estimates, spot-the-error and ordering. Difficulty about 40% level 1, 40% level 2, 20% level 3. The validator reports the mix and warns when a share is more than 12 points off |
| Hints | Exactly four on every problem; the fourth is the full solution |
| Day 4 | The investigation has `sample` rows for learners who could not measure. 1–2 problems use `DATA(...)`: their answer is worked out from the learner's own table (mean, ratio, slope, slope through the origin or intercept), or from the sample until they have entered two rows. Give the sample's value as `value`; the validator recomputes it, and `{value}` in the solution shows the learner's own result |
| Exit check | 4–6 questions; every outcome is tested at least once, and none is a practice problem with new numbers |
| Unit set | The last week of each unit has `unit_set=dict(title=…, intro=…, problems=[…])`: 6–8 mixed problems that connect the unit's weeks, shown on Day 5 as optional |
| Maths | No trigonometry up to Grade 9 (NCERT teaches it in Class 10): perpendicular vectors by Pythagoras, other angles by scale drawing. The validator rejects sin, cos and tan in Grade 9 text |

### Figures

Figures are drawn by the app from a small spec (`src/app/engine/figure.js`), so they suit light and dark themes, scale to phones and read out to screen readers. Make them with `PLOT(x, y, items, alt, caption=…)` for graphs (axes `(min, max, label[, step])`) or `DIAG(view, items, alt, caption=…)` for diagrams (`view = (xmin, ymin, xmax, ymax)`, y up, the same scale both ways). Every figure needs `alt` text that says what it shows.

A diagram along a road, a track or a row of bars is not to scale up the page: give it `stretch=True`, so across and up each fill the box. Then x is in metres along the strip and y counts rows: in a box 110 px high with 5 units of view, one unit is about 18 px, enough for a label between two rows. Without `stretch`, a view 200 m wide gives each unit up the page less than 2 px, and everything ends up on one line.

A label near the edge of a figure widens the view so it is not cut off, which makes the whole drawing a little smaller; better to put the label inside (`at=[x, y]` with `anchor="start"` or `"end"`). Explorable figures and arrow grids keep a fixed view, so that they don't change size under the learner's hand: their labels must stay inside at every slider setting.

To preview a figure while writing, open the app, press F12 and run `document.body.insertAdjacentHTML('beforeend', PU.figure(spec))` with the figure's JSON from the built pack. `python3 e2e/figures.py dist/Pocket_Uni.html` checks every figure in the deeper weeks (labels inside, not on each other, not on a line) with explorable sliders at both ends; CI runs it.

| Item | Draws |
| --- | --- |
| `line`, `curve` | a polyline, or a curve from an expression in `x` (`from`, `to`) |
| `points`, `dot` | data points, or one marked point |
| `area` | a shaded polygon, such as the area under a graph |
| `arrow` | a vector or force arrow |
| `rise` | a gradient triangle with `run` and `riseLabel` |
| `text`, `box`, `circle`, `arc` | labels, objects, angle marks |

Each item takes a colour `c` (1–4), and lines and arrows take `label`, placed beside them on their left (or `side="right"`), at `at="mid"`, `"end"`, `"start"` or a point; `dx`, `dy` nudge it in pixels. `cls="grid"` turns a line into a faint grid line. Labels can use `^2` and `_1` for superscripts and subscripts.

An **explorable figure**, `EXPLORE(params, figure, readout=…)`, adds sliders: any number in its figure may be an expression of the parameters written `"=3+4*cos(a)"`, and labels may contain `{expression}`. The code may use any maths; the learner only moves the slider and watches.

### New problem features

| Feature | How |
| --- | --- |
| A figure or a data table in a problem | `D(day, problem, figure=PLOT(…))`, `table=TABLE(columns, rows)` |
| Choice options with pictures | give an option a `figure` (for example "match the motion to the graph") |
| Multi-part problems | `M(context, [part, part, …], figure=…, table=…)`: 2–4 parts, each an ordinary problem with its own hints; ids end `-p12a`, `-p12b` |
| Drawing an arrow | `V(diff, outcome, prompt, grid, x, y, hints, solution, given=…, wrongs=…)`: the learner drags the arrow's tip (or uses the arrow keys); `x`, `y` are its parts in grid squares; `wrongs` give feedback for expected mistakes |
| Answers from the learner's data | `DATA(...)`, above |

## Problem sets (BSc and above)

From BSc Year 1, Day 5 of each pack week has a marked **problem set**, due that Friday in the learner's calendar. By default it is built from the week's harder practice problems plus two from the week before. To write a dedicated set, add a `problemSet` array to the pack, using the same problem format, with ids ending `-s1`, `-s2`, … (for example `ug1-w03-s2`). The validator checks them like any other problem.
