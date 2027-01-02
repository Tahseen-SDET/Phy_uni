# The board switch and the optional lessons (Phase 7): the path follows the board, progress stays with its weeks, a parent
# can change the order, and one list holds every lesson that is not on the path, with labels that say which class teaches it
# on each board (content/syllabus.json). Everything is written now, so the pages for a week that is still being written are
# tested by taking some lessons away in the test page (WITHOUT).
# Usage: python3 e2e/boards.py dist/LampLite.html
import sys, pathlib, json
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
fails = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)

DONE = "ws => { for (const w of ws) for (let d = 1; d <= 5; d++) state.done['g9:' + w + ':' + d] = true; persist(); }"
WITHOUT = """codes => { const c = PU.content(); window.__all = window.__all || c.weekIndex; window.__packs = window.__packs || { ...c.weeks }; const out = new Set(PU.path.additional('g9').filter(a => codes.includes(a.code)).map(a => a.week)), gone = e => e.year === 'g9' && out.has(e.week);
  c.weekIndex = window.__all.filter(e => !gone(e)); for (const [k, p] of Object.entries(window.__packs)) if (gone(p)) delete c.weeks[k]; else c.weeks[k] = p; }"""
ORDER = "() => Array.from({ length: 36 }, (_, i) => PU.path.label('g9', PU.path.at('g9', i + 1)).replace(/^Week \\d+( · )?/, '') || 'O')"
with sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    def fresh(**k):
        ctx = b.new_context(**({'viewport': {'width': 1280, 'height': 900}} | k)); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('console', lambda m: errs.append(m.text[:200]) if m.type == 'error' else None); pg.on('dialog', lambda d: d.accept())
        pg.goto(APP); pg.wait_for_timeout(800); return ctx, pg
    ctx, pg = fresh(); ev = pg.evaluate; wait = pg.wait_for_timeout
    view = lambda: pg.inner_text('.view.active')
    board = lambda x: (ev("b => { navigate('board'); document.querySelector(`input[name=puBoard][value=${b}]`).click(); }", x), wait(150))

    # ---------- 1. Choosing a board ----------
    pg.select_option('#puYearPick', 'g8'); wait(50); check(pg.locator('.pu-modal [data-pu-board]').count() == 0, 'years with one path do not ask for a board')
    pg.select_option('#puYearPick', 'g9'); wait(50)
    check(pg.locator('.pu-modal [data-pu-board] option').count() == 3, 'the welcome asks which board, for Grade 9')
    pg.select_option('.pu-modal [data-pu-board]', 'igcse'); wait(80)
    check(pg.locator('#puWeekPick option').count() == 9 and 'Momentum' in pg.inner_text('#puWeekPick'), "the places to start from are that board's units")
    pg.click('[data-pl-pick]'); wait(200)
    check(ev("PU.store.get().settings.board") == 'igcse' and 'Week 1 · T1' in view(), 'the choice is saved and the year begins at week 1')
    ev("navigate('home')"); board('cbse')
    check(ev(ORDER)[:12] == ['T1', 'A1', 'C1', 'C2', 'C3', 'T2', 'A2', 'C4', 'C5', 'C6', 'A3', 'C7'], 'the CBSE path is the main path, as before')

    # ---------- 2. Progress stays with its weeks ----------
    ev(DONE, [1, 2, 3, 4]); ev("navigate('home')"); wait(120)
    check('Week 5 · C3' in view(), 'on the CBSE path the next class is week 5, C3')
    board('igcse')
    check(ev("[1,2,3,4].every(w => state.done['g9:' + w + ':5'])") and '20 of 180 classes done' in view(), 'after the switch the same classes are done, and all 180 are written')
    ev("navigate('home')"); wait(120)
    check('Week 3 · T2' in view() and '510' in pg.inner_text('#progressTop'), 'the next class is the first one left on the new path: week 3, T2')
    igcse = ev(ORDER); check(igcse[11:13] == ['X5', 'X6'] and igcse[27:33] == ['X7', 'X8', 'X9', 'X10', 'X11', 'X12'] and igcse[35] == 'O', f'the IGCSE path has the plan\'s order {igcse}')
    ev("jump(PU.path.at('g9', 9), 1)"); wait(150)
    check('TERM 1 · WEEK 9 / 36 · UNIT 3 · C6' in view() and pg.inner_text('.pu-tagrow .pu-board >> nth=0') == 'IGCSE 1.5.1', "a class shows its place on the path, and the learner's own board first")
    ev("PU.store.update(d => { d.hooks[PU.pack('g9', 21).id] = { text: 'x', at: 1 }; d.hooks[PU.pack('g9', 22).id] = { text: 'x', at: 1 }; }); jump(21, 1)"); wait(150)
    check('part of your course' in view() and pg.locator('.pu-additional[open]').count() == 1, "a section that the learner's board asks for is open and says so")
    ev("jump(22, 1)"); wait(150); check(pg.locator('.pu-additional').count() == 1 and pg.locator('.pu-additional[open]').count() == 0, 'one for another board stays folded and optional')
    ev("jump(PU.path.at('g9', 9), 1)"); wait(120)
    want = ev("prettyDate(dateSequence()[8 * 5])"); check(want in pg.inner_text('#view-class .day >> nth=0'), 'its dates follow the path too')

    # ---------- 3. Weeks still being written ----------
    ev("navigate('year')"); wait(150); check('being written' not in view(), 'no week of the IGCSE path is still being written')
    def without(*codes): ev(WITHOUT, list(codes)); ev("PU.store.update(d => { d.settings.board = 'cbse' }); PU.path.at('g9', 1)"); return lambda x: board(x)   # another board in between, so that the path is worked out anew
    without('X13', 'X14')('igcse'); ev("navigate('home')"); wait(120); check('500' in pg.inner_text('#progressTop'), 'two unwritten weeks: 170 physics classes, 160 of chemistry and 170 of biology')
    ev("jump(PU.path.at('g9', 20), 5)"); wait(120); ev("moveDay(1)"); wait(150)
    check(ev("PU.path.pos('g9', state.week)") == 22 and '· C11 ·' in view(), 'moving on passes over X13, which is being written, to C11')
    ev("jump(213, 1)"); wait(120); t = view()
    check('This week is being written' in t and 'passes over it' in t and 'WEEK 21 / 36' in t, 'a week being written says so, and keeps its place')
    ev("jump(PU.path.at('g9', 27), 5)"); wait(120); ev("moveDay(1)"); wait(150); t = view()
    check(ev('state.week') == 207 and 'IGCSE 2.1' in pg.inner_text('.pu-tagrow') and 'WEEK 28 / 36' in t, 'the heat units follow, with their own lessons')
    ev("navigate('year')"); wait(150); t = view()
    check('2 are still being written' in t and 'C12' in pg.inner_text('#puOptional') and 'X13' not in pg.inner_text('#puOptional'), 'the course map counts them, and lists the lessons off the path')

    # ---------- 4. Exams, unit sets and tests follow the path ----------
    ev("PU.store.update(d => { d.exams = {}; }); navigate('exams')"); wait(200)
    pg.click('[data-ex-start="1"]'); wait(200)
    packs = ev("[...new Set([...document.querySelectorAll('#view-exams [data-pu-prob]')].map(x => x.dataset.puProb.split(':')[1].replace(/-[pesuya]\\d+[a-d]?$/, '')))]")
    ok = ev("Array.from({ length: 9 }, (_, i) => PU.pack('g9', PU.path.at('g9', i + 1)).id)")
    check(len(packs) >= 5 and set(packs) <= set(ok), f'the Term 1 exam asks only about weeks 1 to 9 of the path {packs}')
    pg.click('[data-ex-abandon]'); wait(100)
    ev("PU.unit = 3; navigate('unit')"); wait(120); pg.click('[data-pu-testout="3"]'); wait(300)
    topics = ev("[...document.querySelectorAll('#view-exams [data-pu-prob]')].map(x => PU.problems.instance(x.dataset.puProb).problem.topic)")
    check(len(topics) >= 5 and 'kin.relative' not in topics, f'a unit test leaves out topics that the path does not teach {topics}')
    pg.click('[data-ex-abandon]'); wait(100)
    ev("PU.unit = 4; navigate('unit')"); wait(150); t = view()
    check('Why does an airbag save you' in t and 'Momentum and impulse' in t and 'week 9' in t, "the board's own unit has its page")
    ev("PU.unit = 6; navigate('unit')"); wait(120)
    check(pg.locator('[data-pu-testout]').count() == 0, 'a unit that is only part written cannot be tested out of')
    without()('igcse'); ev("PU.unit = 6; navigate('unit')"); wait(120); check(pg.locator('[data-pu-testout]').count() == 1, 'the same unit, all written, can')
    ev("PU.unit = 8; navigate('unit')"); wait(120); pg.click('[data-pu-testout="8"]'); wait(300)
    topics = ev("[...document.querySelectorAll('#view-exams [data-pu-prob]')].map(x => PU.problems.instance(x.dataset.puProb).problem.topic)")
    check(len(topics) >= 5 and all(x.startswith('th.') for x in topics), f'the heat unit, now written, has its own test {topics}'); pg.click('[data-ex-abandon]'); wait(100)

    # ---------- 5. A parent changes the order ----------
    ev("navigate('board')"); wait(120); pg.click('[data-pb="edit"]'); wait(150)
    check(pg.locator('.pu-orow').count() == 36 and pg.locator('.pu-orow.warn').count() == 0, 'the editor lists 36 weeks, and warns about none of them')
    for _ in range(4): pg.click('[data-code="C6"] [data-pb="down"]'); wait(60)   # one press takes it over the edge into the next unit
    check(ev("PU.path.pos('g9', 10)") == 12 and pg.locator('[data-code="X5"].warn').count() == 1 and 'C6' in pg.inner_text('[data-code="X5"] .pu-orderwarn'), 'a week that now comes before what it needs is marked')
    check(ev("document.activeElement.dataset.arg") == 'C6', 'the keyboard stays on the week that moved')
    pg.click('[data-code="X14"] [data-pb="out"]'); wait(80); pg.click('.pu-off [data-arg="C14"]'); wait(80)
    check(ev(ORDER)[22] == 'C14' and pg.locator('.pu-off [data-arg="X14"]').count() == 1, 'a week can be taken out and another put in')
    pg.click('[data-pb="done"]'); wait(100)
    ev("PU.store.flush()"); wait(300); saved = ev(ORDER); pg.reload(); wait(1200)
    check(ev(ORDER) == saved and ev("JSON.parse(localStorage.getItem('pu-academy-v2')).path.board") == 'igcse', 'the order is still there after a reload')
    check(ev("!!PU.store.exportData().course.g9.orders.igcse"), 'a backup includes it')
    ev("navigate('board')"); wait(120); pg.click('[data-pb="edit"]'); wait(100); pg.click('[data-pb="reset"]'); wait(120)
    check(ev(ORDER) == igcse, 'one tap brings back the usual order')

    ev("document.querySelector('[data-code=C6] [data-pb=down]').click(); PU.store.update(d => { d.attempts.push({ id: 'z', pid: 'g9-w01-p1', topic: 'kin.speed', at: 1 }); }); PU.store.resetData()"); wait(200)
    check(ev("PU.store.get().attempts.length") == 0 and ev("PU.path.pos('g9', 10)") == 10 and ev("PU.store.get().settings.board") == 'igcse', 'resetting the answers keeps the board and its order')
    pg.click('[data-pb="reset"]'); wait(100)

    # ---------- 6. Every week of each path opens ----------
    for bid in ('icse', 'igcse'):
        board(bid)
        bad = ev("""() => { const out = [], look = n => { const t = document.querySelector('.view.active').innerText; if (/undefined|NaN|\\[object|null/.test(t) || t.length < 200) out.push(n); };
          for (let i = 1; i <= 36; i++) { const w = PU.path.at('g9', i); for (const d of [1, 5]) { jump(w, d); look(`${i}:${d}`); } state.view = 'book'; draw(); look('book ' + i); }
          for (let n = 1; n <= 9; n++) { PU.unit = n; navigate('unit'); look('unit ' + n); }
          for (const v of ['home', 'year', 'exams', 'parents', 'transcript', 'grades', 'board', 'atlas', 'settings']) { navigate(v); look(v); } return out; }""")
        check(bad == [], f'all 36 weeks, 9 unit pages and the main pages open on the {bid.upper()} path {bad[:5]}')
    board('icse'); icse = ev(ORDER)
    check([x for x in icse if x[0] == 'X'] == ['X5', 'X1', 'X2', 'X4', 'X8', 'X9', 'X12', 'X17', 'X18', 'X15', 'X19', 'X20', 'X21', 'X22'] and icse.count('O') == 7, f'the ICSE path follows the 2028 syllabus: momentum is in, atmospheric pressure is out, 7 weeks are open {icse}')
    t = (ev("navigate('year')"), wait(150), view())[2]; check('being written' not in t, 'no week of the ICSE path is still being written')
    ev("jump(PU.path.at('g9', 14), 1)"); wait(150); t = view(); check('X1' in t and 'WEEK 14 / 36' in t and 'ICSE 9 Fluids' in pg.inner_text('.pu-tagrow'), 'X1 is week 14 of the ICSE path')
    without('X19', 'X20')('icse'); t = (ev("navigate('year')"), wait(150), view())[2]; check('2 are still being written' in t, 'with two lessons taken away, the ICSE map counts them')
    ev("jump(PU.path.at('g9', 27), 5)"); wait(120); ev("moveDay(1)"); wait(150); check(ev('state.week') == 221, 'and moving on passes over them')
    without()('icse')
    ev(DONE, [117]); ev("navigate('home')"); ev(DONE, [1, 2, 6, 3, 4, 5, 9, 10, 205, 12, 13, 14, 16]); ev("navigate('home')"); wait(150)
    check('· X2' in view(), 'a learner who had finished the old lesson on density goes on to X2')
    ev("[1,2,3,4,5].forEach(d => delete state.done['g9:117:' + d]); [1,2,6,3,4,5,9,10,205,12,13,14,16].forEach(w => { if (w > 4) for (let d = 1; d <= 5; d++) delete state.done['g9:' + w + ':' + d]; }); persist()")
    ev("jump(PU.path.at('g9', 27), 5)"); wait(120); check('Term 3 exam' in view(), 'an open week at the end of a term plans that term\'s exam')
    ev("jump(PU.path.at('g9', 13), 3)"); wait(120); check('Unit 3' in view() and pg.locator('[data-pu-set]').count() == 3 and 'Weeks 14 and 15' not in view(), 'an open week offers the sets of the units before it, without the CBSE revision picture')

    # ---------- 7. The optional lessons ----------
    board('cbse'); ev("PU.unit = 4; navigate('unit')"); wait(120)
    check(pg.locator('.pu-further [data-jump^="205:"]').count() == 1 and pg.locator('.pu-further .pu-opt').count() == 2, 'the page of Unit 4 offers X5 and X6 as optional')
    n = ev("PU.path.count('g9').done"); ev(DONE, [10]); ev("jump(10, 5)"); wait(150)
    check('Want to go further? X5' in view(), 'finishing C6 offers momentum'); pg.click('.pu-offer [data-jump="205:1"]'); wait(150)
    check('OPTIONAL LESSON · X5' in view() and 'optional, not on your path' in view() and pg.inner_text('.pu-tagrow .pu-chip.own') == 'CBSE · Class 11', 'X5 opens, marked as optional, with the class that teaches it')
    ev(DONE, [205]); ev("jump(205, 5)"); wait(150); t = view()
    check('Want to go further? X6' in t and 'Back to your path: week 5' in t, 'finishing X5 offers X6, and the way back')
    check(ev("PU.path.count('g9').done") == n + 5 and '/ 180' in pg.inner_text('#progressTop'), 'optional classes do not count towards the 180')
    ev("jump(16, 4)"); wait(120); check(pg.locator('#view-class [data-jump="205:1"]').count() == 1, 'the first open week offers them too')
    ev(DONE, [14]); ev("jump(14, 5)"); wait(150); check('Want to go further? X1' in view(), 'finishing A4 offers density')
    ev("PU.unit = 5; navigate('unit')"); wait(120); check(pg.locator('.pu-further .pu-opt').count() == 6, 'its unit page offers the four fluids lessons and the two on space')
    ev(DONE, [30]); ev("jump(30, 5)"); wait(150); t = view(); check('Want to go further? X7' in t and 'Or X16' in t and pg.locator('.pu-offer [data-jump]').count() == 2, 'finishing C16 offers the first heat unit, and the spectrum')
    ev(DONE, [207]); ev("jump(30, 1); jump(30, 5)"); wait(150); check('Want to go further? X16' in view(), 'a unit that is finished is not offered again')
    code = {c: ev(f"[...Array(36)].map((_, i) => i + 1).find(w => PU.path.label('g9', w).endsWith('· {c}'))") for c in ('C10', 'C13', 'C15', 'A5')}
    for c, x in [('C10', 'X13'), ('C13', 'X15'), ('C15', 'X17'), ('A5', 'X23')]:
        ev(DONE, [code[c]]); ev(f"jump({code[c]}, 5)"); wait(150); check(f'Want to go further? {x}' in view(), f'finishing {c} offers {x}')
    def lessons(sel): return ev("s => [...new Set([...document.querySelectorAll(s + ' [data-jump]')].map(x => +x.dataset.jump.split(':')[0]))].sort((a, b) => a - b)", sel)
    HIGH = [116, 119, 120, 121, 124, 128, 129, 132]
    for bid, n in [('igcse', 19), ('icse', 25), ('cbse', 24)]:
        board(bid); ev("navigate('year')"); wait(150); off = ev("PU.content().weekIndex.filter(e => e.year === 'g9' && !(e.week > 100 && e.week < 200) && !PU.path.pos('g9', e.week)).map(e => e.week).sort((a, b) => a - b)"); t = view()
        check(len(off) == n and lessons('#puOptional') == off, f'the Optional lessons list on the {bid.upper()} map holds all {n} lessons that are off its path {lessons("#puOptional")}')
        check(lessons('#puHigher') == HIGH, f'the 8 lessons for higher classes have their own list ({bid.upper()})')
        check(ev("b => [...document.querySelectorAll('.pu-chips')].every(c => c.children.length === 3 && c.firstElementChild.dataset.puChip === b && c.firstElementChild.classList.contains('own') && c.querySelectorAll('.own').length === 1)", bid), 'each has three labels, with the learner\'s own board first')
        check(not any(x in t for x in ('Extra week', 'Off your path', 'Additional unit', 'Go further')), 'the old names are gone from the map')
    c = pg.locator('#puOptional .pu-opt', has=pg.locator('[data-jump^="203:"]')); check([x.strip() for x in c.locator('.pu-chip').all_inner_texts()] == ['CBSE · Class 8, basics', 'ICSE · Class 8, basics', 'IGCSE · Stage 8, basics'], 'X3 says that only earlier classes have its basics')
    c = pg.locator('#puOptional .pu-opt', has=pg.locator('[data-jump^="218:"]')); c.locator('[data-pu-chip=cbse]').click(); more = c.locator('.pu-chipmore')
    check('Class 10: Light: Reflection and Refraction' in more.inner_text() and c.locator('[aria-expanded=true]').count() == 1 and ev('state.view') == 'year', 'a tap on a label shows the chapter, without opening the lesson')
    c.locator('[data-pu-chip=igcse]').click(); check('IGCSE syllabus does not have this lesson' in more.inner_text() and c.locator('.pu-chip.none').count() == 1, 'and says when a board leaves the lesson out')
    c.locator('[data-pu-chip=igcse]').click(); check(more.inner_text() == '' and c.locator('[aria-expanded=true]').count() == 0, 'a second tap closes it')
    for old, new in [(114, 14), (117, 201), (118, 202), (125, 208), (126, 210), (127, 209), (130, 219), (131, 220)]:
        ev(f"jump({old}, 3)"); wait(120); check(ev('state.week') == new and 'undefined' not in view(), f'a link to the deleted lesson {old} opens the newer one, week {new}')
    ev("jump(32, 2)"); wait(150); check(pg.locator('#view-class [data-jump="207:1"]').count() == 1 and pg.locator('#view-class [data-jump="212:1"]').count() == 1, 'the open week about heat offers the six heat units')
    ev("jump(32, 3)"); wait(150); check(all(pg.locator(f'#view-class [data-jump="{n}:1"]').count() == 1 for n in range(215, 223)), 'its next day offers waves, light, electricity and magnetism')
    ev("jump(27, 3)"); wait(150); check(all(pg.locator(f'#view-class [data-jump="{n}:1"]').count() == 1 for n in (203, 204, 213, 214)), 'the open week before it offers the energy units')
    ev("jump(16, 4)"); wait(150); check(pg.locator('#view-class [data-jump="223:1"]').count() == 1, 'and the first one the units on space')
    ev("state.done['g9:118:1'] = state.done['g9:118:2'] = true; jump(202, 1)"); wait(150); check('You did 2 of 5 days of the older lesson “Pascal\'s and Archimedes\' laws”' in view(), 'work on a deleted lesson is still in the record, and its newer lesson says so')
    for v in ('parents', 'transcript', 'grades', 'home', 'year', 'exams'): ev("v => navigate(v)", v); wait(80); check(not any(x in view() for x in ('undefined', '[object', 'NaN')), f'the {v} page copes with work on a deleted lesson')
    board('igcse'); check(ev("PU.path.pos('g9', 205)") == 12 and ev("[1,2,3,4,5].every(d => state.done['g9:205:' + d])"), 'and on the IGCSE path the same finished week is week 12')
    ev("PU.store.flush(); state.week = 14; state.day = 4; persist(); localStorage.setItem('pu-academy-v2', localStorage.getItem('pu-academy-v2').replace(/\"week\":14\\b/, '\"week\":117'))"); wait(300); pg.reload(); wait(1200)
    check(ev('state.week') == 201 and ev('state.day') == 1 and ev("!!state.done['g9:118:2']"), 'a place saved on a deleted lesson opens the newer one, and the finished days are kept')
    ctx.close()

    # ---------- 8. Chemistry and biology have the same three boards, with paths of their own length ----------
    ROWS = [dict(y='chem-g9', name='chemistry', page=['27 taught weeks and 4 open. All written.', '28 taught weeks and 4 open. All written.', '20 taught weeks and 4 open'], off=(10, 9), units=(9, 9), lasts=('Mixed practice: the later units', 'mixtures and the atom'), swap=('C3', 'C4', 3), nxt=(4, 4), own=24, rows=32,
              want={'icse': 'T1 C1 C2 C5 C6 C7 C8 O C10 C11 C12 C13 X2 X3 X4 O X8 X9 X5 X6 X7 X11 X13 X12 X14 X15 X16 X17 T2 O O'.split(), 'igcse': 'T1 C1 C2 C3 A1 C6 C7 C8 C10 C11 A5 X10 C12 C13 X1 O X2 X3 X4 X5 X8 X9 X13 O X11 X17 X7 X15 X16 T2 O O'.split()}),
            dict(y='bio-g9', name='biology', page=['27 taught weeks and 4 open. All written.', '30 taught weeks and 4 open. All written.', '26 taught weeks and 4 open'], off=(11, 8), units=(7, 7), lasts=('Mixed practice: the later units', 'tissues and movement'), swap=('C15', 'C5', 3), nxt=(4, 3), own=30, rows=34,
              want={'icse': 'C1 T1 C2 C5 C6 C7 C8 C10 C11 X1 X2 C14 C15 C17 C18 O X3 C20 X4 X5 X6 X7 X8 O X9 X10 X11 X12 T2 O O'.split(), 'igcse': 'C1 T1 C14 C15 C17 C18 C2 C3 C4 X4 X7 X5 X6 X8 X2 O X10 X11 X12 C9 C10 C11 X1 C16 O C12 C13 C19 C20 A3 A4 T2 O O'.split()})]
    for S in ROWS:
        ctx, pg = fresh(); ev = lambda js, *a: pg.evaluate(js.replace('YEAR', S['y']), *a); wait = pg.wait_for_timeout; pg.click('[data-pl-close]'); ev("setYear('YEAR', true)"); wait(300)
        CH = "() => PU.path.of('YEAR').units.flatMap(u => u.weeks.map(x => x.slot && x.slot.code || 'O'))"
        ev("navigate('board')"); wait(150); t = view(); check(all(x in t for x in S['page']) and 'counts for physics, chemistry and biology' in t, f"the board page shows what each {S['name']} path holds, and says that the choice counts for all three subjects")
        WANT = S['want']
        for bid in ('icse', 'igcse'):
            board(bid); ev("navigate('year')"); wait(200); t = view(); check('You started at week' not in t and 'Next class: week 1, day 1' in t, f'a learner who chose no starting week starts at the first week of the {bid.upper()} path')
        ev("PU.store.update(d => { d.settings.board = 'cbse' })"); ev("for (const w of [1, 2, 3]) for (let d = 1; d <= 5; d++) state.done['YEAR:' + w + ':' + d] = true; persist()")
        for bid, off, nxt in zip(('icse', 'igcse'), S['off'], S['nxt']):
            board(bid); got = ev(CH); n = len(WANT[bid]); check(got == WANT[bid], f'the {bid.upper()} path of {S["name"]} has the plan\'s order ({len(got)} weeks)')
            ev("navigate('home')"); wait(150); ev("navigate('year')"); wait(200); t = view(); check(f'{off} lessons that are not on your {bid.upper()} path' in t and f'{n} weeks' in t and 'being written' not in t, f'its course map has {n} weeks and lists {off} optional lessons')
            check('You started at week' not in t and f'Next class: week {nxt}, day 1' in t, f'finished weeks count here too, so the next class is in week {nxt}')
            T = ev("PU.path.terms('YEAR')"); check(len(T) == 4 and T[3][1] == n, f'four terms {T}')
            opens = [i + 1 for i, c in enumerate(got) if c == 'O']; plans = []
            for w in opens:
                ev("w => jump(PU.path.at('YEAR', w), 1)", w); wait(120); plans.append(view())
            due = [[t[1] for t in T].index(w) + 1 if w in [t[1] for t in T] else 0 for w in opens[:2]]
            for p, k, w in zip(plans, due, opens): check(f'Term {k} exam' in p if k else 'before the Term' in p, f'open week {w} ends Term {k}, so its plan has the exam')
            check(S['lasts'][0] in plans[2] and 'Year-end final' in plans[3] and 'Term 4 exam' in plans[3] and S['lasts'][1] not in plans[2], 'the last two open weeks revise the units of this path, and end with the exams')
            ev("jump(PU.path.at('YEAR', 8), 1)"); wait(120); check(f'WEEK 8 / {n}' in view().upper(), 'a class shows its place on the path')
            ev("PU.store.update(d => { d.exams = {}; }); navigate('exams')"); wait(200); pg.click('[data-ex-start="1"]'); wait(300)
            packs = ev("[...new Set([...document.querySelectorAll('#view-exams [data-pu-prob]')].map(x => x.dataset.puProb.split(':')[1].replace(/-[pesuya]\\d+[a-d]?$/, '')))]"); ok = ev("t => Array.from({ length: t }, (_, i) => PU.pack('YEAR', PU.path.at('YEAR', i + 1))).filter(Boolean).map(p => p.id)", T[0][1])
            check(len(packs) >= 5 and set(packs) <= set(ok), f'the Term 1 exam asks only about its own weeks {packs}'); pg.click('[data-ex-abandon]'); wait(100)
            units = ev("PU.path.of('YEAR').units.length"); bad = ev("""([n, units]) => { const out = [], look = k => { const t = document.querySelector('.view.active').innerText; if (/undefined|\\bNaN\\b|\\[object|null/.test(t) || t.length < 200) out.push(k); };
              for (let i = 1; i <= n; i++) { const w = PU.path.at('YEAR', i); for (const d of [1, 5]) { jump(w, d); look(`${i}:${d}`); } state.view = 'book'; draw(); look('book ' + i); }
              for (let k = 1; k <= units; k++) { PU.unit = k; navigate('unit'); look('unit ' + k); }
              for (const v of ['home', 'year', 'exams', 'parents', 'transcript', 'grades', 'board', 'atlas', 'settings']) { navigate(v); look(v); } return out; }""", [n, units])
            check(units in S['units'] and bad == [], f'all {n} weeks, {units} unit pages and the main pages open on this path {bad[:5]}')
            sets = ev("PU.path.of('YEAR').units.map(u => { PU.unit = u.number; navigate('unit'); return document.querySelectorAll('#view-unit [data-pu-testout], .view.active [data-pu-testout]').length; })"); check(sum(1 for x in sets if x) >= units - 1, f'every unit with lessons of its own can be tested out of {sets}')
        ev("navigate('board')"); wait(120); pg.click('[data-pb="edit"]'); wait(150); check(pg.locator('.pu-orow').count() == S['rows'] and pg.locator('.pu-orow.warn').count() == 0 and pg.locator(f".pu-orow >> nth={S['rows'] - 1}").locator('[data-pb="down"]').is_disabled(), f"the editor lists the {S['rows']} weeks, warns about none, and the last one cannot go later")
        out, into, at = S['swap']; pg.click(f'[data-code="{out}"] [data-pb="out"]'); wait(80); pg.click(f'.pu-off [data-arg="{into}"]'); wait(80); check(ev(CH)[at] == into and len(ev(CH)) == S['rows'], 'a parent can put another lesson in the place of one'); pg.click('[data-pb="reset"]'); wait(100)
        board('cbse'); check(len(ev(CH)) == S['own'] and ev("[1,2,3].every(w => state.done['YEAR:' + w + ':5'])"), f"back on CBSE the path has {S['own']} weeks, and what was done is still done")
        ctx.close()

    # ---------- 9. Phones ----------
    ctx, pg = fresh(viewport={'width': 360, 'height': 780}, has_touch=True, is_mobile=True); pg.click('[data-pl-close]'); pg.evaluate("setYear('g9'); PU.store.update(d => { d.settings.board = 'icse' })")
    wide = []
    for name, js in [('board', "navigate('board')"), ('editor', "document.querySelector('[data-pb=edit]').click()"), ('map', "PU.mapOpen={g9:true};navigate('year')"), ('labels', "document.querySelectorAll('.pu-chips').forEach((c,i)=>c.children[i%3].click())"), ('being written', f"({WITHOUT})(['X13']); jump(213,1)"), ('X13', f"({WITHOUT})([]); jump(213,1)"), ('X14 day 3', "jump(214,3)"), ('X15 day 4', "jump(215,4)"), ('X16', "jump(216,1)"), ('X17', "jump(217,1)"), ('X18', "jump(218,1)"), ('X18 day 3', "jump(218,3)"), ('X19 day 3', "jump(219,3)"), ('X20', "jump(220,1)"), ('X21 day 3', "jump(221,3)"), ('X22 day 2', "jump(222,2)"), ('X23 day 3', "jump(223,3)"), ('X24', "jump(224,1)"), ('X7', "jump(207,1)"), ('X8 day 3', "jump(208,3)"), ('X10 day 4', "jump(210,4)"), ('X12', "jump(212,1)"), ('X12 day 2', "jump(212,2)"), ('X1', "jump(201,1)"), ('X3 day 3', "jump(203,3)"), ('X4 day 4', "jump(204,4)"), ('X5', "jump(205,1)"), ('X5 day 3', "jump(205,3)"), ('X6 day 4', "jump(206,4)"), ('unit', "PU.unit=4;navigate('unit')")]:
        pg.evaluate(js); pg.wait_for_timeout(200); w = pg.evaluate("document.documentElement.scrollWidth")
        if w > 362: wide.append((name, w))
    check(not wide, f'the new pages fit a 360 px phone {wide}')
    small = pg.evaluate("(() => { navigate('board'); const e = document.querySelector('[data-pb=edit]'); if (e) e.click(); return [...document.querySelectorAll('.pu-obtns button')].filter(x => { const r = x.getBoundingClientRect(); return r.width < 40 || r.height < 32; }).length; })()")
    check(small == 0, f'the arrows are big enough to tap ({small} too small)')
    ctx.close(); b.close()

check(not errs, f'no page errors {errs[:3]}')
print(f'{len(fails)} failed' if fails else 'All passed')
sys.exit(1 if fails else 0)
