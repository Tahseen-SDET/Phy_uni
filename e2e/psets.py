import pathlib
# Weekly problem sets (BSc and above): uses two stand-in BSc Year 1 weeks built from Grade 9 packs.
# Usage: python3 e2e/psets.py dist/Pocket_Uni.html
import sys
from playwright.sync_api import sync_playwright

app = pathlib.Path(sys.argv[1]).resolve().as_uri()
fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)

FIXTURE = """() => {
  const C = PU.content();
  for (const w of [1, 2]) {
    const src = C.weeks['g9:' + (w + 2)];   // Grade 9's C1 and C2 (weeks 3 and 4) stand in for BSc weeks 1 and 2
    const p = JSON.parse(JSON.stringify(src));
    const re = id => id.replace(/^g9-/, 'ug1-');
    p.id = re(p.id); p.year = 'ug1'; p.week = w; delete p.code;
    for (const x of [...p.problems, ...p.exit]) x.id = re(x.id);
    C.weeks['ug1:' + w] = p;
    C.weekIndex.push({ id: p.id, year: 'ug1', week: w, title: p.title, covers: p.covers, status: 'draft' });
  }
}"""
ANSWER = """iid => {
  const inst = PU.problems.instance(iid), p = inst.problem, card = document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"]`);
  if (p.type === 'numeric') { card.querySelector('[data-pu-input]').value = p.answer.value + ' ' + (p.answer.unit || ''); card.querySelector('[data-pu-input]').dispatchEvent(new Event('input', {bubbles: true})); card.querySelector('[data-pu-check="sure"]').click(); return true; }
  if (p.type === 'choice') { card.querySelector(`[data-pu-opt="${p.options.findIndex(o => o.correct)}"]`).click(); document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"] [data-pu-check="sure"]`).click(); return true; }
  return false;
}"""

with sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); dialogs = []
    pg.on('dialog', lambda d: (dialogs.append(d.message), d.accept()))
    pg.goto(app); pg.wait_for_timeout(900)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    pg.evaluate(FIXTURE)
    pg.evaluate("PU.family.set({tutor: {enabled: true, key: 'sk-ant-x', model: 'claude-haiku-5-5', limit: 20}})")

    # Grade 9 has no problem set
    pg.evaluate("setYear('g9'); jump(4,5,'class')"); pg.wait_for_timeout(300)
    check(pg.locator('#puPset').count() == 0, 'school years have no weekly problem set')

    # BSc Year 1, week 2, Friday
    pg.evaluate("setYear('ug1'); jump(2,5,'class')"); pg.wait_for_timeout(400)
    check(pg.locator('#puPset').count() == 1, 'BSc Day 5 shows the weekly problem set')
    due = pg.evaluate("(() => { const d = dateSequence()[9]; return d.toLocaleDateString([], {weekday: 'long', day: 'numeric', month: 'long'}).toUpperCase(); })()")
    check(due in pg.inner_text('#puPset .eyebrow'), f"it is due on the week's Friday ({due})")
    iids = pg.evaluate("[...document.querySelectorAll('#puPset [data-pu-prob]')].map(c => c.dataset.puProb)")
    pids = [i.split(':', 1)[1] for i in iids]
    check(len(iids) == 6 and any(p.startswith('ug1-w01') for p in pids) and any(p.startswith('ug1-w02') for p in pids), 'the set has 6 problems, including some from the week before')
    check(pg.locator('#puPset [data-pu-tutor]').count() == 0, 'the AI tutor is not available on marked problem sets')

    answered = 0
    for iid in iids:
        if pg.evaluate(ANSWER, iid): answered += 1; pg.wait_for_timeout(120)
    status = pg.evaluate("PU.problemSets.setStatus(PU.pack('ug1', 2))")
    check(status['answered'] == answered and abs(status['mark'] - answered / 6) < 1e-9, f'answers are marked as they go ({answered} of 6 right first time)')
    check(f'{answered} of 6 answered' in pg.inner_text('#puPset'), 'the running count updates on the page')

    pg.click('[data-pu-pset-submit]'); pg.wait_for_timeout(400)
    sub = pg.evaluate("PU.store.get().problemSets['ug1-w02']")
    check((answered == 6) or any('Unanswered problems score zero' in m for m in dialogs), 'submitting with gaps asks for confirmation first')
    check(sub and sub['late'] is False and abs(sub['score'] - answered / 6) < 1e-9, 'the submitted set is recorded on time with its mark')
    check('On time' in pg.inner_text('#puPset') and pg.locator('#puPset [data-pu-prob]').count() == 0, 'after submitting, the set shows its mark and is closed')

    # A late submission for week 1: move the calendar back so its Friday has passed
    pg.evaluate("state.start = '2026-09-07'; persist(); jump(1,5,'class')"); pg.wait_for_timeout(400)
    check('Past the due date' in pg.inner_text('#puPset'), 'an overdue set says it will be marked late')
    first = pg.evaluate("[...document.querySelectorAll('#puPset [data-pu-prob]')][0].dataset.puProb")
    pg.evaluate(ANSWER, first); pg.wait_for_timeout(150)
    pg.click('[data-pu-pset-submit]'); pg.wait_for_timeout(400)
    check(pg.evaluate("PU.store.get().problemSets['ug1-w01'].late") is True and 'Late' in pg.inner_text('#puPset'), 'a set submitted after Friday is flagged late')

    # Transcript
    pg.evaluate("navigate('transcript')"); pg.wait_for_timeout(400)
    tr = pg.inner_text('#view-transcript')
    check('Problem sets' in tr and '2 submitted, 1 late' in tr, 'the transcript shows problem-set marks, with late ones flagged')
    check('weekly problem sets from BSc up (30%)' in tr, 'the transcript explains how problem sets count')

    # Survives a reload
    pg.reload(); pg.wait_for_timeout(800)
    check(pg.evaluate("Object.keys(PU.store.get().problemSets).length") == 2, 'submitted sets are saved')
    check(not errs, f'no page errors ({errs[:3]})')
    b.close()
print(f'\n{len(fails)} failures')
sys.exit(1 if fails else 0)
