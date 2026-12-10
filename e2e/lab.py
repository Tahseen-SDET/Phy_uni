import pathlib
# Python lab (JupyterLite) on the hosted site: linked from the app, opens the starter notebook, and does not
# disturb the app's own offline copy. Needs dist/site/python (tools/build_lab.sh). Usage: python3 e2e/lab.py [dist/site]
import sys, os, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

site = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'dist/site')
if not os.path.isdir(os.path.join(site, 'python')):
    print('SKIP: dist/site/python not built (run tools/build_lab.sh)'); sys.exit(0)
H = functools.partial(SimpleHTTPRequestHandler, directory=site); H.log_message = lambda *a: None
H.extensions_map = {**SimpleHTTPRequestHandler.extensions_map, '.js': 'application/javascript', '.wasm': 'application/wasm', '.json': 'application/json'}
srv = ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_port}/'
fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)

with sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(service_workers='allow'); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(URL); pg.wait_for_timeout(900)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    pg.wait_for_function("navigator.serviceWorker.controller !== null", timeout=15000)
    pg.evaluate("setYear('msc1'); navigate('studio')"); pg.wait_for_timeout(300)
    href = pg.get_attribute('#view-studio a[href*="python/lab"]', 'href')
    check(href == './python/lab/index.html?path=Pocket_Uni_analysis.ipynb', 'the research studio links to the Python lab on this site')
    pg.evaluate("PU.labsTab = 'notebook'; navigate('labs')"); pg.wait_for_timeout(300)
    if pg.locator('[data-nb-new]').count(): pg.click('[data-nb-new]'); pg.wait_for_timeout(300)
    check(pg.locator('#view-labs a[href*="python/lab"]').count() >= 1, 'the data notebook has a Python lab button')

    lab = ctx.new_page()
    lab.goto(URL + 'python/lab/index.html?path=Pocket_Uni_analysis.ipynb')
    lab.wait_for_function("navigator.serviceWorker.controller && navigator.serviceWorker.controller.scriptURL.includes('/python/service-worker.js')", timeout=30000)
    check(True, 'the lab runs its own offline worker (needed for Python to read uploaded files)')
    try:
        lab.wait_for_selector('.jp-RenderedMarkdown h1:has-text("Pocket Uni Python lab")', timeout=90000); ok = True
    except Exception: ok = False
    check(ok, 'the Python lab opens the starter notebook')
    check(lab.locator('text=Fit a straight line').count() >= 1, 'the starter notebook explains fitting your own data')
    # With internet (set RUN_KERNEL=1, as CI does), run the notebook's Python, then again offline.
    if os.environ.get('RUN_KERNEL') == '1':
        def run_cells():
            lab.click('.jp-Cell.jp-CodeCell >> nth=0'); lab.keyboard.press('Escape')
            for _ in range(3): lab.keyboard.press('Shift+Enter'); lab.wait_for_timeout(300)
            lab.wait_for_selector('.jp-OutputArea-output:has-text("g from the gradient")', timeout=240000)
            return lab.inner_text('.jp-Notebook')
        out = run_cells()
        check('6 points' in out and 'g from the gradient = 9.8' in out, 'Python runs in the lab and fits the example data (g ≈ 9.8)')
        lab.wait_for_timeout(50000)   # the page re-fetches its files through the lab's offline worker
        ctx.set_offline(True)
        lab.reload(); lab.wait_for_selector('.jp-RenderedMarkdown h1', timeout=90000); lab.wait_for_timeout(3000)
        try:
            out = run_cells(); ok = 'g from the gradient' in out
        except Exception: ok = False
        check(ok, 'after the first visit, Python in the lab also runs offline')
        ctx.set_offline(False)
    lab.wait_for_timeout(17000)
    if os.environ.get('RUN_KERNEL') != '1':
        lab.wait_for_timeout(30000)
        ctx.set_offline(True)
        try:
            lab.reload(); lab.wait_for_selector('.jp-RenderedMarkdown h1', timeout=60000); ok = True
        except Exception: ok = False
        check(ok, 'after the first visit, the lab page itself opens offline')
        regs = lab.evaluate("navigator.serviceWorker.getRegistrations().then(rs => rs.map(r => new URL(r.scope).pathname))")
        check('/' in regs, f'opening the lab offline leaves Pocket Uni\'s offline worker in place ({regs})')
        ctx.set_offline(False)
    regs = lab.evaluate("navigator.serviceWorker.getRegistrations().then(rs => rs.map(r => new URL(r.scope).pathname))")
    check('/' in regs and '/python/' in regs, f'after the lab sets up, Pocket Uni\'s offline worker is back alongside the lab\'s ({regs})')
    lab.close()

    # The app's offline start page must still be the app, not the lab.
    ctx.set_offline(True)
    pg.goto(URL); pg.wait_for_timeout(1200)
    check('POCKET UNI' in pg.inner_text('body').upper(), 'after visiting the lab, the app still starts offline')
    ctx.set_offline(False)
    check(not errs, f'no page errors in the app ({errs[:3]})')
    b.close()
srv.shutdown()
print(f'\n{len(fails)} failures')
sys.exit(1 if fails else 0)
