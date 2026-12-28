# Figure check for every Grade 9 week (main path, optional lessons, lessons for higher classes and open weeks): in every figure a learner can reach on a
# class day (hook, chapter, worked examples, problems, set-up, exit questions, unit set), labels and drawings must stay
# inside the picture, labels must not sit on top of each other, and must not sit on a drawn line. Explorable figures are checked with
# each slider at both ends, then with all sliders at their minimum and at their maximum.
# Usage: python3 e2e/figures.py dist/LampLite.html
import sys, pathlib
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
# Labels in one svg, in the drawing's own units, measured after any rotation (axis titles).
BOXES = r"""
function boxesOf(svg) {
  const R = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal, k = vb.width / R.width;
  return [...svg.querySelectorAll('text')].filter(t => t.textContent.trim() && !t.classList.contains('pu-fig-tick')).map(t => {
    const r = t.getBoundingClientRect();
    return { t: t.textContent.trim(), x: vb.x + (r.left - R.left) * k, y: vb.y + (r.top - R.top) * k, w: r.width * k, h: r.height * k };
  });
}
function issuesOf(svg, lines) {
  const vb = svg.viewBox.baseVal, boxes = boxesOf(svg), out = [];
  for (const b of boxes) if (b.x < vb.x - 1 || b.y < vb.y - 1 || b.x + b.w > vb.x + vb.width + 1 || b.y + b.h > vb.y + vb.height + 1) out.push(`label cut off at the edge: "${b.t}"`);
  const S = svg.getBoundingClientRect(), k = vb.width / S.width;
  for (const p of svg.querySelectorAll('path, line, circle, ellipse, rect')) {
    if (p.closest('defs, clipPath, [clip-path]')) continue;
    const r = p.getBoundingClientRect(), o = Math.max(S.left - r.left, S.top - r.top, r.right - S.right, r.bottom - S.bottom) * k;
    if (o > 3) { out.push(`drawing cut off at the edge by ${o.toFixed(0)}`); break; }
  }
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i], c = boxes[j];
    const ov = Math.max(0, Math.min(a.x + a.w, c.x + c.w) - Math.max(a.x, c.x)) * Math.max(0, Math.min(a.y + a.h, c.y + c.h) - Math.max(a.y, c.y));
    if (ov > 6) out.push(`labels overlap: "${a.t}" / "${c.t}"`);
  }
  if (lines) {
    const strokes = [...svg.querySelectorAll('path, line, circle, ellipse, rect')].filter(p => (p.getAttribute('class') || '').includes('pu-stroke'));
    for (const b of boxes) {
      const inner = { x: b.x + 1.5, y: b.y + 2.5, w: b.w - 3, h: b.h - 5 };   // the letters, not their halo
      let hits = 0;
      for (const p of strokes) {
        let L = 0; try { L = p.getTotalLength(); } catch (e) { continue; }
        for (let s = 0; s <= L; s += 1.5) { const q = p.getPointAtLength(s); if (q.x > inner.x && q.x < inner.x + inner.w && q.y > inner.y && q.y < inner.y + inner.h) hits++; }
      }
      if (hits > 2) out.push(`label on a line: "${b.t}"`);
    }
  }
  return out;
}
"""
PAGE = "() => {" + BOXES + r"""
  return [...document.querySelectorAll('#view-class .pu-fig-svg')].filter(s => !s.closest('.pu-xfig')).map(svg => {
    const where = (svg.closest('[data-pu-prob]') || { dataset: {} }).dataset.puProb || (svg.closest('.pu-chapter') ? 'chapter' : svg.closest('.pu-hook') ? 'hook' : 'worked example');
    return { where, alt: ((svg.querySelector('title') || {}).textContent || '').slice(0, 50), issues: issuesOf(svg, true) };
  }).filter(r => r.issues.length);
}"""
EXPLORE = "(box) => {" + BOXES + "return issuesOf(box.querySelector('.pu-xfig svg'), false); }"
SET = """([box, vals]) => { for (const [id, v] of Object.entries(vals)) { const s = box.querySelector(`[data-pu-xparam="${id}"]`); s.value = v; s.dispatchEvent(new Event('input', { bubbles: true })); } }"""
WORKED = """(w) => { const p = PU.pack(state.year, w); if (!p) return; PU.store.update(x => { x.worked[p.id] = x.worked[p.id] || {}; p.workedExamples.forEach((e, i) => { x.worked[p.id][i] = e.steps.length; }); }); draw(); }"""

# Learners' devices draw text in their own fonts (Roboto, Segoe UI, San Francisco), not the font this machine
# has, so the check runs twice: in the page's own font, then in a wide one (DejaVu Sans, as on Linux).
FONTS = [None, "'DejaVu Sans', Verdana, sans-serif"]
fails = []; figs = states = 0
with sync_playwright() as pw:
    b = pw.chromium.launch()
    errs = []
    for font in FONTS:
      pg = b.new_page(viewport={'width': 1280, 'height': 900}); pg.on('pageerror', lambda e: errs.append(str(e)))
      pg.goto(APP); pg.wait_for_timeout(1000)
      if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
      pg.evaluate("setYear('g9')")
      if font: pg.add_style_tag(content=f".pu-fig-svg {{ font-family: {font} !important; }}")
      tag = ' (wide font)' if font else ''
      weeks = pg.evaluate("[...Array(36).keys()].map(i => i + 1).concat([...Array(36).keys()].map(i => i + 101), [...Array(24).keys()].map(i => i + 201)).filter(w => w <= 36 || PU.pack('g9', w)).map(w => ['g9', w]).concat(SUBJECT_YEARS.flatMap(y => y.slots.filter(s => s.track === 'open').map(s => [y.id, s.week]))).concat(PU.content().weekIndex.filter(e => e.year.includes('-')).map(e => [e.year, e.week]))")
      for y, w in weeks:
          pg.evaluate("y => { if (state.year !== y) setYear(y, true); }", y)
          for d in (1, 2, 3, 4, 5):
              pg.evaluate(f"jump({w},{d},'class')"); pg.wait_for_timeout(200)
              if d == 1 and pg.locator('#puHookText').count():
                  pg.fill('#puHookText', 'My first idea is that it depends on the speed.'); pg.click('[data-pu-hook]'); pg.wait_for_timeout(120)
              if d == 2: pg.evaluate(WORKED, w); pg.wait_for_timeout(150)
              pg.evaluate("document.querySelectorAll('details').forEach(x => x.open = true)"); pg.wait_for_timeout(120)
              figs += pg.locator('#view-class .pu-fig-svg').count()
              for r in pg.evaluate(PAGE):
                  fails.append(f"{y} week {w} day {d}{tag}, {r['where']} [{r['alt']}]: " + '; '.join(r['issues']))
              for k in range(pg.locator('#view-class [data-pu-explore]').count()):
                  box = pg.locator('#view-class [data-pu-explore]').nth(k).element_handle()
                  params = pg.evaluate("b => [...b.querySelectorAll('[data-pu-xparam]')].map(s => [s.dataset.puXparam, +s.min, +s.max, +s.value])", box)
                  combos = [{}] + [{p[0]: v} for p in params for v in (p[1], p[2])] + [{p[0]: p[1] for p in params}, {p[0]: p[2] for p in params}]
                  for c in combos:
                      vals = {p[0]: p[3] for p in params}; vals.update(c)
                      pg.evaluate(SET, [box, vals]); pg.wait_for_timeout(30); states += 1
                      for i in pg.evaluate(EXPLORE, box): fails.append(f"{y} week {w} day {d}{tag}, explorable {k + 1} at {vals}: {i}")
                  pg.evaluate(SET, [box, {p[0]: p[3] for p in params}])
      pg.close()
    b.close()
for f in fails: print('FAIL ' + f)
print(f"{len(weeks)} weeks: {figs // len(FONTS)} figures and {states // len(FONTS)} explorable states, each checked in the page font and a wide font; {len(fails)} problems; page errors: {errs[:2]}")
sys.exit(1 if fails or errs else 0)
