# The experiment tools under every animation (plan A4) and the descriptions for screen readers (plan A7).
# Every animation is opened in the Animation Lab, its sliders are taken to both ends, and its description, readings
# and traces are checked; then recording, the fair-test warning, the live graph, the stopwatch and the links are used
# the way a learner would, on Day 3 of a week.
# Usage: python3 e2e/tools.py dist/LampLite.html
import sys, pathlib
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
fails = []
def check(ok, what):
    print(('PASS' if ok else 'FAIL'), what)
    if not ok: fails.append(what)

SWEEP = """sim=>{const out=[],rows=SIM_CONTROLS[sim],base=Object.fromEntries(rows.map(r=>[r[0],r[4]])),said=new Set();
  const settings=[base,...rows.flatMap(r=>[r[2],r[3]].map(v=>({...base,[r[0]]:v}))),Object.fromEntries(rows.map(r=>[r[0],r[2]])),Object.fromEntries(rows.map(r=>[r[0],r[3]]))];
  for(const p of settings){
    const s=PU.simSay[sim](p);said.add(s);if(!s||s.length<30||/NaN|undefined|Infinity|null|\\[object/.test(s))out.push(['words',s]);
    const T=PU.simTraces[sim];if(T)for(const t of [0,.3,1.7,5.2,11,40]){const [v]=T.f(p,t);if(v!==null&&!Number.isFinite(v))out.push(['trace',JSON.stringify(p),t,v])}
    for(const o of [PU.predict.outputFor(sim,null),...Object.keys(PU.predict.OUTPUTS[sim]||{}).map(i=>PU.predict.outputFor(sim,i))])if(Number.isNaN(o.f(p)))out.push(['result',o.name,JSON.stringify(p)]);
  }
  if(said.size<3)out.push(['the words hardly change',said.size]);return out}"""
# The picture at three moments: does it move?
MOVES = """sim=>{state.playing=false;const c=document.querySelector('#simCanvas'),shot=t=>{state.time=t;drawScene(c,sim,t);return c.toDataURL()};const a=shot(1),b=shot(1.37),d=shot(2.9);return a!==b||a!==d}"""
# Every label an animation writes, at both ends and the quarters of each slider and at five moments: none may overlap another, leave
# the picture or say NaN, in the wide drawing (960 px) or the tall one for phones (330 px).
LABELS = r"""([W,family])=>{const P=CanvasRenderingContext2D.prototype,real=P.fillText,F=Object.getOwnPropertyDescriptor(P,'font'),out={},clean=s=>s.replace(/[\d.\u2212-]+/g,'#');let L=[];
  if(family)Object.defineProperty(P,'font',{configurable:true,get(){return F.get.call(this)},set(v){F.set.call(this,String(v).replace(/px .*/,'px '+family))}});
  P.fillText=function(s,x,y,...r){real.call(this,s,x,y,...r);if(!String(s).trim())return;const t=this.getTransform(),w=Math.min(this.measureText(s).width,r[0]||1e9),h=parseFloat(/([\d.]+)px/.exec(this.font)[1])*.74,al=this.textAlign,b=this.textBaseline,
    x0=al==='center'?x-w/2:al==='right'||al==='end'?x-w:x,y0=b==='middle'?y-h/2:b==='top'?y:y-h,q=[[x0,y0],[x0+w,y0],[x0+w,y0+h],[x0,y0+h]].map(([a,c])=>[t.a*a+t.c*c+t.e,t.b*a+t.d*c+t.f]),X=q.map(c=>c[0]),Y=q.map(c=>c[1]);
    L.push({s:String(s),x:Math.min(...X),y:Math.min(...Y),r:Math.max(...X),b:Math.max(...Y),W:this.canvas.width,H:this.canvas.height})};
  try{for(const sim of SIM_IDS){const C=SIM_CONTROLS[sim],base=Object.fromEntries(C.map(r=>[r[0],r[4]])),sets=[base];
    for(const r of C)for(const f of [0,.25,.75,1]){const k=r[5]||1;sets.push({...base,[r[0]]:Number((r[2]+Math.round((r[3]-r[2])*f/k)*k).toFixed(4))})}
    for(const p of sets)for(const t of [0,.03,1.5,4,7]){state.params={...p};L=[];const c=document.createElement('canvas');c.width=960;c.height=480;c.style.cssText=`width:${W}px;aspect-ratio:2/1;height:auto`;document.body.appendChild(c);drawScene(c,sim,t);c.remove();
      const k=L.length?L[0].W/(W===960?960:480):1,say=m=>{(out[sim]=out[sim]||{})[m]=JSON.stringify(p)+' t='+t};
      L.forEach((a,i)=>{if(/NaN|undefined|Infinity/.test(a.s))say('not a number: '+a.s);if(a.x<-2||a.y<-2||a.r>a.W+2||a.b>a.H+2)say('outside: '+clean(a.s));for(const b of L.slice(i+1))if(Math.min(a.r,b.r)-Math.max(a.x,b.x)>3*k&&Math.min(a.b,b.b)-Math.max(a.y,b.y)>3*k)say(clean(a.s)+' | '+clean(b.s))})}}}
  finally{P.fillText=real;Object.defineProperty(P,'font',F);state.params={}}return out}"""
SET = """([k,v])=>{const i=document.querySelector(`.view.active .sim-shell [data-param="${k}"], #view-${state.view} .sim-shell [data-param="${k}"]`);if(i.type==='checkbox')i.checked=!!v;else i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}))}"""

with sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    def page(w, h):
        pg = b.new_page(viewport=dict(width=w, height=h))
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.on('console', lambda m: errs.append(m.text[:200]) if m.type == 'error' and 'Model error' in m.text else None)   # an animation that stopped drawing
        pg.goto(APP); pg.wait_for_timeout(900)
        if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
        return pg
    pg = page(1180, 1000)
    def put(k, v): pg.evaluate(SET, [k, v]); pg.wait_for_timeout(80)

    # ---- every animation ----
    pg.evaluate("setYear('g9');navigate('lab')"); pg.wait_for_timeout(300)
    sims = pg.evaluate('SIM_IDS'); bad = {}; still = []; silent = []; norow = []; lost = []
    for sim in sims:
        # Each subject's lab lists its own animations: go to the one that has this.
        pg.evaluate("s=>{if(!PU.labSims().includes(s)){for(const y of ['g9','chem-g9','bio-g9']){setYear(y,true);if(PU.labSims().includes(s))break}navigate('lab')}}", sim)
        pg.evaluate("s=>{state.selectedLab=s;state.params={};state.time=0;state.playing=true;draw()}", sim); pg.wait_for_timeout(60)
        if pg.evaluate("[document.querySelector('#labSelect').value, state.view]") != [sim, 'lab']: lost.append(sim)
        r = pg.evaluate(SWEEP, sim)
        if r: bad[sim] = r[:3]
        if sim == 'slope': put('angle', 35)   # on its starting settings the block doesn't slide
        if sim == 'barometer': put('height', 3)   # at sea level there is nothing to climb
        if pg.locator('[data-tool="slow"]').count() != (1 if pg.evaluate(MOVES, sim) else 0): still.append(sim)
        pg.evaluate("state.params={};state.time=0;state.playing=true;draw()")
        try: pg.wait_for_function("document.querySelector('#simState').textContent.length > 30", timeout=8000)
        except Exception: silent.append(sim)
        pg.click('[data-tool="record"]'); pg.wait_for_timeout(30)
        if pg.locator('.pu-modeltable tbody tr').count() != 1: norow.append(sim)
    pg.evaluate("setYear('g9',true);navigate('lab')"); pg.wait_for_timeout(200)
    check(len(sims) >= 98 and not lost, f'{len(sims)} animations, each in the lab of its subject {lost}')
    check(not bad, f'every description, reading and trace holds at the ends of every slider {bad}')
    check(not still, f'slow motion and single steps are offered exactly where the picture moves {still}')
    check(not silent, f'every animation is described in words on the page {silent}')
    for w in (960, 330):
        for family in ('', "'DejaVu Sans', Verdana, sans-serif"):   # the page's own font, and a wide one: learners' devices use theirs
            r = pg.evaluate(LABELS, [w, family]); check(not r, f'no label overlaps another or leaves the picture, {w} px wide{" in a wide font" if family else ""} {r}')
    check(not norow, f'a reading can be recorded from every animation {norow}')
    check(pg.get_attribute('#simCanvas', 'aria-describedby') == 'simState', 'the picture points to its description')

    # ---- a fair test, on Day 3 of the ball on a string (week 8) ----
    pg.evaluate("PU.store.update(d=>{d.notebook.datasets={}});state.params={};jump(8,3,'class')"); pg.wait_for_timeout(300)
    pg.click('[data-pu-pchoice="up"]'); pg.click('[data-pu-plock]'); pg.wait_for_timeout(100)
    for v in (1, 2, 3, 4): put('speed', v); pg.click('[data-tool="record"]'); pg.wait_for_timeout(40)
    rows = pg.evaluate("Object.values(PU.store.get().notebook.datasets).map(d=>d.rows)")
    check(rows == [[['1', '0.5'], ['2', '2'], ['3', '4.5'], ['4', '8']]], f'four readings of the pull go into one table, {rows}')
    check(pg.locator('.ui-toast').count() <= 2, 'recording again does not pile up messages')
    pg.click('[data-tool="record"]'); pg.wait_for_timeout(40)
    check(pg.locator('.pu-modeltable tbody tr').count() == 4, 'the same setting is not recorded twice')
    put('speed', 5); put('mass', 0.8); pg.click('[data-tool="record"]'); pg.wait_for_timeout(60)
    t = pg.inner_text('.pu-fairtest')
    check('Not a fair test' in t and 'mass of the ball' in t, 'changing two sliders between readings brings the fair-test warning')
    pg.click('[data-tool="putback"]'); pg.wait_for_timeout(100)
    check(pg.evaluate("[param('string','mass'),param('string','speed')]") == [0.5, 5] and not pg.locator('.pu-fairtest').count(), '"Put it back" puts back only the slider that should have stayed the same')
    pg.click('[data-tool="record"]'); pg.wait_for_timeout(40)
    check(pg.locator('.pu-modeltable tbody tr').count() == 5, 'and the reading then joins the table')
    put('mass', 1); pg.click('[data-tool="record"]'); pg.wait_for_timeout(60)
    check('You changed a different slider' in pg.inner_text('.pu-fairtest'), 'changing only another slider offers a graph against that one')
    pg.click('[data-tool="switchx"]'); pg.wait_for_timeout(60)
    check(pg.evaluate("[...document.querySelectorAll('[data-tool-pick]')].map(s=>s.value)") == ['', 'mass'] and pg.locator('.pu-modeltable tbody tr').count() == 1, 'and starts a second table against it')
    check(pg.evaluate("Object.keys(PU.store.get().notebook.datasets).length") == 2, 'the first table is kept')
    pg.click('[data-tool="notebook"]'); pg.wait_for_timeout(300)
    check(pg.evaluate("[state.view,PU.labsTab]") == ['labs', 'notebook'] and 'Ball on a string' in pg.inner_text('#view-labs'), 'the table opens in the data notebook')

    # ---- a switch flipped before the check doesn't spoil the comparison ----
    pg.evaluate("PU.store.update(d=>{d.predictions=[]});state.params={};jump(8,3,'class')"); pg.wait_for_timeout(300)
    if pg.locator('[data-pu-pagain]').count(): pg.click('[data-pu-pagain]')
    if pg.locator('[data-pu-pchoice]').count(): pg.click('[data-pu-pchoice="up"]'); pg.click('[data-pu-plock]')
    put('speed', 4); put('string', 0); pg.click('[data-pu-pcheck]'); pg.wait_for_timeout(200); t = pg.inner_text('.pu-predict')
    check('went from 2 to 8 N' in t and 'it increased' in t, 'with the string cut, the check still compares the two speeds with the string whole')
    put('string', 1)

    # ---- time: slow motion, steps, the graph against time ----
    pg.evaluate("jump(8,3,'class')"); pg.wait_for_timeout(300)
    pg.click('[data-tool="slow"]'); pg.locator('#simCanvas').scroll_into_view_if_needed(); pg.wait_for_timeout(400); t0, w0 = pg.evaluate("[state.time,performance.now()]"); pg.wait_for_timeout(1200); t1, w1 = pg.evaluate("[state.time,performance.now()]")
    check(0.35 < (t1 - t0) / ((w1 - w0) / 1000) < 0.65, f'half speed runs at half speed, {(t1 - t0) / ((w1 - w0) / 1000):.2f}')
    pg.click('[data-tool="step"]'); pg.wait_for_timeout(50); a = pg.evaluate('state.time'); pg.click('[data-tool="step"]'); pg.wait_for_timeout(150)
    check(abs(pg.evaluate('state.time') - a - 0.1) < 1e-6 and not pg.evaluate('state.playing'), 'a step pauses the animation and moves it on by 0.1 s')
    try: pg.wait_for_function("document.querySelector('#simState').textContent.includes('Paused at')", timeout=8000)
    except Exception: pass
    check('Paused at' in pg.evaluate("document.querySelector('#simState').textContent"), 'the paused moment is described in words')
    if not pg.locator('#simGraph').count(): pg.click('[data-tool="graph"]')
    pg.click('[data-mode="time"]'); pg.click('[data-animation="toggle"]'); pg.wait_for_timeout(1500)
    drawn = pg.evaluate("""(()=>{const c=document.querySelector('#simGraph'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=0;i<d.length;i+=4)if(Math.abs(d[i]-122)<12&&Math.abs(d[i+1]-95)<12&&Math.abs(d[i+2]-192)<12)n++;return n})()""")
    check(drawn > 60, f'the graph against time draws itself as the animation plays ({drawn} points)')

    # ---- the stopwatch ----
    pg.evaluate("jump(6,3,'class')"); pg.wait_for_timeout(300)
    if pg.locator('[data-pu-pchoice]').count(): pg.click('[data-pu-pchoice="down"]'); pg.click('[data-pu-plock]')
    pg.locator('[data-tool="watch"]').scroll_into_view_if_needed(); pg.wait_for_timeout(1000)   # let the page stop gliding, as a person would
    pg.click('[data-tool="watch"]'); pg.wait_for_timeout(100)
    for d in (500, 700, 600): pg.click('[data-tool="tap"]'); pg.wait_for_timeout(d); pg.click('[data-tool="tap"]')
    t = pg.inner_text('.pu-watch')
    check('Mean of 3 readings' in t and '±' in t and pg.locator('.pu-watchplot .dot').count() == 3, 'three hand timings give a mean, half the range and a plot')
    order = pg.evaluate("(()=>{const c=document.querySelector('#simCanvas').getBoundingClientRect(),b=document.querySelector('[data-tool=\"tap\"]').getBoundingClientRect();return [c.bottom<=b.top,b.bottom<=innerHeight,c.top>=0]})()")
    check(all(order), f'the stopwatch sits under the picture, and both are on the screen {order}')
    pg.click('#simCanvas'); check('Stop after' in pg.inner_text('.pu-watch'), 'a tap on the picture starts it'); pg.wait_for_timeout(600); pg.click('#simCanvas')
    check('Mean of 4 readings' in pg.inner_text('.pu-watch'), 'and another tap stops it')
    put('length', 1.4); pg.wait_for_timeout(200); pg.click('[data-tool="watch"]'); pg.click('[data-tool="watch"]')
    check('Mean of' not in pg.inner_text('.pu-watch'), 'readings of a different pendulum are not mixed in')
    pg.evaluate("jump(26,3,'class')"); pg.wait_for_timeout(300)
    if pg.locator('[data-pu-pchoice]').count(): pg.click('[data-pu-pchoice="down"]'); pg.click('[data-pu-plock]')
    pg.locator('[data-tool="watch"]').scroll_into_view_if_needed(); pg.wait_for_timeout(1000); pg.click('[data-tool="watch"]'); pg.wait_for_timeout(100)
    for d in (500, 700, 600): pg.click('[data-tool="tap"]'); pg.wait_for_timeout(d); pg.click('[data-tool="tap"]')
    check('own value, 1.6 s' in pg.inner_text('.pu-watch').replace('\u00a0', ' '), 'week 26: learners time the same swing themselves, and compare with its true period')

    # ---- more to try ----
    pg.evaluate("jump(15,3,'class')"); pg.wait_for_timeout(300)
    pg.click('.pu-more [data-pu-lab="cannon"]'); pg.wait_for_timeout(300)
    check(pg.evaluate('[state.view,state.labSim]') == ['lab', 'cannon'], '"More to try" opens the animation in the lab')
    dead = pg.evaluate("Object.values(PU.content().weeks).filter(p=>p.year==='g9').flatMap(p=>((PU.pack('g9',p.week).prediction||{}).more||[]).map(m=>m.sim||m[0])).filter(s=>!SIM_CONTROLS[s])")
    check(not dead, f'every link leads to an animation {dead}')

    # ---- on a phone: nothing sticks out, and the drawings are the tall ones ----
    ph = page(360, 780); wide = []
    ph.evaluate("setYear('g9');navigate('lab')"); ph.wait_for_timeout(300)
    for sim in sims:
        ph.evaluate("s=>{state.selectedLab=s;state.params={};draw()}", sim); ph.wait_for_timeout(40)
        ph.click('[data-tool="graph"]'); ph.wait_for_timeout(40)
        if ph.evaluate("document.documentElement.scrollWidth>innerWidth+1||[...document.querySelectorAll('.pu-tools *')].some(e=>e.getClientRects().length&&!e.closest('.sr-only')&&e.getBoundingClientRect().right>innerWidth)"): wide.append(sim)
        ph.click('[data-tool="graph"]')
    ph.evaluate("s=>{state.selectedLab=s;state.params={};draw()}", 'pendulum'); ph.wait_for_timeout(100); ph.locator('[data-tool="watch"]').scroll_into_view_if_needed(); ph.wait_for_timeout(1000); ph.click('[data-tool="watch"]'); ph.wait_for_timeout(200)
    seen = ph.evaluate("(()=>{const c=document.querySelector('#simCanvas').getBoundingClientRect(),b=document.querySelector('[data-tool=\"tap\"]').getBoundingClientRect();return [Math.round(c.top),Math.round(b.bottom),innerHeight]})()")
    check(seen[0] >= 0 and seen[1] <= seen[2], f'on a phone the pendulum and its stopwatch are on the screen together {seen}')
    check(not wide, f'on a phone the tools stay inside the page for every animation {wide}')
    check(not errs, f'no errors on the page {errs[:3]}')
    b.close()
print(f'{len(fails)} failed' if fails else 'all passed'); sys.exit(1 if fails else 0)
