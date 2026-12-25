// Merging one learner's progress from two devices (Google Drive sync). Pure functions, unit-tested.
// Rule of thumb: anything that only grows (completed days, attempts, predictions, tutor chats) is combined;
// anything that is edited (notes, settings, current position) takes the value from the more recently changed copy.
// A sync document: { format: 'pocket-uni-sync', version: 1, profile: {id, name}, updatedAt, legacy: {...}, v4: {...} }
import { mergeStudy } from './study.js';
import { reorderLegacy, reorderV4, G9_ORDER } from '../core/migrate.js';

const isObj = x => x && typeof x === 'object' && !Array.isArray(x);
const clone = x => JSON.parse(JSON.stringify(x === undefined ? null : x));

// Per-key merge for maps: keys from both; on a clash the newer copy wins.
export function mergeMap(older, newer) {
  return { ...(isObj(older) ? clone(older) : {}), ...(isObj(newer) ? clone(newer) : {}) };
}
// Per-key merge where "true" (done) on either side wins.
export function mergeFlags(a, b) {
  const out = mergeMap(a, b);
  for (const src of [a, b]) if (isObj(src)) for (const [k, v] of Object.entries(src)) if (v) out[k] = v;
  return out;
}
// Arrays of events: union by id (or a derived key); for the same event keep the more complete record.
export function mergeEvents(a, b, keyOf = e => e.id, rank = e => Math.max(e.resolvedAt || 0, e.at || 0, (e.tries || 0))) {
  const m = new Map();
  for (const e of [...(Array.isArray(a) ? a : []), ...(Array.isArray(b) ? b : [])]) {
    if (!e || typeof e !== 'object') continue;
    const k = keyOf(e);
    if (k === undefined || k === null) continue;
    const prev = m.get(k);
    if (!prev || rank(e) > rank(prev) || (rank(e) === rank(prev) && Object.keys(e).length > Object.keys(prev).length)) m.set(k, clone(e));
  }
  return [...m.values()].sort((x, y) => (x.at || 0) - (y.at || 0));
}

const LEGACY_SCALARS = ['year', 'week', 'day', 'start', 'skip'];
export function mergeLegacy(local, remote, localIsNewer) {
  const [older, newer] = localIsNewer ? [remote || {}, local || {}] : [local || {}, remote || {}];
  const out = {};
  for (const k of LEGACY_SCALARS) out[k] = newer[k] !== undefined ? newer[k] : older[k];
  out.g9Order = G9_ORDER;
  out.done = mergeFlags(older.done, newer.done);
  out.attendance = mergeFlags(older.attendance, newer.attendance);
  if (older.places || newer.places) out.places = mergeMap(older.places, newer.places);   // where the learner is in each subject
  for (const k of ['notes', 'ratings', 'quiz', 'lab']) {
    out[k] = mergeMap(older[k], newer[k]);
    // An empty note on the newer side does not wipe a written one.
    if (k === 'notes' && isObj(older.notes)) for (const [nk, nv] of Object.entries(older.notes)) if (nv && !out.notes[nk]) out.notes[nk] = nv;
  }
  return out;
}

export function mergeTutor(a, b) {
  const sa = (a && a.sessions) || [], sb = (b && b.sessions) || [];
  const sessions = mergeEvents(sa, sb, s => s.id, s => (s.messages || []).length).sort((x, y) => (x.startedAt || 0) - (y.startedAt || 0));
  const daily = {};
  for (const src of [a && a.daily, b && b.daily]) if (isObj(src)) for (const [d, n] of Object.entries(src)) daily[d] = Math.max(daily[d] || 0, n || 0);
  return { sessions, daily };
}

// A path a parent rearranged is one piece: for each board, the order saved last wins.
function mergeOrders(a, b) {
  const out = {};
  for (const k of new Set([...Object.keys(a || {}), ...Object.keys(b || {})])) { const x = (a || {})[k], y = (b || {})[k]; out[k] = clone(!x ? y : !y ? x : (y.at || 0) >= (x.at || 0) ? y : x); }
  return out;
}
// Where a learner is in each year: unit tests and skipped weeks from both copies; the starting week chosen last.
export function mergeCourse(older, newer) {
  const out = {};
  for (const y of new Set([...Object.keys(older || {}), ...Object.keys(newer || {})])) {
    const a = (older || {})[y] || {}, b = (newer || {})[y] || {}, late = (b.startAt || 0) >= (a.startAt || 0) ? b : a;
    out[y] = { ...clone(a), ...clone(b), skipped: mergeMap(a.skipped, b.skipped), tests: mergeMap(a.tests, b.tests), seen: mergeMap(a.seen, b.seen), ...(a.orders || b.orders ? { orders: mergeOrders(a.orders, b.orders) } : {}) };
    for (const [k, t] of Object.entries(a.tests || {})) { const u = out[y].tests[k]; if (t.passedAt && !(u.passedAt && u.passedAt <= t.passedAt)) out[y].tests[k] = clone(t); }
    if (late.start) { out[y].start = late.start; out[y].startAt = late.startAt; out[y].known = clone(late.known || []); out[y].knownWeeks = clone(late.knownWeeks || []); }
  }
  return out;
}
// A capstone is edited as a whole, so the copy changed last wins; finishing it on either device counts.
export function mergeCapstone(older, newer) {
  const out = {};
  for (const y of new Set([...Object.keys(older || {}), ...Object.keys(newer || {})])) {
    const a = (older || {})[y], b = (newer || {})[y], pick = !a ? b : !b ? a : (b.at || 0) >= (a.at || 0) ? b : a;
    out[y] = { ...clone(pick), ...((a || {}).doneAt || (b || {}).doneAt ? { doneAt: Math.min((a || {}).doneAt || Infinity, (b || {}).doneAt || Infinity) } : {}) };
  }
  return out;
}

const V4_EVENTS = {
  attempts: [e => e.id],
  predictions: [e => e.key ? e.key + '@' + e.at : e.at]
};
export function mergeV4(local, remote, localIsNewer) {
  const [older, newer] = localIsNewer ? [remote || {}, local || {}] : [local || {}, remote || {}];
  const out = {};
  const keys = new Set([...Object.keys(older), ...Object.keys(newer)]);
  for (const k of keys) {
    const o = older[k], n = newer[k];
    if (V4_EVENTS[k]) out[k] = mergeEvents(o, n, V4_EVENTS[k][0]);
    else if (k === 'tutor') out[k] = mergeTutor(o, n);
    else if (k === 'notebook') out[k] = { ...mergeMap(o, n), datasets: mergeMap(o && o.datasets, n && n.datasets) };
    else if (k === 'reviewQueue' || k === 'exams' || k === 'thesis' || k === 'research' || k === 'puzzles' || k === 'judges' || k === 'worked' || k === 'recalls' || k === 'hooks' || k === 'misconceptionVotes' || k === 'electives' || k === 'problemSets') out[k] = mergeMap(o, n);
    else if (k === 'study') out[k] = mergeStudy(o, n);
    else if (k === 'course') out[k] = mergeCourse(o, n);
    else if (k === 'capstone') out[k] = mergeCapstone(o, n);
    else if (k === 'settings') out[k] = mergeMap(o, n);
    else if (k === 'lastBackup' || k === 'updatedAt') out[k] = Math.max(o || 0, n || 0) || null;
    else if (k === 'createdAt') out[k] = Math.min(o || Infinity, n || Infinity) === Infinity ? Date.now() : Math.min(o || Infinity, n || Infinity);
    else out[k] = n !== undefined ? clone(n) : clone(o);
  }
  return out;
}

const inOrder = d => ({ ...d, legacy: d.legacy ? reorderLegacy(clone(d.legacy)) : d.legacy, v4: d.v4 ? reorderV4(clone(d.v4)) : d.v4 });
export function mergeDocs(local, remote) {
  if (!remote) return clone(local);
  if (!local) return clone(remote);
  const localIsNewer = (local.updatedAt || 0) >= (remote.updatedAt || 0);
  // A copy written before Grade 9's new week order is moved to it first, so the same week matches up.
  local = inOrder(local); remote = inOrder(remote);
  return {
    format: 'pocket-uni-sync', version: 1,
    profile: (localIsNewer ? local : remote).profile || local.profile || remote.profile,
    updatedAt: Math.max(local.updatedAt || 0, remote.updatedAt || 0),
    legacy: mergeLegacy(local.legacy, remote.legacy, localIsNewer),
    v4: mergeV4(local.v4, remote.v4, localIsNewer)
  };
}

// True when merging changed nothing relative to the given copy (so no upload or reload is needed).
const stable = x => Array.isArray(x) ? '[' + x.map(stable).join(',') + ']' : isObj(x) ? '{' + Object.keys(x).sort().map(k => JSON.stringify(k) + ':' + stable(x[k])).join(',') + '}' : JSON.stringify(x === undefined ? null : x);
export const sameContent = (a, b) => stable(strip(a)) === stable(strip(b));
function strip(d) { if (!d) return d; const c = clone(d); delete c.updatedAt; if (c.v4) delete c.v4.updatedAt; return c; }
