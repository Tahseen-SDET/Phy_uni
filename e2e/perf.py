# Speed check (plan P1–P3, P6): how fast the hosted site gets ready and how fast a class day opens,
# on a desktop and on emulated phones (CPU slowed down, network throttled).
#  - "first visit": nothing cached on the device yet (the learner's saved progress is there), served
#    gzip-compressed with GitHub Pages' cache headers; the offline worker installs as it would for real.
#  - "next visit": the same device a minute later, so the page comes from the browser's cache.
# Usage: python3 e2e/perf.py dist/site [--budget] [--runs 3] [--profiles desktop,mid,slow] [--json out.json]
#   --budget  exit 1 if the mid-range phone misses the budgets below (used by CI).
import sys, json, threading, functools, statistics, argparse, pathlib, gzip, io, os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument('site'); ap.add_argument('--budget', action='store_true'); ap.add_argument('--runs', type=int, default=3)
ap.add_argument('--profiles', default='desktop,mid,slow'); ap.add_argument('--json')
args = ap.parse_args()

# DevTools network presets (bytes per second, latency in ms).
PROFILES = {
    'desktop': dict(cpu=1, net=None, label='Desktop'),
    'mid': dict(cpu=4, net=dict(latency=165, down=9e6 / 8 * 0.9, up=1.5e6 / 8 * 0.9), label='Mid-range phone (4× slower CPU, fast 4G)'),
    'slow': dict(cpu=6, net=dict(latency=562.5, down=1.6e6 / 8 * 0.9, up=0.75e6 / 8 * 0.9), label='Slow phone (6× slower CPU, 3G)'),
}
# Mid-range phone budgets, in milliseconds (first visit, except next_ready).
BUDGET = {'ready': 3000, 'packs': 4000, 'next_ready': 1500, 'day1': 1000, 'day3': 1000}

ROOT = pathlib.Path(args.site).resolve()
TEXT = ('.html', '.js', '.css', '.json', '.svg', '.webmanifest', '.mjs', '.txt')
class Pages(SimpleHTTPRequestHandler):
    """Static files the way GitHub Pages serves them: gzip for text, 10-minute cache, ETag-less."""
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header('Cache-Control', 'max-age=600')
        super().end_headers()
    def send_head(self):
        path = self.translate_path(self.path)
        if os.path.isdir(path): path = os.path.join(path, 'index.html')
        if path.endswith(TEXT) and 'gzip' in self.headers.get('Accept-Encoding', '') and os.path.isfile(path):
            data = gzip.compress(open(path, 'rb').read(), 6)
            self.send_response(200)
            self.send_header('Content-Type', self.guess_type(path)); self.send_header('Content-Encoding', 'gzip')
            self.send_header('Content-Length', str(len(data))); self.end_headers()
            return io.BytesIO(data)
        return super().send_head()
httpd = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Pages, directory=str(ROOT)))
threading.Thread(target=httpd.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{httpd.server_address[1]}/index.html'

DAY = """async ([w, d]) => { const t0 = performance.now(); jump(w, d, 'class');
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); return performance.now() - t0; }"""
READY = "performance.getEntriesByName('pu:ready').length > 0"
# Grade 9's weeks have arrived: the term file holding the learner's week (week 1 may still be being written,
# so any Grade 9 pack counts).
PACKS = "(()=>{try{return Object.keys(PU.content().weeks).some(k => k.startsWith('g9:'))}catch(e){return false}})()"

def throttle(ctx, pg, prof):
    cdp = ctx.new_cdp_session(pg)
    cdp.send('Network.enable')
    if prof['net']:
        n = prof['net']; cdp.send('Network.emulateNetworkConditions', {'offline': False, 'latency': n['latency'], 'downloadThroughput': n['down'], 'uploadThroughput': n['up']})
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': prof['cpu']})

def timings(pg):
    pg.wait_for_function(READY, timeout=180000)
    pg.wait_for_function(PACKS, timeout=180000, polling=50)
    packs = pg.evaluate('performance.now()')
    m = pg.evaluate("""(()=>{const fcp=performance.getEntriesByName('first-contentful-paint')[0],nav=performance.getEntriesByType('navigation')[0];
      return {fcp: fcp?fcp.startTime:null, ready: performance.getEntriesByName('pu:ready')[0].startTime, html: nav.responseEnd, bytes: nav.transferSize}})()""")
    m['packs'] = packs
    return m

def measure(pw, prof, seed):
    b = pw.chromium.launch()
    ctx = b.new_context(storage_state=seed, viewport={'width': 412, 'height': 915} if prof['cpu'] > 1 else {'width': 1300, 'height': 900})
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    throttle(ctx, pg, prof)
    pg.goto(URL, wait_until='load')
    first = timings(pg)
    pg.wait_for_timeout(1500)
    first['day1'] = pg.evaluate(DAY, [9, 1]); pg.wait_for_timeout(400)
    first['day3'] = pg.evaluate(DAY, [9, 3]); pg.wait_for_timeout(1500)
    pg.goto(URL, wait_until='load')            # next visit: page and year file from the caches
    nxt = timings(pg)
    b.close()
    return {**first, 'next_ready': nxt['ready'], 'next_packs': nxt['packs'], 'errors': errs}

with sync_playwright() as pw:
    # A returning Grade 9 learner: welcome screen done, Grade 9 chosen. Only their saved data is kept.
    b = pw.chromium.launch(); ctx = b.new_context(service_workers='block'); pg = ctx.new_page()
    pg.goto(URL); pg.wait_for_timeout(1500)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    pg.evaluate("setYear('g9'); persist()"); pg.wait_for_timeout(300)
    seed = ctx.storage_state(); b.close()
    results = {}
    for name in args.profiles.split(','):
        prof = PROFILES[name]
        runs = [measure(pw, prof, seed) for _ in range(args.runs)]
        keys = ['html', 'bytes', 'fcp', 'ready', 'packs', 'day1', 'day3', 'next_ready', 'next_packs']
        med = {k: statistics.median([r[k] for r in runs if r.get(k) is not None]) for k in keys}
        med['errors'] = sum((r['errors'] for r in runs), [])
        results[name] = med
        print(f"{prof['label']}\n  first visit: page {med['bytes']/1024:.0f} KB downloaded by {med['html']/1000:.1f} s · first paint {med['fcp']/1000:.1f} s · "
              f"app ready {med['ready']/1000:.1f} s · Grade 9 weeks loaded {med['packs']/1000:.1f} s\n"
              f"  next visit: app ready {med['next_ready']/1000:.1f} s · weeks loaded {med['next_packs']/1000:.1f} s\n"
              f"  open a class day: Day 1 {med['day1']/1000:.2f} s · Day 3 {med['day3']/1000:.2f} s"
              + (f"\n  ERRORS {med['errors'][:2]}" if med['errors'] else ''))
httpd.shutdown()
if args.json: json.dump(results, open(args.json, 'w'), indent=1)

fail = []
if args.budget and 'mid' in results:
    r = results['mid']
    for k, lim in BUDGET.items():
        if r[k] > lim: fail.append(f'{k} {r[k]:.0f} ms > {lim} ms')
if any(r['errors'] for r in results.values()): fail.append('page errors')
print('budget: ' + ('FAIL ' + '; '.join(fail) if fail else 'ok'))
sys.exit(1 if fail else 0)
