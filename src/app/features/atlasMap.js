// The prerequisite map on the Topics page: topics grouped by area and coloured by mastery,
// with a focus view showing what each topic needs and what it unlocks.
import { weekLabel } from '../core/yearplan.js';
import { esc } from '../core/dom.js';
import { content, allPacks, pack, packIndex } from '../core/content.js';
import * as store from '../core/store.js';
import { subject, subjectOf, yearName } from '../core/subjects.js';
import { topicMastery } from '../engine/mastery.js';

let focus = null;
export function graphName(id) { const g = content().graph; const n = g && g.nodes.find(x => x.id === id); return n ? n.name : id; }
const BANDS = ['g3', 'g4', 'g5', 'g6', 'g7', 'g8', 'g9', 'g10', 'g11', 'g12', 'ug1', 'ug2'];
const bandName = b => (typeof YEAR_BY_ID !== 'undefined' && YEAR_BY_ID[b]) ? YEAR_BY_ID[b].name : b;

function masteryClass(m) { if (m.value === null) return 'none'; if (m.mastered) return 'ok'; if (m.value >= 0.6) return 'mid'; return 'low'; }
function weeksTeaching(id) { return packIndex().filter(p => p.covers.includes(id)); }

export function atlasMapHtml() {
  const g = content().graph;
  if (!g) return '';
  const at = store.get().attempts;
  // Another subject's page shows its own topics; the physics page all the rest (with the maths and the methods they use).
  const own = subjectOf(state.year), nodes = g.nodes.filter(n => (n.subject || 'physics') === own), ids = new Set(nodes.map(n => n.id)), links = g.edges.filter(([a, b]) => ids.has(a) || ids.has(b)).length;
  if (focus && !ids.has(focus) && !g.edges.some(([a, b]) => (a === focus && ids.has(b)) || (b === focus && ids.has(a)))) focus = null;
  const cats = [...new Set(nodes.map(n => n.category))];
  const chips = cats.map(c => `<div class="pu-mapcat"><h4>${esc(c)}</h4><div class="pu-chips">${nodes.filter(n => n.category === c).sort((a, b) => BANDS.indexOf(a.band) - BANDS.indexOf(b.band)).map(n => { const m = topicMastery(at, n.id); return `<button type="button" class="pu-node ${masteryClass(m)} ${focus === n.id ? 'focus' : ''}" data-pu-node="${esc(n.id)}" title="${esc(bandName(n.band))}">${esc(n.name)}</button>`; }).join('')}</div></div>`).join('');
  return `<div class="card pad section" id="puTopicMap"><div class="eyebrow">TOPIC MAP · WHAT COMES BEFORE WHAT</div><h2>Prerequisite map</h2><p class="muted small">${nodes.length} topics and ${links} links. Tap a topic to see what it needs, what it unlocks and where it is taught. Colours show your mastery: <span class="pu-node ok sm">mastered</span> <span class="pu-node mid sm">getting there</span> <span class="pu-node low sm">needs work</span> <span class="pu-node none sm">not started</span></p>${focus ? focusHtml(focus) : ''}${chips}</div>`;
}

function focusHtml(id) {
  const g = content().graph, n = g.nodes.find(x => x.id === id);
  if (!n) return '';
  const needs = g.edges.filter(([, b]) => b === id).map(([a]) => a), unlocks = g.edges.filter(([a]) => a === id).map(([, b]) => b);
  const m = topicMastery(store.get().attempts, id), weeks = weeksTeaching(id);
  const col = (title, ids) => `<div class="pu-fcol"><h4>${title}</h4>${ids.length ? ids.map(x => `<button type="button" class="pu-node ${masteryClass(topicMastery(store.get().attempts, x))}" data-pu-node="${esc(x)}">${esc(graphName(x))}</button>`).join('') : '<p class="small muted">None in the map</p>'}</div>`;
  return `<div class="pu-focus">${col('Needs first', needs)}<div class="pu-fcol pu-fmain"><span class="pill">${esc(bandName(n.band))} · ${esc(n.category)}</span><h3>${esc(n.name)}</h3><p>Mastery: <strong>${m.value === null ? 'not started' : Math.round(m.value * 100) + '%'}</strong>${m.mastered ? ' <span class="pill good">mastered</span>' : ''}</p>${weeks.length ? `<p class="small">Taught in: ${weeks.map(p => `<button type="button" class="btn sm secondary" data-atlaschapter="${p.year}:${p.week}">${esc(yearName(p.year))} · ${esc(weekLabel(p))}</button>`).join(' ')}</p>` : '<p class="small muted">No full week pack teaches this yet.</p>'}</div>${col('Unlocks', unlocks)}</div>`;
}

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-pu-node]');
  if (!b) return;
  focus = b.dataset.puNode;
  const el = document.getElementById('puTopicMap');
  if (el) { const w = document.createElement('div'); w.innerHTML = atlasMapHtml(); el.replaceWith(w.firstElementChild); document.getElementById('puTopicMap').scrollIntoView({ behavior: LOOK.glide(), block: 'start' }); }
});

export function enhanceAtlas() {
  const v = document.getElementById('view-atlas');
  if (!v || v.querySelector('#puTopicMap')) return;
  const w = document.createElement('div'); w.innerHTML = atlasMapHtml();
  const h1 = v.querySelector('h1');
  const after = h1 ? (h1.nextElementSibling || h1) : null;
  if (after && after.parentElement === v) after.insertAdjacentElement('afterend', w.firstElementChild); else v.prepend(w.firstElementChild);
}
