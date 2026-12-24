// Access to v4 content. The single-file build embeds every week pack. The hosted site embeds only a small
// index and loads each year's packs on first use (plan 0.3); the service worker then keeps them for offline use.
import * as store from './store.js';
import { slotOf, posOf, pathOf, isOpenWeek, isWaiting } from './yearplan.js';

let C = { weeks: {}, weekIndex: null, weekFiles: {}, graph: null, placement: null, labs: null, historic: {}, research: null, electives: null, formulaTex: {} };
const loaded = new Set();
const loading = {};
const indexEntry = p => ({ id: p.id, year: p.year, week: p.week, title: p.title, ...(p.code ? { code: p.code } : {}), covers: p.covers || [], status: (p.review && p.review.status) || 'draft' });

export function loadContent() {
  const el = document.getElementById('pu-content');
  if (el) { try { C = { ...C, ...JSON.parse(el.textContent) }; } catch (e) { console.error('Content failed to load', e); } }
  C.weekFiles = C.weekFiles || {};
  if (!C.weekIndex) C.weekIndex = Object.values(C.weeks).map(indexEntry);
  return C;
}
export const content = () => C;

// ---------- loading a year's packs ----------
// A year's packs come as one file, or, for a year with its own order (Grade 9), one file per term plus one
// each for its Extra weeks and Additional units: C.weekFiles[year] is then a list of { file, from, to } (week ranges).
const partsOf = year => { const f = C.weekFiles[year]; return !f ? [] : typeof f === 'string' ? [{ file: f, from: 1, to: 999 }] : f; };
const partFor = (year, week) => partsOf(year).find(p => week >= p.from && week <= p.to) || null;
// Ready for one week (its part has arrived), or with no week given, for the whole year.
export function yearReady(year, week) {
  const parts = partsOf(year);
  if (week !== undefined) { const p = partFor(year, week); return !p || loaded.has(p.file); }
  return parts.every(p => loaded.has(p.file));
}
function loadPart(part) {
  if (loaded.has(part.file)) return Promise.resolve(true);
  if (loading[part.file]) return loading[part.file];
  // The page may already have started this download (see the early script in tools/build.mjs).
  const early = window.__puEarly;
  const res = early && early.file === part.file && !early.used ? (early.used = true, early.res) : fetch(part.file);
  loading[part.file] = res
    .then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(packs => { for (const p of packs) C.weeks[`${p.year}:${p.week}`] = p; loaded.add(part.file); PROBLEM_INDEX = null; return true; })
    .catch(e => { console.warn('Could not load week packs from', part.file, e); return false; })
    .finally(() => { delete loading[part.file]; });
  return loading[part.file];
}
// The part that holds `week`, or with no week, every part of the year.
export function ensureYear(year, week) {
  if (week !== undefined) { const p = partFor(year, week); return p ? loadPart(p) : Promise.resolve(true); }
  return Promise.all(partsOf(year).map(loadPart)).then(r => r.every(Boolean));
}
export const yearLoading = year => partsOf(year).some(p => !!loading[p.file]);
// Week files already fetched. On a first visit they arrive before the offline service worker takes over,
// so they are fetched once more through it to be kept for offline use.
export const loadedFiles = () => [...loaded].concat(templatesLoaded && C.templatesFile ? [C.templatesFile] : []);
// The maths library and fonts loaded before the worker took over are fetched again the same way.
if (typeof navigator !== 'undefined' && navigator.serviceWorker) navigator.serviceWorker.addEventListener('controllerchange', () => {
  const urls = new Set(loadedFiles());
  const k = document.getElementById('pu-katex'); if (k) urls.add(k.getAttribute('src'));
  try { for (const e of performance.getEntriesByType('resource')) if (/\/assets\//.test(e.name)) urls.add(e.name); } catch (e) {}
  for (const f of urls) fetch(f).catch(() => {});
});
export function ensureYears(years) { return Promise.all([...new Set(years.filter(Boolean))].map(y => ensureYear(y))); }

// ---------- template tables and drawings (hosted site only; plan P1) ----------
// Tables that only the template pages read come as one file, and the storyboard's drawings as another, fetched after
// start-up and kept offline by the service worker. Until both arrive, pages that need them wait (see main.js).
let templatesLoaded = false, templatesLoading = null;
export const templatesReady = () => !C.templatesFile || templatesLoaded;
export function ensureTemplates() {
  if (templatesReady()) return Promise.resolve(true);
  if (templatesLoading) return templatesLoading;
  const drawings = !C.sketchesFile || typeof weeklyTopicSketch === 'function' ? null : new Promise((ok, no) => {
    const s = document.createElement('script');
    s.src = C.sketchesFile; s.async = true; s.addEventListener('load', ok);
    s.addEventListener('error', () => { s.remove(); no(new Error('the drawings did not load')); });
    document.head.appendChild(s);
  });
  templatesLoading = Promise.all([fetch(C.templatesFile), drawings])
    .then(([r]) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(t => { for (const [k, v] of Object.entries(t)) window[k] = v; templatesLoaded = true; return true; })
    .catch(e => { console.warn('Could not load the template tables', e); return false; })
    .finally(() => { templatesLoading = null; });
  return templatesLoading;
}

// ---------- packs ----------
const showDrafts = () => store.isReady() ? store.get().settings.showDrafts !== false : true;
const visible = status => status === 'published' || showDrafts();
// The index entry for a week, whether or not its year has loaded.
export const indexed = (year, week) => (C.weekIndex || []).find(e => e.year === year && e.week === week) || null;
export const visibleIndexed = (year, week) => { const e = indexed(year, week); return e && visible(e.status) ? e : null; };
// A main-path week of an ordered year (Grade 9) that has no pack at all yet: still being written, or open.
// A written week hidden because drafts are hidden is not one of these.
export const unwrittenSlot = (year, week) => !!slotOf(year, week) && !indexed(year, week);

// A week pack is shown if it is published, or if it is a draft and the learner's settings allow drafts.
// If the pack exists but its year has not loaded yet, loading starts and the page redraws when it arrives.
export function pack(year, week) {
  if (!yearReady(year, week)) {
    const part = partFor(year, week);
    if (visibleIndexed(year, week) && part && !loading[part.file]) ensureYear(year, week).then(ok => { if (ok && typeof draw === 'function') draw(); });
    return null;
  }
  const p = C.weeks[`${year}:${week}`];
  if (!p) return null;
  return visible((p.review && p.review.status) || 'draft') ? p : null;
}
export const packById = id => Object.values(C.weeks).find(p => p.id === id) || null;
export const hasAnyPack = year => (C.weekIndex || []).some(p => p.year === year);
export function coverage(year) {
  const weeks = pathOf(year).weeks, packs = weeks.map(w => indexed(year, w)).filter(Boolean), open = weeks.filter(w => isOpenWeek(year, w)).length;   // the learner's path, not Extra weeks
  return { total: weeks.length, written: packs.length, open, waiting: weeks.filter(w => isWaiting(year, w)).length, published: packs.filter(p => p.status === 'published').length };
}
// In the order of the learner's path; weeks off it come after.
const place = p => posOf(p.year, p.week) || p.week + 100;
const byYearWeek = (a, b) => a.year === b.year ? place(a) - place(b) : a.year.localeCompare(b.year);
// Full packs that are loaded (all of them in the single-file build).
export const allPacks = () => Object.values(C.weeks).sort(byYearWeek);
// Light index entries for every pack in every year, visible to this learner.
export const packIndex = () => (C.weekIndex || []).filter(e => visible(e.status)).slice().sort(byYearWeek);
export const packYears = () => [...new Set((C.weekIndex || []).map(e => e.year))];

// Every problem across loaded packs, by id, with its pack.
let PROBLEM_INDEX = null;
// A part of a multi-part problem, made to stand on its own (exams, review, the report card): it carries
// the shared question text, figure and table with it.
export const standalonePart = (q, parent) => ({ ...q, prompt: `${parent.prompt}\n\n${q.prompt}`, figure: q.figure || parent.figure, table: q.table || parent.table });
export const flatParts = list => (list || []).flatMap(x => x.type === 'multi' ? x.parts.map(q => standalonePart(q, x)) : [x]);
// Every problem in a week pack, multi-part problems split into parts: practice, exit, unit set and "your turn".
export const packProblems = p => flatParts([...(p.problems || []), ...(p.exit || []), ...((p.unitSet || {}).problems || []), ...(p.workedExamples || []).map(w => w.yourTurn && w.yourTurn.problem).filter(Boolean), ...(p.additional || []).flatMap(a => a.problems || [])]);

export function problemIndex() {
  if (PROBLEM_INDEX) return PROBLEM_INDEX;
  PROBLEM_INDEX = {};
  for (const p of Object.values(C.weeks)) for (const pr of packProblems(p)) PROBLEM_INDEX[pr.id] = { problem: pr, pack: p };
  for (const it of (C.placement && C.placement.items) || []) PROBLEM_INDEX[it.id] = { problem: it, pack: null };
  return PROBLEM_INDEX;
}
export const graphNode = id => ((C.graph && C.graph.nodes) || []).find(n => n.id === id) || null;
