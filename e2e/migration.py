import pathlib
# Upgrade test: a save written by the real v3.6 app is kept as a safety copy before v4 converts it,
# and that copy downloads as a backup that Import restores.
# Usage: python3 e2e/migration.py dist/Pocket_Uni.html [tools/v3.6-original.html]
import sys, os, json
from playwright.sync_api import sync_playwright
from g9order import NEW, ORDER   # Grade 9's week order: the v3.6 save's week 1 is now week NEW[1]

app = pathlib.Path(sys.argv[1]).resolve().as_uri()
old = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), '..', 'tools', 'v3.6-original.html')).resolve().as_uri()
fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(accept_downloads=True)
    pg = ctx.new_page()
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('dialog', lambda d: d.accept())

    # 1. Make a save with the original v3.6 app.
    pg.goto(old); pg.wait_for_timeout(600)
    pg.evaluate("""() => { setYear('g9'); state.done['g9:1:1'] = true; state.done['g9:1:2'] = true;
                         state.notes['g9:1:1'] = 'Speed is distance over time.'; state.ratings['g9:1:1'] = 'confident'; persist(); }""")
    v36 = pg.evaluate("localStorage.getItem('pu-academy-v2')")
    check(v36 and 'schemaVersion' not in json.loads(v36), 'the v3.6 app wrote a save without a schema version')

    # 2. Open Pocket Uni v4 on the same save (copy it across, since file pages may not share storage).
    pg.goto(app); pg.wait_for_timeout(300)
    pg.evaluate("s => { localStorage.clear(); localStorage.setItem('pu-academy-v2', s); }", v36)
    pg.reload(); pg.wait_for_timeout(900)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    saved = json.loads(pg.evaluate("localStorage.getItem('pu-academy-v2')"))
    check(saved.get('schemaVersion') == 3, 'v4 converted the save to schemaVersion 3')
    W = NEW[1]
    check(saved['notes'].get(f'g9:{W}:1') == 'Speed is distance over time.' and saved.get('g9Order') == ORDER, 'the note survived the conversion and moved with its week to the new order')
    check(saved['done'].get(f'g9:{W}:2') is True and 'g9:1:1' not in saved['done'], 'completed days moved to the new week numbers')
    copies = pg.evaluate("PU.store.getSafetyCopies()")
    check(sorted(c['kind'] for c in copies) == ['pre-reorder', 'v3.6-save'], 'one safety copy of the v3.6 save was kept, and one from before the new week order')
    copies = [c for c in copies if c['kind'] == 'v3.6-save']
    check(copies and copies[0]['data'] == json.loads(v36), 'the safety copy is the untouched v3.6 save')
    first_at = copies[0]['at'] if copies else None

    # 3. Later reloads keep the original copy.
    pg.evaluate(f"state.notes['g9:{W}:1'] = 'changed later'; persist();")
    pg.reload(); pg.wait_for_timeout(700)
    copies = [c for c in pg.evaluate("PU.store.getSafetyCopies()") if c['kind'] == 'v3.6-save']
    check(len(copies) == 1 and copies[0]['at'] == first_at and copies[0]['data']['notes']['g9:1:1'] == 'Speed is distance over time.', 'the safety copy is not overwritten later')

    # 4. Settings offers it as a download that is a valid backup.
    pg.evaluate("navigate('settings')"); pg.wait_for_timeout(400)
    check(pg.locator('[data-pu-safety]').count() == 2, 'Settings lists the copies saved before the upgrades')
    with pg.expect_download() as dl:
        pg.click('[data-pu-safety="0"]')
    data = json.load(open(dl.value.path(), encoding='utf-8'))
    check(pg.evaluate("d => PU.validateBackup(d, SCHOOL_YEARS.map(y => y.id))", data) is None and data['version'] == 2, 'the download is a valid version-2 backup')

    # 5. Importing it restores the v3.6 progress.
    pg.set_input_files('#importFile', dl.value.path()); pg.wait_for_timeout(600)
    check(pg.evaluate(f"state.notes['g9:{W}:1']") == 'Speed is distance over time.' and pg.evaluate(f"state.done['g9:{W}:2']") is True, 'importing the copy restores the v3.6 progress, in the new week order')

    # 5b. A backup file exported by the real v3.6 app imports into v4 with nothing lost.
    pg.goto(old); pg.wait_for_timeout(600)
    pg.evaluate("""() => { setYear('g10'); state.week = 7; state.day = 3; state.done['g10:7:1'] = true; state.done['g10:7:2'] = true;
                         state.notes['g10:7:1'] = 'Momentum is conserved in every collision.'; state.ratings['g10:7:1'] = 'growing'; persist(); }""")
    with pg.expect_download() as dl36:
        pg.evaluate("downloadExport()")
    exp = json.load(open(dl36.value.path(), encoding='utf-8'))
    check(exp.get('app') == 'Physics Universe Academy' and exp.get('version') == 2, 'the v3.6 app exports a version-2 backup file')
    pg.goto(app); pg.wait_for_timeout(300)
    pg.evaluate("localStorage.clear(); indexedDB.deleteDatabase('pocket-uni')"); pg.reload(); pg.wait_for_timeout(900)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    pg.evaluate("navigate('settings')"); pg.wait_for_timeout(300)
    pg.set_input_files('#importFile', dl36.value.path()); pg.wait_for_timeout(700)
    got = pg.evaluate("({year: state.year, week: state.week, day: state.day, done: state.done, notes: state.notes, ratings: state.ratings})")
    check(got['year'] == 'g10' and got['week'] == 7 and got['day'] == 3, 'import restores the year, week and day')
    # The old app's storage still has the Grade 9 progress made above, so its backup has old Grade 9 keys: they move.
    moved = lambda k: (lambda p: f"g9:{NEW[int(p[1])]}" + (':' + p[2] if len(p) > 2 else ''))(k.split(':')) if k.startswith('g9:') else k
    check(all(got['done'].get(moved(k)) == v for k, v in exp['done'].items()) and got['notes'] == {moved(k): v for k, v in exp['notes'].items()} and got['ratings'] == {moved(k): v for k, v in exp['ratings'].items()}, 'import restores every completed day, note and rating')
    pg.reload(); pg.wait_for_timeout(800)
    check(pg.evaluate("state.notes['g10:7:1']") == 'Momentum is conserved in every collision.', 'the imported progress is still there after a reload')

    # 6. A fresh learner gets no safety copy.
    p2 = b.new_context().new_page(); p2.on('pageerror', lambda e: errs.append(str(e)))
    p2.goto(app); p2.wait_for_timeout(700)
    check(p2.evaluate("PU.store.getSafetyCopies()") == [], 'a brand-new learner has no safety copy')

    # 7. Problem-set data in an older v4 format is kept before it is upgraded.
    old_v4 = {'schemaVersion': 3, 'attempts': [{'pid': 'g9-w01-p1', 'at': 1, 'correct': True}], 'predictions': []}
    p2.evaluate("d => { localStorage.setItem('pu-academy-v2', JSON.stringify({schemaVersion: 3, year: 'g9', week: 1, day: 1, done: {}, notes: {}, ratings: {}})); localStorage.setItem('pu-v4:main', JSON.stringify(d)); }", old_v4)
    p2.reload(); p2.wait_for_timeout(800)
    c2 = p2.evaluate("PU.store.getSafetyCopies()")
    v4c = [c for c in c2 if c['kind'] == 'v4-data']
    check(len(v4c) == 1 and v4c[0]['data'] == old_v4 and not any(c['kind'] == 'pre-reorder-v4' for c in c2), 'older problem-set data is kept once before its format upgrade')
    check(p2.evaluate("state.week") == NEW[1], 'the learner\'s current Grade 9 week moved with its content')
    check(p2.evaluate("PU.store.get().attempts.length") == 1, 'the upgraded problem-set data still has its attempt')

    # 8. A save made in the CBSE order of 19 December (order 2) moves only by the step that put A3 after C6.
    p3 = b.new_context().new_page(); p3.on('pageerror', lambda e: errs.append(str(e)))
    p3.goto(app); p3.wait_for_timeout(400)
    p3.evaluate("localStorage.setItem('pu-academy-v2', JSON.stringify({schemaVersion: 3, g9Order: 2, year: 'g9', week: 8, day: 2, done: {'g9:8:1': true, 'g9:3:1': true}, notes: {'g9:11:2': 'Newton 2'}, ratings: {}}))")
    p3.reload(); p3.wait_for_timeout(900)
    got3 = p3.evaluate("({week: state.week, done: Object.keys(state.done).sort(), notes: state.notes, order: JSON.parse(localStorage.getItem('pu-academy-v2')).g9Order})")
    check(got3['week'] == 11 and got3['done'] == ['g9:11:1', 'g9:3:1'] and got3['notes'] == {'g9:10:2': 'Newton 2'} and got3['order'] == ORDER, 'a save in the 19 December order moves A3 to week 11 and C6 to week 10, and nothing else')
    check([c['kind'] for c in p3.evaluate("PU.store.getSafetyCopies()")] == ['pre-reorder-2'], 'it keeps its own safety copy from before that step')

    check(not errs, f'no page errors ({errs[:3]})')
    b.close()
print(f'\n{len(fails)} failures')
sys.exit(1 if fails else 0)
