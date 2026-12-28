// The shell diagram on the page: a nucleus and its shells. A tap on a shell adds an electron, a tap on an electron takes it
// away, and each shell has − and + buttons, which the keyboard reaches too.
import { esc } from '../core/dom.js';
import { electronsOf, nameOf, shellAnswer, shellCount, shellWords, spots, superscript, symbolOf } from './shells.js';

const MAX = [3, 10, 10, 4];   // a learner may put in too many, and is told so
export const shellState = inst => inst.shells || (inst.shells = Array(shellCount(inst.problem)).fill(0));
export const shellReady = inst => !!inst.shells && inst.shells.some(n => n > 0);
export const shellLabel = p => `${symbolOf(p.z)}${superscript(p.charge || 0)}`;
const place = (n, first) => n > (first ? 2 : 8) ? Array.from({ length: n }, (_, i) => -90 + 360 * i / n) : spots(n, first);

export function shellSvg(p, list, live = false) {
  const R0 = 46, dR = 26, N = list.length, size = 2 * (R0 + dR * (N - 1) + 18), c = size / 2;
  const rings = list.map((n, i) => { const r = R0 + dR * i; return `<circle class="pu-shell-ring" cx="${c}" cy="${c}" r="${r}"/>${live ? `<circle class="pu-shell-hit" cx="${c}" cy="${c}" r="${r}" data-pu-shell="${i}:1"/>` : ''}`; }).join('');
  const dots = list.map((n, i) => { const r = R0 + dR * i; return place(n, i === 0).map(a => `<circle class="pu-shell-e" cx="${(c + r * Math.cos(a * Math.PI / 180)).toFixed(1)}" cy="${(c + r * Math.sin(a * Math.PI / 180)).toFixed(1)}" r="6.5"${live ? ` data-pu-shell="${i}:-1"` : ''}/>`).join(''); }).join('');
  return `<svg class="pu-shell-svg" viewBox="0 0 ${size} ${size}" role="img" aria-label="${esc(`${nameOf(p.z)}, nucleus with ${p.z} protons, electrons in the shells: ${shellWords(list)}`)}">${rings}<circle class="pu-shell-core" cx="${c}" cy="${c}" r="25"/><text x="${c}" y="${c - 4}" text-anchor="middle" class="pu-shell-sym">${esc(shellLabel(p))}</text><text x="${c}" y="${c + 13}" text-anchor="middle" class="pu-shell-z">${p.z} p</text>${dots}</svg>`;
}
export function shellHtml(inst) {
  const p = inst.problem, s = shellState(inst), dis = inst.solved ? ' disabled' : '', sum = s.reduce((a, b) => a + b, 0);
  const row = (n, i) => `<li><span>Shell ${i + 1}</span><span class="pu-rx-step" role="group" aria-label="Electrons in shell ${i + 1}"><button type="button" data-pu-shell="${i}:-1" aria-label="One less in shell ${i + 1}"${dis || (n <= 0 ? ' disabled' : '')}>−</button><output>${n}</output><button type="button" data-pu-shell="${i}:1" aria-label="One more in shell ${i + 1}"${dis || (n >= MAX[i] ? ' disabled' : '')}>+</button></span></li>`;
  return `<div class="pu-shells"><div class="pu-shell-pic">${shellSvg(p, s, !inst.solved)}</div><div class="pu-shell-side"><ol class="pu-shell-rows">${s.map(row).join('')}</ol><p class="pu-shell-sum" aria-live="polite">Placed: <strong>${sum}</strong> electron${sum === 1 ? '' : 's'}</p>${inst.solved ? '' : '<p class="small muted">Tap a shell to add an electron, and an electron to take it away. Or use the buttons.</p>'}</div></div>`;
}
export const shellSolution = p => `<div class="pu-shells"><div class="pu-shell-pic">${shellSvg(p, shellAnswer(p))}</div></div>`;
export const shellAnswerWords = p => `${shellWords(shellAnswer(p))} (${electronsOf(p)} electron${electronsOf(p) === 1 ? '' : 's'})`;

export function mountShells(INST, refresh) {
  document.addEventListener('click', e => {
    const t = e.target.closest && e.target.closest('[data-pu-shell]'), card = t && t.closest('[data-pu-prob]'), inst = card && INST.get(card.dataset.puProb);
    if (!inst || inst.solved) return;
    const [i, d] = t.dataset.puShell.split(':').map(Number), s = shellState(inst), n = Math.min(MAX[i], Math.max(0, s[i] + d));
    if (n === s[i]) return;
    s[i] = n; refresh(inst);
    if (t.tagName !== 'BUTTON') return;
    const c = document.querySelector(`[data-pu-prob="${CSS.escape(inst.iid)}"]`), again = c && (c.querySelector(`button[data-pu-shell="${i}:${d}"]:not([disabled])`) || c.querySelector(`button[data-pu-shell="${i}:${-d}"]`)); if (again) again.focus();
  });
}
