// The year-end capstone (J6): an investigation the learner designs, carries out and reports, using the data
// notebook, marked with a rubric and defended in a recorded viva. It builds on weeks 31 and 33.
// store.capstone[year] = { plan: {…}, names: { change, changeUnit, measure, measureUnit }, report: {…}, self: {…}, other: {…}, otherName, aloud: {…}, at, doneAt }
import { esc, toast } from '../core/dom.js';
import { content } from '../core/content.js';
import * as store from '../core/store.js';
import { yearName } from '../core/subjects.js';
import { words } from '../engine/dayplan.js';
import { createDataset, openDataset, plotSvg, fitFor, fitText } from './notebook.js';
import { recorderHtml, hydrateAudio, recordings } from './research.js';
import { checkBadges } from './badges.js';

const C = () => content().capstone || { years: [], ideas: [], plan: [], report: [], rubric: [], viva: [] };
export const hasCapstone = year => C().years.includes(year);
const STEPS = [['plan', '1 · Plan'], ['data', '2 · Measure'], ['report', '3 · Report'], ['mark', '4 · Mark it'], ['viva', '5 · Viva']];
let step = null;
const blank = () => ({ plan: {}, names: { change: '', changeUnit: '', measure: '', measureUnit: '' }, report: {}, self: {}, other: {}, otherName: '', aloud: {} });
const mine = () => ({ ...blank(), ...((store.get().capstone || {})[state.year] || {}) });
function change(fn) { store.update(d => { d.capstone = d.capstone || {}; const c = d.capstone[state.year] = { ...blank(), ...(d.capstone[state.year] || {}) }; fn(c); c.at = Date.now(); }); }
const dsId = () => 'capstone-' + state.year;
const dataset = () => store.get().notebook.datasets[dsId()] || null;
const rowsOf = d => d ? d.rows.filter(r => Number.isFinite(parseFloat(r[0])) && Number.isFinite(parseFloat(r[1]))).length : 0;

export const MIN_ROWS = 5, MIN_WORDS = 15;
export function progress() {
  const c = mine(), R = C(), rows = rowsOf(dataset());
  const plan = R.plan.every(f => words(c.plan[f.id]) >= 3) && !!c.names.change && !!c.names.measure;
  const report = R.report.every(f => words(c.report[f.id]) >= MIN_WORDS), mark = R.rubric.every(r => c.self[r.id] !== undefined);
  const viva = R.viva.filter((_, i) => (c.aloud || {})[i] || recordings(i).length).length;
  return { plan, data: rows >= MIN_ROWS, report, mark, viva: viva >= 3, rows, vivaDone: viva, all: plan && rows >= MIN_ROWS && report && mark && viva >= 3 };
}
const field = (f, val, group) => `<label class="pu-field"><strong>${esc(f.label)}</strong><span class="small muted">${esc(f.help)}</span><textarea data-cap="${group}:${f.id}">${esc(val || '')}</textarea></label>`;

function planHtml(c) {
  const ideas = C().ideas;
  return `<section class="card pad section"><h2>Choose a question</h2><p class="muted">Use your own, or start from one of these. A good one changes one thing and measures one thing.</p><details class="pu-reveal" ${c.plan.question ? '' : 'open'}><summary>${ideas.length} questions you can answer at home</summary><ul class="pu-ideas">${ideas.map((x, i) => `<li><button type="button" class="pu-idea ${c.plan.question === x.q ? 'sel' : ''}" data-cap-idea="${i}"><strong>${esc(x.q)}</strong><small>${esc(x.kit)}.${x.care ? ' <b>Take care:</b> ' + esc(x.care) : ''}</small></button></li>`).join('')}</ul></details></section>
  <section class="card pad section"><h2>Your plan</h2>${field(C().plan[0], c.plan.question, 'plan')}
  <div class="pu-form-grid pu-capnames"><label>What I change<input data-cap="names:change" value="${esc(c.names.change)}" placeholder="Drop height"></label><label>Unit of what I change<input data-cap="names:changeUnit" value="${esc(c.names.changeUnit)}" placeholder="m"></label><label>What I measure<input data-cap="names:measure" value="${esc(c.names.measure)}" placeholder="Bounce height"></label><label>Unit of what I measure<input data-cap="names:measureUnit" value="${esc(c.names.measureUnit)}" placeholder="m"></label></div>
  ${C().plan.slice(1).map(f => field(f, c.plan[f.id], 'plan')).join('')}<p class="small muted">Saved as you type. Show an adult your plan before you start.</p><button class="btn" data-cap-step="data">Next: measure →</button></section>`;
}
function dataHtml(c, pr) {
  const d = dataset(), f = d && fitFor(d);
  return `<section class="card pad section"><h2>Measure</h2><p>Your readings go in the data notebook, which draws the graph and fits a line. Take at least five settings, and repeat each one.</p>${d ? `<p><strong>${pr.rows}</strong> complete row${pr.rows === 1 ? '' : 's'} so far${pr.data ? ' ✓' : `; aim for ${MIN_ROWS} or more`}.</p><div class="pu-capplot">${plotSvg(d, f)}</div>${fitText(d, f)}<button class="btn" data-cap-open>Open my table</button>` : c.names.change && c.names.measure ? `<p>Your table will have the columns <strong>${esc(c.names.change)}</strong> and <strong>${esc(c.names.measure)}</strong>. You can change them in the notebook.</p><button class="btn" data-cap-open>Make my table</button>` : '<p class="muted">First name what you change and what you measure, in your plan.</p><button class="btn outline" data-cap-step="plan">← Back to the plan</button>'}${pr.data ? '<button class="btn secondary" data-cap-step="report">Next: write the report →</button>' : ''}</section>`;
}
function reportHtml(c) {
  const d = dataset(), f = d && fitFor(d);
  return `<section class="card pad section"><h2>Write the report</h2><p class="muted">Short is fine: two to five sentences each. Your plan and your graph are added for you.</p>${d ? `<div class="pu-capplot">${plotSvg(d, f)}</div>${fitText(d, f)}` : ''}${C().report.map(x => field(x, c.report[x.id], 'report')).join('')}<div class="row"><button class="btn" data-cap-step="mark">Next: mark it →</button><button class="btn outline" data-cap-print>🖨 Print, or save as PDF</button></div></section>`;
}
const total = marks => C().rubric.reduce((n, r) => n + (Number(marks[r.id]) || 0), 0), top = () => C().rubric.length * 3;
const band = n => { const x = n / top(); return x >= 0.8 ? 'Excellent' : x >= 0.55 ? 'Secure' : 'Developing'; };
function markHtml(c) {
  const row = (r, who) => `<fieldset class="pu-rub"><legend>${esc(r.name)}</legend>${r.levels.map((l, i) => `<label class="pu-tick"><input type="radio" name="${who}-${r.id}" value="${i}" data-cap-mark="${who}:${r.id}" ${Number(c[who][r.id]) === i && c[who][r.id] !== undefined ? 'checked' : ''}> <span><b>${i}</b> · ${esc(l)}</span></label>`).join('')}</fieldset>`;
  const full = C().rubric.every(r => c.self[r.id] !== undefined), theirs = C().rubric.every(r => c.other[r.id] !== undefined);
  return `<section class="card pad section"><h2>Mark your own work</h2><p class="muted">Read your report as if a stranger wrote it. Choose the highest line that is true, then go back and improve the lowest one.</p>${C().rubric.map(r => row(r, 'self')).join('')}<p aria-live="polite">${full ? `<strong>Your mark: ${total(c.self)} of ${top()} · ${band(total(c.self))}</strong>` : 'Mark all six lines to see your total.'}</p><button class="btn" data-cap-step="viva">Next: the viva →</button></section>
  <section class="card pad section"><h2>Ask someone else</h2><details class="pu-reveal"><summary>A parent, teacher or friend can mark it too</summary><label class="pu-field"><span class="small">Who is marking</span><input data-cap="otherName" value="${esc(c.otherName)}" maxlength="40"></label>${C().rubric.map(r => row(r, 'other')).join('')}<p aria-live="polite">${theirs ? `<strong>Their mark: ${total(c.other)} of ${top()} · ${band(total(c.other))}</strong>` : ''}</p></details></section>`;
}
function vivaHtml(c, pr) {
  return `<section class="card pad section"><h2>Your viva</h2><p>A viva is a talk about your work with someone who asks questions. Answer out loud, without notes, in a minute or two each. Record yourself and listen back, or ask someone to put the questions to you. Recordings stay on this device.</p><p class="small muted">Answer at least three of the five. ${pr.vivaDone} done.</p>${C().viva.map((q, i) => `<div class="pu-claim"><p><strong>${i + 1}. ${esc(q)}</strong></p>${recorderHtml(i)}<label class="pu-tick"><input type="checkbox" data-cap-aloud="${i}" ${(c.aloud || {})[i] ? 'checked' : ''}> <span>I answered this out loud to someone</span></label></div>`).join('')}</section>`;
}
function finishHtml(c, pr) {
  if (c.doneAt) return `<section class="card pad section callout green"><h2>🚀 Capstone finished</h2><p>Finished on ${new Date(c.doneAt).toLocaleDateString(undefined, { day: 'numeric', month: 'long', year: 'numeric' })}${C().rubric.every(r => c.self[r.id] !== undefined) ? `, with ${total(c.self)} of ${top()} by your own marking` : ''}. You can keep improving it.</p><button class="btn outline" data-cap-print>🖨 Print, or save as PDF</button></section>`;
  const need = [[pr.plan, 'Fill in every part of your plan', 'plan'], [pr.data, `Record ${MIN_ROWS} or more complete rows (${pr.rows} so far)`, 'data'], [pr.report, `Write each part of the report: ${MIN_WORDS} words or more`, 'report'], [pr.mark, 'Mark all six lines of the rubric', 'mark'], [pr.viva, `Answer three viva questions (${pr.vivaDone} so far)`, 'viva']].filter(x => !x[0]);
  return `<section class="card pad section"><h2>${pr.all ? 'Ready to finish' : 'Before you finish'}</h2>${need.length ? `<ul>${need.map(([, t, s]) => `<li><button type="button" class="pu-linkbtn" data-cap-step="${s}">${esc(t)}</button></li>`).join('')}</ul>` : '<p>Everything is here. Finish it, and show it to someone.</p><button class="btn mint" data-cap-finish>✓ Finish my capstone</button>'}</section>`;
}

export function renderCapstone(v) {
  if (!hasCapstone(state.year)) { v.innerHTML = '<div class="eyebrow">CAPSTONE</div><h1>Your own investigation</h1><p class="muted">Grade 9 ends with a capstone: an investigation you design, carry out and defend. Choose Grade 9 at the top to open it.</p>'; return; }
  const c = mine(), pr = progress();
  if (!step) step = (STEPS.find(([id]) => !pr[id]) || STEPS[0])[0];
  const body = step === 'plan' ? planHtml(c) : step === 'data' ? dataHtml(c, pr) : step === 'report' ? reportHtml(c) : step === 'mark' ? markHtml(c) : vivaHtml(c, pr);
  v.innerHTML = `<div class="eyebrow">CAPSTONE · ${esc(yearName(state.year))}</div><h1>${esc(c.plan.question || 'Your own investigation')}</h1><p class="muted">The last piece of the year: a question of your own, answered with your own measurements. Weeks 34 and 35 are set aside for it, and you can start whenever you like.</p>
  <ol class="pu-capsteps">${STEPS.map(([id, n]) => `<li><button type="button" class="${step === id ? 'now' : ''} ${pr[id] ? 'done' : ''}" data-cap-step="${id}" ${step === id ? 'aria-current="step"' : ''}>${pr[id] ? '✓ ' : ''}${n}</button></li>`).join('')}</ol>${body}${finishHtml(c, pr)}<div class="pu-capprint">${printHtml(c)}</div>`;
  if (step === 'viva') hydrateAudio();
}
// The finished report on one page, shown only when printing.
function printHtml(c) {
  const d = dataset(), f = d && fitFor(d), p = (t, x) => x ? `<h2>${esc(t)}</h2><p>${esc(x).replace(/\n/g, '<br>')}</p>` : '';
  return `<h1>${esc(c.plan.question || 'My investigation')}</h1><p>${esc(currentProfile().name)} · ${esc(currentYear().name)} · ${new Date().toLocaleDateString(undefined, { day: 'numeric', month: 'long', year: 'numeric' })}</p>${C().plan.slice(1).map(x => p(x.label, c.plan[x.id])).join('')}${d ? `<h2>Results</h2><table class="pu-table pu-static"><thead><tr>${d.columns.map(x => `<th>${esc(x.name)}${x.unit ? ` (${esc(x.unit)})` : ''}</th>`).join('')}</tr></thead><tbody>${d.rows.filter(r => r.some(x => String(x || '').trim())).map(r => `<tr>${d.columns.map((_, i) => `<td>${esc(r[i] ?? '')}</td>`).join('')}</tr>`).join('')}</tbody></table>${plotSvg(d, f)}${fitText(d, f)}` : ''}${C().report.map(x => p(x.label, c.report[x.id])).join('')}`;
}

export function openCapstone(s) { if (s) step = s; navigate('capstone'); }
const redraw = () => { const y = window.scrollY; draw(); window.scrollTo(0, y); };
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button'); if (!b) return;
  if (b.dataset.puCapstone) { openCapstone(b.dataset.puCapstone); return; }
  if (state.view !== 'capstone') return;
  if (b.dataset.capStep) { step = b.dataset.capStep; draw(); const h = document.querySelector('.pu-capsteps'); if (h) h.scrollIntoView({ block: 'start' }); return; }
  if (b.dataset.capIdea) {
    const x = C().ideas[Number(b.dataset.capIdea)];
    if (mine().plan.question && mine().plan.question !== x.q && !confirm('Replace the question in your plan?')) return;
    change(c => { c.plan = { ...c.plan, question: x.q }; c.names = { change: x.change[0], changeUnit: x.change[1], measure: x.measure[0], measureUnit: x.measure[1] }; }); redraw(); return;
  }
  if (b.hasAttribute('data-cap-open')) {
    const c = mine();
    if (!dataset()) createDataset({ id: dsId(), title: 'Capstone: ' + (c.plan.question || c.names.measure), columns: [{ name: c.names.change, unit: c.names.changeUnit }, { name: c.names.measure, unit: c.names.measureUnit }], rows: Array.from({ length: 6 }, () => ['', '']), source: { kind: 'capstone', ref: state.year }, note: 'My capstone investigation' });
    openDataset(dsId()); return;
  }
  if (b.hasAttribute('data-cap-print')) { document.body.classList.add('pu-printing-cap'); window.print(); setTimeout(() => document.body.classList.remove('pu-printing-cap'), 500); return; }
  if (b.hasAttribute('data-cap-finish')) { if (!progress().all) return; change(c => { c.doneAt = c.doneAt || Date.now(); }); if (!checkBadges().length) toast('Capstone finished.'); redraw(); }
});
document.addEventListener('input', e => {
  const t = e.target; if (!t || !t.dataset || state.view !== 'capstone' || !t.dataset.cap) return;
  const [g, id] = t.dataset.cap.split(':');
  change(c => { if (id) c[g] = { ...c[g], [id]: t.value }; else c[g] = t.value; });
});
document.addEventListener('change', e => {
  const t = e.target; if (!t || !t.dataset || state.view !== 'capstone') return;
  if (t.dataset.capMark) { const [who, id] = t.dataset.capMark.split(':'), open = !!t.closest('details'); change(c => { c[who] = { ...c[who], [id]: Number(t.value) }; }); redraw(); const again = document.querySelector(`[data-cap-mark="${who}:${id}"][value="${t.value}"]`); if (again) { if (open) again.closest('details').open = true; again.focus({ preventScroll: true }); } return; }
  if (t.dataset.capAloud !== undefined) { change(c => { c.aloud = { ...c.aloud, [t.dataset.capAloud]: t.checked }; }); redraw(); }
});
