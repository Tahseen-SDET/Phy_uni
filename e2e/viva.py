import pathlib
# Recorded viva (research studio): record with a fake microphone, play back, self-mark, mark as reviewed,
# delete, and a refused microphone. Usage: python3 e2e/viva.py dist/Pocket_Uni.html
import sys
from playwright.sync_api import sync_playwright

app = pathlib.Path(sys.argv[1]).resolve().as_uri()
fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)

def open_viva(pg):
    pg.goto(app); pg.wait_for_timeout(900)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    pg.evaluate("setYear('msc1'); navigate('studio')"); pg.wait_for_timeout(300)
    pg.click('[data-rs-tab="viva"]'); pg.wait_for_timeout(300)

with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    ctx = b.new_context(permissions=['microphone']); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('dialog', lambda d: d.accept())
    open_viva(pg)
    check(pg.locator('[data-rs-rec]').count() >= 3, 'each viva question has a "Record my answer" button')

    pg.click('[data-rs-rec="0"]'); pg.wait_for_timeout(2600)
    check(pg.locator('[data-rs-recstop="0"]').count() == 1 and pg.locator('[data-rs-rec="1"]').is_disabled(), 'while recording, a Stop button and timer show and other recordings wait')
    check(pg.inner_text('[data-rs-clock]') in ('0:02', '0:03'), 'the recording timer counts up')
    pg.click('[data-rs-recstop="0"]'); pg.wait_for_timeout(1200)
    rec = pg.evaluate("PU.store.get().research.msc1.recordings[0]")
    check(rec and len(rec) == 1 and rec[0]['size'] > 0 and 2000 <= rec[0]['dur'] <= 4500, 'stopping saves the recording with its length')
    blob = pg.evaluate("PU.store.getFile(PU.store.get().research.msc1.recordings[0][0].key).then(b => b ? b.size : 0)")
    check(blob > 0, 'the audio is stored on this device')
    pg.wait_for_function("document.querySelector('[data-rs-audio]') && document.querySelector('[data-rs-audio]').src.startsWith('blob:')", timeout=5000)
    playable = pg.evaluate("""new Promise(res => { const a = document.querySelector('[data-rs-audio]'); a.preload = 'auto';
        a.onloadedmetadata = () => res(true); a.onerror = () => res(false); a.load(); setTimeout(() => res(a.readyState > 0), 4000); })""")
    check(playable, 'the recording can be played back')

    boxes = pg.locator('[data-rs-vmark^="0:0:"]')
    check(boxes.count() == 6, 'the take has the six-point viva checklist')
    boxes.nth(0).check(); pg.wait_for_timeout(250)
    pg.locator('[data-rs-vmark^="0:0:"]').nth(2).check(); pg.wait_for_timeout(250)
    check('2 of 6' in pg.inner_text('.pu-viva-take'), 'self-marking updates the score (2 of 6)')
    pg.check('[data-rs-vreviewed="0:0"]'); pg.wait_for_timeout(200)

    pg.reload(); pg.wait_for_timeout(900)
    pg.evaluate("navigate('studio')"); pg.wait_for_timeout(300)
    if pg.locator('[data-rs-tab="viva"]').count(): pg.click('[data-rs-tab="viva"]'); pg.wait_for_timeout(500)
    r0 = pg.evaluate("PU.store.get().research.msc1.recordings[0][0]")
    check(sum(1 for v in r0['marks'].values() if v) == 2 and r0['reviewed'] is True, 'marks and the reviewed tick are saved')
    pg.wait_for_function("document.querySelector('[data-rs-audio]') && document.querySelector('[data-rs-audio]').src.startsWith('blob:')", timeout=5000)
    check(True, 'after a reload the recording is still there to play')

    key = r0['key']
    pg.click('[data-rs-vdel="0:0"]'); pg.wait_for_timeout(500)
    check(pg.evaluate("PU.store.get().research.msc1.recordings[0].length") == 0 and pg.evaluate("k => PU.store.getFile(k).then(b => !b)", key), 'deleting a take removes the audio too')
    check(not errs, f'no page errors ({errs[:3]})')
    b.close()

    # Microphone refused
    b2 = pw.chromium.launch(); c2 = b2.new_context(); p2 = c2.new_page(); e2 = []
    p2.on('pageerror', lambda e: e2.append(str(e)))
    open_viva(p2)
    p2.click('[data-rs-rec="0"]'); p2.wait_for_timeout(1500)
    body = p2.inner_text('body')
    check('Microphone access was not allowed' in body and p2.locator('[data-rs-recstop]').count() == 0, 'if the microphone is refused, the studio says how to allow it')
    check(not e2, f'no page errors ({e2[:3]})')
    b2.close()
print(f'\n{len(fails)} failures')
sys.exit(1 if fails else 0)
