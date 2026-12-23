// Spaced review warm-ups and gap-repair bridges.
import { esc, rich } from '../core/dom.js';
import { problemIndex, pack, allPacks, graphNode } from '../core/content.js';
import * as store from '../core/store.js';
import { dueReviews, topicMastery } from '../engine/mastery.js';
import { problemList } from '../engine/problems.js';
import { weekLabel } from '../core/yearplan.js';

let warmupSeed = Date.now();
export function dueItems(limit = 3) {
  const idx = problemIndex();
  return dueReviews(store.get().reviewQueue, Date.now(), 50).filter(pid => idx[pid]).slice(0, limit).map(pid => idx[pid].problem);
}
export const dueCount = () => dueReviews(store.get().reviewQueue, Date.now(), 999).length;

export function warmupHtml(limit = 3) {
  const items = dueItems(limit);
  if (!items.length) return '';
  return `<div class="card pad section pu-warmup"><div class="eyebrow">WARM-UP · SPACED REVIEW</div><h3>${items.length} question${items.length > 1 ? 's' : ''} from earlier weeks</h3><p class="small muted">Questions you solved before come back after 1, 3, 7, 21 and 60 days. Remembering them now is what makes learning last.</p>${problemList(items, { mode: 'review', iidPrefix: 'review' + warmupSeed })}</div>`;
}

// ---------- gap repair ----------
// When a learner is struggling with a problem, offer 3 problems from the week that teaches a weak prerequisite.
function bridgeFor(problem) {
  const C = window.PU.content();
  if (!C.graph || !problem.topic) return null;
  const prereqs = C.graph.edges.filter(([, b]) => b === problem.topic).map(([a]) => a);
  const attempts = store.get().attempts;
  for (const t of prereqs) {
    const m = topicMastery(attempts, t);
    if (m.value !== null && m.value >= 0.6) continue;
    const src = allPacks().find(p => p.covers.includes(t) && pack(p.year, p.week));
    if (!src) continue;
    const pool = src.problems.filter(x => x.difficulty !== 3).slice(0, 3);
    if (pool.length) return { topic: t, pack: src, problems: pool };
  }
  return null;
}

document.addEventListener('pu:struggling', ev => {
  const { iid, problem } = ev.detail;
  const card = document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"]`);
  const slot = card && card.querySelector('.pu-bridge');
  if (!slot || slot.innerHTML) return;
  const br = bridgeFor(problem);
  if (!br) return;
  const node = graphNode(br.topic);
  slot.innerHTML = `<div class="callout"><strong>This problem uses ${esc(node ? node.name : br.topic)}.</strong><p class="small">Your mastery of that topic is low or untested. A 10-minute bridge with 3 problems from ${esc(weekLabel(br.pack))} (${esc(br.pack.title)}) may help, then come back here.</p><button class="btn sm secondary" data-pu-bridge="${esc(br.pack.id)}|${esc(br.topic)}">Open the bridge</button><div class="pu-bridge-body"></div></div>`;
});

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-pu-bridge]');
  if (!b) return;
  const [pid, topic] = b.dataset.puBridge.split('|');
  const src = allPacks().find(p => p.id === pid);
  if (!src) return;
  const body = b.parentElement.querySelector('.pu-bridge-body');
  body.innerHTML = `<p class="small"><strong>Bridge:</strong> ${esc(graphNode(topic)?.name || topic)}</p>${problemList(src.problems.filter(x => x.difficulty !== 3).slice(0, 3), { mode: 'bridge', ctx: { packId: src.id } })}`;
  b.remove();
});

export function resetWarmupSeed() { warmupSeed = Date.now(); }
export const richText = rich;
