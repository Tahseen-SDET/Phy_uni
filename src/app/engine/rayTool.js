// The ray-diagram tool on the page: handles that turn the two reflected rays and carry the image, by finger, mouse or keyboard.
import { esc } from '../core/dom.js';
import { figureSvg, frame } from './figure.js';
import { rayAnswer, rayHit, rayLines, RAY_IN, raySpec } from './raydiag.js';

const deg = v => Math.round(Math.atan(v) * 180 / Math.PI), show = v => String(Math.round(v * 2) / 2);
// Where the handles wait before they are moved: never on the right answer.
function waiting(p) {
  const v = p.view, x = -v.left * 0.5, right = rayAnswer(p);
  const r = rayLines(p).map((l, i) => { const spots = [[x, v.up * 0.8], [x, -v.down * 0.8], [x * 1.3, v.up * 0.35]]; return spots.slice(i).concat(spots).find(s => Math.abs((s[1] - l.y) / -s[0] - l.slope) > 0.35 * (v.up + v.down) / (v.left + v.right) * 1.6) || spots[0]; });
  const img = [v.right * 0.5, v.up * 0.35]; if (Math.abs(img[0] - right.img[0]) < v.right * 0.3) img[1] = -v.down * 0.35;
  return { r, img, moved: [] };
}
export const rayState = inst => inst.ray || (inst.ray = waiting(inst.problem));
export const rayReady = inst => !!inst.ray && inst.ray.moved.length === inst.problem.rays.length + 1;
export const rayResponse = inst => { const s = rayState(inst); return { r: s.r.map((q, i) => s.moved.includes(i) ? q : null), img: s.moved.includes('img') ? s.img : null }; };

function readRay(p, l, q, i) {
  const slope = (q[1] - l.y) / -q[0], n = `Ray ${i + 1}`;
  if (p.mirror === 'plane') return `${n}: in at ${Math.abs(deg((l.y - p.object.h) / p.object.d))}° to the normal, out at ${Math.abs(deg(slope))}°`;
  const t = -l.y / slope; if (Math.abs(slope) < 1e-9 || Math.abs(t) > 6 * p.view.left) return `${n}: goes back parallel to the axis`;
  if (Math.abs(l.y) < 1e-9) return `${n}: leaves the pole ${Math.abs(slope) < 1e-9 ? 'along the axis' : slope > 0 ? 'above the axis' : 'below the axis'}`;
  return t > 0 ? `${n}: crosses the axis ${show(t)} cm in front of the mirror` : `${n}: seems to come from ${show(-t)} cm behind the mirror`;
}
const readImg = s => `Image: ${show(Math.abs(s.img[0]))} cm ${s.img[0] < 0 ? 'in front of' : 'behind'} the mirror, ${show(Math.abs(s.img[1]))} cm ${s.img[1] < 0 ? 'below' : 'above'} the axis`;

export function rayBody(inst) {
  const p = inst.problem, s = rayState(inst), L = rayLines(p), spec = raySpec(p, s), F = frame(spec), dis = inst.solved ? -1 : 0;
  const handle = (id, [x, y], c, words) => `<g class="pu-vec-handle${s.moved.includes(id) ? '' : ' wait'}" tabindex="${dis}" role="button" data-pu-rayhandle="${id}" aria-label="${esc(words)}. Drag it, or use the arrow keys."><circle class="pu-vec-ring pu-stroke pu-c${c}" cx="${F.X(x).toFixed(1)}" cy="${F.Y(y).toFixed(1)}" r="11" stroke-width="2"/><circle class="pu-fill-solid pu-c${c}" cx="${F.X(x).toFixed(1)}" cy="${F.Y(y).toFixed(1)}" r="${s.moved.includes(id) ? 6 : 4}"/><text class="pu-ray-no" x="${F.X(x).toFixed(1)}" y="${(F.Y(y) + (y < 0 ? 24 : -15)).toFixed(1)}" text-anchor="middle" font-size="12" font-weight="800">${id === 'img' ? 'image' : Number(id) + 1}</text></g>`;
  const hs = L.map((l, i) => handle(i, s.r[i], i + 2, readRay(p, l, s.r[i], i))).join('') + handle('img', s.img, 4, readImg(s));
  const svg = figureSvg(spec, {}, false).replace('role="img"', 'role="group"').replace('</svg>', hs + '</svg>');
  const rows = L.map((l, i) => `<li><strong>${s.moved.includes(i) ? '✓' : '○'}</strong> ${esc(s.moved.includes(i) ? readRay(p, l, s.r[i], i) : `Turn ray ${i + 1}`)}</li>`).join('') + `<li><strong>${s.moved.includes('img') ? '✓' : '○'}</strong> ${esc(s.moved.includes('img') ? readImg(s) : 'Put the image where the rays, or their dashed lines, meet')}</li>`;
  const about = L.map((l, i) => `ray ${i + 1} ${typeof l.ray === 'number' ? (Math.abs(l.ray) < 0.05 ? 'meets the glass at the middle line' : `meets the glass ${show(Math.abs(rayHit(p, l.ray)))} cm ${l.ray < 0 ? 'below' : 'above'} the middle line`) : RAY_IN[l.ray]}`).join('; ');
  return `${svg}<ul class="pu-ray-read" aria-live="polite">${rows}</ul>${inst.solved ? '' : `<p class="small muted">Blue: the object. From its tip, ${esc(about)}. Drag a numbered handle to turn that ray after the mirror, then drag the purple one to put the tip of the image in place. With a keyboard: Tab to a handle, then use the arrow keys.</p>`}`;
}
export const rayHtml = inst => `<div class="pu-vec pu-ray" data-pu-ray="${esc(inst.iid)}">${rayBody(inst)}</div>`;
// The finished diagram, for the worked solution.
export const raySolution = p => { const a = rayAnswer(p); return `<div class="pu-vec pu-ray">${figureSvg(raySpec(p, a), {}, false)}</div>`; };

function put(inst, id, x, y) {
  const s = rayState(inst), v = inst.problem.view, clamp = (n, a, b) => Math.min(b, Math.max(a, n));
  y = clamp(y, -v.down * 0.97, v.up * 0.97);
  if (id === 'img') s.img = [clamp(x, -v.left * 0.98, v.right * 0.98), y]; else s.r[id] = [clamp(x, -v.left * 0.97, -v.left * 0.12), y];
  if (!s.moved.includes(id)) s.moved.push(id);
}
export function mountRays(INST, refresh) {
  let drag = null; const idOf = h => h.dataset.puRayhandle === 'img' ? 'img' : Number(h.dataset.puRayhandle);
  const at = (inst, box, e) => {
    const svg = box.querySelector('svg'), F = frame(raySpec(inst.problem, rayState(inst))), r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
    const px = vb.x + (e.clientX - r.left) * vb.width / r.width, py = vb.y + (e.clientY - r.top) * vb.height / r.height;
    return { px, py, F, x: (px - F.X(0)) / (F.X(1) - F.X(0)), y: (py - F.Y(0)) / (F.Y(1) - F.Y(0)) };
  };
  document.addEventListener('pointerdown', e => {
    const box = e.target.closest && e.target.closest('[data-pu-ray]'); if (!box || !e.target.closest('svg')) return;
    const inst = INST.get(box.dataset.puRay); if (!inst || inst.solved) return;
    const m = at(inst, box, e), s = rayState(inst), all = [...s.r.map((q, i) => [i, q]), ['img', s.img]].map(([id, q]) => [id, Math.hypot(m.F.X(q[0]) - m.px, m.F.Y(q[1]) - m.py)]).sort((a, b) => a[1] - b[1]);
    if (all[0][1] > 34) return;
    drag = { inst, box, id: all[0][0] }; try { box.setPointerCapture(e.pointerId); } catch (x) { /* not supported */ } e.preventDefault();
  });
  document.addEventListener('pointermove', e => { if (!drag) return; const m = at(drag.inst, drag.box, e); put(drag.inst, drag.id, m.x, m.y); drag.box.innerHTML = rayBody(drag.inst); });
  const end = () => { if (!drag) return; const { inst } = drag; drag = null; refresh(inst); };
  document.addEventListener('pointerup', end); document.addEventListener('pointercancel', end);
  document.addEventListener('keydown', e => {
    const h = e.target.closest && e.target.closest('[data-pu-rayhandle]'); if (!h) return;
    const box = h.closest('[data-pu-ray]'), inst = box && INST.get(box.dataset.puRay); if (!inst || inst.solved) return;
    const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] }[e.key]; if (!d) return; e.preventDefault();
    const s = rayState(inst), v = inst.problem.view, id = idOf(h), q = id === 'img' ? s.img : s.r[id], st = v.step || 5, vs = v.vstep || st;
    put(inst, id, q[0] + d[0] * st / 4, q[1] + d[1] * vs / 8); refresh(inst);
    const again = document.querySelector(`[data-pu-ray="${CSS.escape(inst.iid)}"] [data-pu-rayhandle="${id}"]`); if (again) again.focus();
  });
}
