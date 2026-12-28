# The dot structure (Chemistry C10): put shared pairs and lone pairs into a molecule with a mouse, a finger or the keyboard; the
# feedback says what is wrong; every such question in the packs can be answered on the page, and the drawing fits a phone.
# Usage: python3 e2e/dots.py dist/LampLite.html
import sys, pathlib
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
fails = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)
HOOK = "() => { const t = document.querySelector('#puHookText'); if (t) { t.value = 'The two atoms hold on to each other too tightly, I think.'; t.dispatchEvent(new Event('input', { bubbles: true })); document.querySelector('[data-pu-hook]').click(); } }"
ALL = "() => Object.values(PU.content().weeks).filter(p => p.year === 'chem-g9').flatMap(p => [...p.problems.map(q => [p.week, q.day, q]), ...p.exit.map(q => [p.week, 5, q]), ...((p.unitSet || {}).problems || []).map(q => [p.week, 5, q])].filter(([, , q]) => q.type === 'dots').map(([w, d, q]) => [w, d, q.id]))"
INST = "PU.problems.instance(document.querySelector(`[data-pu-prob*=\"${id}\"]`).dataset.puProb)"
STATE = f"id => JSON.parse(JSON.stringify({INST}.dots))"
GOAL = f"id => PU.problems.dots({INST}.problem)"

with sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    def fresh(**k):
        ctx = b.new_context(**({'viewport': {'width': 1100, 'height': 900}} | k)); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.goto(APP); pg.wait_for_timeout(800); pg.click('[data-pl-close]'); pg.evaluate("setYear('chem-g9', true)"); return ctx, pg
    ctx, pg = fresh()
    card = lambda pid: pg.locator(f'[data-pu-prob$="{pid}"]').first
    def go(w, d): pg.evaluate(f"jump({w},{d},'class')"); pg.wait_for_timeout(200); pg.evaluate(HOOK); pg.wait_for_timeout(150); pg.evaluate("document.querySelectorAll('details.pu-stage').forEach(d => d.open = true)"); pg.wait_for_timeout(80)
    def plus(pid, k, n=1):
        for _ in range(n): card(pid).locator(f'button[data-pu-dots="{k}:1"]').click()
    def answer(pid):
        a = pg.evaluate(GOAL, pid)
        for k, n in enumerate(a['links']): plus(pid, f'l:{k}', n)
        for k, n in enumerate(a['lone']): plus(pid, f'a:{k}', n)
    def tell(pid): card(pid).locator('[data-pu-check="unsure"]').click(); pg.wait_for_timeout(120); return card(pid).locator('.pu-feedback').inner_text()

    # ---------- 1. Every such question in the packs ----------
    todo = pg.evaluate(ALL); check(len(todo) >= 14 and any(d == 5 for _, d, _ in todo), f'the packs ask for {len(todo)} dot structures, in exit checks too')
    bad = []
    for w, d, pid in todo:
        go(w, d)
        if not card(pid).count(): bad.append((pid, 'not on the page')); continue
        answer(pid); card(pid).locator('[data-pu-check="sure"]').click(); pg.wait_for_timeout(120)
        if 'is-solved' not in card(pid).get_attribute('class'): bad.append((pid, card(pid).locator('.pu-feedback').inner_text()[:120]))
    check(not bad, f'all of them can be solved with the buttons {bad[:2]}')

    # ---------- 2. Taps on the drawing, and feedback: hydrogen fluoride, then nitrogen ----------
    pid = 'chem-g9-c10-p3'; ctx.close(); ctx, pg = fresh(); go(15, 1)
    check(not card(pid).locator('[data-pu-check="sure"]').is_visible(), 'an empty molecule cannot be checked, so it is never marked wrong')
    def still(pid): card(pid).locator('.pu-dot-svg').first.evaluate("e => e.scrollIntoView({ block: 'center', behavior: 'instant' })"); pg.wait_for_timeout(200)
    def middle(sel, i=0): q = card(pid).locator(sel).nth(i).bounding_box(); return q['x'] + q['width'] / 2, q['y'] + q['height'] / 2
    still(pid); pg.mouse.click(*middle('.pu-dot-tap')); pg.wait_for_timeout(60); pg.mouse.click(*middle('.pu-dot-atom', 1)); pg.wait_for_timeout(60)
    check(pg.evaluate(STATE, pid) == {'links': [1], 'lone': [0, 1]}, f'a tap between the atoms shares a pair, and a tap on an atom gives it a lone pair {pg.evaluate(STATE, pid)}')
    few = tell(pid); pg.mouse.click(*middle('.pu-dot-pair[data-pu-dots^="a:1"] .pu-dot-hit')); pg.wait_for_timeout(60)
    check(pg.evaluate(STATE, pid)['lone'] == [0, 0], 'a tap on a pair takes it away')
    check('only 4 electrons' in few and 'needs 8' in few, f'the feedback counts the electrons round an atom: {few[:110]!r}')
    pid = 'chem-g9-c10-p9'; go(15, 2); still(pid); plus(pid, 'l:0', 1); plus(pid, 'a:0', 3); plus(pid, 'a:1', 3); many = tell(pid)
    check('only 10 outer electrons' in many, f'full shells with electrons from nowhere are not accepted: {many[:150]!r}')

    # ---------- 3. The keyboard ----------
    card(pid).locator('button[data-pu-dots="a:0:-1"]').focus()
    for _ in range(2): pg.keyboard.press('Enter'); pg.wait_for_timeout(60)
    check(pg.evaluate("document.activeElement.dataset.puDots") == 'a:0:-1', 'a button keeps the focus after it is pressed')
    card(pid).locator('button[data-pu-dots="a:1:-1"]').focus()
    for _ in range(2): pg.keyboard.press('Space'); pg.wait_for_timeout(60)
    card(pid).locator('button[data-pu-dots="l:0:1"]').focus()
    for _ in range(2): pg.keyboard.press('Enter'); pg.wait_for_timeout(60)
    check(pg.evaluate(STATE, pid) == {'links': [3], 'lone': [1, 1]} and 'Placed: 10' in card(pid).inner_text(), 'the molecule can be finished with the keyboard, and the sum is said')
    card(pid).locator('[data-pu-check="sure"]').click(); pg.wait_for_timeout(120)
    check('is-solved' in card(pid).get_attribute('class') and card(pid).locator('button[data-pu-dots]:not([disabled])').count() == 0, 'a solved molecule can no longer be changed')
    check('share 3 pairs' in (card(pid).locator('.pu-dot-svg').first.get_attribute('aria-label') or ''), 'the drawing says its pairs to a screen reader')
    ctx.close()

    # ---------- 4. A phone, with the widest molecule ----------
    ctx, pg = fresh(viewport={'width': 360, 'height': 780}, has_touch=True, is_mobile=True); go(16, 1); pid = 'chem-g9-a4-p7'
    still(pid); s = card(pid).locator('.pu-dot-svg').first.bounding_box(); sizes = [x.bounding_box() for x in card(pid).locator('button[data-pu-dots]').all()]
    check(s['x'] >= 0 and s['x'] + s['width'] <= 360 and pg.evaluate("document.documentElement.scrollWidth") <= 360, 'the drawing fits a phone, and the page does not scroll sideways')
    check(min(min(q['width'], q['height']) for q in sizes) >= 32, 'its buttons are large enough for a finger')
    x, y = middle('.pu-dot-tap', 1); pg.touchscreen.tap(x, y); pg.wait_for_timeout(80); check(pg.evaluate(STATE, pid)['links'] == [0, 1, 0], 'a tap between two atoms works')
    ctx.close(); check(not errs, f'no script errors {errs[:2]}'); b.close()
print('ALL PASS' if not fails else f'{len(fails)} FAILED: {fails}'); sys.exit(1 if fails else 0)
