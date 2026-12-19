// Save-format versions and migrations. Pure functions, unit-tested.
// Legacy (v3.6) per-learner save, key 'pu-academy-v2[:id]':
//   { year, week, day, start, done, notes, ratings, attendance, skip, quiz, lab }  (no schemaVersion => 2)
// v3 adds schemaVersion: 3 to that object (written by persist()).
// v4 learner data lives in IndexedDB (see store.js) with schemaVersion 4.

import { map as G9_OLD_TO_NEW } from '../../../content/years/g9-order.json';   // only the map is bundled

export const LEGACY_VERSION = 3;
export const V4_VERSION = 4;

// ---------- Grade 9's new week order (19 December 2026) ----------
// Saves written before then use the old week numbers. Every record keyed by a Grade 9 week ("g9:5:2",
// "g9:5", "g9:5:class") moves to that week's new slot, or to 100 + its old number for a week that left the
// main path (an Extra week). A save is stamped with g9Order so this happens once.
export const G9_ORDER = 2;
const G9_MAP = Object.fromEntries(Object.entries(G9_OLD_TO_NEW).map(([k, v]) => [Number(k), v]));
export const newG9Week = w => G9_MAP[w] || w;
const G9_KEY = /^g9:(\d+)(:.*)?$/;
const moveKey = k => { const m = G9_KEY.exec(k); return m ? `g9:${newG9Week(Number(m[1]))}${m[2] || ''}` : k; };
const isObj = x => x && typeof x === 'object' && !Array.isArray(x);
export function reorderKeys(obj) {
  if (!isObj(obj)) return obj;
  const out = {};
  for (const [k, v] of Object.entries(obj)) out[moveKey(k)] = v;   // the map is one-to-one, so nothing collides
  return out;
}
// A legacy save, the legacy block of a sync file, or a backup file. Changes it in place and returns it.
export function reorderLegacy(s) {
  if (!isObj(s) || s.g9Order === G9_ORDER) return s;
  for (const k of ['done', 'notes', 'ratings', 'attendance', 'quiz', 'lab']) if (isObj(s[k])) s[k] = reorderKeys(s[k]);
  if (s.year === 'g9' && Number.isFinite(Number(s.week))) s.week = newG9Week(Number(s.week));
  s.g9Order = G9_ORDER;
  return s;
}
// The v4 data: Day 3 predictions are keyed by week; problem-set records carry their week.
export function reorderV4(d) {
  if (!isObj(d) || d.g9Order === G9_ORDER) return d;
  if (Array.isArray(d.predictions)) d.predictions = d.predictions.map(x => isObj(x) && typeof x.key === 'string' ? { ...x, key: moveKey(x.key) } : x);
  if (isObj(d.problemSets)) d.problemSets = Object.fromEntries(Object.entries(d.problemSets).map(([k, r]) => [k, isObj(r) && r.year === 'g9' && Number.isFinite(r.week) ? { ...r, week: newG9Week(r.week) } : r]));
  d.g9Order = G9_ORDER;
  return d;
}

export function migrateLegacySave(obj) {
  const o = obj && typeof obj === 'object' ? { ...obj } : {};
  const from = o.schemaVersion || 2;
  if (from < 3) {
    o.done = o.done && typeof o.done === 'object' ? o.done : {};
    o.notes = o.notes && typeof o.notes === 'object' ? o.notes : {};
    o.ratings = o.ratings && typeof o.ratings === 'object' ? o.ratings : {};
    o.attendance = o.attendance && typeof o.attendance === 'object' ? o.attendance : {};
    o.quiz = o.quiz && typeof o.quiz === 'object' ? o.quiz : {};
    o.lab = o.lab && typeof o.lab === 'object' ? o.lab : {};
    o.schemaVersion = 3;
  }
  return o;
}

export function emptyV4() {
  return {
    schemaVersion: V4_VERSION, attempts: [], predictions: [], reviewQueue: {}, hooks: {}, misconceptionVotes: {},
    exams: {}, placement: null, notebook: { datasets: {} }, research: {}, electives: {}, thesis: {},
    puzzles: {}, judges: {}, worked: {}, recalls: {}, tutor: { sessions: [], daily: {} }, problemSets: {}, settings: { showDrafts: true, parentOverride: false }, lastBackup: null, createdAt: Date.now(),
    g9Order: G9_ORDER
  };
}

export function migrateV4(obj) {
  const base = emptyV4();
  if (!obj || typeof obj !== 'object') return base;
  const o = { ...base, ...obj };
  if (obj.g9Order !== G9_ORDER) { delete o.g9Order; reorderV4(o); }
  o.settings = { ...base.settings, ...(obj.settings || {}) };
  o.notebook = { ...base.notebook, ...(obj.notebook || {}) };
  if (!Array.isArray(o.attempts)) o.attempts = [];
  if (!Array.isArray(o.predictions)) o.predictions = [];
  o.schemaVersion = V4_VERSION;
  return o;
}

// Backups: v2 (v3.6 export) and v3 (v4 export with a "v4" block) are both accepted.
export function validateBackup(data, yearIds) {
  if (!data || data.app !== 'Physics Universe Academy') return 'Not a Physics Universe Academy backup';
  if (![2, 3].includes(data.version)) return 'Unsupported backup version ' + data.version;
  if (!yearIds.includes(data.year)) return 'Backup has an unknown school year';
  for (const k of ['done', 'notes', 'ratings']) if (typeof data[k] !== 'object' || data[k] === null) return 'Backup is missing ' + k;
  return null;
}
