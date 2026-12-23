// Figures in pages: static figures, and explorable ones whose sliders redraw the drawing and its readings.
import { figureHtml, exploreHtml, readouts, paramText } from '../engine/figure.js';

const EXPLORE = new Map();
export { figureHtml };
export function exploreBlock(ex, key) {
  if (!ex) return '';
  EXPLORE.set(key, ex);
  return exploreHtml(ex, key);
}

function paramsOf(box, ex) {
  const P = {};
  for (const p of ex.params || []) {
    const el = box.querySelector(`[data-pu-xparam="${CSS.escape(p.id)}"]`);
    P[p.id] = el ? Number(el.value) : p.value;
  }
  return P;
}
document.addEventListener('input', e => {
  const t = e.target;
  if (!t || !t.dataset || t.dataset.puXparam === undefined) return;
  const box = t.closest('[data-pu-explore]'), ex = box && EXPLORE.get(box.dataset.puExplore);
  if (!ex) return;
  const P = paramsOf(box, ex);
  box.querySelector('.pu-xfig').innerHTML = figureHtml(ex.figure, P, false);
  for (const p of ex.params || []) {
    const o = box.querySelector(`[data-pu-xout="${CSS.escape(p.id)}"]`);
    if (o) o.textContent = paramText(p, P[p.id]);
    if (p.names) box.querySelector(`[data-pu-xparam="${CSS.escape(p.id)}"]`).setAttribute('aria-valuetext', paramText(p, P[p.id]));
  }
  const r = box.querySelector('.pu-xreadouts'); if (r) r.innerHTML = readouts(ex, P);
});
