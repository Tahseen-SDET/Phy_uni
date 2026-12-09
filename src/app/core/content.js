// Access to v4 content embedded at build time (<script id="pu-content">).
import * as store from './store.js';

let C = { weeks: {}, graph: null, placement: null, labs: null, historic: {}, research: null, electives: null, formulaTex: {} };
export function loadContent() {
  const el = document.getElementById('pu-content');
  if (el) { try { C = { ...C, ...JSON.parse(el.textContent) }; } catch (e) { console.error('Content failed to load', e); } }
  return C;
}
export const content = () => C;

// A week pack is shown if it is published, or if it is a draft and the learner's settings allow drafts.
export function pack(year, week) {
  const p = C.weeks[`${year}:${week}`];
  if (!p) return null;
  const st = (p.review && p.review.status) || 'draft';
  if (st === 'published') return p;
  const showDrafts = store.isReady() ? store.get().settings.showDrafts !== false : true;
  return showDrafts ? p : null;
}
export const hasAnyPack = year => Object.values(C.weeks).some(p => p.year === year);
export function coverage(year) {
  const packs = Object.values(C.weeks).filter(p => p.year === year);
  return { total: 36, written: packs.length, published: packs.filter(p => p.review && p.review.status === 'published').length };
}
export const allPacks = () => Object.values(C.weeks).sort((a, b) => a.year === b.year ? a.week - b.week : a.year.localeCompare(b.year));

// Every problem across packs, by id, with its pack.
let PROBLEM_INDEX = null;
export function problemIndex() {
  if (PROBLEM_INDEX) return PROBLEM_INDEX;
  PROBLEM_INDEX = {};
  for (const p of Object.values(C.weeks)) {
    for (const pr of [...(p.problems || []), ...(p.exit || [])]) PROBLEM_INDEX[pr.id] = { problem: pr, pack: p };
  }
  for (const it of (C.placement && C.placement.items) || []) PROBLEM_INDEX[it.id] = { problem: it, pack: null };
  return PROBLEM_INDEX;
}
export const graphNode = id => ((C.graph && C.graph.nodes) || []).find(n => n.id === id) || null;
