# The looks through the page: fourteen themes and sixteen colour sets from the picker, day and night, lettering, text
# size and movement; what is saved and what comes over from before; the opening; and that no theme widens the page.
# Usage: python3 e2e/look.py dist/site   (served over http: what is saved must survive a reload)
import sys, pathlib, json, threading, functools, http.server
from playwright.sync_api import sync_playwright
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(pathlib.Path(sys.argv[1]).resolve()))); threading.Thread(target=srv.serve_forever, daemon=True).start()
APP = f'http://127.0.0.1:{srv.server_port}/'; KEY = 'physicsUniverseAcademyAppearanceV1'
fails = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)
SAVE = {'schemaVersion': 3, 'g9Order': 3, 'year': 'g9', 'week': 5, 'day': 3, 'start': '2026-11-16', 'skip': '', 'quiz': {}, 'lab': {}, 'done': {'g9:1:1': True}, 'notes': {}, 'ratings': {}, 'attendance': {}}
WHO = {'active': 'main', 'list': [{'id': 'main', 'name': 'Tara', 'avatar': '🦊', 'noName': True}]}
HTML = "Object.assign({}, document.documentElement.dataset)"
with sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    def app(look=None, clock=None, script=None, seed=True, **k):
        ctx = b.new_context(**({'viewport': {'width': 1280, 'height': 900}} | k)); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        if clock: pg.clock.install(time=clock)
        if script: ctx.add_init_script(script)
        if seed:
            ctx.add_init_script(f"if (!localStorage.getItem('pu-academy-v2')) {{ localStorage.setItem('pu-academy-v2', {json.dumps(json.dumps(SAVE))}); localStorage.setItem('pu-profiles-v1', {json.dumps(json.dumps(WHO))}); {f'localStorage.setItem({json.dumps(KEY)}, {json.dumps(json.dumps(look))})' if look else ''} }}")
        pg.goto(APP); pg.clock.run_for(1200) if clock else pg.wait_for_timeout(900); return ctx, pg
    # ---------- 1. A new learner, and one from before ----------
    ctx, pg = app(); ev = pg.evaluate; wait = pg.wait_for_timeout; d = ev(HTML)
    check([d['style'], d['look'], d['theme'], d['size'], d['move'], d['letters']] == ['firstlook', 'door', 'light', 'normal', 'full', 'own'], f'a new learner starts in First Look, by day ({d})')
    pg.emulate_media(color_scheme='dark'); wait(100); check(ev(HTML)['look'] == 'doornight', "and follows the phone's dark mode")
    pg.emulate_media(color_scheme='light'); ctx.close()
    for old, want in (({'theme': 'dark', 'accent': 'violet', 'focus': False}, ['doornight', 'dark']), ({'theme': 'light', 'accent': 'sunset'}, ['marigold', 'light']), ({'theme': 'dark', 'accent': 'teal'}, ['deepsea', 'dark']), ({'theme': 'system', 'accent': 'ocean'}, ['sky', 'light'])):
        ctx, pg = app(old); d = pg.evaluate(HTML); check([d['look'], d['theme']] == want, f"a choice from before the themes is kept: {old['theme']}, {old['accent']} becomes {d['look']}"); ctx.close()
    ctx, pg = app({'v': 2, 'style': 'gone', 'day': 'nope', 'mode': 7}); check(pg.evaluate(HTML)['style'] == 'firstlook', 'a saved look that no longer exists falls back to First Look'); ctx.close()

    # ---------- 2. The picker ----------
    ctx, pg = app(); ev = pg.evaluate; wait = pg.wait_for_timeout
    pg.click('#themeToggle'); wait(200)
    check(pg.locator('#appearancePopover [data-ll-style]').count() == 14 and pg.locator('#appearancePopover [data-ll-set]').count() == 18 and pg.get_attribute('#themeToggle', 'aria-expanded') == 'true', 'the palette button opens the picker, with fourteen themes and sixteen colour sets')
    look = "(() => { const g = (s, k) => getComputedStyle(document.querySelector(s))[k]; return [g('h1', 'fontFamily').split(',')[0], g('.ll-stage', 'borderRadius'), g('.pu-weekcard', 'boxShadow'), g('.pu-start', 'borderRadius'), g('body', 'backgroundImage').slice(0, 60), g('.ll-lamp', 'width'), document.querySelector('.ll-stage .ll-scene').className, [...document.querySelector('.ll-now').childNodes].filter(n => n.nodeType === 3).map(n => n.data).join('').split(' · ')[0]].join(' | '); })()"
    seen, wide = {}, []
    for sid in ev("LOOKS.styles.map(s => s[0])"):
        pg.click(f'#appearancePopover [data-ll-style="{sid}"]'); wait(60); seen[sid] = ev(look)
        if ev("document.documentElement.scrollWidth - innerWidth") > 0: wide.append(sid)
        if ev("document.documentElement.dataset.style") != sid or f's-{sid}' not in seen[sid] or pg.get_attribute(f'#appearancePopover [data-ll-style="{sid}"]', 'aria-pressed') != 'true': wide.append(sid + ' not applied')
    if len(set(seen.values())) < 14 or '-v' in sys.argv: print(json.dumps(seen, indent=1))
    check(len({' | '.join(v.split(' | ')[:-2]) for v in seen.values()}) == 14 and len({v.split(' | ')[-1] for v in seen.values()}) == 14, 'every theme changes the shapes, the lettering or the paper, the picture and the words for the next class')
    check(not wide, f'no theme makes the page wider than the window {wide}')
    pg.click('#appearancePopover [data-ll-style="clay"]'); pg.click('#appearancePopover [data-ll-set="mint:day"]'); wait(60); d = ev(HTML)
    check([d['style'], d['look']] == ['clay', 'mint'], 'a colour set goes on any theme')
    pg.click('#appearancePopover [data-ll-set="ember:night"]'); wait(60); check(ev(HTML)['look'] == 'mint' and 'Saved' in pg.inner_text('.toast-stack'), 'a night colour chosen by day waits for the night, and says so')
    pg.click('#appearancePopover [data-ll-opt="mode:night"]'); wait(60); check(ev(HTML)['look'] == 'ember' and ev(HTML)['theme'] == 'dark', '"Always night" shows it')
    pg.click('#appearancePopover [data-ll-style="comic"]'); wait(60); check(ev(HTML)['look'] == 'ember', 'the chosen colours stay when the theme changes')
    pg.click('#appearancePopover [data-ll-set="own:night"]'); wait(60); check(ev(HTML)['look'] == 'pownight', "and the theme's own colours come back when asked")
    pg.keyboard.press('Escape'); wait(60); check(not pg.locator('#appearancePopover').is_visible() and ev("document.activeElement.id") == 'themeToggle', 'Escape closes the picker and goes back to its button')
    pg.reload(); wait(900); d = ev(HTML); check([d['style'], d['look']] == ['comic', 'pownight'], f'the look is still there after a reload {d}')
    before = ev("[localStorage.getItem('pu-academy-v2').length > 0, Object.keys(state.done).length]"); check(before == [True, 1], "changing the look leaves the learner's records alone")

    # ---------- 3. Lettering, text size and movement, in Settings ----------
    pg.click('#themeToggle'); wait(100); pg.click('[data-ll-more]'); wait(300)
    check(ev("state.view") == 'settings' and pg.locator('#lookCard .tp-name small').count() == 14, 'the rest of the choices are in Settings, where each theme is described')
    px = lambda s, k='fontSize': ev(f"getComputedStyle(document.querySelector('{s}')).{k}")
    base = float(px('#lookCard p.muted')[:-2]); pg.click('#lookCard [data-ll-opt="size:large"]'); wait(60); big = float(px('#lookCard p.muted')[:-2]); pg.click('#lookCard [data-ll-opt="size:small"]'); wait(60); small = float(px('#lookCard p.muted')[:-2])
    check(small < base < big and big / small > 1.2, f'three text sizes: {small}, {base}, {big} px')
    pg.click('#lookCard [data-ll-opt="letters:easy"]'); wait(60); easy = [px('body', 'fontFamily'), px('h1', 'fontFamily')]; pg.click('#lookCard [data-ll-opt="letters:plain"]'); wait(60); plain = [px('body', 'fontFamily'), px('h1', 'fontFamily')]
    check(all('Atkinson' in f for f in easy) and all(f.startswith('Inter') for f in plain), 'easy-read and plain lettering reach the text and the headings of every theme')
    pg.click('#lookCard [data-ll-opt="move:none"]'); wait(60)
    ev("LOOK.p.style = 'newspaper'; LOOK.p.letters = 'own'; saveUiPrefs(); jump(5, 1)"); wait(300); check(px('.pu-fig text', 'fontFamily').startswith('Inter') and px('.view.active p', 'fontFamily').startswith('Lora'), 'drawings keep the letters they were drawn with, in a theme with its own')
    ev("jump(8, 3); document.querySelector('.view.active canvas').scrollIntoView({ block: 'center' })"); wait(700); t = ev("state.time"); wait(400)
    check(ev("state.time") == t and ev("LOOK.still()") and px('.view.active', 'animationName') == 'none', '"None" stops the animations and the movement of the page')
    ev("LOOK.p.move = 'calm'; saveUiPrefs()"); wait(700); check(ev("state.time") > t and ev("LOOK.glide()") == 'auto', '"Calm" keeps the lessons moving, without gliding pages'); ctx.close()
    ctx, pg = app({'v': 2, 'style': 'aurora'}, reduced_motion='reduce'); check(pg.evaluate("LOOK.still() && LOOK.glide() === 'auto'"), "a phone set to less movement is respected, whatever the choice here"); ctx.close()

    # ---------- 4. In the evening ----------
    ctx, pg = app({'v': 2, 'style': 'festival', 'mode': 'evening'}, clock='2026-12-30T17:58:30'); a = pg.evaluate(HTML)['look']; pg.clock.run_for(180000); c = pg.evaluate(HTML)['look']; check([a, c] == ['toran', 'diya'], f'the night colours come on at six in the evening by themselves ({a}, {c})'); ctx.close()

    # ---------- 5. The opening ----------
    HUMAN = "Object.defineProperty(navigator, 'webdriver', { get: () => false })"
    ctx, pg = app(script=HUMAN); check(pg.evaluate("document.documentElement.dataset.open") == '' and pg.locator('.ll-open').is_visible() and pg.evaluate("performance.getEntriesByName('pu:ready').length") == 1, 'the door opens on the first visit of a day, and the app gets ready behind it')
    pg.wait_for_timeout(2600); check(not pg.locator('.ll-open').is_visible(), 'it is over within three seconds'); pg.reload(); pg.wait_for_timeout(200); check(not pg.locator('.ll-open').is_visible(), 'and does not come back the same day'); ctx.close()
    ctx, pg = app(script=HUMAN); pg.mouse.click(700, 420); check(not pg.locator('.ll-open').is_visible(), 'a tap ends it'); ctx.close()
    for name, k, look in (('less movement on the phone', {'reduced_motion': 'reduce'}, None), ('calm movement here', {}, {'v': 2, 'move': 'calm'})):
        ctx, pg = app(look, script=HUMAN, **k); check(not pg.locator('.ll-open').is_visible(), f'it does not play with {name}'); ctx.close()

    # ---------- 6. A phone, and the largest text ----------
    ctx, pg = app({'v': 2, 'size': 'large'}, clock='2027-01-01T15:00:00', viewport={'width': 360, 'height': 780}, has_touch=True, is_mobile=True); ev = pg.evaluate; bad = []
    for sid in ev("LOOKS.styles.map(s => s[0])"):
        ev("s => { LOOK.p.style = s; saveUiPrefs(); }", sid)
        for name, js in (('today', "navigate('home')"), ('course', "navigate('year')"), ('class', "jump(5, 1)"), ('settings', "navigate('settings')"), ('exams', "navigate('exams')")):
            ev(js); pg.wait_for_timeout(120); w = ev("document.documentElement.scrollWidth"); nav = ev("[...document.querySelectorAll('#nav button span')].filter(s => s.scrollWidth > s.parentElement.clientWidth + 1).map(s => s.textContent)")
            if w > 361 or nav: bad.append((sid, name, w, nav))
        ev("LOOK.p.size = 'normal'; saveUiPrefs(); navigate('home')"); pg.wait_for_timeout(80); y = ev("document.querySelector('.pu-start').getBoundingClientRect().bottom - document.querySelector('.sidebar').getBoundingClientRect().top"); ev("LOOK.p.size = 'large'; saveUiPrefs()")
        if y > 0: bad.append((sid, 'Start is behind the menu by', round(y)))
    check(not bad, f'every theme fits a 360 px phone with the largest text, and Start is on the first screen at the normal size {bad}')
    pg.click('#themeToggle'); pg.wait_for_timeout(150); r = ev("(() => { const p = document.getElementById('appearancePopover').getBoundingClientRect(); return [p.left, p.right, p.bottom]; })()"); check(r[0] >= 0 and r[1] <= 360 and r[2] <= 781, f'the picker opens as a sheet on a phone {r}'); ctx.close(); b.close()
check(not errs, f'no page errors {errs[:3]}')
print(f'{len(fails)} failed' if fails else 'All passed'); sys.exit(1 if fails else 0)
