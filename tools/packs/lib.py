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
    # Options may also be dicts: dict(text=..., figure=..., feedback=..., misconception=...).
    norm = [o if isinstance(o, dict) else dict(text=o[0], **({"feedback": o[1]} if len(o) > 1 and o[1] else {}), **({"misconception": o[2]} if len(o) > 2 and o[2] else {})) for o in options]
    starred = any(o['text'].startswith('*') for o in norm)
    for i, o in enumerate(norm):
        d = dict(o)
        correct = d['text'].startswith('*') if starred else i == 0
        if starred and d['text'].startswith('*'): d['text'] = d['text'][1:]
        d.pop('correct', None)
        if correct: d = dict(text=d['text'], correct=True, **{k: v for k, v in d.items() if k != 'text'})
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

def PRED(control, setup, explain, look, output=None, frm=None, to=None, question=None, caption=None, set=None, show=None, more=None):
    """Day 3 prediction. look: what the animation shows (read first). output: an id from OUTPUTS in predict.js
    (default: the animation's main result). frm/to: the control's starting value and the value to move it to.
    caption: one plain line (no TeX, at most 110 characters) drawn under the animation.
    set: starting values for the other sliders, when the animation's own don't suit the week. show: the sliders to show
    (default: all of them). more: other animations worth trying, as (animation id, why), linked under the model."""
    d = dict(control=control, setup=setup, explain=explain, look=look)
    if output: d['output'] = output
    if question: d['question'] = question
    if caption: d['caption'] = caption
    if frm is not None: d['from'] = frm
    if to is not None: d['to'] = to
    if set: d['set'] = set
    if show: d['show'] = show
    if more: d['more'] = [dict(sim=a, text=b) for a, b in more]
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

# ---------- version 2: the deeper week standard (CONTENT_GUIDE.md, "Deeper weeks") ----------
# Figures are specs the app draws (src/app/engine/figure.js); see the guide for the item kinds.
def PLOT(x, y, items, alt, caption=None, w=None, h=None, wide=False):
    """x, y: (min, max, label) or (min, max, label, step)."""
    ax = lambda a: dict(min=a[0], max=a[1], label=a[2], **({"step": a[3]} if len(a) > 3 else {}))
    d = dict(type="plot", x=ax(x), y=ax(y), items=items, alt=alt)
    if caption: d["caption"] = caption
    if w: d["w"] = w
    if h: d["h"] = h
    if wide: d["wide"] = True
    return d

def DIAG(view, items, alt, caption=None, w=None, h=None, wide=False, stretch=False):
    """stretch=True: a strip diagram (road, track, bars), with across and up scaled separately to fill the box."""
    d = dict(type="diagram", view=list(view), items=items, alt=alt)
    if stretch: d["stretch"] = True
    if caption: d["caption"] = caption
    if w: d["w"] = w
    if h: d["h"] = h
    if wide: d["wide"] = True
    return d

def EXPLORE(params, figure, readout=(), title=None, text=None):
    """params: (id, label, min, max, step, value, unit), where unit may be a list of names, one for each step; readout: (label, expression, unit)."""
    d = dict(params=[dict(id=a, label=b, min=c, max=e, step=f, value=g, **({"names": list(u)} if isinstance(u, (list, tuple)) else {"unit": u} if u else {})) for a, b, c, e, f, g, u in params], figure=figure)
    if readout: d["readout"] = [dict(label=a, expr=b, **({"unit": c} if c else {})) for a, b, c in readout]
    if title: d["title"] = title
    if text: d["text"] = text
    return d

def SEC(heading, text, figure=None, explore=None, after=None):
    d = dict(heading=heading, text=text)
    if figure: d["figure"] = figure
    if explore: d["explore"] = explore
    if after: d["after"] = after
    return d

def STEP(kind, text, figure=None):
    d = dict(kind=kind, text=text)
    if figure: d["figure"] = figure
    return d

def WX(title, situation, steps, answer, slip=None, figure=None, your_turn=None):
    """your_turn = (after, problem): steps[:after] are shown, then the learner solves `problem`, then the rest."""
    d = dict(title=title, situation=situation, steps=steps, answer=answer)
    if slip: d["commonSlip"] = slip
    if figure: d["figure"] = figure
    if your_turn: d["_turn"] = your_turn
    return d

def TABLE(columns, rows, caption=None):
    d = dict(columns=[list(c) if isinstance(c, (list, tuple)) else c for c in columns], rows=rows)
    if caption: d["caption"] = caption
    return d

def D(day, prob, ch=False, **extra):
    """Put a problem on a day (1-4); ch=True makes it that day's optional challenge. extra: figure, table, ..."""
    p = dict(prob); p["day"] = day
    if ch: p["challenge"] = True
    for k, v in extra.items():
        if v is not None: p[k] = v
    return p

def F(prob, **extra):
    """Add fields (figure, table, ...) to a problem without a day (exit, unit set, your turn)."""
    p = dict(prob)
    for k, v in extra.items():
        if v is not None: p[k] = v
    return p

def V(diff, out, prompt, grid, x, y, hints, solution, given=None, origin=None, wrongs=None, tol=0.01, alt=None, topic=None):
    """Draw an arrow by dragging its tip. grid: dict(min=[x, y], max=[x, y], step, unit, names=[right, left, up, down]).
    x, y: the correct arrow's sideways and up-down parts in grid units. wrongs: [(x, y, feedback)]."""
    d = dict(type="vector", difficulty=diff, outcome=out, prompt=prompt, grid=grid, answer=dict(x=x, y=y, tol=tol), hints=hints, solution=solution, _topic=topic)
    if given: d["given"] = given
    if origin: d["origin"] = origin
    if wrongs: d["wrongs"] = [dict(x=a, y=b, feedback=c) for a, b, c in wrongs]
    if alt: d["alt"] = alt
    return d

def M(prompt, parts, figure=None, table=None):
    """A multi-part problem: one context, then 2-4 parts (ordinary problems)."""
    d = dict(type="multi", prompt=prompt, parts=parts)
    if figure: d["figure"] = figure
    if table: d["table"] = table
    return d

def DATA(diff, out, prompt, fn, x, y, value, unit, hints, solution, tol=0.05, topic=None):
    """A Day 4 problem answered from the learner's own investigation data (fn: mean, ratio, slope, slope0, intercept).
    value: the answer for the pack's sample data (the validator recomputes it). solution may use {value}."""
    return dict(type="numeric", difficulty=diff, outcome=out, prompt=prompt, answer=dict(value=value, unit=unit, tolerance=tol, fromData=dict(fn=fn, x=x, y=y)), hints=hints, solution=solution, _topic=topic)

def pack2(week, *, sim=None, covers, prereq, outcomes, hook, reveal, hook_figure=None, core, chapter, points, eqs=(), mis, worked, problems, exit, prediction, inv, sample, vocab, judge, puzzle, unit_set=None, focus=None, toolkit=None, additional=None, year="g9"):
    p = pack(week, sim=sim, covers=covers, prereq=prereq, outcomes=outcomes, hook=hook, reveal=reveal, core=core, steps=points, eqs=eqs, mis=mis,
             worked=[], problems=problems, exit=exit, prediction=prediction, inv=inv, vocab=vocab, judge=judge, puzzle=puzzle, year=year)
    p["version"] = 2
    p["chapter"] = chapter
    p["workedExamples"] = worked
    if hook_figure: p["hook"]["figure"] = hook_figure
    p["investigation"] = dict(inv, sample=sample)
    if unit_set: p["unitSet"] = dict(unit_set)
    if focus: p["focus"] = focus
    if toolkit: p["toolkit"] = dict(skill=toolkit[0], text=toolkit[1])
    if additional: p["additional"] = list(additional)
    return p

def ADD(title, source, body, figure=None, problems=()):
    """An optional Additional section (ICSE or IGCSE) inside a main-path week. CBSE-only learners may skip it,
    so its problems never block finishing a day."""
    d = dict(title=title, **{"from": source}, body=body)
    if figure: d["figure"] = figure
    if problems: d["problems"] = list(problems)
    return d

def ADV(day, prob, **extra):
    """A problem in a Core week's Advanced tier (CBSE Science Advanced level)."""
    return D(day, prob, tier="advanced", **extra)

def MODEL(prob, **extra):
    """A Day 3 problem answered with the week's animation."""
    return D(3, prob, usesModel=True, **extra)

def READ(prob, **extra):
    """A reading from an instrument's scale (or a corrected reading): every digit counts, so a rounded value isn't accepted."""
    p = dict(prob); p["answer"] = dict(p["answer"], exact=True); p.update(extra)
    return p

def TOOL(prob, **extra):
    """A Day 4 problem that practises the week's Toolkit skill."""
    return D(4, prob, toolkit=True, **extra)

def RAY(diff, out, prompt, mirror, d, h, rays, view, hints, solution, f=None, topic=None, right=None, mis=None):
    """Draw a mirror's ray diagram: the learner turns two reflected rays, then puts the image where they meet.
    mirror: "plane", "concave" or "convex"; d, h: the object's distance and height in cm; f: the focal length (> 0).
    rays: two of "parallel", "focus", "centre", "pole"; for a plane mirror, the heights at which they meet the glass.
    view: (left, right, up, down, step, vstep): the centimetres shown and those between grid lines, across and up."""
    v = dict(zip(("left", "right", "up", "down", "step", "vstep"), view))
    q = dict(type="ray", difficulty=diff, outcome=out, prompt=prompt, mirror=mirror, object=dict(d=d, h=h), rays=list(rays), view=v, hints=hints, solution=solution, _topic=topic)
    if f: q["f"] = f
    if right: q["feedbackRight"] = right
    if mis: q["misconception"] = mis
    return q

def EQN(diff, out, prompt, left, right, answer, hints, solution, ask="balance", names=None, topic=None, right_say=None):
    """Balance a chemical equation. left, right: formulas such as "Ca(OH)2", "SO4^2-"; answer: the smallest whole numbers, left then
    right. ask="balance" gives the formulas; ask="write" has the learner type the whole equation (name the substances in the prompt,
    and in names = {formula: name}, so that the feedback doesn't give a formula away)."""
    q = dict(type="equation", ask=ask, difficulty=diff, outcome=out, prompt=prompt, left=list(left), right=list(right), answer=list(answer), hints=hints, solution=solution, _topic=topic)
    if names: q["names"] = names
    if right_say: q["feedbackRight"] = right_say
    return q

def FORMULA(diff, out, prompt, formula, hints, solution, topic=None):
    """Type the formula of a named substance, such as "Al2(SO4)3"."""
    return dict(type="equation", ask="formula", difficulty=diff, outcome=out, prompt=prompt, formula=formula, hints=hints, solution=solution, _topic=topic)

def SHELLS(diff, out, prompt, z, hints, solution, charge=0, shells=None, topic=None, right_say=None):
    """Shell diagram: the learner puts the electrons of element z (1 to 20), or of its ion with the given charge, into the shells.
    shells: how many shells are drawn (default 3, or as many as the answer needs)."""
    q = dict(type="shells", difficulty=diff, outcome=out, prompt=prompt, z=z, hints=hints, solution=solution, _topic=topic)
    if charge: q["charge"] = charge
    if shells: q["shells"] = shells
    if right_say: q["feedbackRight"] = right_say
    return q

def DOTS(diff, out, prompt, mol, hints, solution, topic=None, right_say=None):
    """Dot structure: the learner places the shared pairs and lone pairs of a molecule, given by its formula ("CO2").
    The molecules it knows are in src/app/engine/lewis.js."""
    q = dict(type="dots", difficulty=diff, outcome=out, prompt=prompt, mol=mol, hints=hints, solution=solution, _topic=topic)
    if right_say: q["feedbackRight"] = right_say
    return q

def FBD(diff, out, prompt, obj, forces, distractors, hints, solution, sizes=(), surface=None, topic=None):
    """Draw a free-body diagram: the learner adds the forces that act on `obj`, with directions and sizes.
    forces: [(id, label, dir, size)], dir one of up, down, left, right, up-left, up-right, down-left, down-right;
    size 1-5, a reference size that satisfies `sizes`, such as [("normal", "=", "weight"), ("push", ">", "friction")].
    distractors: [(id, label, why)] or [(id, label, why, misconception)]: forces offered that do not act."""
    d = dict(type="fbd", difficulty=diff, outcome=out, prompt=prompt, object=obj,
             forces=[dict(id=i, label=l, dir=dr, size=s) for i, l, dr, s in forces],
             distractors=[dict(id=x[0], label=x[1], why=x[2], **({"misconception": x[3]} if len(x) > 3 else {})) for x in distractors],
             hints=hints, solution=solution, _topic=topic)
    if sizes: d["sizes"] = [list(x) for x in sizes]
    if surface: d["surface"] = surface
    return d

def LABEL(diff, out, prompt, figure, pins, hints, solution, ask="choose", extra=(), given=None, topic=None, right_say=None):
    """Labelled diagram: the learner gives each numbered part of a picture its name.
    pins: [(name, (x, y) of the number, (x, y) it points to, where it is in words, hint[, other names that count])].
    ask: "choose" from the names and `extra`; "write" them from memory; "wrong": the names in `given` stand in the picture, one to three of
    them wrong, and the learner marks those. The place and the hint must not name the part."""
    q = dict(type="label", ask=ask, difficulty=diff, outcome=out, prompt=prompt, figure=figure,
             pins=[dict(name=x[0], at=list(x[1]), to=list(x[2]), where=x[3], hint=x[4], **({"also": list(x[5])} if len(x) > 5 else {})) for x in pins], hints=hints, solution=solution, _topic=topic)
    if extra: q["extra"] = list(extra)
    if given: q["shown"] = list(given)
    if right_say: q["feedbackRight"] = right_say
    return q
