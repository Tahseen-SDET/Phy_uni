// Save-format versions and migrations. Pure functions, unit-tested.
// Legacy (v3.6) per-learner save, key 'pu-academy-v2[:id]':
//   { year, week, day, start, done, notes, ratings, attendance, skip, quiz, lab }  (no schemaVersion => 2)
// v3 adds schemaVersion: 3 to that object (written by persist()).
// v4 learner data lives in IndexedDB (see store.js) with schemaVersion 4.

import { steps as G9_STEPS } from '../../../content/years/g9-order.json';   // only the steps are bundled

export const LEGACY_VERSION = 3;
export const V4_VERSION = 4;

// ---------- Grade 9's week order ----------
// Saves written in an earlier order use its week numbers. Every record keyed by a Grade 9 week ("g9:5:2", "g9:5",
// "g9:5:class") moves through each later step of content/years/g9-order.json in turn: order 2 (19 December 2026)
// put the old weeks into the CBSE order, sending weeks that left the main path to 100 + their old number (Extra
// weeks); order 3 (the same night) moved A3 after C6. A save is stamped with g9Order, the order it is written in,
// so each step happens once. No stamp means order 1.
const STEPS = G9_STEPS.map(s => ({ order: s.order, map: Object.fromEntries(Object.entries(s.map).map(([k, v]) => [Number(k), v])) }));
export const G9_ORDER = STEPS[STEPS.length - 1].order;
export const newG9Week = (w, from = 1) => STEPS.filter(s => s.order > from).reduce((x, s) => s.map[x] || x, w);
const G9_KEY = /^g9:(\d+)(:.*)?$/;
const moveKey = (k, from) => { const m = G9_KEY.exec(k); return m ? `g9:${newG9Week(Number(m[1]), from)}${m[2] || ''}` : k; };
const orderOf = s => Number(s.g9Order) || 1;
const isObj = x => x && typeof x === 'object' && !Array.isArray(x);
export function reorderKeys(obj, from = 1) {
  if (!isObj(obj)) return obj;
  const out = {};
  for (const [k, v] of Object.entries(obj)) out[moveKey(k, from)] = v;   // each step is one-to-one, so nothing collides
  return out;
}
// A legacy save, the legacy block of a sync file, or a backup file. Changes it in place and returns it.
export function reorderLegacy(s) {
  if (!isObj(s) || orderOf(s) >= G9_ORDER) return s;
  const from = orderOf(s);
  for (const k of ['done', 'notes', 'ratings', 'attendance', 'quiz', 'lab']) if (isObj(s[k])) s[k] = reorderKeys(s[k], from);
  if (isObj(s.places) && isObj(s.places.g9) && Number.isFinite(Number(s.places.g9.week))) s.places.g9.week = newG9Week(Number(s.places.g9.week), from);
  if (s.year === 'g9' && Number.isFinite(Number(s.week))) s.week = newG9Week(Number(s.week), from);
  s.g9Order = G9_ORDER;
  return s;
}
// The v4 data: Day 3 predictions are keyed by week; problem-set records carry their week.
export function reorderV4(d) {
  if (!isObj(d) || orderOf(d) >= G9_ORDER) return d;
  const from = orderOf(d);
  if (Array.isArray(d.predictions)) d.predictions = d.predictions.map(x => isObj(x) && typeof x.key === 'string' ? { ...x, key: moveKey(x.key, from) } : x);
  if (isObj(d.study) && isObj(d.study.finished)) d.study.finished = reorderKeys(d.study.finished, from);
  if (isObj(d.course) && isObj(d.course.g9)) {
    const c = d.course.g9;
    if (c.start) c.start = newG9Week(c.start, from);
    if (isObj(c.skipped)) c.skipped = Object.fromEntries(Object.entries(c.skipped).map(([w, at]) => [newG9Week(Number(w), from), at]));
  }
  if (isObj(d.problemSets)) d.problemSets = Object.fromEntries(Object.entries(d.problemSets).map(([k, r]) => [k, isObj(r) && r.year === 'g9' && Number.isFinite(r.week) ? { ...r, week: newG9Week(r.week, from) } : r]));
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
    puzzles: {}, judges: {}, worked: {}, recalls: {}, tutor: { sessions: [], daily: {} }, problemSets: {},
    // Phase 6: minutes, finished classes and badges (engine/study.js); each year's starting week, unit tests and
    // skipped weeks (features/course.js); the capstone; and the day's review questions.
    study: { log: {}, finished: {}, badges: {} }, course: {}, capstone: {}, daily: null, settings: { showDrafts: true, parentOverride: false }, lastBackup: null, createdAt: Date.now(),
    g9Order: G9_ORDER
  };
}

export function migrateV4(obj) {
  const base = emptyV4();
  if (!obj || typeof obj !== 'object') return base;
  const o = { ...base, ...obj };
  if (orderOf(obj) < G9_ORDER) { o.g9Order = obj.g9Order; reorderV4(o); }
  o.settings = { ...base.settings, ...(obj.settings || {}) };
  o.notebook = { ...base.notebook, ...(obj.notebook || {}) };
  if (!Array.isArray(o.attempts)) o.attempts = [];
  if (!Array.isArray(o.predictions)) o.predictions = [];
  o.study = { ...base.study, ...(isObj(obj.study) ? obj.study : {}) };
  for (const k of ['course', 'capstone']) if (!isObj(o[k])) o[k] = {};
  o.schemaVersion = V4_VERSION;
  return o;
}

// The app's names, oldest first. Backups go on saying the first one, so that every version of the app can read them.
export const APPS = ['Physics Universe Academy', 'Pocket Uni', 'LampLite'];
// Backups: v2 (v3.6 export) and v3 (v4 export with a "v4" block) are both accepted.
export function validateBackup(data, yearIds) {
  if (!data || !APPS.includes(data.app)) return 'Not a LampLite backup';
  if (![2, 3].includes(data.version)) return 'Unsupported backup version ' + data.version;
  if (!yearIds.includes(data.year)) return 'Backup has an unknown school year';
  for (const k of ['done', 'notes', 'ratings']) if (typeof data[k] !== 'object' || data[k] === null) return 'Backup is missing ' + k;
  return null;
}

// What a backup may put back: only records of years, weeks and days that exist, of the right kind and size. A week is
// 1 to 36 on the main path, or 101 up off it: lessons for higher classes (101), optional ones (201) and open weeks (301).
const isWeek = w => /^\d{1,3}$/.test(w) && ((w >= 1 && w <= 36) || (w >= 101 && w <= 336));
export function cleanBackup(data, yearIds, start) {
  const years = new Set(yearIds), num = v => Number(v) || 1, day = v => Math.max(1, Math.min(5, num(v)));
  const forWeek = k => { const [y, w, ...rest] = k.split(':'); return !rest.length && years.has(y) && isWeek(w); };
  const forDay = k => { const [y, w, d, ...rest] = k.split(':'); return !rest.length && years.has(y) && isWeek(w) && /^[1-5]$/.test(d); };
  const pick = (o, ok, to = v => v) => Object.fromEntries(Object.entries(isObj(o) ? o : {}).filter(([k, v]) => ok(k, v)).map(([k, v]) => [k, to(v)]));
  const week = w => isWeek(String(w)) ? Number(w) : Math.max(1, Math.min(36, num(w)));
  return {
    year: data.year, week: week(data.week), day: day(data.day), start: /^\d{4}-\d{2}-\d{2}$/.test(data.start) ? data.start : start,
    done: pick(data.done, forDay, v => !!v),
    notes: pick(data.notes, (k, v) => typeof v === 'string' && v.length < 10000),
    ratings: pick(data.ratings, (k, v) => ['retry', 'growing', 'confident'].includes(v)),
    attendance: Object.fromEntries(Object.entries(pick(data.attendance, (k, v) => k.length < 40 && ['boolean', 'number', 'string'].includes(typeof v))).slice(0, 5000)),
    places: pick(data.places, (y, p) => years.has(y) && isObj(p), p => ({ week: week(p.week), day: day(p.day) })),
    skip: typeof data.skip === 'string' ? data.skip.slice(0, 500) : '',
    quiz: pick(data.quiz, (k, v) => forWeek(k) && v && Number.isFinite(v.score) && Number.isFinite(v.total)),
    lab: pick(data.lab, (k, v) => forWeek(k) && Array.isArray(v), v => v.filter(r => r && Number.isFinite(r.v) && ['up', 'down', 'same'].includes(r.o)).slice(0, 10))
  };
}
