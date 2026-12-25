# Balanced-equation answers: the Lab's equation practice, answered in the browser with the buttons, the keyboard and by typing.
# Usage: python3 e2e/equations.py [dist/LampLite.html]
import json, os, sys
from playwright.sync_api import sync_playwright

FILE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'dist/LampLite.html')
fails = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)
START = {'schemaVersion': 3, 'g9Order': 3, 'year': 'g9', 'week': 1, 'day': 1, 'start': '2026-12-21', 'done': {}, 'notes': {}, 'ratings': {}, 'attendance': {}}
SEED = "s=>{localStorage.setItem('pu-academy-v2',JSON.stringify(s));localStorage.setItem('pu-profiles-v1',JSON.stringify({active:'main',list:[{id:'main',name:'Tara',avatar:'🦊',noName:true}]}))}"
card = lambda q: f'[data-pu-prob="try:{q}"]'
def open_page(b, w=1280, h=860):
    pg = b.new_context(viewport={'width': w, 'height': h}, has_touch=w < 500).new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e))); pg.on('console', lambda m: pg.errs.append(m.text) if m.type == 'error' else None)
    pg.goto('file://' + FILE); pg.evaluate(SEED, START); pg.reload(); pg.wait_for_timeout(700)
    return pg
def answer(pg, q, wrong=False):
    c = pg.locator(card(q['id']))
    if q['ask'] == 'balance':
        for i, n in enumerate(q['answer']):
            for _ in range(n - 1): c.locator(f'[data-pu-eqstep="{i}:1"]').click()
    elif q['ask'] == 'formula': c.locator('[data-pu-input]').fill(q['formula'])
    else:
        k = len(q['left']); side = lambda fs, o: ' + '.join((str(q['answer'][o + i]) if q['answer'][o + i] > 1 else '') + f for i, f in enumerate(fs))
        c.locator('[data-pu-input]').fill(side(q['left'], 0) + ' -> ' + side(q['right'], k))
    c.locator('[data-pu-check="sure"]').click()

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = open_page(b)
    pg.evaluate("navigate('labs')"); pg.wait_for_timeout(200)
    check(pg.locator('[data-labs-go="equations"], [data-labs-tab="equations"]').count() == 0, 'the physics Lab has no Equations page')
    pg.click('[data-pu-subject="chemistry"]'); pg.wait_for_timeout(200)
    pg.click('#subnav [data-labs-go="equations"]'); pg.wait_for_timeout(200)
    check(pg.inner_text('h1') == 'Balance the atoms.', 'the chemistry Lab has an Equations page')
    steps = pg.evaluate('PU.equations'); qs = [q for s in steps for q in s['items']]
    # by hand, on the first question
    q = qs[0]; c = pg.locator(card(q['id']))
    check('H₂' in c.inner_text() and 'O₂' in c.inner_text() and 'H₂O' in c.inner_text(), 'the formulas show with their small numbers')
    check(c.locator('.pu-confseg.pu-wait').count() == 1, 'an answer can be checked only once a number has been changed')
    c.locator('[data-pu-eqcount]').click(); rows = c.locator('.pu-rx .pu-rx-count tbody tr').all_inner_texts()
    check(len(rows) == 2 and 'oxygen (O)\t2\t1\tno' in rows[1], f'the atom count shows both sides ({rows})')
    c.locator('[data-pu-eqstep="2:1"]').focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(50)
    check(c.locator('output').all_inner_texts() == ['1', '1', '2'] and pg.evaluate("document.activeElement.dataset.puEqstep") == '2:1', 'the buttons work from the keyboard and keep their place')
    c.locator('[data-pu-check="sure"]').click()
    check('Count the hydrogen atoms: 2 on the left and 4 on the right.' in c.locator('.pu-feedback').inner_text(), 'a wrong answer names an atom to count')
    for _ in range(3): c.locator('[data-pu-eqstep="0:1"]').click()
    c.locator('[data-pu-eqstep="1:1"]').click()
    for _ in range(2): c.locator('[data-pu-eqstep="2:1"]').click()
    c.locator('[data-pu-check="sure"]').click()
    check('Divide every number by 2.' in c.locator('.pu-feedback').inner_text(), 'numbers that balance but aren’t the smallest are sent back')
    for i, k in ((0, 2), (1, 1), (2, 2)):
        for _ in range(k): c.locator(f'[data-pu-eqstep="{i}:-1"]').click()
    c.locator('[data-pu-check="sure"]').click()
    check(c.locator('.pill.good', has_text='Solved').count() == 1 and '2H₂ + O₂ → 2H₂O' in c.locator('.pu-solution').inner_text(), 'the right numbers are accepted, and the solution shows the equation')
    # every other question, step by step
    bad = []
    for s in steps:
        pg.click(f'[data-eq-step="{s["id"]}"]'); pg.wait_for_timeout(80)
        for q in s['items']:
            if q is qs[0]: continue
            answer(pg, q)
            if pg.locator(card(q['id']) + '.is-solved').count() != 1: bad.append((q['id'], pg.locator(card(q['id']) + ' .pu-feedback').inner_text()))
    check(not bad, f'all {len(qs)} questions accept their answers ({bad[:3]})')
    # typing
    pg.reload(); pg.wait_for_timeout(700); pg.evaluate("PU.labsTab='equations'; navigate('labs')"); pg.wait_for_timeout(200)
    chips = pg.locator('[data-eq-step]').all_inner_texts()
    check(all(x.endswith('7 of 7') for x in chips), f'what is solved is remembered after a reload ({chips})')
    pg.click('[data-eq-step="write"]'); w = next(q for q in qs if q['ask'] == 'write'); c = pg.locator(card(w['id'])); box = c.locator('[data-pu-input]')
    box.click(); pg.keyboard.type('2C + O2 '); c.locator('[data-pu-eqarrow]').click(); pg.keyboard.type(' 2co')
    check(c.locator('[data-pu-eqread]').inner_text() == '', 'nothing is read back while a formula can’t be read')
    pg.keyboard.press('Enter'); check('capital letter' in c.locator('.pu-feedback').inner_text() and pg.evaluate("PU.store.get().attempts.filter(a=>a.pid==='%s').length" % w['id']) == 1, 'a slip in typing gets a hint and isn’t marked as an attempt')
    box = c.locator('[data-pu-input]'); box.click(); pg.keyboard.press('End'); [pg.keyboard.press('Backspace') for _ in range(2)]; pg.keyboard.type('CO')
    check(c.locator('[data-pu-eqread]').inner_text() == 'Reads as 2C + O₂ → 2CO', 'the equation is read back as it is typed')
    pg.keyboard.press('Enter'); check(pg.locator(card(w['id']) + '.is-solved').count() == 1, 'Enter checks a typed equation')
    # back to physics from the Equations page
    pg.click('[data-pu-subject="physics"]'); pg.wait_for_timeout(200)
    check(pg.locator('[data-labs-tab="equations"], [data-labs-go="equations"]').count() == 0 and pg.inner_text('h1') == 'Measure, plot, fit, conclude.', 'changing to physics opens the physics Lab')
    check(not pg.errs, f'no page errors ({pg.errs[:3]})')
    # on a phone
    ph = open_page(b, 390, 844); ph.evaluate("setYear('chem-g9'); PU.labsTab='equations'; navigate('labs')"); ph.wait_for_timeout(300); wide = []
    for s in steps:
        ph.click(f'[data-eq-step="{s["id"]}"]'); ph.wait_for_timeout(80)
        for t in ph.locator('[data-pu-eqcount]').all(): t.click()
        wide += ph.evaluate("[...document.querySelectorAll('.pu-prob, .pu-rx-sp, .pu-rx-in, .pu-rx-count')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).map(e=>e.className)")
        small = ph.evaluate("[...document.querySelectorAll('.pu-rx-step button')].filter(e=>e.getBoundingClientRect().height<34||e.getBoundingClientRect().width<34).length")
        if small: wide.append(f'{small} small buttons')
        if ph.evaluate("[...document.querySelectorAll('.pu-rx-in')].some(e=>e.getBoundingClientRect().height>60)"): wide.append('a tall answer box')
    check(not wide and ph.evaluate('document.documentElement.scrollWidth<=innerWidth+1'), f'every question fits a phone ({wide[:3]})')
    check(not ph.errs, f'no page errors on the phone ({ph.errs[:3]})')
    b.close()
print(len(fails), 'failures'); sys.exit(1 if fails else 0)
