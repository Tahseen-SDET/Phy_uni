# Phase 8 through the page: a grade with two subjects. A saved physics year opens unchanged; Today has a class for each
# subject, in any order; a class not taken stays next; progress, places, exams, topics and the lab keep apart by subject;
# a backup brings everything back; and each subject's lessons are a download of their own on the hosted site.
# Usage: python3 e2e/subjects.py dist   (the folder with LampLite.html and site/)
import sys, pathlib, json, threading, http.server, functools
from playwright.sync_api import sync_playwright

DIST = pathlib.Path(sys.argv[1]).resolve()
if DIST.is_file(): DIST = DIST.parent
APP = (DIST / 'LampLite.html').as_uri()
fails = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)

# A learner in the middle of Grade 9 physics, saved by the version before subjects: it has no "places" and no subject anywhere.
OLD = {'schemaVersion': 3, 'g9Order': 3, 'year': 'g9', 'week': 5, 'day': 3, 'start': '2026-11-16', 'skip': '', 'quiz': {'g9:2': {'score': 2, 'total': 3, 'at': 1}}, 'lab': {},
       'done': {f'g9:{w}:{d}': True for w in (1, 2, 3, 4) for d in range(1, 6)} | {'g9:5:1': True, 'g9:5:2': True, 'g9:201:1': True, 'g9:201:2': True, 'g9:224:1': True},
       'notes': {'g9:3:1': 'Distance is the length of the path that I walked.'}, 'ratings': {'g9:3:1': 'confident'}, 'attendance': {}}
WHO = {'active': 'main', 'list': [{'id': 'main', 'name': 'Tara', 'avatar': '🦊', 'noName': True}]}
SOLVE = """(day) => { const p = PU.pack(state.year, state.week), out = [];
  for (const card of document.querySelectorAll('#view-class [data-pu-prob]')) { const iid = card.dataset.puProb; if (/^review/.test(iid)) continue; const inst = PU.problems.instance(iid), q = inst.problem, c = () => document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"]`);
    if (q.type === 'numeric' || q.type === 'estimate') { const i = c().querySelector('.pu-num'); i.value = q.answer.value + ' ' + (q.answer.unit || ''); i.dispatchEvent(new Event('input', { bubbles: true })); c().querySelector('[data-pu-check="sure"]').click(); }
    else if (q.type === 'choice') { c().querySelector(`[data-pu-opt="${q.options.findIndex(o => o.correct)}"]`).click(); c().querySelector('[data-pu-check="sure"]').click(); }
    else if (q.type === 'spot') { c().querySelector(`[data-pu-line="${q.wrong}"]`).click(); c().querySelector('[data-pu-check="sure"]').click(); }
    else if (q.type === 'order') { inst.order = q.items.map((_, i) => i); c().querySelector('[data-pu-check="sure"]').click(); }
    else if (q.type === 'explain') { const t = c().querySelector('.pu-text'); t.value = 'The droplets scatter the light to the side. The molecules of clean air are far too small to do that.'; t.dispatchEvent(new Event('input', { bubbles: true })); c().querySelector('[data-pu-compare]').click(); c().querySelectorAll('[data-pu-tick]').forEach(x => x.click()); c().querySelector('[data-pu-selfmark]').click(); }
    out.push([iid, c().classList.contains('is-solved')]); }
  return out; }"""

# Answers the problem card inside `box` through the page: right, or wrong on purpose.
ANSWER = """([sel, right]) => {
  const card = document.querySelector(sel); if (!card) return null;
  const inst = PU.problems.instance(card.dataset.puProb), p = inst.problem;
  if (p.type === 'numeric' || p.type === 'estimate') { const i = card.querySelector('.pu-num'); let v = p.answer && p.answer.value; if (v === undefined) v = PU.expected(p); i.value = right ? `${v} ${(p.answer && p.answer.unit) || ''}` : '987654 ' + ((p.answer && p.answer.unit) || ''); i.dispatchEvent(new Event('input', { bubbles: true })); }
  else if (p.type === 'choice') { const k = p.options.findIndex(o => right ? o.correct : !o.correct); card.querySelector(`[data-pu-opt="${k}"]`).click(); }
  else if (p.type === 'shells') { inst.shells = right ? [...PU.problems.shells(p)] : [1]; }
  else if (p.type === 'label') { inst.labels = right ? PU.problems.labels(p) : p.pins.map(() => p.ask === 'wrong' ? true : 'x'); }
  else if (p.type === 'dots') { const a = PU.problems.dots(p); inst.dots = right ? a : { links: a.links, lone: a.lone.map(() => 4) }; }
  else if (p.type === 'equation') { if (p.ask === 'balance') inst.eq = { n: right ? [...p.answer] : p.answer.map(() => 9), touched: true, count: false }; else { const i = card.querySelector('.pu-text, .pu-num, input'); inst.text = right ? p.formula || `${p.left.map((f, k) => p.answer[k] + f).join(' + ')} -> ${p.right.map((f, k) => p.answer[p.left.length + k] + f).join(' + ')}` : 'H9'; if (i) i.value = inst.text; } }
  else if (p.type === 'fbd') { inst.fbd = right ? Object.fromEntries(p.forces.map(f => [f.id, { dir: f.dir, size: f.size || 3 }])) : {}; }
  else if (p.type === 'ray') { const a = PU.problems.ray(p); inst.ray = { ...a, img: right ? a.img : [-p.view.left / 2, 0], moved: [0, 1, 'img'] }; }
  else if (p.type === 'vector') { const o = p.origin || [0, 0]; inst.vec = right ? [o[0] + p.answer.x, o[1] + p.answer.y] : [o[0], o[1]]; }
  else if (p.type === 'order') { inst.order = right ? p.items.map((_, i) => i) : p.items.map((_, i) => i).reverse(); }
  else if (p.type === 'spot') { inst.selected = right ? p.wrong : (p.wrong + 1) % p.lines.length; }
  else if (p.type === 'sketch') { inst.selected = right ? p.answer : p.shapes.find(s => s !== p.answer); }
  else return p.type;
  return true; }"""

with sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    def open_app(save=OLD, url=APP, **k):
        ctx = b.new_context(**({'viewport': {'width': 1280, 'height': 900}, 'accept_downloads': True} | k)); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('console', lambda m: errs.append(m.text[:200]) if m.type == 'error' else None); pg.on('dialog', lambda d: d.accept())
        pg.goto(url); pg.evaluate("([s, p]) => { localStorage.setItem('pu-academy-v2', JSON.stringify(s)); localStorage.setItem('pu-profiles-v1', JSON.stringify(p)); }", [save, WHO])
        pg.reload(); pg.wait_for_timeout(900); return ctx, pg
    ctx, pg = open_app(); ev = pg.evaluate; wait = pg.wait_for_timeout
    text = lambda s='.view.active': pg.inner_text(s)
    def stage(s): pg.click(f'[data-ll-subj="{s}"]'); wait(80); return pg.inner_text('.ll-stage')
    subs = lambda: pg.get_attribute('.ll-subs', 'aria-label') or ''

    # ---------- 1. The name, and a physics year from before ----------
    check(pg.title() == 'LampLite: light up every why' and 'LampLite' in text('#brand') and 'Light up every why' in text('#brand'), 'the app is called LampLite, with its line under the name')
    check(ev("[state.year, state.week, state.day, Object.keys(state.done).length]") == ['g9', 5, 3, 25] and ev("state.notes['g9:3:1']").startswith('Distance'), 'an older physics save opens where it was, with all 25 finished days')
    check(ev("PU.path.count('g9').done") == 22, 'the physics path counts the same classes as before')

    # ---------- 2. Today: a class in each subject ----------
    t = text()
    check(pg.locator('[data-ll-subj]').count() == 3 and '0 of 3 done' in subs() and pg.locator('.ll-stage').count() == 1 and pg.get_attribute('[data-ll-subj="physics"]', 'aria-pressed') == 'true', 'Today has a class for each subject, and one of them on the stage')
    a, c = stage('physics'), stage('chemistry')
    check('Week 5' in a and 'Day 3' in a and 'Motion graphs' in a and 'trial' not in c.lower() and 'Solutions, suspensions and colloids' in c, 'physics goes on from week 5, day 3, and chemistry begins with its first lesson')
    check(all(x in ' '.join(pg.locator('.ll-sub.soon').all_inner_texts()) for x in ('Maths', 'Lessons on the way')) and 'Grade 9' in text('#breadcrumb').title(), 'the subjects still to come are named')
    stage('physics'); pg.click('.ll-stage [data-pu-aside]'); wait(100)
    check(pg.get_attribute('[data-ll-subj="chemistry"]', 'aria-pressed') == 'true' and 'Not today' in pg.inner_text('[data-ll-subj="physics"]') and 'stays your next physics class' in stage('physics'), '"Not today" puts the other subject on the stage, and the class stays next')
    wait(1500); pg.reload()
    try: pg.wait_for_function("(document.querySelector('[data-ll-subj=\"physics\"]') || {}).innerText?.includes('Not today')", timeout=20000); kept = True   # the saved data arrives a moment after the page, later still on a busy machine
    except Exception: kept = False; print('the page shows:', ev("JSON.stringify([PU.store.isReady() && PU.store.get().aside, state.view, document.querySelector('#view-home').innerText.slice(0, 400)])"))
    check(kept, 'that choice lasts for the day'); wait(300)

    # ---------- 3. A chemistry class, done through the page ----------
    stage('chemistry'); pg.click('.ll-stage .pu-start'); wait(300)
    check(ev("[state.year, state.week, state.day, state.view]") == ['chem-g9', 1, 1, 'class'] and 'NCERT Ch 5' in text() and 'ICSE 9 Water' in text() and 'IGCSE' in text(), 'Start opens the chemistry class, with its place on all three boards')
    pg.fill('#puHookText', 'The mud is much heavier than the milk, so it sinks.'); pg.click('[data-pu-hook]'); wait(150)
    check('What chemistry says' in text() and 'physicist' not in text().lower() and 'physics' not in text('#view-class').lower().replace('physics x', ''), 'the lesson speaks of chemistry')
    for _ in range(3): pg.locator('[data-pu-vote$=":disagree"]').first.click(); wait(80)
    solved = ev(SOLVE, 1); check(len(solved) >= 6 and all(x[1] for x in solved), f'all {len(solved)} questions of Day 1 take their right answers')
    pg.fill('#puReflect', 'The size of the pieces decides what a mixture does.'); pg.click('[data-pu-reflect]'); wait(150)
    pg.click('#puFinish [data-mark]'); wait(300)
    check(ev("[!!state.done['chem-g9:1:1'], Object.keys(state.done).filter(k => k.startsWith('g9:')).length]") == [True, 25], 'the class is finished, and no physics record moved')
    ev("navigate('home')"); wait(200); t = text()
    check('1 of 3 done' in subs() and 'Done for today' in stage('chemistry') and 'day 2' in stage('chemistry'), 'Today shows chemistry done for today, and its next class')
    stage('physics'); pg.locator('[data-pu-aside$=":off"]').click(); wait(100); a = pg.inner_text('.ll-stage')
    check('Week 5' in a and 'Day 3' in a and 'Start class' in a, 'the physics class that was not taken is still next')

    # ---------- 4. The subject bar: every page keeps to one subject ----------
    ev("navigate('year')"); wait(150)
    check(pg.locator('#subjectbar button').count() == 3 and pg.locator('#subjectbar .on').inner_text().strip().endswith('Chemistry') and '4 units, 24 weeks' in text() and '20 weeks have full lessons and 4 are open' in text() and 'trial' not in text(), 'the course map shows the chemistry year, with the subjects above it')
    check(pg.locator('.pu-unit').count() == 4 and '1 of 120 classes done' in text() and 'Term 2 exam, after week 12' in pg.locator('.pu-unit').nth(1).text_content(), 'its four units are there, with the term exams at their places')
    pg.click('#subjectbar [data-pu-subject="physics"]'); wait(200)
    check(ev("[state.year, state.week, state.day]") == ['g9', 5, 3] and '9 units, 36 weeks' in text(), 'one tap goes back to physics, at the place left there')
    ev("navigate('atlas')"); wait(400); phys = pg.locator('#puTopicMap .pu-node').count(); check('Pure substances' not in text('#puTopicMap'), "physics' topic map has no chemistry in it")
    pg.click('#subjectbar [data-pu-subject="chemistry"]'); wait(400); check('Pure substances and mixtures' in text('#puTopicMap') and pg.locator('#puTopicMap .pu-chips .pu-node').count() == 75 and phys > 100, "chemistry's topic map has its own")
    ev("navigate('exams')"); wait(150); check(all(x in text() for x in ('Term 1 exam', 'Weeks 19–24', 'Year-end final', 'All four terms', 'Unit sets')) and pg.locator('[data-pu-testout]').count() == 3 and pg.locator('[data-ex-start]:not([data-ex-timed])').count() == 5, 'chemistry has four term exams, a final, and a mixed set for each of its three units of lessons')
    ev("navigate('grades')"); wait(200); g = text('.pu-report'); check('Solutions, suspensions and colloids' in g and 'How scientists' not in g, "chemistry's report card has chemistry's answers only")
    ev("navigate('lab')"); wait(400); check(pg.locator('#labSelect option').first.inner_text() == 'Solutions and colloids' and pg.locator('#labSelect option').count() == 46, "the lab opens on chemistry's own animation")
    pg.click('#subjectbar [data-pu-subject="physics"]'); wait(400); check(ev("[...document.querySelectorAll('#labSelect option')].map(o => o.value).includes('solution')") is False, 'and the physics lab does not list it')
    ev("navigate('home')"); wait(150); check(pg.locator('#subjectbar').is_hidden(), 'Today has no subject bar: it shows them all')
    check('/ 450 days' in text('#progressTop'), 'the top bar counts the days of all subjects there')

    # ---------- 5. The parent's page, review and settings ----------
    ev("PU.store.update(d => { const now = Date.now(); d.study.log = { [new Date(now).toLocaleDateString('en-CA')]: { d1: { physics: 1500, chemistry: 2400 } } }; d.study.finished['g9:5:2'] = now; })")
    ev("navigate('parents')"); wait(200); t = text()
    check('By subject:' in t and 'Physics: 25 min, 1 class' in t and 'Chemistry: 40 min, 1 class' in t, "the parent's page adds up both subjects and tells them apart")
    ev("PU.store.update(d => { const p = PU.pack('chem-g9', 1), q = PU.pack('g9', 3), t = Date.now() - 4 * 864e5; for (const x of [p.problems.find(x => x.day === 2 && x.type === 'numeric'), q.problems.find(x => x.type === 'choice')]) { d.reviewQueue[x.id] = { due: Date.now() - 864e5, stage: 0 }; d.attempts.push({ id: 'z' + x.id, pid: x.id, topic: x.topic, mode: 'practice', score: 1, at: t, resolvedAt: t, tries: 1, hints: 0 }); } d.daily = null; }); navigate('home')"); wait(300)
    if pg.locator('[data-pu-daily]').count(): pg.click('[data-pu-daily]'); wait(300)
    r = text('#puDaily') if pg.locator('#puDaily').is_visible() else ''
    check('Chemistry' in r and 'Physics' in r, 'the daily review mixes the subjects, and each question names its own')
    ev("navigate('settings')"); wait(200); [pg.uncheck(f'[data-pu-subject-on="{x}"]') or wait(100) for x in ('chemistry', 'biology')]; ev("navigate('home')"); wait(200)
    check(pg.locator('[data-ll-subj]').count() == 1 and pg.locator('.ll-stage').count() == 1 and 'Chemistry' not in pg.inner_text('.ll-stage') and ev("!!state.done['chem-g9:1:1']"), 'a subject switched off in Settings leaves Today, and keeps its progress')
    ev("navigate('settings')"); wait(200); pg.locator('[data-pu-subject-on="physics"]').click(); wait(150); check(pg.locator('[data-pu-subject-on="physics"]').is_checked(), 'one subject always stays')
    pg.check('[data-pu-subject-on="chemistry"]'); wait(100); pg.check('[data-pu-subject-on="biology"]'); wait(100)

    # ---------- 5b. Biology, with its whole CBSE path ----------
    ev("navigate('home')"); wait(150); c = stage('biology'); check('Cells, the units of life' in c and 'week 1' in c.lower() and 'Biology' not in ' '.join(pg.locator('.ll-sub.soon').all_inner_texts()), 'biology begins with its first written lesson')
    ev("setYear('bio-g9', true); navigate('year')"); wait(200); ev("document.querySelectorAll('#view-year details').forEach(d => { d.open = true; })"); wait(100); t = text(); check('6 units, 30 weeks' in t and 'trial' not in t.lower() and pg.locator('.pu-unit').count() == 6 and 'Being written' not in t, 'its course map shows the whole path')
    ev("navigate('lab')"); wait(300); check(pg.locator('#labSelect option').all_inner_texts() == ['A protein’s way out', 'A cell in salt water', 'Pollen on its way', 'From a leaf to a ribosome', 'A microscope to use', 'Two lenses in a row', 'A cell divides', 'Two dots or one?', 'Where a root grows', 'Water up, food down', 'Three kinds of muscle', 'An arm and its two muscles', 'One parent is enough', 'Pollen tubes on their way', 'The days of the cycle', 'From one cell to a baby', 'Sorting with a key', 'Life in a drop of pond water', 'From the pond to dry land', 'How thick can a body be?', 'Warm bodies and cold bodies', 'A carbon atom’s journey', 'Rain on a hill', 'A lake with too much fertiliser', 'Bacteria in a fermenter', 'Moving a gene into a bacterium', 'Seeds in salt water', 'A seed that sprouts', 'Sugar with and without oxygen', 'Tests for food', 'A plate for one day', 'A bite on its way', 'An enzyme at work', 'The wall of the gut', 'The skin in heat and cold', 'An illness goes round', 'Antibodies that remember', 'Bacteria under a medicine'], 'its lab has its thirty-eight animations')
    ev("navigate('year')"); wait(200); ev("document.querySelectorAll('#view-year details').forEach(d => { d.open = true; })"); wait(100); t = text(); check(all(x in t for x in ('Seeds and germination', 'Respiration', 'What food is made of', 'A balanced diet', 'Teeth and the gut', 'Enzymes', 'Digestion and absorption', 'Useful and harmful microbes', 'Skin and body temperature', 'Diseases and how they spread', 'Immunity and vaccines', 'Medicines against germs')), 'its twelve optional lessons are listed')
    ev("jump(207, 1, 'class')"); wait(300); t = text('#view-class'); check('optional' in t.lower() and 'X7' in t and 'ICSE · Class 9' in t.replace('\n', ' '), 'an optional lesson opens and says which class teaches it')
    ev("jump(15, 2, 'class')"); wait(300); check('Open week' in text('#view-class') and 'Half the year is behind you' in text('#view-class'), 'its open week has a plan'); ev("jump(3, 1, 'class')"); wait(200); pg.fill('#puHookText', 'The smell makes the gland work, so the juice comes.'); pg.click('[data-pu-hook]'); wait(150)
    check('What biology says' in text('#view-class'), 'the lesson speaks of biology'); ev("setYear('g9', true); navigate('home')"); wait(150)

    # ---------- 6. A backup, and what it brings back ----------
    ev("setYear('chem-g9', true); jump(1, 4)"); wait(150)
    with pg.expect_download() as dl: ev("downloadExport()")
    f = DIST / 'backup-test.json'; dl.value.save_as(f); data = json.loads(f.read_text())
    check(dl.value.suggested_filename.startswith('LampLite_Tara') and data['places']['g9'] == {'week': 5, 'day': 3}, 'the backup carries the new name and the place in each subject')
    ctx2, p2 = open_app(save={**OLD, 'done': {}, 'week': 1, 'day': 1}); p2.evaluate("navigate('settings')"); p2.wait_for_timeout(200); p2.set_input_files('#importFile', str(f)); p2.wait_for_timeout(900)
    got = p2.evaluate("[state.year, state.week, state.day, Object.keys(state.done).length, !!state.done['g9:201:2'], !!state.done['g9:224:1'], !!state.done['chem-g9:1:1'], state.places.g9.week, PU.store.get().attempts.length > 5]")
    check(got == ['chem-g9', 1, 4, 26, True, True, True, 5, True], f'restored on another device: every finished day is back, optional lessons and chemistry too ({got})')
    f.unlink(); ctx2.close()

    # ---------- 7. Other grades, and moving between them ----------
    ev("navigate('home')"); pg.select_option('#yearSelect', 'g10'); wait(300)
    check(ev('state.year') == 'g10' and pg.locator('.ll-subs').count() == 0 and pg.locator('.pu-next').count() == 1, 'a grade with one subject looks as it did')
    pg.select_option('#yearSelect', 'g9'); wait(300); check(ev("[state.year, state.week, state.day]") == ['g9', 5, 3], 'and Grade 9 opens where it was left')
    # From one lesson to the next, through an open week, to the end of the year.
    ev("setYear('chem-g9', true); for (let d = 1; d <= 5; d++) state.done['chem-g9:1:' + d] = true; navigate('home')"); wait(250)
    c = stage('chemistry'); check('Working safely and measuring' in c and 'week 2' in c.lower(), 'after C1 the next chemistry class is T1')
    ev("for (let w = 2; w <= 12; w++) for (let d = 1; d <= 5; d++) state.done['chem-g9:' + w + ':' + d] = true; navigate('home')"); wait(250)
    check('Open week: catch up' in stage('chemistry') and 'week 13' in stage('chemistry').lower(), 'after week 12 comes the open week')
    ev("jump(13, 1, 'class')"); wait(300); t = text('#view-class'); check('You are up to date.' in t and 'Revise from one page' in t and pg.locator('#view-class .pu-fig-svg').count() == 1, 'it has its plan, and the units so far on one page')
    pg.click('[data-pu-skipweek="13"]'); wait(150); ev("navigate('home')"); wait(250); check('The laws of chemical combination' in stage('chemistry') and 'week 14' in stage('chemistry').lower(), 'passed over, the next class is C9')
    ev("jump(22, 2, 'class')"); wait(200); check('Balance your first equations' in text('#view-class'), 'an open week has a day for balancing equations'); pg.click('[data-pu-equations]'); wait(300); check('Balance the atoms.' in text() and pg.locator('[data-eq-step]').count() == 4, 'its button opens the equations in the Lab')
    # The optional lessons: from the open week and from the course map, with a label for each board, and no days of the year.
    ev("jump(22, 4, 'class')"); wait(300); t = text('#view-class'); check(all(x in t for x in ('X2 · Balancing equations', 'X13 · Oxidation and reduction', 'These lessons are not on the CBSE path')) and pg.locator('#view-class .pu-plain [data-jump]').count() == 11, 'week 22 offers the optional lessons')
    ev("navigate('year')"); wait(300); t = text(); check('17 lessons that are not on your CBSE path' in t and 'Families of elements' in t and 'Hard and soft water' in t and 'Density' not in t and '24 weeks' in t, 'the course map lists the seventeen optional lessons of chemistry, and none of physics')
    n = ev("[document.querySelector('#progressTop').textContent, Object.keys(state.done).length]"); ev("jump(202, 1, 'class')"); wait(300); t = text('#view-class')
    check('OPTIONAL LESSON · X2' in t.upper() and 'CBSE · Class 10' in t and 'ICSE · Class 9' in t and 'IGCSE · Year 1' in t, 'an optional lesson says which class teaches it on each board')
    ev("state.done['chem-g9:202:1'] = true; draw()"); wait(150); check(pg.inner_text('#progressTop') == n[0].strip(), "a class of an optional lesson doesn't count among the days of the year"); ev("delete state.done['chem-g9:202:1']")
    ev("for (let w = 14; w <= 24; w++) for (let d = 1; d <= 5; d++) state.done['chem-g9:' + w + ':' + d] = true; navigate('home')"); wait(250)
    check("You've finished every class of the year." in stage('chemistry'), 'after the last class the card says that the year is finished')
    # The last lesson of each unit has the unit's mixed set.
    ev("jump(6, 5, 'class')"); wait(300); check('Unit 1 review: mixtures and how to part them' in text('#view-class') and pg.locator('.pu-unitset .pu-prob').count() == 8, 'the last lesson of a finished unit has the mixed set')
    ev("jump(12, 5, 'class')"); wait(300); check('Unit 2 review: inside the atom' in text('#view-class') and pg.locator('.pu-unitset .pu-prob').count() == 8 and pg.locator('.pu-unitset .pu-shells').count() >= 1, 'and so has Unit 2, with a shell diagram in it')
    ev("jump(20, 5, 'class')"); wait(300); check('Unit 3 review: how atoms join' in text('#view-class') and pg.locator('.pu-unitset .pu-prob').count() == 8 and pg.locator('.pu-unitset .pu-dots').count() == 1, 'Unit 3 has a dot structure in its set')
    ev("jump(18, 5, 'class')"); wait(200); check(pg.locator('.pu-unitset').count() == 0, 'a lesson in the middle of a unit has none')
    ev("navigate('exams')"); wait(200); pg.click('[data-pu-testout="1"]'); wait(400)
    n = pg.locator('#view-exams [data-pu-prob]').count(); check('Unit 1 test' in text() and n >= 5 and pg.locator('#view-exams [data-pu-hint]').count() == 0, 'the set can be taken as a test, without hints')
    for i in range(n):
        ev(ANSWER, [ev(f"'[data-pu-prob=\"' + document.querySelectorAll('#view-exams [data-pu-prob]')[{i}].dataset.puProb + '\"]'"), True])
    pg.click('[data-ex-submit]'); wait(300); check("You've tested out of Unit 1" in text() and ev("Object.keys(PU.store.get().course['chem-g9'].tests).length") == 1, 'passing it counts the unit as done, for chemistry only')
    # A term exam: 24 questions from the term's weeks, without hints.
    ev("navigate('home'); navigate('exams')"); wait(200)
    if pg.locator('[data-ex-back]').count(): pg.click('[data-ex-back]'); wait(150)
    pg.click('[data-ex-start="3"]:not([data-ex-timed])'); wait(400); n = pg.locator('#view-exams [data-pu-prob]').count()
    weeks = ev("[...new Set([...document.querySelectorAll('#view-exams [data-pu-prob]')].map(c => PU.problems.instance(c.dataset.puProb).problem.id.split('-').slice(0, 3).join('-')))]")
    check('Term 3 exam' in text() and n == 24 and pg.locator('#view-exams [data-pu-hint]').count() == 0 and all(w.startswith('chem-g9') for w in weeks) and sum(w in ('chem-g9-c9', 'chem-g9-c10', 'chem-g9-a4', 'chem-g9-c11', 'chem-g9-c12') for w in weeks) >= 3, f'the Term 3 exam has 24 chemistry questions ({len(weeks)} lessons)')
    for i in range(n):
        ev(ANSWER, [ev(f"'[data-pu-prob=\"' + document.querySelectorAll('#view-exams [data-pu-prob]')[{i}].dataset.puProb + '\"]'"), True])
    pg.click('[data-ex-submit]'); wait(300); check('24/24' in text() and ev("Object.values(PU.store.get().exams).filter(x => x.year === 'chem-g9' && x.term === 3).length") == 1, f'and right answers give full marks ({text()[:90]!r})')
    ev("PU.store.update(d => { delete d.course['chem-g9'].tests; delete d.course['chem-g9'].skipped; d.exams = {} })"); wait(100)
    ev("for (let w = 1; w <= 24; w++) for (let d = 1; d <= 5; d++) delete state.done['chem-g9:' + w + ':' + d]"); wait(100)
    ctx.close()

    # ---------- 8. The hosted site: each subject is its own download ----------
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(DIST / 'site'))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    URL = f'http://127.0.0.1:{srv.server_address[1]}/'
    ctx, pg = open_app(url=URL, service_workers='block'); got = []
    pg.on('request', lambda r: got.append(r.url.split('/')[-1]))
    pg.reload(); pg.wait_for_timeout(2500)
    chem = [u for u in got if 'weeks-chem-g9' in u]
    pg.click('[data-ll-subj="chemistry"]'); pg.wait_for_timeout(200)
    check(len(chem) == 1 and pg.locator('.ll-stage .pu-nextpic:not(.view) svg').count() == 1, "chemistry's lessons are one small file of their own, and its card has its picture")
    pg.evaluate("navigate('settings'); document.querySelector('[data-pu-subject-on=\"chemistry\"]').click()"); pg.wait_for_timeout(600); got.clear(); pg.reload(); pg.wait_for_timeout(6500)
    check(not [u for u in got if 'weeks-chem' in u], 'a subject that is switched off is not downloaded')
    m = json.loads((DIST / 'site/manifest.webmanifest').read_text()); check(m['short_name'] == 'LampLite', 'on a phone it installs as LampLite')
    srv.shutdown(); b.close()

print(f'{len(fails)} failed; page errors: {errs[:4]}')
sys.exit(1 if fails or errs else 0)
