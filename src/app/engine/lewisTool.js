// The dot structure on the page: the atoms of a molecule, with shared pairs between them and lone pairs on them. A tap between
// two atoms adds a shared pair, a tap on an atom a lone pair, a tap on a pair takes it away; the − and + buttons do the same.
import { esc } from '../core/dom.js';
import { MOLS, atomsOf, dotsAnswer, dotsPlaced, dotsWords, loneSpots } from './lewis.js';

const MAX = { l: 4, a: 4 }, D = 84;
export const dotsState = inst => inst.dots || (inst.dots = { links: MOLS[inst.problem.mol][2].map(() => 0), lone: atomsOf(inst.problem.mol).map(() => 0) });
export const dotsReady = inst => !!inst.dots && dotsPlaced(inst.dots) > 0;
export const dotsAnswerWords = p => dotsWords(p.mol);

export function dotsSvg(m, r, live = false) {
  const [name, atoms, links] = MOLS[m], xs = atoms.map(a => a[1] * D), ys = atoms.map(a => a[2] * D), pad = 48, x0 = Math.min(...xs) - pad, y0 = Math.min(...ys) - pad, w = Math.max(...xs) - x0 + pad, h = Math.max(...ys) - y0 + pad;
  const pair = (x, y, a, id) => { const s = Math.sin(a) * 5.4, c = Math.cos(a) * 5.4, f = v => v.toFixed(1); return `<g class="pu-dot-pair"${id ? ` data-pu-dots="${id}:-1"` : ''}>${id ? `<circle class="pu-dot-hit" cx="${f(x)}" cy="${f(y)}" r="9"/>` : ''}<circle cx="${f(x - s)}" cy="${f(y + c)}" r="3.7"/><circle cx="${f(x + s)}" cy="${f(y - c)}" r="3.7"/></g>`; };
  let back = '', front = '';
  links.forEach(([i, j], k) => {
    const a = Math.atan2(ys[j] - ys[i], xs[j] - xs[i]), mx = (xs[i] + xs[j]) / 2, my = (ys[i] + ys[j]) / 2, n = r.links[k];
    back += `<line class="pu-dot-link${n ? '' : ' none'}" x1="${xs[i]}" y1="${ys[i]}" x2="${xs[j]}" y2="${ys[j]}"/>`;
    if (live) front += `<line class="pu-dot-tap" x1="${mx - Math.cos(a) * 22}" y1="${my - Math.sin(a) * 22}" x2="${mx + Math.cos(a) * 22}" y2="${my + Math.sin(a) * 22}" data-pu-dots="l:${k}:1"/>`;
    for (let q = 0; q < n; q++) { const d = (q - (n - 1) / 2) * 10; front += pair(mx + Math.cos(a) * d, my + Math.sin(a) * d, a, live && `l:${k}`); }
  });
  atoms.forEach(([s], i) => {
    front += `<circle class="pu-dot-atom" cx="${xs[i]}" cy="${ys[i]}" r="17"${live ? ` data-pu-dots="a:${i}:1"` : ''}/><text class="pu-dot-sym" x="${xs[i]}" y="${ys[i] + 1}" text-anchor="middle">${s}</text>`;
    loneSpots(m, i, r.lone[i]).forEach(d => { const a = d * Math.PI / 180; front += pair(xs[i] + Math.cos(a) * 27, ys[i] + Math.sin(a) * 27, a, live && `a:${i}`); });
  });
  const at = atomsOf(m), says = [...links.map(([i, j], k) => `${at[i]} and ${at[j]} share ${r.links[k]} pair${r.links[k] === 1 ? '' : 's'}`), ...at.map((s, i) => s !== 'H' || r.lone[i] ? `${s} has ${r.lone[i]} lone pair${r.lone[i] === 1 ? '' : 's'}` : '').filter(Boolean)];
  return `<svg class="pu-dot-svg" viewBox="${x0} ${y0} ${w} ${h}" style="max-width:${Math.round(w * 1.15)}px" role="img" aria-label="${esc(`Dot structure of ${name}: ${says.join('; ')}`)}">${back}${front}</svg>`;
}
// A name for each atom when there are several of a kind: "left O", or "O 2".
function tag(m, i) { const at = atomsOf(m), same = at.map((s, k) => s === at[i] ? k : -1).filter(k => k >= 0); return same.length === 1 ? at[i] : same.length === 2 && MOLS[m][1][same[0]][1] !== MOLS[m][1][same[1]][1] ? `${MOLS[m][1][i][1] < MOLS[m][1][same.find(k => k !== i)][1] ? 'left' : 'right'} ${at[i]}` : `${at[i]} ${same.indexOf(i) + 1}`; }
// A hydrogen atom is counted among those on the same neighbour: in methanol C–H 1 to 3, and O–H without a number.
function tagAt(m, i, j) { const t = tag(m, j), own = MOLS[m][2].filter(([a, b]) => a === i && atomsOf(m)[b] === 'H').map(l => l[1]); return !/^H \d$/.test(t) || !own.includes(j) ? t : own.length === 1 ? 'H' : `H ${own.indexOf(j) + 1}`; }
export function dotsHtml(inst) {
  const m = inst.problem.mol, r = dotsState(inst), at = atomsOf(m), dis = inst.solved ? ' disabled' : '', n = dotsPlaced(r);
  const step = (id, v, label, max) => `<li><span>${esc(label)}</span><span class="pu-rx-step" role="group" aria-label="${esc(label)}"><button type="button" data-pu-dots="${id}:-1" aria-label="One less: ${esc(label)}"${dis || (v <= 0 ? ' disabled' : '')}>−</button><output>${v}</output><button type="button" data-pu-dots="${id}:1" aria-label="One more: ${esc(label)}"${dis || (v >= max ? ' disabled' : '')}>+</button></span></li>`;
  const rows = [...MOLS[m][2].map(([i, j], k) => step(`l:${k}`, r.links[k], `Shared: ${tag(m, i)}–${tagAt(m, i, j)}`, MAX.l)), ...at.map((s, i) => s === 'H' ? '' : step(`a:${i}`, r.lone[i], `Lone pairs: ${tag(m, i)}`, MAX.a))];
  return `<div class="pu-shells pu-dots"><div class="pu-shell-pic">${dotsSvg(m, r, !inst.solved)}</div><div class="pu-shell-side"><ol class="pu-shell-rows">${rows.join('')}</ol><p class="pu-shell-sum" aria-live="polite">Placed: <strong>${n}</strong> outer electrons</p>${inst.solved ? '' : '<p class="small muted">Tap between two atoms for a shared pair, and an atom for a lone pair. Tap a pair to take it away. Or use the buttons.</p>'}</div></div>`;
}
export const dotsSolution = p => `<div class="pu-shells"><div class="pu-shell-pic">${dotsSvg(p.mol, dotsAnswer(p.mol))}</div></div>`;

export function mountDots(INST, refresh) {
  document.addEventListener('click', e => {
    const t = e.target.closest && e.target.closest('[data-pu-dots]'), card = t && t.closest('[data-pu-prob]'), inst = card && INST.get(card.dataset.puProb);
    if (!inst || inst.solved) return;
    const [kind, k, d] = t.dataset.puDots.split(':'), r = dotsState(inst), list = kind === 'l' ? r.links : r.lone, v = Math.min(MAX[kind], Math.max(0, list[k] + Number(d)));
    if (v === list[k]) return;
    list[k] = v; refresh(inst);
    if (t.tagName !== 'BUTTON') return;
    const c = document.querySelector(`[data-pu-prob="${CSS.escape(inst.iid)}"]`), again = c && (c.querySelector(`button[data-pu-dots="${kind}:${k}:${d}"]:not([disabled])`) || c.querySelector(`button[data-pu-dots="${kind}:${k}:${-d}"]`)); if (again) again.focus();
  });
}
