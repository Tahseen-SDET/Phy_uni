import pathlib
# Every view in every one of the 22 years renders without a page error.
# Usage: python3 e2e/allviews.py dist/Pocket_Uni.html | dist/site
#   With the hosted build (a folder), it is served over http, and the first page that needs the template
#   tables (a separate file there) must show its waiting card and then open.
import sys, os, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
path = os.path.abspath(sys.argv[1])
SITE = os.path.isdir(path)
if SITE:
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=path)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    URL = f'http://127.0.0.1:{srv.server_port}/'
else:
    URL = pathlib.Path(path).resolve().as_uri()
VIEWS = ['home','year','class','book','lab','atlas','grades','catalog','resources','settings','exams','labs','studio','transcript','unit','badges','parents','capstone']
with sync_playwright() as pw:
    # The service worker is blocked on the site: once it controls the page (within about half a second, as it
    # claims the page on its first install), its fetches skip pg.route, and the late templates file would not be late.
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 900}, service_workers='block' if SITE else 'allow')
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    if SITE: pg.route('**/content/templates.*.json', lambda route: (pg.wait_for_timeout(1500), route.continue_()))   # arrive late
    pg.goto(URL); pg.wait_for_timeout(600)
    if SITE:
        pg.evaluate("setYear('g5'); jump(3,1,'class')")
        waiting = 'Opening this page' in pg.inner_text('#view-class')
        pg.wait_for_function('PU.templatesReady()', timeout=30000); pg.wait_for_timeout(300)
        opened = 'Opening this page' not in pg.inner_text('#view-class') and len(pg.inner_text('#view-class')) > 200
        print(f"template page before its tables arrive: {'waits' if waiting else 'DID NOT WAIT'}, then {'opens' if opened else 'DID NOT OPEN'}")
        if not (waiting and opened): errs.append('template tables: waiting card or reopen failed')
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    years = pg.evaluate("SCHOOL_YEARS.map(y=>y.id)"); empty = []
    for y in years:
        pg.evaluate(f"setYear('{y}')")
        for w in (1, 20, 36):
            for v in VIEWS:
                pg.evaluate(f"state.week={w}; state.day={1 + w % 5}; navigate('{v}')")
                if len(pg.inner_text(f'#view-{v}').strip()) < 40: empty.append((y, w, v))
    for bt in ['read','listen','animate','examples','study','present']:
        pg.evaluate(f"setYear('g9'); state.week=7; state.bookTab='{bt}'; navigate('book')")
    print(f'{len(years)} years × 3 weeks × {len(VIEWS)} views rendered; empty views: {empty[:5]}; page errors: {errs[:3]}')
    b.close(); sys.exit(1 if errs or empty else 0)
