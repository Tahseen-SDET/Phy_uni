import pathlib
# Phone check for the hosted build (dist/site), served over http://localhost so the service worker runs.
# Emulates an Android phone and an iPhone in Chromium: layout, install manifest, offline start,
# and the motion-sensor lab including the iPhone's motion-permission step.
# Usage: python3 e2e/phone.py [dist/site] [screenshot-dir]
import sys, os, json, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

site = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'dist/site')
shots = sys.argv[2] if len(sys.argv) > 2 else None
Handler = functools.partial(SimpleHTTPRequestHandler, directory=site)
Handler.log_message = lambda *a: None
srv = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_port}/'

fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)

IOS_PERMISSION = """
  window.__motionAsks = 0;
  if (window.DeviceMotionEvent) DeviceMotionEvent.requestPermission = async () => { window.__motionAsks++; return 'granted'; };
"""
SHAKE = """() => { let i = 0; const t = setInterval(() => {
  window.dispatchEvent(new DeviceMotionEvent('devicemotion', { acceleration: { x: 3, y: 4, z: 0 },
    accelerationIncludingGravity: { x: 3, y: 4, z: 9.81 }, rotationRate: { alpha: 0, beta: 0, gamma: 0 }, interval: 50 }));
  if (++i >= 40) clearInterval(t); }, 50); }"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for name, ios in [('Pixel 7', False), ('iPhone 14', True)]:
        dev = {k: v for k, v in pw.devices[name].items() if k != 'default_browser_type'}
        # Real Android Chrome allows motion sensors by default; real iOS asks (stubbed below as 'Allow').
        ctx = b.new_context(**dev, service_workers='allow', permissions=[] if ios else ['accelerometer', 'gyroscope'])
        if ios: ctx.add_init_script(IOS_PERMISSION)
        pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        tag = f'[{name}]'

        # Load and layout
        pg.goto(URL); pg.wait_for_timeout(1200)
        if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
        check('POCKET UNI' in pg.inner_text('body').upper(), f'{tag} the app loads')
        over = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        check(over <= 1, f'{tag} the page fits the screen width (overflow {over}px)')
        pg.evaluate("setYear('g9'); jump(3,2,'class')"); pg.wait_for_timeout(300)
        over = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        check(over <= 1, f'{tag} a Grade 9 lesson fits the screen width (overflow {over}px)')
        if shots: pg.screenshot(path=f'{shots}/phone-{name.replace(" ", "")}-lesson.png')

        # Installable: manifest and icons
        man = pg.evaluate("fetch(document.querySelector('link[rel=manifest]').href).then(r => r.json())")
        check(man.get('display') == 'standalone' and man.get('start_url') == './', f'{tag} manifest opens as a standalone app')
        sizes = {i['sizes'] for i in man['icons']}
        icons_ok = all(pg.evaluate("u => fetch(u).then(r => r.ok)", URL + i['src']) for i in man['icons'])
        check({'192x192', '512x512'} <= sizes and icons_ok, f'{tag} home-screen icons 192 and 512 are present')
        apple = pg.evaluate("(document.querySelector('link[rel=apple-touch-icon]') || {}).href || ''")
        check(apple.endswith('icon-192.png'), f'{tag} iPhone home-screen icon is linked')

        # Offline: service worker installs and the app starts with no network
        ready = pg.evaluate("navigator.serviceWorker.ready.then(r => !!r.active)")
        check(ready, f'{tag} the offline service worker is active')
        pg.reload(); pg.wait_for_timeout(800)
        check(pg.evaluate("!!navigator.serviceWorker.controller"), f'{tag} the service worker controls the page')
        ctx.set_offline(True)
        pg.reload(); pg.wait_for_timeout(1200)
        if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
        body = pg.inner_text('body').upper()
        check('POCKET UNI' in body, f'{tag} the app starts in airplane mode')
        pg.evaluate("setYear('g9'); jump(9,2,'class')"); pg.wait_for_timeout(300)
        check(pg.locator('[data-pu-prob]').count() > 0, f'{tag} Grade 9 problems work offline')
        ctx.set_offline(False)

        # First visit only (no reload), then offline: the year's lessons must still be there.
        fresh = b.new_context(**dev, service_workers='allow'); fp = fresh.new_page()
        fp.goto(URL); fp.wait_for_timeout(300)
        if fp.locator('[data-pl-close]').count(): fp.click('[data-pl-close]')
        fp.evaluate("setYear('g9'); jump(5,2,'class')")   # opened straight away, before the offline worker takes over
        fp.wait_for_function("navigator.serviceWorker.controller !== null", timeout=15000); fp.wait_for_timeout(1500)
        fresh.set_offline(True); fp.reload(); fp.wait_for_timeout(1200)
        if fp.locator('[data-pl-close]').count(): fp.click('[data-pl-close]')
        fp.evaluate("setYear('g9'); jump(5,2,'class')"); fp.wait_for_timeout(500)
        check(fp.locator('[data-pu-prob]').count() > 0, f'{tag} after a single first visit, Grade 9 lessons work offline')
        # The later animations and the experiment tools are a separate file; it has to be in the offline copy too.
        fp.evaluate("jump(8,3,'class')"); fp.wait_for_timeout(1500)
        check(fp.locator('[data-tool="record"]').count() == 1 and fp.evaluate("!!window.PU_SCENES"), f'{tag} after a single first visit, the later animations and tools work offline')
        # So are the older weeks' tables and storyboard drawings.
        ok = fp.evaluate("PU.ensureTemplates()"); check(ok and fp.evaluate("typeof weeklyTopicSketch === 'function'"), f'{tag} after a single first visit, the older weeks\' tables and drawings work offline')
        fresh.close()

        # Motion graphs: on a phone the two graphs are stacked, so their numbers stay big enough to read.
        pg.evaluate("setYear('g9'); jump(5,3,'class')"); pg.wait_for_timeout(500)
        cv = pg.evaluate("(()=>{const c=document.querySelector('#simCanvas'),r=c.getBoundingClientRect();return {tall:r.height>r.width,ratio:Math.abs(r.height/r.width-c.height/c.width),px:13*r.width/480}})()")
        check(cv['tall'] and cv['ratio'] < 0.02 and cv['px'] >= 8, f'{tag} the motion graphs use their taller phone layout {cv}')

        # Motion-sensor lab (turntable): permission on iPhone, readings, result
        pg.evaluate("navigate('labs')"); pg.wait_for_timeout(200)
        pg.click('[data-labs-tab="sensors"]'); pg.wait_for_timeout(200)
        pg.click('[data-sx-open="turntable"]'); pg.wait_for_timeout(200)
        check(pg.locator('text=does not report motion').count() == 0, f'{tag} the lab sees a motion sensor')
        pg.click('[data-sx-acc="start"]'); pg.wait_for_timeout(150)
        if ios: check(pg.evaluate("window.__motionAsks") == 1, f'{tag} tapping Record asks iOS for motion permission')
        pg.evaluate(SHAKE); pg.wait_for_timeout(5600)
        out = pg.inner_text('#sxAcc')
        check('Average 5' in out, f'{tag} the accelerometer records and averages readings ({out})')
        if shots: pg.screenshot(path=f'{shots}/phone-{name.replace(" ", "")}-sensor.png')
        pg.fill('#sxToolX', '0.3'); pg.click('[data-sx-addlast]'); pg.wait_for_timeout(200)
        rows = pg.evaluate("(PU.store.get().notebook.datasets['lab-turntable'] || {rows: []}).rows.length")
        check(rows == 1, f'{tag} the reading goes into the data notebook')

        # If the learner blocks motion sensors, the lab says how to fix it.
        if not ios:
            ctx.clear_permissions(); pg.click('[data-sx-acc="start"]'); pg.wait_for_timeout(400)
            check('site settings' in pg.inner_text('body'), f'{tag} blocked motion sensors show how to allow them')

        check(not errs, f'{tag} no page errors ({errs[:3]})')
        ctx.close()
    b.close()
srv.shutdown()
print(f'\n{len(fails)} failures')
sys.exit(1 if fails else 0)
