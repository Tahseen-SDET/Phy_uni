# The shell diagram (Chemistry C7): put electrons on the shells with a mouse, a finger or the keyboard; the feedback says what is
# wrong; every shell question in the packs can be answered on the page, and the drawing fits a phone.
# Usage: python3 e2e/shells.py dist/LampLite.html
import sys, pathlib
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
fails = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)
HOOK = "() => { const t = document.querySelector('#puHookText'); if (t) { t.value = 'It has no room for the eleventh electron, I think.'; t.dispatchEvent(new Event('input', { bubbles: true })); document.querySelector('[data-pu-hook]').click(); } }"
ALL = "() => Object.values(PU.content().weeks).filter(p => p.year === 'chem-g9').flatMap(p => [...p.problems.map(q => [p.week, q.day, q]), ...p.exit.map(q => [p.week, 5, q]), ...((p.unitSet || {}).problems || []).map(q => [p.week, 5, q])].filter(([, , q]) => q.type === 'shells').map(([w, d, q]) => [w, d, q.id]))"
STATE = "id => [...PU.problems.instance(document.querySelector(`[data-pu-prob*=\"${id}\"]`).dataset.puProb).shells]"
GOAL = "id => [...PU.problems.shells(PU.problems.instance(document.querySelector(`[data-pu-prob*=\"${id}\"]`).dataset.puProb).problem)]"

with sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    def fresh(**k):
        ctx = b.new_context(**({'viewport': {'width': 1100, 'height': 900}} | k)); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.goto(APP); pg.wait_for_timeout(800); pg.click('[data-pl-close]'); pg.evaluate("setYear('chem-g9', true)"); return ctx, pg
    ctx, pg = fresh()
    card = lambda pid: pg.locator(f'[data-pu-prob*="{pid}"]').first
    def go(w, d): pg.evaluate(f"jump({w},{d},'class')"); pg.wait_for_timeout(200); pg.evaluate(HOOK); pg.wait_for_timeout(150); pg.evaluate("document.querySelectorAll('details.pu-stage').forEach(d => d.open = true)"); pg.wait_for_timeout(80)
    def plus(pid, i, n=1):
        for _ in range(n): card(pid).locator(f'button[data-pu-shell="{i}:1"]').click()

    # ---------- 1. Every shell question in the packs ----------
    todo = pg.evaluate(ALL); check(len(todo) >= 7 and any(d == 5 for _, d, _ in todo), f'the packs ask for {len(todo)} shell diagrams, in an exit check too')
    bad = []
    for w, d, pid in todo:
        go(w, d)
        if not card(pid).count(): bad.append((pid, 'not on the page')); continue
        for i, n in enumerate(pg.evaluate(GOAL, pid)): plus(pid, i, n)
        card(pid).locator('[data-pu-check="sure"]').click(); pg.wait_for_timeout(120)
        if 'is-solved' not in card(pid).get_attribute('class'): bad.append((pid, card(pid).locator('.pu-feedback').inner_text()[:120]))
    check(not bad, f'all of them can be solved with the buttons {bad[:2]}')

    # ---------- 2. Taps on the drawing, and feedback ----------
    pid = 'chem-g9-c7-p1'; ctx.close(); ctx, pg = fresh(); go(10, 1)
    check(not card(pid).locator('[data-pu-check="sure"]').is_visible(), 'an empty atom cannot be checked, so it is never marked wrong')
    def still(pid): card(pid).locator('.pu-shell-svg').first.evaluate("e => e.scrollIntoView({ block: 'center', behavior: 'instant' })"); pg.wait_for_timeout(200)
    def ring(i):   # a point on the ring, to the lower right, where no electron sits yet
        q = card(pid).locator('.pu-shell-ring').nth(i).bounding_box(); r = q['width'] / 2; return q['x'] + r + r * .5, q['y'] + r + r * .866
    still(pid)
    for i in (0, 0, 1, 1, 1): pg.mouse.click(*ring(i)); pg.wait_for_timeout(60)
    check(pg.evaluate(STATE, pid)[:2] == [2, 3], f'a tap on a shell puts an electron there {pg.evaluate(STATE, pid)}')
    card(pid).locator('.pu-shell-e[data-pu-shell]').last.click(); pg.wait_for_timeout(60); check(pg.evaluate(STATE, pid)[:2] == [2, 2], 'a tap on an electron takes it away')
    plus(pid, 1, 3); card(pid).locator('[data-pu-check="unsure"]').click(); pg.wait_for_timeout(120); low = card(pid).locator('.pu-feedback').inner_text()
    plus(pid, 1, 1); plus(pid, 0, 1); card(pid).locator('button[data-pu-shell="1:-1"]').click(); card(pid).locator('[data-pu-check="unsure"]').click(); pg.wait_for_timeout(120); full = card(pid).locator('.pu-feedback').inner_text()
    check('is-solved' not in card(pid).get_attribute('class') and 'too few' in low and 'first shell holds 2' in full, f'the feedback tells a wrong number from a shell that is too full: {low[:80]!r} / {full[:80]!r}')

    # ---------- 3. The keyboard ----------
    card(pid).locator('button[data-pu-shell="0:-1"]').focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(60)
    check(pg.evaluate("document.activeElement.dataset.puShell") == '0:-1', 'a button keeps the focus after it is pressed')
    card(pid).locator('button[data-pu-shell="1:1"]').focus(); pg.keyboard.press('Space'); pg.wait_for_timeout(60)
    check(pg.evaluate(STATE, pid)[:2] == [2, 6] and 'Placed: 8' in card(pid).inner_text(), 'the diagram can be finished with the keyboard, and the sum is said')
    card(pid).locator('[data-pu-check="sure"]').click(); pg.wait_for_timeout(120)
    check('is-solved' in card(pid).get_attribute('class') and card(pid).locator('button[data-pu-shell]:not([disabled])').count() == 0, 'a solved diagram can no longer be changed')
    check('2, 6' in (card(pid).locator('.pu-shell-svg').first.get_attribute('aria-label') or ''), 'the drawing says its arrangement to a screen reader')
    ctx.close()

    # ---------- 4. A phone ----------
    ctx, pg = fresh(viewport={'width': 360, 'height': 780}, has_touch=True, is_mobile=True); go(10, 1); pid = 'chem-g9-c7-p4'
    still(pid); s = card(pid).locator('.pu-shell-svg').first.bounding_box(); sizes = [x.bounding_box() for x in card(pid).locator('button[data-pu-shell]').all()]
    check(s['x'] >= 0 and s['x'] + s['width'] <= 360 and pg.evaluate("document.documentElement.scrollWidth") <= 360, 'the drawing fits a phone, and the page does not scroll sideways')
    check(min(min(q['width'], q['height']) for q in sizes) >= 32, 'its buttons are large enough for a finger')
    x, y = ring(2); pg.touchscreen.tap(x, y); pg.wait_for_timeout(80); check(pg.evaluate(STATE, pid) == [0, 0, 1], 'a tap on the outer shell works')
    ctx.close(); check(not errs, f'no script errors {errs[:2]}'); b.close()
print('ALL PASS' if not fails else f'{len(fails)} FAILED: {fails}'); sys.exit(1 if fails else 0)
