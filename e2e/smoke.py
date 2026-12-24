import tempfile
import pathlib
# End-to-end smoke test of Pocket Uni: every v4 feature, desktop and phone sizes.
# Usage: python3 e2e/smoke.py dist/Pocket_Uni.html [screenshot-dir]
import sys, os, json
from playwright.sync_api import sync_playwright

path = os.path.abspath(sys.argv[1]); shots = sys.argv[2] if len(sys.argv) > 2 else None
fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)
def shot(pg, name, full=False):
    if shots: pg.screenshot(path=f'{shots}/{name}.png', full_page=full)

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={'width': 1300, 'height': 950}, accept_downloads=True)
    pg = ctx.new_page()
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(pathlib.Path(path).resolve().as_uri()); pg.wait_for_timeout(700)

    # 1. Placement check from the first-run welcome
    check(pg.locator('.pu-modal').count() == 1, 'first-run welcome appears')
    shot(pg, '01-welcome')
    pg.select_option('#puAge', '14'); pg.click('[data-pl-begin]'); pg.wait_for_timeout(100)
    n = 0
    while pg.locator('[data-pl-next]').count() and n < 25:
        item = pg.evaluate("(()=>{const c=document.querySelector('.pu-modal [data-pu-prob]');const i=PU.problems.instance(c.dataset.puProb);return {iid:c.dataset.puProb,level:i.problem.level,type:i.problem.type,ans:i.problem.answer,opts:i.problem.options}})()")
        lvl = ['kg','g2','g4','g6','g8','g9','g10','g11','g12','ug1','ug2','ug3','msc1'].index(item['level'])
        knows = lvl <= 4  # simulate a learner secure up to Grade 8
        if knows:
            if item['type'] == 'choice':
                idx = [k for k, o in enumerate(item['opts']) if o.get('correct')][0]
                pg.click(f'.pu-modal [data-pu-opt="{idx}"]')
            else:
                pg.fill('.pu-modal .pu-num', f"{item['ans']['value']} {item['ans']['unit']}")
            pg.click('[data-pl-next]')
        else:
            pg.click('[data-pl-skip]')
        n += 1; pg.wait_for_timeout(30)
    res = pg.inner_text('.pu-modal')
    shot(pg, '02-placement-result')
    check('Grade 9' in res, f'placement suggests Grade 9 for a learner secure to Grade 8 ({n} questions)')
    pg.click('[data-pl-start]'); pg.wait_for_timeout(200)
    check(pg.evaluate('state.year') == 'g9', 'starting the suggested year sets Grade 9')
    check('Suggested start' in pg.inner_text('#view-home'), 'the Today page shows the placement result')
    shot(pg, '03-home')

    # 2. A week: struggle on a problem to trigger the bridge offer
    pg.evaluate("jump(116,1,'class')"); pg.wait_for_timeout(200)
    pg.fill('#puHookText', 'I think it depends on how fast you throw it'); pg.click('[data-pu-hook]'); pg.wait_for_timeout(100)
    iid = pg.evaluate("[...document.querySelectorAll('#view-class [data-pu-prob]')].map(e=>e.dataset.puProb).find(i=>PU.problems.instance(i).problem.type==='numeric')")
    sel = f'[data-pu-prob="{iid}"]'
    for _ in range(2):
        pg.fill(sel + ' .pu-num', '999 kg'); pg.click(sel + ' [data-pu-check="sure"]'); pg.wait_for_timeout(60)
    check(pg.locator(sel + ' [data-pu-stuck]').count() == 1, "after two wrong tries, 'I'm stuck' appears")
    bridge = pg.locator(sel + ' .pu-bridge').inner_text()
    check('bridge' in bridge.lower(), 'a gap-repair bridge is offered for a weak prerequisite')
    if pg.locator(sel + ' [data-pu-bridge]').count():
        pg.click(sel + ' [data-pu-bridge]'); pg.wait_for_timeout(100)
        check(pg.locator(sel + ' .pu-bridge-body [data-pu-prob]').count() >= 1, 'bridge opens with problems from the earlier week')
    shot(pg, '04-bridge')

    # 3. Spaced review: make an item due and find it on the Today page
    pg.evaluate("jump(4,2,'class')"); pg.wait_for_timeout(100)
    pg.evaluate("PU.store.update(d=>{d.reviewQueue={'g9-w01-p2':{box:0,due:Date.now()-1000,last:Date.now()-86400000}}})")
    pg.evaluate("draw()"); pg.wait_for_timeout(100)
    check(pg.locator('.pu-reviewline').count() == 1, 'a class says that a review question is due')
    pg.click('.pu-reviewline [data-pu-daily-go]'); pg.wait_for_timeout(200)
    check(pg.evaluate("state.view") == 'home' and pg.locator('#puDaily [data-pu-prob$=":g9-w01-p2"]').count() == 1, 'and it opens on the Today page')

    # 4. Exams: sit term 1 and submit
    pg.evaluate("navigate('exams')"); pg.wait_for_timeout(150)
    shot(pg, '05-exams')
    pg.click('[data-ex-start="1"]:not([data-ex-timed])'); pg.wait_for_timeout(150)
    q = pg.locator('#view-exams [data-pu-prob]').count()
    check(q == 24, f'term 1 exam has 24 questions ({q})')
    pg.evaluate("""(()=>{document.querySelectorAll('#view-exams [data-pu-prob]').forEach((c,k)=>{if(k%2)return;const i=PU.problems.instance(c.dataset.puProb),p=i.problem;
      if(p.type==='numeric'||p.type==='estimate'){i.text=p.answer.value+' '+(p.answer.unit||'')}else if(p.type==='vector'){const o=p.origin||[0,0];i.vec=[o[0]+p.answer.x,o[1]+p.answer.y]}else if(p.type==='choice'){i.selected=p.options.findIndex(o=>o.correct)}else if(p.type==='spot'){i.selected=p.wrong}else if(p.type==='sketch'){i.selected=p.answer}else if(p.type==='order'){i.order=p.items.map((_,j)=>j)}else if(p.type==='fbd'){i.fbd=Object.fromEntries(p.forces.map(f=>[f.id,{dir:f.dir,size:f.size||3}]))}else if(p.type==='ray'){i.ray={...PU.problems.ray(p),moved:[0,1,'img']}}})})()""")
    pg.on('dialog', lambda d: d.accept())
    pg.click('[data-ex-submit]'); pg.wait_for_timeout(200)
    txt = pg.inner_text('#view-exams')
    check('Term 1 exam: 12/24' in txt, 'exam marks half-answered paper as 12/24')
    pg.click('[data-ex-review]'); pg.wait_for_timeout(100)
    check(pg.locator('#exReview [data-pu-prob]').count() == 24, 'exam review shows all answers with solutions available')
    shot(pg, '06-exam-result')

    # 5. Report card, topic map
    pg.evaluate("navigate('grades')"); pg.wait_for_timeout(150)
    check('What the answers show' in pg.inner_text('#view-grades'), 'report card has the week-by-week section')
    check('For parents' in pg.inner_text('#view-grades'), 'report card has a parent summary line')
    shot(pg, '07-report')
    pg.evaluate("navigate('atlas')"); pg.wait_for_timeout(150)
    pg.click('[data-pu-node="kin.freefall"]'); pg.wait_for_timeout(150)
    t = pg.inner_text('#puTopicMap')
    check('Needs first' in t and 'Unlocks' in t and 'Week 15' in t, 'topic map focus shows needs, unlocks and the teaching week')
    shot(pg, '08-topic-map')

    # 6. Labs: notebook CSV import, sensor lab, historic experiment
    pg.evaluate("navigate('labs')"); pg.wait_for_timeout(150)
    csv = os.path.join(tempfile.gettempdir(), 'pu_test.csv'); open(csv, 'w', encoding='utf-8').write('Length (m),Period (s)\n0.2,0.90\n0.4,1.27\n0.6,1.55\n0.8,1.79\n1.0,2.01\n')
    pg.set_input_files('#nbImport', csv); pg.wait_for_timeout(200)
    pg.click('[data-nb-fit="power"]'); pg.wait_for_timeout(150)
    fit = pg.inner_text('#nbFit')
    check('square root' in fit, f'power-law fit reads the pendulum data as a square-root law')
    shot(pg, '09-notebook')
    pg.click('[data-labs-tab="sensors"]'); pg.wait_for_timeout(100)
    labs = pg.locator('[data-sx-open]').count()
    check(labs == 7, f'7 phone-sensor labs listed ({labs})')
    pg.click('[data-sx-open="pendulum"]'); pg.wait_for_timeout(100)
    pg.fill('#sxX', '0.5'); pg.fill('#sxY', '1.42'); pg.click('[data-sx-typed]'); pg.wait_for_timeout(100)
    check(pg.evaluate("PU.store.get().notebook.datasets['lab-pendulum'].rows.length") == 1, 'typed sensor reading lands in the notebook')
    shot(pg, '10-sensor-lab')
    pg.click('[data-labs-tab="history"]'); pg.wait_for_timeout(100)
    check(pg.locator('[data-hx-open]').count() == 8, '8 historic experiments listed')
    pg.click('[data-hx-open="kepler"]'); pg.wait_for_timeout(100)
    check(pg.locator('text=What Johannes Kepler concluded').count() == 0, 'conclusion hidden before the learner writes one')
    pg.fill('#hxConc', 'The period squared is proportional to the orbit size cubed for every planet.'); pg.click('[data-hx-save]'); pg.wait_for_timeout(100)
    check(pg.locator('text=What Johannes Kepler concluded').count() == 1, 'conclusion revealed after the learner saves theirs')
    pg.click('[data-hx-analyse="kepler"]'); pg.wait_for_timeout(150)
    check('3/2 power' in pg.inner_text('#nbFit') or '1.5' in pg.inner_text('#nbFit'), 'Kepler data fits a 3/2 power law in the notebook')
    shot(pg, '11-kepler')

    # 7. Research studio, electives and transcript (BSc Year 3)
    pg.evaluate("setYear('ug3'); navigate('studio')"); pg.wait_for_timeout(150)
    check('Research studio' in pg.inner_text('#view-studio'), 'research studio opens for BSc Year 3')
    pg.click('[data-rs-tab="lit"]'); pg.click('[data-rs-addpaper]'); pg.wait_for_timeout(100)
    check(pg.locator('[data-rs-paper]').count() == 4, 'literature map row added')
    pg.click('[data-rs-tab="thesis"]'); pg.wait_for_timeout(100)
    f = os.path.join(tempfile.gettempdir(), 'pu_draft.txt'); open(f, 'w', encoding='utf-8').write('draft chapter')
    pg.set_input_files('[data-rs-file="proposal"]', f); pg.wait_for_timeout(300)
    check('pu_draft.txt' in pg.inner_text('#view-studio'), 'a file can be attached to a thesis milestone')
    shot(pg, '12-studio')
    pg.evaluate("navigate('transcript')"); pg.wait_for_timeout(150)
    pg.select_option('[data-el-pick="ug3:0"]', 'astro'); pg.wait_for_timeout(150)
    check(pg.evaluate("YEAR_BY_ID.ug3.units[5].title") == 'Astrophysics', 'choosing an elective replaces unit 6 of BSc Year 3')
    check('/ 60 credits' in pg.inner_text('#view-transcript'), 'transcript shows the 60-credit year')
    shot(pg, '13-transcript')
    pg.evaluate("navigate('class')"); pg.wait_for_timeout(150)
    check(pg.locator('.pu-studio-card').count() == 1 and pg.locator('.pu-preview-banner').count() == 1, 'research years show the studio card and an honest preview banner')

    # 8. Settings: hide drafts, then backup round-trip
    pg.evaluate("setYear('g9'); navigate('settings')"); pg.wait_for_timeout(150)
    pg.click('[data-pu-set="showDrafts"]'); pg.wait_for_timeout(100)
    pg.evaluate("jump(5,1,'class')"); pg.wait_for_timeout(100)
    check(pg.locator('.pu-preview-banner').count() == 1, 'with drafts hidden, Grade 9 weeks fall back to the labelled preview')
    pg.evaluate("navigate('settings')"); pg.wait_for_timeout(100)
    pg.click('[data-pu-set="showDrafts"]'); pg.wait_for_timeout(100)
    with pg.expect_download() as dl:
        pg.click('[data-export] >> nth=0')
    p = dl.value.path(); data = json.load(open(p, encoding='utf-8'))
    check(data['version'] == 3 and data['v4'] and len(data['v4']['attempts']) > 0, 'backup is version 3 and carries problem-set data')
    attempts = len(data['v4']['attempts'])
    pg.evaluate("PU.store.resetData()"); pg.wait_for_timeout(100)
    pg.set_input_files('#importFile', p); pg.wait_for_timeout(500)
    check(pg.evaluate("PU.store.get().attempts.length") == attempts, 'importing the backup restores every attempt')

    # 9. Reload: data persists in IndexedDB; legacy save stamped
    pg.reload(); pg.wait_for_timeout(800)
    check(pg.evaluate("PU.store.get().attempts.length") == attempts, 'attempts persist after reload (IndexedDB)')
    check(pg.evaluate("JSON.parse(localStorage.getItem('pu-academy-v2')).schemaVersion") == 3, 'legacy save carries schemaVersion 3')

    # 10. Every view renders on a phone, light and dark
    m = b.new_page(viewport={'width': 390, 'height': 844}, is_mobile=True)
    m.on('pageerror', lambda e: errs.append('mobile: ' + str(e)))
    m.goto(pathlib.Path(path).resolve().as_uri()); m.wait_for_timeout(500)
    if m.locator('[data-pl-close]').count(): m.click('[data-pl-close]')
    m.evaluate("setYear('g9'); jump(9,2,'class')"); m.wait_for_timeout(200)
    if shots: m.screenshot(path=f'{shots}/14-phone-class.png', full_page=False)
    for v in ['home', 'year', 'unit', 'badges', 'parents', 'capstone', 'exams', 'labs', 'studio', 'transcript', 'grades', 'atlas', 'settings', 'book']:
        m.evaluate(f"navigate('{v}')"); m.wait_for_timeout(80)
    m.evaluate("document.documentElement.dataset.theme='dark'; jump(4,1,'class')"); m.wait_for_timeout(150)
    if shots: m.screenshot(path=f'{shots}/15-phone-dark.png', full_page=False)

    check(not errs, f'no page errors ({errs[:3]})')
    b.close()
print(f'\n{len(fails)} failures')
sys.exit(1 if fails else 0)
