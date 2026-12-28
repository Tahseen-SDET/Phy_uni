// "Data & Labs" view: the data notebook, phone-sensor labs and historic experiments.
import { esc, rich, toast } from '../core/dom.js';
import { content } from '../core/content.js';
import * as store from '../core/store.js';
import { notebookHtml, createDataset, openDataset } from './notebook.js';
import { mySubjects } from './timetable.js';
import { subjectOf } from '../core/subjects.js';
import { problemList } from '../engine/problems.js';

const TABS = [['notebook', '📈 Data notebook'], ['sensors', '📱 Phone-sensor labs'], ['history', '🏛️ Historic experiments']];
let histOpen = null, eqStep = 'warm';
// The phone-sensor labs come with the later file (src/late/sensors.js).
const sensors = () => window.PU.sensors, stopAll = () => { if (sensors()) sensors().stopAll(); };
const waiting = what => { window.PU.ensureLate(); return `<div class="card pad" role="status"><p class="muted">Loading the ${what}…</p></div>`; };

// Balancing equations: practice in the Lab of a chemistry year. The questions come with the later file (src/late/eqdata.js).
export const hasEquations = () => subjectOf(state.year) === 'chemistry' && mySubjects().some(s => s.id === 'chemistry');
function equationsHtml() {
  const steps = window.PU.equations;
  if (!steps) return waiting('equations');
  const solved = new Set(store.get().attempts.filter(a => a.mode === 'try' && a.score > 0).map(a => a.pid)), cur = steps.find(s => s.id === eqStep) || steps[0];
  const chips = steps.map(s => `<button type="button" class="btn sm ${s === cur ? '' : 'outline'}" aria-pressed="${s === cur}" data-eq-step="${s.id}">${esc(s.name)} · ${s.items.filter(q => solved.has(q.id)).length} of ${s.items.length}</button>`).join('');
  return `<p>In a reaction, atoms only change partners: none is made and none is lost. So a balanced equation has the same atoms on both sides, in the smallest whole numbers.</p><p>Change only the number <strong>in front of</strong> a formula. The small numbers inside it say which substance it is: H₂O is water, and H₂O₂ is hydrogen peroxide.</p><p class="small muted">Where it is taught: CBSE Class 10, ICSE Class 9 and IGCSE topic 3.</p><div class="row pu-tabs" role="group" aria-label="Steps">${chips}</div><h2 class="pu-rx-h">${esc(cur.name)}</h2><p class="muted">${esc(cur.about)}</p>${problemList(cur.items, { mode: 'try' })}`;
}

function historyHtml() {
  const H = Object.values(content().historic || {}).sort((a, b) => a.year - b.year);
  const cur = H.find(h => h.id === histOpen);
  if (!cur) return `<p class="muted">Analyse the data behind famous discoveries before reading what the scientist concluded. Each set is labelled as original or reconstructed.</p><div class="grid2">${H.map(h => `<div class="card pad"><span class="pill">${esc(h.year)} · ${esc(h.scientist)}</span><h3 style="margin-top:10px">${esc(h.title)}</h3><p class="small">${rich(h.teaser)}</p><button class="btn sm" data-hx-open="${esc(h.id)}">Open the experiment</button></div>`).join('')}</div>`;
  const mine = store.get().research['hist:' + cur.id] || {};
  return `<button class="btn sm outline" data-hx-back>← All experiments</button><div class="card pad section"><span class="pill">${esc(cur.year)} · ${esc(cur.scientist)}</span><h2 style="margin-top:10px">${esc(cur.title)}</h2>${rich(cur.story)}<div class="callout"><strong>Your task</strong><p>${rich(cur.task)}</p></div><h3>The data</h3><table class="pu-table pu-static"><thead><tr>${cur.columns.map(c => `<th>${esc(c.name)}${c.unit ? ` (${esc(c.unit)})` : ''}</th>`).join('')}</tr></thead><tbody>${cur.rows.map(r => `<tr>${r.map(v => `<td>${v}</td>`).join('')}</tr>`).join('')}</tbody></table><p class="small muted"><strong>Where the numbers come from:</strong> ${rich(cur.provenance)}</p><div class="row"><button class="btn" data-hx-analyse="${esc(cur.id)}">📈 Analyse in the data notebook</button></div><h3>Questions</h3><ol>${cur.questions.map(q => `<li>${rich(q)}</li>`).join('')}</ol><label for="hxConc"><strong>Your conclusion</strong></label><textarea class="pu-text" id="hxConc">${esc(mine.text || '')}</textarea><div class="row"><button class="btn sm" data-hx-save="${esc(cur.id)}">Save my conclusion</button></div>${mine.text && mine.text.length > 30 ? `<div class="callout green"><strong>What ${esc(cur.scientist)} concluded</strong>${rich(cur.conclusion)}</div>` : '<p class="small muted">What the scientist concluded appears after you save a conclusion of your own (a sentence or two).</p>'}</div>`;
}

export function renderLabs(v) {
  const eq = hasEquations();
  if (window.PU.labsTab === 'equations' && !eq) window.PU.labsTab = 'notebook';
  const tab = window.PU.labsTab || 'notebook';
  if (tab !== 'sensors') stopAll();
  const body = tab === 'notebook' ? notebookHtml() : tab === 'sensors' ? (sensors() ? sensors().sensorsHtml() : waiting('sensor labs')) : tab === 'equations' ? equationsHtml() : historyHtml();
  v.innerHTML = `<div class="eyebrow">DATA &amp; LABS</div>${tab === 'equations' ? '<h1>Balance the atoms.</h1>' : '<h1>Measure, plot, fit, conclude.</h1><p class="muted">Real data teaches more than an animation. Record measurements, fit them, and compare with what famous experiments found.</p>'}<div class="row pu-tabs" role="tablist">${(eq ? [...TABS, ['equations', '⚖️ Equations']] : TABS).map(([id, l]) => `<button class="btn sm ${tab === id ? '' : 'outline'}" role="tab" aria-selected="${tab === id}" data-labs-tab="${id}">${l}</button>`).join('')}</div><div class="section">${body}</div>`;
}

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button'); if (!b) return;
  if (b.dataset.labsTab) { window.PU.labsTab = b.dataset.labsTab; if (b.dataset.labsTab !== 'sensors' && sensors()) sensors().sensorState.lab = null; draw(); return; }
  if (b.dataset.eqStep) { eqStep = b.dataset.eqStep; draw(); return; }
  if (b.dataset.hxOpen) { histOpen = b.dataset.hxOpen; draw(); window.scrollTo(0, 0); return; }
  if (b.hasAttribute('data-hx-back')) { histOpen = null; draw(); return; }
  if (b.dataset.hxAnalyse) {
    const h = content().historic[b.dataset.hxAnalyse] || Object.values(content().historic).find(x => x.id === b.dataset.hxAnalyse);
    const id = 'hist-' + h.id;
    if (!store.get().notebook.datasets[id]) createDataset({ id, title: `${h.title} (${h.year})`, columns: h.columns.slice(0, 3).map(c => ({ name: c.name, unit: c.unit || '' })), rows: h.rows.map(r => r.slice(0, 3).map(String)), source: { kind: 'historic', ref: h.id }, fit: h.fit || 'linear', note: h.task });
    openDataset(id); return;
  }
  if (b.dataset.hxSave) { const t = (document.getElementById('hxConc') || {}).value || ''; store.update(d => { d.research['hist:' + b.dataset.hxSave] = { text: t.trim(), at: Date.now() }; }); toast('Conclusion saved.'); draw(); }
});
// Leaving the view stops any running sensor.
document.addEventListener('click', e => { const n = e.target.closest && e.target.closest('[data-nav]'); if (n && n.dataset.nav !== 'labs') stopAll(); }, true);
