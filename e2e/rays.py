# The ray-diagram tool (Phase 7, X17 and X18): turn two reflected rays and put the image in place, with a mouse, a finger or
# the keyboard; the feedback names the ray that is wrong, and all ray problems in the packs can be drawn on the page.
# Usage: python3 e2e/rays.py dist/Pocket_Uni.html
import sys, pathlib
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
fails = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)

# Where a point of the drawing (in cm) is on the screen: from two handles whose places in cm are known.
AT = """([pid, x, y]) => { const el = [...document.querySelectorAll('[data-pu-ray]')].find(e => e.dataset.puRay.includes(pid)), s = PU.problems.instance(el.dataset.puRay).ray,
  c = k => { const q = el.querySelector(`[data-pu-rayhandle="${k}"] .pu-vec-ring`).getBoundingClientRect(); return [q.x + q.width / 2, q.y + q.height / 2]; },
  pts = [[s.r[0], c(0)], [s.r[1], c(1)], [s.img, c('img')]],
  lin = (k, v) => { let best = null; for (const a of pts) for (const b of pts) { const d = Math.abs(a[0][k] - b[0][k]); if (!best || d > best[2]) best = [a, b, d]; } const [a, b] = best; return a[1][k] + (v - a[0][k]) * (b[1][k] - a[1][k]) / (b[0][k] - a[0][k]); };
  return [lin(0, x), lin(1, y)]; }"""
BOX = "([pid, h]) => { const el = [...document.querySelectorAll('[data-pu-ray]')].find(e => e.dataset.puRay.includes(pid)); el.scrollIntoView({ block: 'center', behavior: 'instant' }); const q = el.querySelector(`[data-pu-rayhandle=\"${h}\"] .pu-vec-ring`).getBoundingClientRect(); return [q.x + q.width / 2, q.y + q.height / 2, q.width]; }"
GOAL = "pid => { const el = [...document.querySelectorAll('[data-pu-ray]')].find(e => e.dataset.puRay.includes(pid)); return PU.problems.ray(PU.problems.instance(el.dataset.puRay).problem); }"
HOOK = "() => { const t = document.querySelector('#puHookText'); if (t) { t.value = 'It seems to come from behind the glass, I think.'; t.dispatchEvent(new Event('input', { bubbles: true })); document.querySelector('[data-pu-hook]').click(); } }"
RAYS = "() => Object.values(PU.content().weeks).filter(p => p.year === 'g9').flatMap(p => [...p.problems.map(q => [p.week, q.day, q.id]), ...p.exit.map(q => [p.week, 5, q.id])].filter(([, , id]) => [...p.problems, ...p.exit].find(q => q.id === id).type === 'ray'))"

with sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    def fresh(**k):
        ctx = b.new_context(**({'viewport': {'width': 1100, 'height': 900}} | k)); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.goto(APP); pg.wait_for_timeout(800); pg.click('[data-pl-close]'); pg.evaluate("setYear('g9')"); return ctx, pg
    ctx, pg = fresh()
    card = lambda pid: pg.locator(f'[data-pu-prob*="{pid}"]').first
    def drag(pid, h, x, y):
        x0, y0, _ = pg.evaluate(BOX, [pid, str(h)]); x1, y1 = pg.evaluate(AT, [pid, x, y])
        pg.mouse.move(x0, y0); pg.mouse.down(); pg.mouse.move((x0 + x1) / 2, (y0 + y1) / 2, steps=3); pg.mouse.move(x1, y1, steps=3); pg.mouse.up(); pg.wait_for_timeout(60)
    def go(w, d): pg.evaluate(f"jump({w},{d},'class')"); pg.wait_for_timeout(200); pg.evaluate(HOOK); pg.wait_for_timeout(150); pg.evaluate("document.querySelectorAll('details.pu-stage').forEach(d => d.open = true)"); pg.wait_for_timeout(80)

    # ---------- 1. Every ray problem in the packs, drawn with the mouse ----------
    allrays = pg.evaluate(RAYS); check(len(allrays) >= 6 and {w for w, _, _ in allrays} == {217, 218}, f'the packs have ray problems, in X17 and X18, also in the exit checks {[i for _, _, i in allrays]}')
    check(sum(d == 5 for _, d, _ in allrays) == 2, 'both units ask for a ray diagram in the exit check')
    bad = []
    for w, d, pid in allrays:
        go(w, d)
        if not card(pid).count(): bad.append((pid, 'not on the page')); continue
        g = pg.evaluate(GOAL, pid)
        for i, (x, y) in enumerate(g['r']): drag(pid, i, x, y)
        drag(pid, 'img', *g['img']); card(pid).locator('[data-pu-check="sure"]').click(); pg.wait_for_timeout(120)
        if 'is-solved' not in card(pid).get_attribute('class'): bad.append((pid, card(pid).locator('.pu-feedback').inner_text()[:120]))
    check(not bad, f'all {len(allrays)} can be solved by dragging {bad[:2]}')

    # ---------- 2. Feedback that names what is wrong ----------
    pid = 'g9-x18-p4'; ctx.close(); ctx, pg = fresh(); go(218, 1)
    q = pg.evaluate(GOAL, pid); t = card(pid).inner_text()
    check('Turn ray 1' in t and 'Put the image where' in t, 'before anything is moved, the list says what to do')
    drag(pid, 1, *q['r'][1]); check(not card(pid).locator('[data-pu-check="sure"]').is_visible(), 'an unfinished drawing cannot be checked yet, so it is never marked wrong')
    drag(pid, 0, q['r'][0][0], q['r'][0][1] + 4); drag(pid, 1, *q['r'][1]); drag(pid, 'img', *q['img']); card(pid).locator('[data-pu-check="unsure"]').click(); pg.wait_for_timeout(120)
    check('Look at ray 1 again' in card(pid).inner_text() and 'reflected through F' in card(pid).inner_text(), 'a wrong first ray is named, with its rule')
    drag(pid, 0, *q['r'][0]); drag(pid, 'img', -q['img'][0] * 0.6, -q['img'][1]); card(pid).locator('[data-pu-check="unsure"]').click(); pg.wait_for_timeout(120)
    check('Both rays are right' in card(pid).inner_text(), 'right rays with a wrong image are told so')

    # ---------- 3. The keyboard ----------
    h = card(pid).locator('[data-pu-rayhandle="img"]'); h.focus(); before = pg.evaluate("id => PU.problems.instance(document.querySelector(`[data-pu-prob*=\"${id}\"]`).dataset.puProb).ray.img.slice()", pid)
    pg.keyboard.press('ArrowLeft'); pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(80)
    after = pg.evaluate("id => PU.problems.instance(document.querySelector(`[data-pu-prob*=\"${id}\"]`).dataset.puProb).ray.img.slice()", pid)
    check(after[0] < before[0] and after[1] < before[1] and pg.evaluate("document.activeElement.dataset.puRayhandle") == 'img', f'arrow keys move the image, and the handle keeps the focus {before} {after}')
    lab = card(pid).locator('[data-pu-rayhandle="img"]').get_attribute('aria-label')
    check('in front of the mirror' in lab or 'behind the mirror' in lab, f'the handle says where it is: {lab[:70]}')
    for i in range(80):   # to the answer, with the keyboard alone
        x, y = pg.evaluate("id => PU.problems.instance(document.querySelector(`[data-pu-prob*=\"${id}\"]`).dataset.puProb).ray.img", pid); dx, dy = q['img'][0] - x, q['img'][1] - y
        if abs(dx) < 0.7 and abs(dy) < 0.2: break
        pg.keyboard.press(('ArrowRight' if dx > 0 else 'ArrowLeft') if abs(dx) >= 0.7 else ('ArrowUp' if dy > 0 else 'ArrowDown'))
    card(pid).locator('[data-pu-check="sure"]').click(); pg.wait_for_timeout(120)
    check('is-solved' in card(pid).get_attribute('class') and 'real and upside down' in card(pid).inner_text(), 'the drawing can be finished with the keyboard, and the answer describes the image')
    check(card(pid).locator('[data-pu-rayhandle="img"]').get_attribute('tabindex') == '-1', 'a solved drawing can no longer be moved')
    ctx.close()

    # ---------- 4. A phone ----------
    ctx, pg = fresh(viewport={'width': 360, 'height': 740}, has_touch=True, is_mobile=True); pid = 'g9-x17-p4'; go(217, 1)
    check(pg.evaluate("document.documentElement.scrollWidth") <= 362, 'the page with the tool fits a 360 px phone')
    x0, y0, w0 = pg.evaluate(BOX, [pid, '0']); g = pg.evaluate(GOAL, pid); x1, y1 = pg.evaluate(AT, [pid, *g['r'][0]]); top = pg.evaluate('scrollY')
    cd = ctx.new_cdp_session(pg); touch = lambda kind, *p: cd.send('Input.dispatchTouchEvent', {'type': kind, 'touchPoints': [{'x': p[0], 'y': p[1]}] if p else []})
    touch('touchStart', x0 + 12, y0 + 8)   # a finger seldom hits the middle
    for k in range(1, 7): touch('touchMove', x0 + (x1 - x0) * k / 6, y0 + (y1 - y0) * k / 6)
    touch('touchEnd'); pg.wait_for_timeout(150)
    s = pg.evaluate("id => PU.problems.instance(document.querySelector(`[data-pu-prob*=\"${id}\"]`).dataset.puProb).ray", pid)
    check(s['moved'] == [0] and abs(s['r'][0][1] - g['r'][0][1]) < 1.5, f'a finger turns the ray, though it lands beside the handle {s["r"][0]} {g["r"][0]}')
    check(abs(pg.evaluate('scrollY') - top) < 3, 'and the page does not scroll away under it')
    ctx.close(); b.close()

check(not errs, f'no page errors {errs[:3]}')
print(f'{len(fails)} failed'); sys.exit(1 if fails else 0)
