"""Compact authoring helpers for week packs.

Each unit file (e.g. g9_u1.py) defines PACKS = [pack(...), ...]. Running build_packs.py turns them into
content/weeks/<year>/wNN.json, filling titles from the syllabus and numbering problem ids automatically.
Use raw strings (r"...") for anything containing TeX.
"""

def N(diff, out, prompt, value, unit, check, hints, solution, tol=0.02, topic=None, delta=False):
    ans = dict(value=value, unit=unit, tolerance=tol)
    if delta: ans["delta"] = True
    return dict(type="numeric", difficulty=diff, outcome=out, prompt=prompt, answer=ans, check=check, hints=hints, solution=solution, _topic=topic)

def E(diff, out, prompt, value, unit, factor, hints, solution, topic=None):
    return dict(type="estimate", difficulty=diff, outcome=out, prompt=prompt, answer=dict(value=value, unit=unit, factor=factor), hints=hints, solution=solution, _topic=topic)

def C(diff, out, prompt, options, hints, solution, topic=None):
    """options: list of (text, feedback[, misconception]); the FIRST option is correct (the app shuffles nothing, so order them as you want shown and mark with '*' prefix instead if not first)."""
    opts = []
    starred = any(o[0].startswith('*') for o in options)
    for i, o in enumerate(options):
        text = o[0]
        correct = text.startswith('*') if starred else i == 0
        if starred and text.startswith('*'): text = text[1:]
        d = dict(text=text)
        if correct: d['correct'] = True
        if len(o) > 1 and o[1]: d['feedback'] = o[1]
        if len(o) > 2 and o[2]: d['misconception'] = o[2]
        opts.append(d)
    return dict(type="choice", difficulty=diff, outcome=out, prompt=prompt, options=opts, hints=hints, solution=solution, _topic=topic)

def O(diff, out, prompt, items, hints, solution, topic=None):
    return dict(type="order", difficulty=diff, outcome=out, prompt=prompt, items=items, hints=hints, solution=solution, _topic=topic)

def S(diff, out, prompt, lines, wrong, feedback, hints, solution, topic=None):
    return dict(type="spot", difficulty=diff, outcome=out, prompt=prompt, lines=lines, wrong=wrong, feedback=feedback, hints=hints, solution=solution, _topic=topic)

def K(diff, out, prompt, axes, shapes, answer, feedback, shapeFeedback, hints, solution, topic=None):
    return dict(type="sketch", difficulty=diff, outcome=out, prompt=prompt, axes=axes, shapes=shapes, answer=answer, feedback=feedback, shapeFeedback=shapeFeedback, hints=hints, solution=solution, _topic=topic)

def X(diff, out, prompt, model, rubric, hints, solution, topic=None):
    return dict(type="explain", difficulty=diff, outcome=out, prompt=prompt, model=model, rubric=rubric, hints=hints, solution=solution, _topic=topic)

def pack(week, *, sim=None, covers, prereq, outcomes, hook, reveal, core, steps, eqs=(), mis, worked, problems, exit, prediction, inv, vocab, judge, puzzle, year="g9"):
    return dict(year=year, week=week, sim=sim, covers=covers, prerequisites=prereq,
                outcomes=[dict(id=f"o{i+1}", text=t) for i, t in enumerate(outcomes)],
                hook=dict(question=hook, reveal=reveal), coreIdea=core.replace('\\n\\n', '\n\n'), explanation=steps,
                keyEquations=[dict(tex=t, meaning=m) for t, m in eqs],
                misconceptions=[dict(id=f"m{i+1}", claim=c, whyWrong=w) for i, (c, w) in enumerate(mis)],
                workedExamples=[dict(title=t, situation=s, steps=st, answer=a, **({"commonSlip": sl} if sl else {})) for t, s, st, a, sl in worked],
                problems=problems, exit=exit,
                prediction=prediction if isinstance(prediction, dict) else dict(control=prediction[0], setup=prediction[1], explain=prediction[2]),
                investigation=inv, vocabulary=[list(v) for v in vocab],
                judge=judge, puzzle=dict(question=puzzle[0], approach=puzzle[1]))

def PRED(control, setup, explain, look, output=None, frm=None, to=None, question=None, caption=None):
    """Day 3 prediction. look: what the animation shows (read first). output: an id from OUTPUTS in predict.js
    (default: the animation's main result). frm/to: the control's starting value and the value to move it to.
    caption: one plain line (no TeX, at most 110 characters) drawn under the animation."""
    d = dict(control=control, setup=setup, explain=explain, look=look)
    if output: d['output'] = output
    if question: d['question'] = question
    if caption: d['caption'] = caption
    if frm is not None: d['from'] = frm
    if to is not None: d['to'] = to
    return d

def INV(question, independent, dependent, controlled, method, safety, columns, analysis, sensorLab=None):
    d = dict(question=question, independent=independent, dependent=dependent, controlled=controlled, method=method, safety=safety,
             columns=[dict(name=n, unit=u) for n, u in columns], analysis=analysis)
    if sensorLab: d['sensorLab'] = sensorLab
    return d

def J(situation, a, b, better, why, mis=None):
    d = dict(situation=situation, a=a, b=b, better=better, why=why)
    if mis: d['misconception'] = mis
    return d
