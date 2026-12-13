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
- [ ] Distractors in choice questions are plausible, and their feedback is helpful.
- [ ] The investigation is safe for home or school, with the safety note adequate.
- [ ] The exit check fairly tests the week's outcomes.
- [ ] Numbers, units and significant figures are sensible.

When a pack passes, set its review block and rebuild:

```json
"review": { "status": "published", "reviewer": "Name, qualification", "date": "2027-01-15", "note": "Reviewed against the checklist." }
```

The validator refuses `published` without a reviewer and a date.

## Editing

The Grade 9 packs are generated from compact Python files in `tools/packs/g9_u1.py` to `g9_u9.py` (week 2 is hand-written JSON in `content/weeks/g9/w02.json`). Edit the Python, then:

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
| `frm`, `to` | The slider's starting value and the value to move it to (both inside the slider's range) |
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

All problems take 2–4 `hints`; the last rung should be the full solution.

## Problem sets (BSc and above)

From BSc Year 1, Day 5 of each pack week has a marked **problem set**, due that Friday in the learner's calendar. By default it is built from the week's harder practice problems plus two from the week before. To write a dedicated set, add a `problemSet` array to the pack, using the same problem format, with ids ending `-s1`, `-s2`, … (for example `ug1-w03-s2`). The validator checks them like any other problem.
