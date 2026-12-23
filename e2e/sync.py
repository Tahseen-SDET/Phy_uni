import pathlib
# Google Drive sync test: two devices share a stand-in Google Drive (and a stand-in Google sign-in).
# Covers first sync, merging both ways, the different-learner guard, the parent view, adding a learner
# from Drive, expired sign-in and offline. Usage: python3 e2e/sync.py [dist/site]
import sys, os, json, re, threading, functools, urllib.parse
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

site = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'dist/site')
H = functools.partial(SimpleHTTPRequestHandler, directory=site); H.log_message = lambda *a: None
srv = ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_port}/'

fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)

DRIVE = {}   # id -> {name, content}
COUNT = {'n': 0}
def drive(route):
    req = route.request
    cors = {'access-control-allow-origin': '*'}
    if not (req.headers.get('authorization') or '').startswith('Bearer tok'):
        return route.fulfill(status=401, body='{}', headers=cors)
    u = urllib.parse.urlparse(req.url); qs = urllib.parse.parse_qs(u.query); path = u.path
    if req.method == 'GET' and path == '/drive/v3/files':
        q = qs.get('q', [''])[0]; m = re.search(r"name='(.+)'", q)
        files = [{'id': i, 'name': f['name'], 'modifiedTime': '2026-12-10T00:00:00Z'} for i, f in DRIVE.items() if not m or f['name'] == m.group(1)]
        return route.fulfill(status=200, content_type='application/json', body=json.dumps({'files': files}), headers=cors)
    m = re.match(r'^/drive/v3/files/([^/]+)$', path)
    if req.method == 'GET' and m and qs.get('alt') == ['media']:
        f = DRIVE.get(m.group(1))
        return route.fulfill(status=200 if f else 404, content_type='application/json', body=f['content'] if f else '{}', headers=cors)
    if req.method == 'POST' and path == '/upload/drive/v3/files':
        body = req.post_data or ''
        parts = [p for p in re.split(r'--pu[a-z0-9]+(?:--)?', body) if p.strip()]
        meta = json.loads(parts[0].split('\r\n\r\n', 1)[1].strip()); content = parts[1].split('\r\n\r\n', 1)[1].rstrip('\r\n')
        COUNT['n'] += 1; fid = f'file{COUNT["n"]}'
        assert meta['parents'] == ['appDataFolder']
        DRIVE[fid] = {'name': meta['name'], 'content': content}
        return route.fulfill(status=200, content_type='application/json', body=json.dumps({'id': fid}), headers=cors)
    m = re.match(r'^/upload/drive/v3/files/([^/]+)$', path)
    if req.method == 'PATCH' and m and m.group(1) in DRIVE:
        DRIVE[m.group(1)]['content'] = req.post_data
        return route.fulfill(status=200, content_type='application/json', body='{}', headers=cors)
    return route.fulfill(status=400, body='{}', headers=cors)

GIS = """
window.__gis = 0;
window.google = { accounts: { oauth2: {
  initTokenClient(cfg) { return { requestAccessToken(o) { window.__gis++; window.__gisCfg = { client_id: cfg.client_id, scope: cfg.scope, prompt: o && o.prompt };
    setTimeout(() => cfg.callback({ access_token: 'tok-' + window.__gis, expires_in: 3600, scope: cfg.scope }), 20); } }; },
  hasGrantedAllScopes: () => true, revoke: (t, cb) => cb && cb({ successful: true }) } } };
"""
CLIENT = '1234-abc.apps.googleusercontent.com'

def device(b, name):
    ctx = b.new_context(); ctx.add_init_script(GIS); ctx.route('https://www.googleapis.com/**', drive)
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('dialog', lambda d: d.dismiss() if 'Combine' in d.message else d.accept())
    pg.goto(URL); pg.wait_for_timeout(900)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    return ctx, pg, errs

def parent_setup(pg):
    pg.evaluate("navigate('settings')"); pg.wait_for_timeout(300)
    pg.fill('[data-fam-newpin]', '1357'); pg.fill('[data-fam-newpin2]', '1357'); pg.click('[data-fam-setpin]'); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('.pu-sync details').open = true")
    pg.fill('[data-sync-client]', CLIENT); pg.click('[data-sync-saveclient]'); pg.wait_for_timeout(200)

def sync(pg):
    pg.evaluate("navigate('settings')"); pg.wait_for_timeout(250)
    pg.click('[data-sync-now]'); pg.wait_for_timeout(1500)

def drive_doc(name):
    f = next((f for f in DRIVE.values() if f['name'] == name), None)
    return json.loads(f['content']) if f else None

with sync_playwright() as pw:
    b = pw.chromium.launch()

    # ---- device A: progress, then first sync ----
    A, pa, ea = device(b, 'A')
    parent_setup(pa)
    check(pa.locator('[data-sync-now]').is_enabled(), 'after the parent adds a client ID, "Connect Google Drive" is available')
    pa.evaluate("setYear('g9'); state.done['g9:1:1'] = true; state.notes['g9:1:1'] = 'from A'; persist();")
    pa.evaluate("jump(3,2,'class')"); pa.wait_for_timeout(400)
    iid = pa.evaluate("[...document.querySelectorAll('[data-pu-prob]')].find(c => c.dataset.type === 'numeric').dataset.puProb")
    pa.fill(f'[data-pu-prob="{iid}"] [data-pu-input]', '1 m'); pa.click(f'[data-pu-prob="{iid}"] [data-pu-check="unsure"]'); pa.wait_for_timeout(300)
    sync(pa)
    cfg = pa.evaluate("window.__gisCfg")
    check(cfg['client_id'] == CLIENT and cfg['scope'].endswith('/auth/drive.appdata') and cfg['prompt'] == 'consent', 'Google sign-in asks only for the private app-data folder, with consent the first time')
    d = drive_doc('learner-main.json')
    check(d and d['legacy']['done'].get('g9:1:1') and len(d['v4']['attempts']) == 1, 'the first sync uploads A\'s progress to Drive')
    check('sk-ant' not in json.dumps(d) and 'pinHash' not in json.dumps(d), 'no parent PIN or tutor key goes to Drive')

    # ---- device B: fresh, gets A's progress, adds its own ----
    B, pb, eb = device(b, 'B')
    parent_setup(pb)
    sync(pb)
    check(pb.evaluate("state.done['g9:1:1']") is True and pb.evaluate("state.year") == 'g9' and pb.evaluate("PU.store.get().attempts.length") == 1, 'a new device receives the progress from Drive')
    pb.evaluate("state.done['g9:1:2'] = true; state.notes['g9:1:1'] = 'edited on B'; persist();")
    pb.wait_for_timeout(300); sync(pb)
    sync(pa)
    check(pa.evaluate("state.done['g9:1:2']") is True and pa.evaluate("state.notes['g9:1:1']") == 'edited on B', 'A receives B\'s new progress and the newer note')
    check(pa.evaluate("Object.keys(state.done).filter(k => state.done[k]).length") == 2 and pa.evaluate("PU.store.get().attempts.length") == 1, 'nothing is duplicated or lost after syncing both ways')
    n_files = len(DRIVE)
    sync(pa)
    check(len(DRIVE) == n_files, 'syncing again with no changes does not create new files')

    # ---- Phase 6: minutes from both devices add up; a unit test and a badge reach the other one ----
    LOG = "PU.store.update(d => { const t = new Date(), k = [t.getFullYear(), String(t.getMonth() + 1).padStart(2, '0'), String(t.getDate()).padStart(2, '0')].join('-'); d.study.log[k] = { '%s': { physics: %d } }; })"
    pa.evaluate(LOG % ('devA', 1200)); pb.evaluate(LOG % ('devB', 600))
    pb.evaluate("PU.store.update(d => { d.study.badges.week = 5; d.course.g9 = { tests: { 'g9-a1': { pct: 0.9, passedAt: 5 } } }; })")
    pa.wait_for_timeout(400); pb.wait_for_timeout(400); sync(pa); sync(pb); sync(pa)
    mins = "Object.values(PU.store.get().study.log).flatMap(d => Object.values(d)).reduce((n, x) => n + x.physics, 0)"
    check(pa.evaluate(mins) == 1800 and pb.evaluate(mins) == 1800, 'study minutes from two devices add up on both')
    check(pa.evaluate("PU.store.get().study.badges.week") == 5 and pa.evaluate("PU.store.get().course.g9.tests['g9-a1'].passedAt") == 5, 'a badge and a unit test reach the other device')

    # ---- device C: a different child in the same slot is not merged ----
    C, pc, ec = device(b, 'C')
    pc.evaluate("PROFILES.list[0].name = 'Zara'; saveProfiles(); state.done['g5:1:1'] = true; persist();")
    parent_setup(pc)
    before = DRIVE[next(i for i, f in DRIVE.items() if f['name'] == 'learner-main.json')]['content']
    sync(pc)
    after = DRIVE[next(i for i, f in DRIVE.items() if f['name'] == 'learner-main.json')]['content']
    check(before == after and pc.evaluate("!state.done['g9:1:1']"), 'a different learner in the same slot is not combined without permission')
    C.close()

    # ---- a second learner on A, then the parent view on B ----
    pa.evaluate("PROFILES.list.push({id: 'psam', name: 'Sam'}); switchProfile('psam')"); pa.wait_for_timeout(1200)
    if pa.locator('[data-pl-close]').count(): pa.click('[data-pl-close]')
    pa.evaluate("setYear('g10'); state.done['g10:3:1'] = true; persist();")
    sync(pa)
    check(drive_doc('learner-psam.json') is not None, 'each learner has a separate file in Drive')
    pb.evaluate("navigate('settings')"); pb.wait_for_timeout(250)
    if pb.locator('[data-fam-unlock]').count(): pb.fill('[data-fam-pin]', '1357'); pb.click('[data-fam-unlock]'); pb.wait_for_timeout(250)
    pb.evaluate("document.querySelector('.pu-sync details').open = true"); pb.click('[data-sync-parent]'); pb.wait_for_timeout(1500)
    pv = pb.text_content('#puParentView')
    check(pb.locator('.pu-parent-learner').count() == 2 and 'Sam' in pv and '2 class days completed' in pv, 'the parent view lists every learner with their progress')
    check('This week:' in pv and '30 min studied' in pv and 'Ask this week' in pv, 'with the week\'s study time and one thing to ask')
    pb.click('[data-sync-add]'); pb.wait_for_timeout(2600)
    check(pb.evaluate("PROFILES.active") == 'psam' and pb.evaluate("state.done['g10:3:1']") is True, '"Add to this device" brings Sam\'s progress to B')

    # ---- expired sign-in and offline ----
    gis = pb.evaluate("window.__gis")
    pb.evaluate("sessionStorage.removeItem('pu-gtoken')"); pb.reload(); pb.wait_for_timeout(900)
    sync(pb)
    check(pb.evaluate("window.__gis") == gis + 1 and pb.evaluate("PU.sync.syncStatus()") == 'ok', 'when the sign-in has expired, "Sync now" signs in again and syncs')
    B.set_offline(True)
    pb.click('[data-sync-now]'); pb.wait_for_timeout(600)
    check(pb.evaluate("PU.sync.syncStatus()") == 'network', 'offline, sync waits and says progress is safe on the device')
    B.set_offline(False)

    # ---- the downloaded single file explains that sync needs the web app ----
    F = b.new_context(); pf = F.new_page(); pf.goto(pathlib.Path(site).parent.joinpath('Pocket_Uni.html').resolve().as_uri()); pf.wait_for_timeout(800)
    pf.evaluate("navigate('settings')"); pf.wait_for_timeout(300)
    check('installed web app' in pf.inner_text('.pu-sync'), 'the downloaded file explains that sync works in the web app')

    check(not (ea or eb), f'no page errors ({(ea + eb)[:3]})')
    b.close()
srv.shutdown()
print(f'\n{len(fails)} failures')
sys.exit(1 if fails else 0)
