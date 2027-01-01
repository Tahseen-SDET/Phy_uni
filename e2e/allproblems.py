import pathlib
# Answers every problem in every week pack with its own correct answer, through the real UI, and checks the app accepts it.
import sys, json
from g9order import NEW, PACKED, UNWRITTEN   # Grade 9's week order (stage 4b)
from playwright.sync_api import sync_playwright
path = sys.argv[1]
JS_SOLVE = r"""
async (iid) => {
  const inst = PU.problems.instance(iid); const p = inst.problem; const card = document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"]`);
  const fmtv = v => (Math.abs(v) >= 1e5 || (Math.abs(v) < 1e-3 && v !== 0)) ? v.toExponential(6) : String(v);
  if (p.type === 'numeric' || p.type === 'estimate') { const inp = card.querySelector('.pu-num'); inp.value = fmtv(p.answer.value) + ' ' + (p.answer.unit || ''); inp.dispatchEvent(new Event('input', {bubbles:true})); card.querySelector('[data-pu-check="sure"]').click(); }
  else if (p.type === 'choice') { card.querySelector(`[data-pu-opt="${p.options.findIndex(o=>o.correct)}"]`).click(); document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"] [data-pu-check="sure"]`).click(); }
  else if (p.type === 'spot') { card.querySelector(`[data-pu-line="${p.wrong}"]`).click(); document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"] [data-pu-check="sure"]`).click(); }
  else if (p.type === 'sketch') { card.querySelector(`[data-pu-shape="${p.answer}"]`).click(); document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"] [data-pu-check="sure"]`).click(); }
  else if (p.type === 'order') { inst.order = p.items.map((_, i) => i); card.querySelector('[data-pu-check="sure"]').click(); }
  else if (p.type === 'vector') { const o = p.origin || [0, 0]; inst.vec = [o[0] + p.answer.x, o[1] + p.answer.y]; card.querySelector('[data-pu-check="sure"]').click(); }
  else if (p.type === 'shells') { inst.shells = [...PU.problems.shells(p)]; card.querySelector('[data-pu-check="sure"]').click(); }
  else if (p.type === 'label') { inst.labels = PU.problems.labels(p); card.querySelector('[data-pu-check="sure"]').click(); }
  else if (p.type === 'dots') { inst.dots = PU.problems.dots(p); card.querySelector('[data-pu-check="sure"]').click(); }
  else if (p.type === 'fbd') { inst.fbd = Object.fromEntries(p.forces.map(f => [f.id, { dir: f.dir, size: f.size || 3 }])); card.querySelector('[data-pu-check="sure"]').click(); }
  else if (p.type === 'equation') { if (p.ask === 'balance') inst.eq = { n: [...p.answer], touched: true, count: false }; else inst.text = p.formula || `${p.left.map((f, i) => p.answer[i] + f).join(' + ')} -> ${p.right.map((f, i) => p.answer[p.left.length + i] + f).join(' + ')}`; card.querySelector('[data-pu-check="sure"]').click(); }
  else if (p.type === 'ray') { inst.ray = { ...PU.problems.ray(p), moved: [0, 1, 'img'] }; card.querySelector('[data-pu-check="sure"]').click(); }
  else if (p.type === 'explain') { const t = card.querySelector('.pu-text'); t.value = 'This is my explanation of the physics. It has two full sentences in it.'; t.dispatchEvent(new Event('input', {bubbles:true})); card.querySelector('[data-pu-compare]').click();
    const c2 = document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"]`); c2.querySelectorAll('[data-pu-tick]').forEach(x => x.click()); c2.querySelector('[data-pu-selfmark]').click(); }
  const after = document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"]`);
  return { ok: !!(after && after.classList.contains('is-solved')), fb: after ? after.querySelector('.pu-feedback').textContent : 'gone', type: p.type };
}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 900})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(pathlib.Path(path).resolve().as_uri()); pg.wait_for_timeout(600)
    if pg.locator('[data-pl-pick]').count(): pg.click('[data-pl-pick]')
    pg.evaluate("setYear('g9')")
    total = 0; bad = []; seen = set()
    # Grade 9's weeks, then every written week of the other subjects.
    others = pg.evaluate("PU.content().weekIndex.filter(e => e.year.includes('-')).map(e => [e.year, e.week])")
    for y, w in [('g9', w) for w in PACKED] + others:
        pg.evaluate("y => { if (state.year !== y) setYear(y, true); }", y)
        for d in [1, 2, 3, 4, 5]:
            pg.evaluate(f"jump({w},{d},'class')"); pg.wait_for_timeout(30)
            if d == 1 and pg.locator('#puHookText').count():
                pg.fill('#puHookText', 'My first idea is that it depends on the speed.'); pg.click('[data-pu-hook]'); pg.wait_for_timeout(30)
            if d == 2:   # open the worked examples up to their "your turn" problems
                pg.evaluate("(()=>{const p=PU.pack(state.year,state.week); if(!p) return; PU.store.update(x=>{x.worked[p.id]=x.worked[p.id]||{}; p.workedExamples.forEach((w,i)=>{ if(w.yourTurn) x.worked[p.id][i]=w.yourTurn.after; });}); draw();})()"); pg.wait_for_timeout(30)
            iids = pg.evaluate("[...document.querySelectorAll('#view-class [data-pu-prob]')].map(e=>e.dataset.puProb).filter(i=>!i.startsWith('review'))")
            for iid in iids:
                r = pg.evaluate(JS_SOLVE, iid); total += 1; seen.add(iid.split(':')[-1])
                if not r['ok']: bad.append((y, w, d, iid, r['type'], r['fb'][:90]))
    print('problems answered:', total, '| not accepted:', len(bad))
    for x in bad[:20]: print('  ', x)
    st = pg.evaluate("(()=>{const at=PU.store.get().attempts;return {attempts:at.length, exitsPassed:PU.content().weeks && Object.values(PU.content().weeks).filter(p=>{const ids=p.exit.map(e=>e.id);const last={};at.filter(a=>a.mode==='exit').forEach(a=>{if(ids.includes(a.pid))last[a.pid]=a});return Object.values(last).filter(a=>a.score>=0.6).length/ids.length>=0.8}).length, review:Object.keys(PU.store.get().reviewQueue).length}})()")
    print('state:', st)
    # Every problem in every pack must have been answered: a page that redraws itself or loses the learner's first idea would hide some.
    want = pg.evaluate("""(()=>{const out=[],add=p=>p.parts?p.parts.forEach(add):out.push(p.id);Object.values(PU.content().weeks).filter(p=>p.year==='g9'||p.year.includes('-')).map(p=>PU.pack(p.year,p.week)).forEach(p=>{[...p.problems,...p.exit,...((p.unitSet||{}).problems||[]),...(p.additional||[]).flatMap(a=>a.problems||[]),...p.workedExamples.filter(w=>w.yourTurn).map(w=>w.yourTurn.problem)].forEach(add)});return out})()""")
    missed = [i for i in want if i not in seen]
    print('problems in the packs:', len(want), '| never shown to the test:', len(missed), missed[:10])
    print('page errors:', errs[:5])
    b.close()
    sys.exit(1 if bad or errs or missed else 0)
