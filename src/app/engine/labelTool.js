// The labelled diagram on the page. The pins in the picture and the rows beside it are one thing: a tap on either chooses a
// part, and a tap on a name puts it there. Rows and names are buttons, so the keyboard reaches everything.
import { esc } from '../core/dom.js';
import { figureHtml } from './figure.js';
import { seededShuffle } from './mastery.js';
import { labelAnswer, labelWords, wrongPins } from './labels.js';

const num = { choose: 'Tap a number, then its name.', write: 'Write the name of each part.', wrong: '' };
export function labelState(inst) { const p = inst.problem; return inst.labels || (inst.labels = p.pins.map(() => p.ask === 'wrong' ? false : '')); }
export const labelReady = inst => { const s = labelState(inst); return inst.problem.ask === 'wrong' ? s.some(Boolean) : s.every(v => String(v).trim()); };
export const labelResponse = inst => [...labelState(inst)];
// The names to choose from, in an order that stays the same for a question.
export const labelBank = p => seededShuffle([...p.pins.map(q => q.name), ...(p.extra || [])].sort(), p.id);
const active = inst => inst.solved || inst.problem.ask !== 'choose' ? -1 : inst.pin ?? 0;
const mark = (inst, i) => inst.solved ? 'ok' : (inst.marks || [])[i] === true ? 'ok' : (inst.marks || [])[i] === false ? 'no' : '';

function picture(p, state, live) {
  // A finger gets room around each number, up to half the way to the next one.
  const room = q => Math.min(21, ...p.pins.filter(o => o !== q).map(o => Math.hypot(o.at[0] - q.at[0], o.at[1] - q.at[1]) / 2));
  const pins = p.pins.map((q, i) => ({ pin: q.at, to: q.to, n: i + 1, state: state(i), live, hit: room(q) }));
  return figureHtml({ ...p.figure, items: [...p.figure.items, ...pins] });
}
export function labelHtml(inst) {
  const p = inst.problem, s = labelState(inst), on = active(inst), dis = inst.solved ? ' disabled' : '', M = i => mark(inst, i);
  const pic = picture(p, i => [on === i ? 'on' : '', s[i] ? 'set' : '', M(i)].filter(Boolean).join(' '), !inst.solved && p.ask !== 'write');
  const tick = i => M(i) ? `<span class="pu-lab-mark" aria-label="${M(i) === 'ok' ? 'right' : 'not right'}">${M(i) === 'ok' ? '✓' : '✗'}</span>` : '';
  const row = (q, i) => {
    const cls = `pu-lab-row ${M(i)}${on === i ? ' on' : ''}`, no = `<b>${i + 1}</b>`;
    if (p.ask === 'write') return `<li class="${cls}"><label>${no}<input type="text" data-pu-labtext="${i}" value="${esc(s[i])}" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="its name" aria-label="Number ${i + 1}, ${esc(q.where)}"${dis}></label>${tick(i)}</li>`;
    if (p.ask === 'wrong') return `<li class="${cls}"><button type="button" data-pu-pin="${i}" aria-pressed="${!!s[i]}" aria-label="Number ${i + 1}, ${esc(q.where)}, is called ${esc(p.shown[i])}. Mark it as wrong"${dis}>${no}<span>${esc(p.shown[i])}</span>${s[i] ? '<em>wrong</em>' : ''}</button>${tick(i)}</li>`;
    return `<li class="${cls}"><button type="button" data-pu-pin="${i}" aria-pressed="${on === i}" aria-label="Number ${i + 1}, ${esc(q.where)}: ${s[i] ? esc(s[i]) : 'no name yet'}"${dis}>${no}<span${s[i] ? '' : ' class="muted"'}>${s[i] ? esc(s[i]) : 'no name yet'}</span></button>${tick(i)}</li>`;
  };
  const bank = p.ask === 'choose' && !inst.solved ? `<div class="pu-lab-bank" role="group" aria-label="Names for number ${on + 1}">${labelBank(p).map(n => `<button type="button" data-pu-name="${esc(n)}" class="${s.includes(n) ? 'used' : ''}" aria-pressed="${s[on] === n}">${esc(n)}</button>`).join('')}</div>` : '';
  const k = p.ask === 'wrong' ? wrongPins(p).filter(Boolean).length : 0;
  const how = inst.solved ? '' : `<p class="small muted">${k ? `Mark the ${k === 1 ? 'label that is' : ['', '', 'two', 'three'][k] + ' labels that are'} wrong.` : num[p.ask]}</p>`;
  return `<div class="pu-lab"><div class="pu-lab-pic">${pic}</div><div class="pu-lab-side">${how}<ol class="pu-lab-rows">${p.pins.map(row).join('')}</ol>${bank}</div></div>`;
}
export const labelSolution = p => `<div class="pu-lab"><div class="pu-lab-pic">${picture(p, () => 'ok')}</div><ol class="pu-lab-rows">${p.pins.map((q, i) => `<li class="pu-lab-row"><b>${i + 1}</b> <span>${esc(q.name)}</span></li>`).join('')}</ol></div>`;
export const labelAnswerWords = labelWords;
export { labelAnswer };

export function mountLabels(INST, refresh) {
  const find = t => { const card = t && t.closest('[data-pu-prob]'), inst = card && INST.get(card.dataset.puProb); return inst && inst.problem.type === 'label' && !inst.solved ? inst : null; };
  const clear = (inst, i) => { if (inst.marks) inst.marks[i] = null; };
  const back = (inst, sel) => { const c = document.querySelector(`[data-pu-prob="${CSS.escape(inst.iid)}"]`), b = c && c.querySelector(sel); if (b) b.focus(); };
  document.addEventListener('click', e => {
    const t = e.target.closest && e.target.closest('[data-pu-pin],[data-pu-name]'), inst = find(t); if (!inst) return;
    const s = labelState(inst), p = inst.problem, key = t.tagName === 'BUTTON';
    if (t.dataset.puName !== undefined) {
      const n = t.dataset.puName, i = active(inst), had = s.indexOf(n);
      if (s[i] === n) s[i] = ''; else { if (had >= 0) { s[had] = ''; clear(inst, had); } s[i] = n; }
      clear(inst, i);
      const free = s.map((v, j) => v ? -1 : j).filter(j => j >= 0);   // on to the next part that has no name
      if (s[i] && free.length) inst.pin = free.find(j => j > i) ?? free[0];
      refresh(inst); back(inst, `[data-pu-name="${CSS.escape(n)}"]`); return;
    }
    const i = Number(t.dataset.puPin);
    if (p.ask === 'wrong') { s[i] = !s[i]; clear(inst, i); } else inst.pin = i;
    refresh(inst); if (key) back(inst, `button[data-pu-pin="${i}"]`);
  });
  document.addEventListener('input', e => {
    const t = e.target; if (!t.dataset || t.dataset.puLabtext === undefined) return;
    const inst = find(t); if (!inst) return;
    const was = labelReady(inst), i = Number(t.dataset.puLabtext), at = t.selectionStart; labelState(inst)[i] = t.value; clear(inst, i);
    if (labelReady(inst) === was) return;   // the whole card is drawn again only when the Check buttons have to change
    refresh(inst); const c = document.querySelector(`[data-pu-prob="${CSS.escape(inst.iid)}"] [data-pu-labtext="${i}"]`); if (c) { c.focus(); c.setSelectionRange(at, at); }
  });
}
