# Accessibility check (plans P5 and P6): axe-core on the main views and every step of a Grade 9 class day,
# by day and by night, and on the main views in every theme and colour set, so contrast, headings, labels and button names can't quietly get worse.
# Usage: python3 e2e/a11y.py dist/LampLite.html
import sys, pathlib, json
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
AXE = pathlib.Path(__file__).resolve().parent.parent / 'node_modules/axe-core/axe.min.js'
# Every axe rule for WCAG 2.0/2.1 levels A and AA; these screens pass all of them today.
TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']
VIEWS = [
    ('today', "state.view='home'; draw()"), ('course map', "state.view='year'; draw()"),
    # Phase 6: a day's review open on the Today page, a unit page, an open week, the capstone's five steps, badges and the parent summary.
    ('today with review', "(()=>{ const D=864e5, p=PU.pack('g9',3); PU.store.update(d=>{ for (const x of p.problems.filter(q=>q.type!=='multi'&&!q.usesModel).slice(0,4)) d.attempts.push({id:'s'+x.id,pid:x.id,topic:x.topic,at:Date.now()-2*D,resolvedAt:1,mode:'practice',score:0,sureWrong:true}); d.study.log={'2026-12-23':{a:{physics:3000}}}; d.study.badges={class:Date.now()}; d.daily=null; d.placement={year:'g9',gaps:['fl.pressure'],at:Date.now(),age:14}; }); navigate('home'); const b=document.querySelector('[data-pu-daily]'); if(b) b.click(); })()"),
    ('unit page', "PU.unit=4; navigate('unit')"), ('open week, weak topics', "jump(16,2,'class')"), ('open week, look back', "jump(36,5,'class')"),
    ('capstone plan', "navigate('capstone')"), ('capstone data', "document.querySelector('[data-cap-step=data]').click()"), ('capstone report', "document.querySelector('[data-cap-step=report]').click()"),
    ('capstone marks', "document.querySelector('[data-cap-step=mark]').click()"), ('capstone viva', "document.querySelector('[data-cap-step=viva]').click()"),
    ('badges', "navigate('badges')"), ('parents', "navigate('parents')"), ('exams', "navigate('exams')"), ('transcript', "navigate('transcript')"),
    ('day 1', "jump(17,1,'class')"), ('day 2', "jump(17,2,'class')"), ('day 3', "jump(17,3,'class')"),
    ('day 4', "jump(17,4,'class')"), ('day 5', "jump(17,5,'class')"),
    ('chapter', "jump(17,1,'book')"), ('audio', "state.bookTab='listen'; draw()"), ('animation', "state.bookTab='animate'; draw()"),
    ('examples', "state.bookTab='examples'; draw()"), ('study', "state.bookTab='study'; draw()"), ('slides', "state.bookTab='present'; draw()"),
    ('report card', "state.view='grades'; draw()"), ('settings', "state.view='settings'; draw()"),
    # Deeper weeks (pack version 2): chapter figures and sliders, drawn arrows, picture options, worked
    # examples with a "your turn" problem, data tables and the unit's mixed set.
    ('v2 day 1', "jump(3,1,'class')"), ('v2 day 2', "jump(3,2,'class')"), ('v2 day 4', "jump(3,4,'class')"),
    ('v2 picture options', "jump(5,1,'class')"), ('v2 unit set', "jump(5,5,'class')"),
    ('first week', "jump(1,1,'class')"), ('vernier and screw gauge', "jump(6,1,'class')"), ('reading a gauge', "jump(6,4,'class')"), ('open week', "jump(16,1,'class')"), ('lesson for higher classes', "jump(116,2,'class')"), ('toolkit textbook', "jump(6,1,'book')"),
    ('v2 your turn', "(()=>{jump(4,2,'class'); const p=PU.pack('g9',4); PU.store.update(x=>{x.worked[p.id]=x.worked[p.id]||{}; p.workedExamples.forEach((w,i)=>{ x.worked[p.id][i]=w.yourTurn ? w.yourTurn.after : w.steps.length; });}); draw();})()"),
    # The experiment tools (Phase 5): a live graph with a recorded reading and the fair-test warning, and the stopwatch.
    ('experiment tools', "(()=>{jump(8,3,'class'); const set=(k,v)=>{const i=document.querySelector(`#view-class [data-param=\"${k}\"]`); i.value=v; i.dispatchEvent(new Event('input',{bubbles:true}));}, tap=t=>document.querySelector(`[data-tool=\"${t}\"]`).click(); PU.store.update(d=>d.notebook.datasets={}); set('speed',1); tap('record'); set('speed',2); tap('record'); set('speed',3); set('mass',1); tap('record');})()"),
    ('stopwatch', "(()=>{jump(26,3,'class'); const tap=t=>document.querySelector(`[data-tool=\"${t}\"]`).click(); if(!document.querySelector('.pu-watch')) tap('watch'); for(const n of [1,2,3]){tap('tap'); state.time+=1.6+n/20; tap('tap');}})()"),
    # Phase 7: the board switch with its order editor, another board's map and a week being written, and the momentum weeks.
    ('board', "navigate('board')"), ('board order', "(()=>{PU.store.update(d=>{d.settings.board='igcse'}); navigate('board'); const e=document.querySelector('[data-pb=edit]'); if (e) e.click(); document.querySelector('[data-code=X6] [data-pb=up]').click();})()"),
    ('IGCSE map', "PU.mapOpen={g9:true}; navigate('year'); document.querySelectorAll('.pu-chips').forEach((c,i)=>c.children[i%3].click())"), ('optional lesson off the path', "jump(224,1,'class'); document.querySelectorAll('.pu-tagrow [data-pu-chip]')[2].click()"), ('week being written', "(()=>{ const c=PU.content(), k=Object.keys(c.weeks).find(x=>c.weeks[x].week===213); window.__all=c.weekIndex; window.__x=[k,c.weeks[k]]; delete c.weeks[k]; c.weekIndex=c.weekIndex.filter(e=>e.week!==213); jump(213,1,'class'); })()"), ('IGCSE unit', "PU.unit=4; navigate('unit')"),
    ('back to CBSE', "PU.content().weekIndex=window.__all; PU.content().weeks[window.__x[0]]=window.__x[1]; PU.store.update(d=>{d.settings.board='cbse'}); navigate('year')"), ('X1 day 1', "jump(201,1,'class')"), ('X2 day 3', "jump(202,3,'class')"), ('X3 day 1', "jump(203,1,'class')"), ('X4 day 3', "jump(204,3,'class')"), ('X5 day 1', "jump(205,1,'class')"), ('X5 day 2', "jump(205,2,'class')"), ('X6 day 1', "jump(206,1,'class')"), ('X6 day 3', "jump(206,3,'class')"), ('X6 day 4', "jump(206,4,'class')"),
    ('X7 day 1', "jump(207,1,'class')"), ('X8 day 2', "jump(208,2,'class')"), ('X9 day 3', "jump(209,3,'class')"), ('X10 day 4', "jump(210,4,'class')"), ('X11 day 5', "jump(211,5,'class')"), ('X12 day 1', "jump(212,1,'class')"), ('X12 day 3', "jump(212,3,'class')"),
    # The rest of the optional lessons, with the ray-diagram tool: as it opens, and after a wrong and a right answer.
    ('X13 day 3', "jump(213,3,'class')"), ('X14 day 2', "jump(214,2,'class')"), ('X15 day 1', "jump(215,1,'class')"), ('X16 day 3', "jump(216,3,'class')"), ('X17 day 1', "jump(217,1,'class')"),
    ('ray diagrams answered', "(()=>{jump(218,1,'class'); document.querySelectorAll('[data-pu-ray]').forEach((b,k)=>{const id=b.dataset.puRay, i=PU.problems.instance(id), a=PU.problems.ray(i.problem); i.ray={...a, img:k?a.img:[-2,1], moved:[0,1,'img']}; document.querySelector(`[data-pu-prob=\"${CSS.escape(id)}\"] [data-pu-check=sure]`)?.click();});})()"),
    ('X18 day 3', "jump(218,3,'class')"), ('X19 day 1', "jump(219,1,'class')"), ('X20 day 3', "jump(220,3,'class')"), ('X21 day 1', "jump(221,1,'class')"), ('X22 day 4', "jump(222,4,'class')"), ('X23 day 3', "jump(223,3,'class')"), ('X24 day 5', "jump(224,5,'class')"),
    ('v2 chapter', "jump(3,1,'book')"), ('v2 examples', "state.bookTab='examples'; draw()"),
    # Phase 8: the day's classes with one done and one set aside, the subject bar, and chemistry's pages and lesson.
    ('today, a class done', "(()=>{state.done['g9:1:1']=true; PU.store.update(d=>{d.study.finished['g9:1:1']=Date.now(); d.aside={day:null,subjects:[]}}); navigate('home')})()"), ('today, not today', "document.querySelector('[data-pu-aside]')?.click()"),
    ('chemistry map', "setYear('chem-g9', true); navigate('year')"), ('chemistry topics', "navigate('atlas')"), ('chemistry exams', "navigate('exams')"), ('chemistry report', "navigate('grades')"), ('chemistry lab', "navigate('lab')"), ('chemistry resources', "navigate('resources')"),
    ('equations', "PU.labsTab='equations'; navigate('labs'); document.querySelector('[data-eq-step=\"warm\"]').click(); document.querySelector('[data-pu-eqcount]').click(); document.querySelector('[data-pu-eqstep=\"0:1\"]').click()"), ('equations to write', "document.querySelector('[data-eq-step=\"write\"]').click()"),
    *[(f'chemistry day {d}', f"jump(1,{d},'class'); PU.store.update(x=>{{x.hooks['chem-g9-w01']={{text:'because the mud is heavier',at:1}}}}); draw()") for d in (1, 2, 3, 4, 5)],
    *[(f'chemistry {c} day {d}', f"jump({w},{d},'class')") for c, w, d in (('C2', 3, 1), ('C2', 3, 3), ('C5', 7, 1), ('C5', 7, 4), ('C12', 18, 1), ('C12', 18, 2), ('C12', 18, 3), ('T1', 2, 1), ('T1', 2, 3), ('C3', 4, 1), ('C3', 4, 3), ('C4', 5, 2), ('C4', 5, 3), ('A1', 6, 1), ('A1', 6, 3), ('A1', 6, 5), ('A2', 8, 1), ('A2', 8, 3), ('C6', 9, 1), ('C6', 9, 3), ('C7', 10, 1), ('C7', 10, 3), ('A3', 11, 1), ('A3', 11, 3), ('A3', 11, 4), ('C8', 12, 2), ('C8', 12, 3), ('C8', 12, 5), ('C9', 14, 1), ('C9', 14, 3), ('C10', 15, 1), ('C10', 15, 3), ('A4', 16, 1), ('A4', 16, 3), ('C11', 17, 2), ('C11', 17, 3), ('C13', 19, 2), ('C13', 19, 3), ('A5', 20, 2), ('A5', 20, 3), ('A5', 20, 5), ('T2', 21, 1), ('T2', 21, 3), *[(f'X{w - 200}', w, d) for w in (201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214) for d in (1, 2, 3)], ('X1', 201, 5), ('X6', 206, 4), ('X8', 208, 4), ('X11', 211, 4), ('X13', 213, 5), ('X14', 214, 5))],
    ('chemistry open week', "jump(13,1,'class')"), ('equations in an open week', "jump(22,2,'class')"), ('optional lessons in an open week', "jump(22,4,'class')"), *[(f'chemistry {c} day {d}', f"jump({w},{d},'class')") for c, w, d in (('acid rain', 215, 1), ('acid rain', 215, 3), ('ozone layer', 216, 1), ('ozone layer', 216, 3), ('testing gases', 217, 1), ('testing gases', 217, 3), ('testing gases', 217, 4))],
    ('flames in the lab', "state.labSim='flames'; navigate('lab')"), ('chemistry on the ICSE path', "PU.store.update(d=>{d.settings.board='icse'}); PU.mapOpen={'chem-g9':true}; navigate('year')"), ('ICSE unit of chemistry', "PU.unit=8; navigate('unit')"), ('ICSE chemistry board page', "navigate('board')"), ('the extra sections of C10 and C11', "PU.store.update(x=>{x.hooks['chem-g9-c10']=x.hooks['chem-g9-c11']={text:'they share electrons, I think',at:1}}); jump(15,1,'class')"), ('C11 with its extra section', "jump(17,1,'class')"), ('back to the CBSE path', "PU.store.update(d=>{d.settings.board='cbse'}); navigate('year')"), ('chemistry unit page', "PU.unit=3; navigate('unit')"),
    # The shell diagram: empty, after a wrong answer, and solved.
    ('shell diagrams answered', "(()=>{jump(10,1,'class'); [...document.querySelectorAll('[data-pu-prob]')].filter(c=>c.querySelector('.pu-shells')).forEach((c,k)=>{const i=PU.problems.instance(c.dataset.puProb); i.shells=k?[1,0,0]:[...PU.problems.shells(i.problem)]; document.querySelector(`[data-pu-prob=\"${CSS.escape(c.dataset.puProb)}\"] [data-pu-check=sure]`)?.click();});})()"),
    # The dot structure: solved, and after a wrong answer.
    ('dot structures answered', "(()=>{jump(16,1,'class'); [...document.querySelectorAll('[data-pu-prob]')].filter(c=>c.querySelector('.pu-dots')).forEach((c,k)=>{const i=PU.problems.instance(c.dataset.puProb), a=PU.problems.dots(i.problem); i.dots=k?{links:a.links.map(()=>1), lone:a.lone.map(()=>1)}:a; document.querySelector(`[data-pu-prob=\"${CSS.escape(c.dataset.puProb)}\"] [data-pu-check=sure]`)?.click();});})()"),
    # Biology: its pages, each lesson, and the labelled pictures as they open, with a wrong label, and solved.
    ('biology map', "setYear('bio-g9', true); navigate('year')"), ('biology topics', "navigate('atlas')"), ('biology lab', "navigate('lab')"), *[(f'biology open week {w} day {d}', f"jump({w},{d},'class')") for w in (15, 28, 29, 30) for d in (1, 2, 4, 5)], ('biology exams', "navigate('exams')"),
    *[(f'biology {c} day {d}', f"jump({w},{d},'class'); PU.store.update(x=>{{x.hooks['bio-g9-{c.lower()}']={{text:'because it is carried over by something',at:1}}}}); draw()") for c, w in (('C1', 1), ('T1', 2), ('C2', 3), ('A1', 4), ('C3', 5), ('C4', 6), ('A2', 7), ('C5', 8), ('C6', 9), ('C7', 10), ('C8', 11), ('C9', 12), ('C10', 13), ('C11', 14), ('C12', 16), ('C13', 17), ('C14', 18), ('C15', 19), ('C16', 20), ('C17', 21), ('C18', 22), ('C19', 23), ('C20', 24), ('A3', 25), ('A4', 26), ('T2', 27), ('X1', 201), ('X2', 202), ('X4', 204), ('X5', 205), ('X6', 206), ('X7', 207), ('X8', 208), ('X3', 203), ('X9', 209), ('X10', 210), ('X11', 211), ('X12', 212)) for d in (1, 2, 3, 4, 5)],
    *[(f'labelled pictures answered, {n}', f"(()=>{{jump({w},{d},'class'); [...document.querySelectorAll('[data-pu-prob]')].filter(c=>c.querySelector('.pu-lab')).forEach((c,k)=>{{const i=PU.problems.instance(c.dataset.puProb), a=PU.problems.labels(i.problem); i.labels={wrong}; document.querySelector(`[data-pu-prob=\"${{CSS.escape(c.dataset.puProb)}}\"] [data-pu-check=sure]`)?.click(); draw();}});}})()") for n, w, d, wrong in (('right', 13, 1, 'a'), ('two wrong', 3, 1, "i.problem.ask==='wrong'?a.map(x=>!x):[a[1],a[0],...a.slice(2)]"), ('wrong labels', 13, 2, 'a'))],
    ('back to physics', "setYear('g9')"),
]
# Folded steps and closed panels are opened, so everything a learner can reach is checked.
OPEN = "document.querySelectorAll('details').forEach(d => d.open = true)"
RUN = """async (tags) => {
  const r = await axe.run(document, { runOnly: { type: 'tag', values: tags } });
  return r.violations.map(v => ({ id: v.id, n: v.nodes.length, ex: v.nodes.slice(0, 2).map(n => n.target.join(' ').slice(0, 80)) }));
}"""
fails = []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 900})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(APP); pg.wait_for_timeout(1200)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    pg.evaluate("setYear('g9')"); pg.add_script_tag(path=str(AXE))
    def look(style, mode, day='own', night='own'): pg.evaluate("p => { Object.assign(LOOK.p, p); saveUiPrefs(); }", {'style': style, 'mode': mode, 'day': day, 'night': night})
    def scan(tag, name, js):
        pg.evaluate(js); pg.wait_for_timeout(450); pg.evaluate(OPEN); pg.mouse.move(2, 2); pg.wait_for_timeout(250)
        for v in pg.evaluate(RUN, TAGS): fails.append(f"  [{tag}] {name}: {v['id']} ×{v['n']} {v['ex']}")
    n = 0
    # Every screen in the theme the app opens with, by day and by night; then the main screens in every other theme and colour set.
    for mode in ('day', 'night'):
        look('firstlook', mode)
        for name, js in VIEWS: scan(mode, name, js); n += 1
    some = dict(VIEWS); SOME = ['today', 'course map', 'day 1', 'day 3', 'chapter', 'exams', 'parents', 'settings']
    pg.evaluate("setYear('g9')")
    for style in pg.evaluate("LOOKS.styles.map(s => s[0]).slice(1)"):
        for mode in ('day', 'night'):
            look(style, mode)
            for name in SOME: scan(f'{style}, {mode}', name, some[name]); n += 1
            pg.evaluate("navigate('home'); document.getElementById('themeToggle').click()"); scan(f'{style}, {mode}', 'the picker', '0'); pg.keyboard.press('Escape'); n += 1
    for sid, _, family in pg.evaluate("LOOKS.sets"):
        look('firstlook', 'night' if family == 'dark' else 'day', *(('own', sid) if family == 'dark' else (sid, 'own')))
        for name in ('today', 'day 1', 'exams'): scan(sid, name, some[name]); n += 1
    b.close()
for f in fails: print('FAIL' + f)
print(f"{n} screens checked against WCAG 2.1 A and AA (axe): {len(fails)} violations; page errors: {errs[:2]}")
sys.exit(1 if fails or errs else 0)
