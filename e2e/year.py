# The year around the lessons (Phase 6): the starting-week check, the six-item menu, the Today page and its daily
# review, study time, streak and badges, unit pages and testing out, open weeks, the capstone and the parent summary.
# Usage: python3 e2e/year.py dist/LampLite.html
import sys, pathlib, json
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
fails = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)

# Answers the problem card inside `box` through the page: right, or wrong on purpose.
ANSWER = """([sel, right]) => {
  const card = document.querySelector(sel); if (!card) return null;
  const inst = PU.problems.instance(card.dataset.puProb), p = inst.problem;
  if (p.type === 'numeric' || p.type === 'estimate') { const i = card.querySelector('.pu-num'); let v = p.answer && p.answer.value; if (v === undefined) v = PU.expected(p); i.value = right ? `${v} ${(p.answer && p.answer.unit) || ''}` : '987654 ' + ((p.answer && p.answer.unit) || ''); i.dispatchEvent(new Event('input', { bubbles: true })); }
  else if (p.type === 'choice') { const k = p.options.findIndex(o => right ? o.correct : !o.correct); card.querySelector(`[data-pu-opt="${k}"]`).click(); }
  else if (p.type === 'fbd') { inst.fbd = right ? Object.fromEntries(p.forces.map(f => [f.id, { dir: f.dir, size: f.size || 3 }])) : {}; }
  else if (p.type === 'ray') { const a = PU.problems.ray(p); inst.ray = { ...a, img: right ? a.img : [-p.view.left / 2, 0], moved: [0, 1, 'img'] }; }
  else if (p.type === 'vector') { const o = p.origin || [0, 0]; inst.vec = right ? [o[0] + p.answer.x, o[1] + p.answer.y] : [o[0], o[1]]; }
  else if (p.type === 'order') { inst.order = right ? p.items.map((_, i) => i) : p.items.map((_, i) => i).reverse(); }
  else if (p.type === 'spot') { inst.selected = right ? p.wrong : (p.wrong + 1) % p.lines.length; }
  else if (p.type === 'sketch') { inst.selected = right ? p.answer : p.shapes.find(s => s !== p.answer); }
  else return p.type;
  return true; }"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={'width': 1280, 'height': 900}); ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('dialog', lambda d: d.accept())
    ev = pg.evaluate
    wait = pg.wait_for_timeout
    pg.goto(APP); wait(800)
    view = lambda: pg.inner_text('.view.active')

    # ---------- 1. The starting-week check (J2) ----------
    pg.select_option('#puYearPick', 'g9'); wait(60)
    check(pg.locator('#puWeekPick option').count() == 9, 'choosing Grade 9 by hand offers a start at each of its 9 units')
    pg.click('[data-pl-close]'); wait(150)
    ev("setYear('g9'); navigate('home')"); wait(150)
    check('Find my start' in view(), 'the Today page offers the check to a new learner')
    ev("PU.store.update(d => { d.placement = { year: 'g9', gaps: ['fl.pressure'], at: Date.now(), age: 14 } }); draw()"); wait(100)
    check('Suggested start: Grade 9' in view() and 'Pressure' in view(), 'it shows the year suggested and the topics to patch first')
    pg.click('[data-pu-findweek]'); wait(400)
    n, stop = 0, 0
    while pg.locator('.pu-modal [data-pl-next]').count() and n < 30:
        unit = ev("Number(/Unit (\\d+)/.exec(document.querySelector('.pu-modal .small.muted').textContent)[1])")
        ok = unit <= 2
        if ok: ev(ANSWER, ['.pu-modal [data-pu-prob]', True]); pg.click('[data-pl-next]')
        else: pg.click('[data-pl-skip]')
        n += 1; wait(60)
    res = pg.inner_text('.pu-modal')
    check(n == 6 and 'Suggested start: week 6' in res and 'Units 1 to 2' in res, f'someone who knows Units 1 and 2 is sent to week 6 after {n} questions')
    pg.click('[data-pl-week="6"]'); wait(200)
    check('week 6' in view().lower() and ev('state.week') == 6, 'starting there makes week 6 the next class')
    check(ev("PU.store.get().course.g9.known").__len__() == 2 and 'Suggested start: Grade 9, week 6' in view(), 'the start is remembered and shown')
    ev("navigate('year')"); wait(150)
    check(pg.locator('.pu-unit').count() == 9 and 'You know this' in view(), 'the course map shows 9 units and marks the ones already known')

    # ---------- 2. The menu (U6) ----------
    names = [x.strip().split('\n')[-1].strip() for x in pg.locator('#nav button').all_inner_texts()]
    check([x.split(' ', 1)[-1] if not x[0].isalpha() else x for x in names] == ['Today', 'Course', 'Practice', 'Lab', 'Progress', 'Settings'], f'the menu has six items: {names}')
    want = {'year': ['Course map', 'Class', 'Textbook', 'Topics', 'Resources', 'All years'], 'lab': ['Animations', 'Data notebook', 'Phone sensors', 'Famous experiments', 'Capstone'], 'grades': ['Report card', 'Badges', 'For parents', 'Transcript']}
    for v, tabs in want.items():
        pg.click(f'#nav [data-nav="{v}"]'); wait(150)
        check(pg.locator('#subnav button').all_inner_texts() == tabs, f'{v} has its pages as tabs: {tabs}')
        bad = []
        for i, t in enumerate(tabs):
            pg.locator('#subnav button').nth(i).click(); wait(140)
            cur = pg.locator('#subnav [aria-current="page"]').all_inner_texts()
            if cur != [t] or pg.locator('#nav [aria-current="page"]').get_attribute('data-nav') != v or not pg.locator('.view.active h1').count(): bad.append((t, cur))
        check(not bad, f'every {v} tab opens its page and keeps the menu item lit {bad}')
    for v in ['home', 'exams', 'settings']:
        pg.click(f'#nav [data-nav="{v}"]'); wait(120)
        check(pg.locator('#subnav').is_hidden() and pg.locator('.view.active h1').count() > 0, f'{v} is a single page')

    # ---------- 3. A class, the streak and the first badge (J5) ----------
    ev("PU.store.update(d => { d.settings.parentOverride = true }); jump(6, 1)"); wait(200)
    pg.click('#view-class [data-mark]'); wait(250)
    st = ev("PU.store.get().study")
    check('g9:6:1' in st['finished'] and 'class' in st['badges'], 'finishing a class notes the time and earns the first badge')
    ev("navigate('home')"); wait(150); done = pg.get_attribute('.ll-subs', 'aria-label'); pg.click('[data-ll-subj="physics"]'); wait(100)
    t = view()
    check('1 of 2 done' in done and 'day 2.' in pg.inner_text('.pu-classdone') and '1 study day in a row' in t and 'First class' in t, 'Today shows physics done, with day 2 next, the streak and the badge')
    pg.click('.pu-classdone [data-jump]'); wait(200)
    check(ev("[state.year, state.view, state.week, state.day].join()") == 'g9,class,6,2', 'and the next class can be taken now')
    pg.click('#view-class [data-mark]'); wait(150); pg.click('#view-class [data-mark]'); wait(150)
    check('g9:6:2' not in ev("PU.store.get().study.finished"), 'marking a class unfinished takes its time back')

    # ---------- 4. The daily review (J4) ----------
    ev("""() => { const D = 86400000, now = Date.now(), p = PU.pack('g9', 3), q = PU.pack('g9', 4), one = (x, at, o) => ({ id: 'r' + x.id, pid: x.id, topic: x.topic, at, resolvedAt: at, mode: 'practice', correct: false, score: 0, ...o });
      const ch = p.problems.filter(x => x.type === 'choice' && !x.usesModel), nu = q.problems.filter(x => x.type === 'numeric' && !x.usesModel);
      PU.store.update(d => { d.attempts.push(one(ch[0], now - 2 * D, { sureWrong: true }), one(nu[0], now - 9 * D, { score: 1, correct: true }), one(nu[1], now - 9 * D, { score: 1, correct: true })); d.reviewQueue[nu[0].id] = { box: 1, due: now - 5000, last: now - 9 * D }; d.reviewQueue[nu[1].id] = { box: 1, due: now - 9000, last: now - 9 * D }; d.daily = null; }); }""")
    ev("jump(6, 2)"); wait(200)
    check('3 review questions' in pg.inner_text('#view-class .pu-reviewline') and pg.locator('#view-class .pu-warmup').count() == 0, 'a class shows one line about the review, not the questions')
    pg.click('#view-class [data-pu-daily-go]'); wait(300)
    ids = ev("[...document.querySelectorAll('#puDaily [data-pu-prob]')].map(c => c.dataset.puProb.split(':')[1])")
    first = ev("PU.pack('g9', 3).problems.filter(x => x.type === 'choice' && !x.usesModel)[0].id")
    check(len(ids) == 3 and ids[0] == first, 'it opens the questions on the Today page, the "sure but wrong" one first')
    check(pg.locator('#puDaily .pu-board:not(.subj)').count() == 0 and pg.locator('#puDaily .pu-board.subj').count() == 3, 'each question names its subject; board tags wait until a review question is solved')
    for i in range(3):
        sel = f'#puDaily [data-pu-prob]:nth-of-type({i + 1})'
        sel = f'[data-pu-prob$=":{ids[i]}"]'
        ev(ANSWER, [sel, True]); wait(60); pg.click(sel + ' [data-pu-check="sure"]'); wait(120)
    check("Today's 3 questions are done" in pg.inner_text('.pu-reviewcard'), 'the card says so when all three are done')
    check(ev(f"PU.store.get().reviewQueue['{first}'].box") == 0 and 'mind' in ev("PU.store.get().study.badges"), 'the corrected question joins the review queue and earns "Changed my mind"')
    ev("navigate('home')"); wait(150)
    check(pg.locator('#puDaily [data-pu-prob]').count() == 0, 'they do not come back the same day')

    # ---------- 5. Unit pages and testing out (J2, J3) ----------
    ev("navigate('year')"); wait(120)
    ev("document.querySelector('[data-pu-udet=\"4\"]').open = true"); pg.click('[data-pu-udet="4"] [data-pu-unit="4"]'); wait(200)
    t = view()
    check('Forces, the laws of motion and frames' in t and 'By the end you can' in t and 'Before you start' in t and 'IGCSE 1.5.1' in t and 'ICSE 9 Laws of Motion' in t, 'a unit page has its question, goals, what to know first and weeks with board tags')
    def sit(right):
        for i in range(pg.locator('#view-exams [data-pu-prob]').count()):
            sel = ev(f"'[data-pu-prob=\"' + document.querySelectorAll('#view-exams [data-pu-prob]')[{i}].dataset.puProb + '\"]'")
            if right(i): ev(ANSWER, [sel, True])
        pg.click('[data-ex-submit]'); wait(250)
    pg.click('[data-pu-testout="4"]'); wait(400)
    check('Unit 4 test' in view() and pg.locator('#view-exams [data-pu-hint]').count() == 0, 'its mixed set opens as a test with no hints')
    sit(lambda i: i < 2)
    check('Not this time' in view() and not ev("PU.store.get().course.g9.tests[Object.keys(PU.store.get().course.g9.tests)[0]].passedAt"), 'under 80% does not pass the unit')
    ev("PU.unit = 4; navigate('unit')"); wait(150)
    check('You can try again' in view() and pg.locator('[data-pu-testout="4"]').count() == 0, 'the next try waits a day')
    ev("PU.store.update(d => { for (const t of Object.values(d.course.g9.tests)) t.at -= 2 * 86400000 }); draw()"); wait(120)
    pg.click('[data-pu-testout="4"]'); wait(400); sit(lambda i: True)
    check("You've tested out of Unit 4" in view(), 'a pass counts the unit as done')
    check(ev("Object.values(PU.store.get().exams).length") == 0, 'a unit test is not mistaken for a term exam')
    ev("navigate('year')"); wait(120)
    check('Tested out' in pg.inner_text('[data-pu-udet="4"] > summary') and 'unit' in ev("PU.store.get().study.badges"), 'the map marks it and the milestone badge is earned')
    ev("for (const w of [6, 7, 8]) for (let d = 1; d <= 5; d++) state.done['g9:' + w + ':' + d] = true; persist(); navigate('home')"); wait(150)
    check('is week 14, day 1' in pg.inner_text('.pu-classdone'), 'the next class passes over the unit, from week 8 to week 14')

    # ---------- 6. Open weeks ----------
    ev("jump(16, 1)"); wait(150)
    t = view()
    check(pg.locator('#view-class .day').count() == 5 and 'Catch up' in t and 'Week 14, day 1' in t, 'an open week has five planned days, the first listing unfinished classes')
    pg.click('#view-class [data-mark]'); wait(150)
    check(ev("state.done['g9:16:1']") is True and 'Day done' in view(), 'its days can be marked done')
    for d, w in [(2, 'weak'), (3, 'sets'), (4, 'extras'), (5, 'look')]:
        ev(f"jump(16, {d})"); wait(120)
        check(pg.locator({'weak': '.pu-weak, [data-nav="exams"]', 'sets': '[data-pu-set]', 'extras': '#view-class [data-jump="205:1"]', 'look': '#puLook'}[w]).count() > 0, f'day {d} of the open week has its task ({w})')
    pg.fill('#puLook', 'I could teach circular motion.'); pg.click('#view-class [data-mark]'); wait(120)
    check(ev("state.notes['g9:16:5']") == 'I could teach circular motion.', 'marking the look-back day done saves what was written')
    ev("for (const w of [14, 15]) for (let d = 1; d <= 5; d++) state.done['g9:' + w + ':' + d] = true; persist(); jump(16, 2)"); wait(100)
    pg.click('[data-pu-skipweek="16"]'); wait(120); ev("navigate('home')"); wait(120)
    check('is week 17, day 1' in pg.inner_text('.pu-classdone'), 'passing over an open week moves the next class on')
    ev("jump(35, 1)"); wait(120); pg.click('[data-pu-capstone="report"]'); wait(150)
    check(ev("state.view") == 'capstone' and 'Write the report' in view(), "a capstone day opens that step of the capstone")

    # ---------- 7. The capstone (J6) ----------
    pg.click('.pu-capsteps [data-cap-step="plan"]'); wait(100); pg.click('[data-cap-idea="0"]'); wait(100)
    check(pg.input_value('[data-cap="plan:question"]').startswith('How does the height') and pg.input_value('[data-cap="names:change"]') == 'Drop height', 'an idea fills in the question and the variables')
    for f in ['why', 'keep', 'range', 'method', 'safety']: pg.fill(f'[data-cap="plan:{f}"]', 'The same ball and the same floor each time.')
    pg.click('.pu-capsteps [data-cap-step="data"]'); wait(100); pg.click('[data-cap-open]'); wait(200)
    check(ev("state.view") == 'labs' and 'Drop height' in ev("PU.store.get().notebook.datasets['capstone-g9'].columns[0].name"), 'its table opens in the data notebook with the right columns')
    ev("PU.store.update(d => { d.notebook.datasets['capstone-g9'].rows = [[0.4, 0.29], [0.8, 0.6], [1.2, 0.88], [1.6, 1.19], [2.0, 1.49]].map(r => r.map(String)) }); draw()"); wait(120)
    pg.click('#view-labs [data-pu-capstone]'); wait(150)
    check('5 complete rows' in view() and pg.locator('#view-capstone svg.pu-plot').count() > 0, 'back in the capstone, the graph is there')
    pg.click('.pu-capsteps [data-cap-step="report"]'); wait(100)
    for f in ['did', 'found', 'conclusion', 'evaluation']: pg.fill(f'[data-cap="report:{f}"]', 'The bounce height was about three quarters of the drop height every time, so the graph is a straight line through the origin.')
    pg.click('.pu-capsteps [data-cap-step="mark"]'); wait(100)
    for r in ['plan', 'data', 'graph', 'conclusion', 'evaluation', 'viva']: pg.check(f'[data-cap-mark="self:{r}"][value="2"]'); wait(40)
    check('Your mark: 12 of 18' in view() and 'Secure' in view(), 'the rubric adds up the marks')
    check(pg.locator('[data-cap-finish]').count() == 0, 'it cannot be finished before the viva')
    pg.click('.pu-capsteps [data-cap-step="viva"]'); wait(120)
    for i in range(3): pg.check(f'[data-cap-aloud="{i}"]'); wait(50)
    pg.click('[data-cap-finish]'); wait(200)
    check('Capstone finished' in view() and 'capstone' in ev("PU.store.get().study.badges"), 'with every part done it can be finished, and earns its badge')

    # ---------- 8. The parent summary (J7) ----------
    ev("PU.store.update(d => { const k = Object.keys(d.study.log)[0], t = new Date(), pad = n => String(n).padStart(2, '0'); d.study.log[`${t.getFullYear()}-${pad(t.getMonth() + 1)}-${pad(t.getDate())}`] = { other: { physics: 5400 } }; }); setLearnerWho('Aarav', ''); navigate('parents')"); wait(200)
    t = view()
    check("Aarav's week" in t and '1 h 30 min' in t and 'Ask this week' in t and 'Listen for' in t, 'the week shows time studied and one thing to ask')
    pg.click('[data-pw-share], [data-pw-copy]'); wait(200)
    text = ev("navigator.clipboard.readText()")
    check("Aarav's physics week" in text and 'Time: 1 h 30 min' in text and 'Ask this week' in text and '<' not in text, 'the summary copies as plain text')
    pg.click('[data-pw="1"]'); wait(120)
    check('This week' not in pg.inner_text('.pu-weeknav') and '0 min' in view(), 'earlier weeks can be opened')

    # ---------- 9. Board tags on questions ----------
    ev("jump(4, 1)"); wait(200)
    tags = ev("[...document.querySelectorAll('#view-class [data-pu-prob] .pu-boards')].map(x => x.textContent)")
    check(len(tags) >= 5 and all('IGCSE 1.2' in x for x in tags), 'each practice question shows its CBSE, ICSE and IGCSE place')
    miss = ev("""() => { const out = []; for (let w = 1; w <= 224; w++) { const p = PU.pack('g9', w); if (!p) continue; for (const q of [...p.problems, ...p.exit]) { const t = q.type === 'multi' ? q.parts[0].topic || q.topic : q.topic; if (!PU.content().boards.topics[t]) out.push(q.id); } } return out; }""")
    check(miss == [], f'every question of every week has a topic with board tags {miss[:3]}')

    # ---------- 10. Everything survives a reload ----------
    ev("PU.store.flush()"); wait(300); pg.reload(); wait(1200)
    got = ev("(() => { const d = PU.store.get(); return { b: Object.keys(d.study.badges).length, c: !!d.capstone.g9.doneAt, t: Object.values(d.course.g9.tests).some(x => x.passedAt), s: d.course.g9.start }; })()")
    check(got['b'] >= 4 and got['c'] and got['t'] and got['s'] == 6, f'badges, capstone, unit test and start week are still there after a reload {got}')
    check(ev("state.view") == 'home' and pg.locator('[data-ll-subj]').count() == 2, 'the app opens on the Today page')
    # A backup carries all of it.
    check(ev("(() => { const d = PU.store.exportData(); return !!(d.study && d.course.g9 && d.capstone.g9); })()"), 'a backup includes it all')
    ctx.close()

    # ---------- 11. Study time (J5): only while learning ----------
    ctx = b.new_context(viewport={'width': 1280, 'height': 900}); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.clock.install(); pg.goto(APP); pg.clock.run_for(1500); pg.click('[data-pl-close]'); pg.evaluate("setYear('g9')")
    mins = lambda: pg.evaluate("Object.values(PU.store.get().study.log).flatMap(d => Object.values(d)).reduce((n, x) => n + (x.physics || 0), 0)")
    pg.evaluate("navigate('settings')"); pg.mouse.move(300, 300); pg.clock.run_for(120000)
    check(mins() == 0, 'time in Settings does not count')
    pg.evaluate("jump(1, 1)"); pg.mouse.move(400, 400); pg.clock.run_for(125000); a = mins()
    check(100 <= a <= 125, f'two minutes in a class count as {a} seconds')
    pg.clock.run_for(600000); c = mins()
    check(c <= 200, f'ten idle minutes add almost nothing ({c} seconds in all)')
    ctx.close()

    # ---------- 12. Phones: nothing wider than the screen ----------
    ctx = b.new_context(viewport={'width': 360, 'height': 780}, has_touch=True, is_mobile=True); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(APP); wait2 = pg.wait_for_timeout; wait2(800); pg.click('[data-pl-close]'); pg.evaluate("setYear('g9')")
    wide = []
    for name, js in [('today', "navigate('home')"), ('map', "PU.mapOpen={g9:true};navigate('year')"), ('unit', "PU.unit=7;navigate('unit')"), ('badges', "navigate('badges')"), ('parents', "navigate('parents')"), ('capstone', "navigate('capstone')"), ('capstone marks', "document.querySelector('[data-cap-step=mark]').click()"), ('exams', "navigate('exams')"), ('open week', "jump(27,4)"), ('class', "jump(5,1)")]:
        pg.evaluate(js); wait2(200)
        w = pg.evaluate("document.documentElement.scrollWidth")
        if w > 362: wide.append((name, w))
    check(not wide, f'every new page fits a 360 px phone {wide}')
    pg.evaluate("navigate('home')"); wait2(150)
    y = pg.evaluate("document.querySelector('.pu-start').getBoundingClientRect().bottom")
    check(y < 640, f'Start is on the first screen of a phone (at {round(y)} px)')
    bar = pg.evaluate("(() => { const n = document.querySelector('#nav').getBoundingClientRect(), b = [...document.querySelectorAll('#nav button')].map(x => x.getBoundingClientRect()); return { low: innerHeight - n.bottom < 20, all: b.length === 6 && b.every(r => r.left >= 0 && r.right <= innerWidth && r.height >= 44 && r.width >= 44) }; })()")
    pg.click('#nav [data-nav="grades"]'); wait2(300)
    check(bar['low'] and bar['all'] and pg.evaluate("state.view") == 'grades', f'the six sections are in reach at the bottom of a phone {bar}')
    ctx.close(); b.close()

check(not errs, f'no page errors {errs[:3]}')
print(f'{len(fails)} failed' if fails else 'All passed')
sys.exit(1 if fails else 0)
