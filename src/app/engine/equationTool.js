// Balanced-equation answers on the page: a number in front of each formula with − and + buttons and a count of the atoms
// on each side, or a line to type a formula or a whole equation into, shown as it will be read.
import { esc } from '../core/dom.js';
import { balance, countAtoms, elementName, equationText, formulaText, parseEquation, parseFormula } from './equation.js';

const MAX = 20;
export const eqState = inst => inst.eq || (inst.eq = { n: [...inst.problem.left, ...inst.problem.right].map(() => 1), touched: false, count: false });
export const eqReady = inst => inst.problem.ask === 'write' || inst.problem.ask === 'formula' ? !!String(inst.text || '').trim() : !!inst.eq && inst.eq.touched;
export const eqResponse = inst => inst.problem.ask === 'write' || inst.problem.ask === 'formula' ? inst.text : [...eqState(inst).n];
export const eqLabel = p => p.ask === 'formula' ? 'Write the formula' : p.ask === 'write' ? 'Write the equation' : 'Balance the equation';
export const eqShort = (p, r) => Array.isArray(r) ? equationText(p.left, p.right, r) : String(r || '').slice(0, 80);

// Two atoms to a side, as a table: the same numbers on both sides mean that atom balances.
function countTable(p, nums) {
  return `<div class="pu-tablewrap"><table class="pu-ptable pu-rx-count"><caption class="small muted">Atoms on each side, with the numbers above</caption><thead><tr><th scope="col">Atom</th><th scope="col">Left</th><th scope="col">Right</th><th scope="col">Same?</th></tr></thead><tbody>${countAtoms(p.left, p.right, nums).map(r => `<tr><th scope="row">${r.el === 'charge' ? 'Total charge' : `${esc(elementName(r.el))} (${esc(r.el)})`}</th><td>${r.left}</td><td>${r.right}</td><td>${r.left === r.right ? '✓ yes' : 'no'}</td></tr>`).join('')}</tbody></table></div>`;
}
function readBack(p, text) {
  if (!String(text || '').trim()) return '';
  if (p.ask === 'formula') { const f = parseFormula(text); return f.error ? '' : `Reads as ${formulaText(f.text)}`; }
  const e = parseEquation(text); if (e.error) return '';
  const all = [...e.left, ...e.right];
  return `Reads as ${equationText(e.left.map(q => q.f.text), e.right.map(q => q.f.text), all.map(q => q.n))}`;
}
export function eqHtml(inst) {
  const p = inst.problem, dis = inst.solved ? ' disabled' : '', iid = esc(inst.iid);
  if (p.ask === 'write' || p.ask === 'formula') {
    const whole = p.ask === 'write';
    return `<div class="pu-rx-type"><div class="pu-rx-line"><input class="pu-num pu-rx-in${whole ? ' wide' : ''}" data-pu-input="${iid}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="${whole ? 'e.g. 2Zn + O2 -> 2ZnO' : 'e.g. K2SO4'}" aria-label="${whole ? 'Your equation' : 'Your formula'}" value="${esc(inst.text)}"${dis}>${whole ? `<button type="button" class="btn sm outline" data-pu-eqarrow${dis} aria-label="Add an arrow">→</button>` : ''}</div><p class="small pu-rx-read" data-pu-eqread aria-live="polite">${esc(readBack(p, inst.text))}</p><p class="small muted">Type small numbers as plain ones: H2O, Ca(OH)2.${whole ? ' For the arrow, type -&gt; or press →.' : ''}</p></div>`;
  }
  const st = eqState(inst), all = [...p.left, ...p.right];
  const one = (f, i) => { const name = formulaText(f); return `<span class="pu-rx-sp"><span class="pu-rx-step" role="group" aria-label="Number in front of ${esc(name)}"><button type="button" data-pu-eqstep="${i}:-1" aria-label="One less ${esc(name)}"${dis || (st.n[i] <= 1 ? ' disabled' : '')}>−</button><output>${st.n[i]}</output><button type="button" data-pu-eqstep="${i}:1" aria-label="One more ${esc(name)}"${dis || (st.n[i] >= MAX ? ' disabled' : '')}>+</button></span><span class="pu-rx-f">${esc(name)}</span></span>`; };
  const join = (list, o) => list.map((f, i) => one(f, o + i)).join('<span class="pu-rx-op" aria-hidden="true">+</span>');
  const exam = inst.mode === 'exam';
  return `<div class="pu-rx"><div class="pu-rx-row" role="group" aria-label="The equation">${join(p.left, 0)}<span class="pu-rx-op" aria-hidden="true">→</span>${join(p.right, p.left.length)}</div><p class="sr-only" aria-live="polite">${esc(equationText(p.left, p.right, st.n))}</p>${exam ? '' : `<button type="button" class="btn sm outline" data-pu-eqcount aria-expanded="${!!st.count}">${st.count ? 'Hide the atom count' : 'Count the atoms'}</button>${st.count && all.length ? countTable(p, st.n) : ''}`}</div>`;
}
// The finished equation, with its atoms counted, for the worked solution.
export const eqSolution = p => p.ask === 'formula' ? '' : countTable(p, p.answer || balance(p.left, p.right));

export function mountEquations(INST, refresh) {
  const instOf = el => { const c = el.closest('[data-pu-prob]'); return c && INST.get(c.dataset.puProb); };
  const again = (inst, sel) => { const c = document.querySelector(`[data-pu-prob="${CSS.escape(inst.iid)}"]`), t = c && (c.querySelector(sel + ':not([disabled])') || c.querySelector('[data-pu-eqstep]:not([disabled])')); if (t) t.focus(); };
  document.addEventListener('click', e => {
    const t = e.target.closest && e.target.closest('[data-pu-eqstep],[data-pu-eqcount],[data-pu-eqarrow]'); if (!t) return;
    const inst = instOf(t); if (!inst) return;
    if (t.dataset.puEqcount !== undefined) { const st = eqState(inst); st.count = !st.count; refresh(inst); again(inst, '[data-pu-eqcount]'); return; }
    if (inst.solved) return;
    if (t.dataset.puEqarrow !== undefined) {
      const box = t.closest('.pu-rx-type').querySelector('input'), at = box.selectionStart ?? box.value.length;
      box.value = `${box.value.slice(0, at).trimEnd()} → ${box.value.slice(box.selectionEnd ?? at).trimStart()}`; box.focus(); box.setSelectionRange(box.value.length, box.value.length);
      box.dispatchEvent(new Event('input', { bubbles: true })); return;
    }
    const [i, d] = t.dataset.puEqstep.split(':').map(Number), st = eqState(inst);
    st.n[i] = Math.min(MAX, Math.max(1, st.n[i] + d)); st.touched = true;
    refresh(inst); again(inst, `[data-pu-eqstep="${i}:${d}"]`);
  });
  document.addEventListener('input', e => {
    const box = e.target && e.target.closest && e.target.closest('.pu-rx-type'); if (!box) return;
    const inst = instOf(box); if (inst) box.querySelector('[data-pu-eqread]').textContent = readBack(inst.problem, e.target.value);
  });
}
