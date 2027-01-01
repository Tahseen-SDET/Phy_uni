# The labelled picture (Biology): put the names on a picture with a mouse, a finger or the keyboard, write them from memory, and
# find the wrong ones; each label is marked by itself; every such question in the packs can be answered on the page; it fits a phone.
# Usage: python3 e2e/labels.py dist/LampLite.html
import sys, pathlib
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
fails = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)
HOOK = "() => { const t = document.querySelector('#puHookText'); if (t) { t.value = 'It is carried over by something that flies, I think.'; t.dispatchEvent(new Event('input', { bubbles: true })); document.querySelector('[data-pu-hook]').click(); } }"
ALL = "() => Object.values(PU.content().weeks).filter(p => p.year === 'bio-g9').flatMap(p => [...p.problems.map(q => [p.week, q.day, q]), ...p.exit.map(q => [p.week, 5, q]), ...((p.unitSet || {}).problems || []).map(q => [p.week, 5, q])].filter(([, , q]) => q.type === 'label').map(([w, d, q]) => [w, d, q.id, q.ask, q.pins.map(x => x.name)]))"
INST = "id => PU.problems.instance(document.querySelector(`[data-pu-prob*=\"${id}\"]`).dataset.puProb)"

with sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    def fresh(**k):
        ctx = b.new_context(**({'viewport': {'width': 1100, 'height': 900}} | k)); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.goto(APP); pg.wait_for_timeout(800); pg.click('[data-pl-close]'); pg.evaluate("setYear('bio-g9', true)"); return ctx, pg
    ctx, pg = fresh()
    card = lambda pid: pg.locator(f'[data-pu-prob*="{pid}"]').first
    def go(w, d): pg.evaluate(f"jump({w},{d},'class')"); pg.wait_for_timeout(200); pg.evaluate(HOOK); pg.wait_for_timeout(150); pg.evaluate("document.querySelectorAll('details.pu-stage').forEach(d => d.open = true)"); pg.wait_for_timeout(80)
    solved = lambda pid: 'is-solved' in card(pid).get_attribute('class')
    labels = lambda pid: pg.evaluate(f"id => [...({INST})(id).labels]", pid)
    say = lambda pid: card(pid).locator('.pu-feedback').inner_text()
    def sure(pid): card(pid).locator('[data-pu-check="sure"]').click(); pg.wait_for_timeout(120)
    def still(x): x.evaluate("e => e.scrollIntoView({ block: 'center', behavior: 'instant' })"); pg.wait_for_timeout(250)
    def name(pid, n): card(pid).locator(f'[data-pu-name="{n}"]').click(); pg.wait_for_timeout(40)

    # ---------- 1. Every labelled picture in the packs ----------
    todo = pg.evaluate(ALL); asks = {a for *_, a, _ in todo}
    check(len(todo) >= 10 and asks == {'choose', 'write', 'wrong'} and any(d == 5 for _, d, *_ in todo), f'the packs ask for {len(todo)} labelled pictures, in all three ways, in an exit check too')
    bad = []
    for w, d, pid, ask, names in todo:
        go(w, d)
        if not card(pid).count(): bad.append((pid, 'not on the page')); continue
        if ask == 'write':
            for i, n in enumerate(names): card(pid).locator(f'[data-pu-labtext="{i}"]').fill(n)
        elif ask == 'choose':
            for n in names: name(pid, n)   # after each name the next part is chosen by itself
        else:
            for i, x in enumerate(pg.evaluate(f"id => {{ const p = ({INST})(id).problem; return p.pins.map((q, i) => q.name !== p.shown[i]); }}", pid)):
                if x: card(pid).locator(f'button[data-pu-pin="{i}"]').click()
        sure(pid)
        if not solved(pid): bad.append((pid, say(pid)[:120]))
    check(not bad, f'all of them can be solved with the buttons and the keys {bad[:2]}')

    # ---------- 2. Names to choose: the picture, the marks, and a second try ----------
    first = next(t for t in todo if t[3] == 'choose' and t[2].startswith('bio-g9-c10')); w, d, pid, _, names = first
    ctx.close(); ctx, pg = fresh(); go(w, d)
    check(not card(pid).locator('[data-pu-check="sure"]').is_visible(), 'a picture without names cannot be checked, so it is never marked wrong')
    pin = card(pid).locator('svg [data-pu-pin="2"] .pu-pin-no'); still(pin); pin.click(force=True); pg.wait_for_timeout(60); name(pid, names[2])
    check(labels(pid)[2] == names[2] and labels(pid)[0] == '', f'a tap on a number in the picture chooses that part {labels(pid)}')
    card(pid).locator('button[data-pu-pin="0"]').click(); name(pid, names[1]); name(pid, names[0])
    for i in range(3, len(names)): card(pid).locator(f'button[data-pu-pin="{i}"]').click(); name(pid, names[i])
    check(labels(pid)[:2] == [names[1], names[0]] and card(pid).locator('[data-pu-check="sure"]').is_visible(), 'when every part has a name, it can be checked')
    sure(pid); rows = card(pid).locator('.pu-lab-row'); marks = [rows.nth(i).get_attribute('class') for i in range(len(names))]
    check(not solved(pid) and [('no' in m.split(), 'ok' in m.split()) for m in marks] == [(True, False)] * 2 + [(False, True)] * (len(names) - 2), f'each label is marked by itself {marks}')
    check('Look again at 1 and 2' in say(pid) and not any(n.lower() in say(pid).lower() for n in names[:2]), f'the feedback says where to look and gives no name away: {say(pid)[:110]!r}')
    card(pid).locator('button[data-pu-pin="0"]').click(); name(pid, names[0])
    check(labels(pid)[:2] == [names[0], ''], 'a name that moves to another part leaves the first one')
    name(pid, names[1]); sure(pid); check(solved(pid) and card(pid).locator('.pu-lab-side button:not([disabled])').count() == 0, 'a second try can put it right, and a solved picture no longer changes')

    # ---------- 3. The keyboard, and what a screen reader hears ----------
    ctx.close(); ctx, pg = fresh(); go(w, d)
    lab = ' '.join(card(pid).locator('button[data-pu-pin="0"]').text_content().split())   # what it shows, and what only a screen reader gets
    check(lab.startswith('1 no name yet, ') and len(lab) > 22 and names[0].lower() not in lab.lower(), f'a part is described by its place, and not by its name: {lab!r}')
    for i, n in enumerate(names):
        card(pid).locator(f'button[data-pu-pin="{i}"]').focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(40)
        if i == 0: check(pg.evaluate("document.activeElement.dataset.puPin") == '0', 'a button keeps the focus after it is pressed')
        card(pid).locator(f'button[data-pu-name="{n}"]').focus(); pg.keyboard.press('Space'); pg.wait_for_timeout(40)
    sure(pid); check(solved(pid), 'the picture can be labelled with the keyboard alone')

    # ---------- 4. Names from memory ----------
    w2, d2, p2, _, n2 = next(t for t in todo if t[3] == 'write'); go(w2, d2); box = lambda i: card(p2).locator(f'[data-pu-labtext="{i}"]')
    box(0).click(); pg.keyboard.type(n2[0].upper()); check(pg.evaluate("document.activeElement.dataset.puLabtext") == '0', 'typing keeps the cursor in its box')
    for i in range(1, len(n2)): box(i).fill(n2[i] if i > 1 else n2[i][:-1])
    sure(p2); check(solved(p2) and 'spelling' in say(p2), f'capitals do not matter, and a small slip is accepted with a word about it: {say(p2)[:110]!r}')

    # ---------- 5. Wrong labels ----------
    w3, d3, p3, _, _ = next(t for t in todo if t[3] == 'wrong'); go(w3, d3); right = pg.evaluate(f"id => {{ const p = ({INST})(id).problem; return p.pins.map((q, i) => q.name !== p.shown[i]); }}", p3)
    for i, x in enumerate(right):
        if not x: card(p3).locator(f'button[data-pu-pin="{i}"]').click(); break
    sure(p3); check(not solved(p3) and 'Mark' in say(p3), f'one mark where two are needed is not an answer yet: {say(p3)[:90]!r}')

    # ---------- 6. A phone ----------
    ctx.close(); ctx, pg = fresh(viewport={'width': 360, 'height': 780}, has_touch=True, is_mobile=True); wide = []; small = []
    for w, d, pid, ask, names in todo:
        go(w, d); c = card(pid); c.scroll_into_view_if_needed(); q = c.locator('.pu-lab').first.bounding_box()
        if q['x'] < 0 or q['x'] + q['width'] > 360 or pg.evaluate("document.documentElement.scrollWidth") > 360: wide.append(pid)
        small += [(pid, round(x['height'])) for x in pg.evaluate("id => [...document.querySelectorAll(`[data-pu-prob*=\"${id}\"] .pu-lab-side button, [data-pu-prob*=\"${id}\"] .pu-lab-row > label`)].map(e => { const r = e.getBoundingClientRect(); return { height: r.height }; })", pid) if x['height'] < 40]
    check(not wide, f'no picture is wider than a phone {wide}'); check(not small, f'every button is large enough for a finger {small[:4]}')
    w, d, pid, _, names = first; go(w, d); p = card(pid).locator('svg [data-pu-pin="1"] .pu-pin-no'); still(p); p.tap(force=True); pg.wait_for_timeout(60); card(pid).locator(f'[data-pu-name="{names[1]}"]').tap(); pg.wait_for_timeout(60)
    check(labels(pid)[1] == names[1], 'a finger can choose a number in the picture, and then its name')
    b.close()

print(f'{len(fails)} failed; page errors: {errs[:4]}')
sys.exit(1 if fails or errs else 0)
