// Save-format versions and migrations. Pure functions, unit-tested.
// Legacy (v3.6) per-learner save, key 'pu-academy-v2[:id]':
//   { year, week, day, start, done, notes, ratings, attendance, skip, quiz, lab }  (no schemaVersion => 2)
// v3 adds schemaVersion: 3 to that object (written by persist()).
// v4 learner data lives in IndexedDB (see store.js) with schemaVersion 4.

export const LEGACY_VERSION = 3;
export const V4_VERSION = 4;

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
    puzzles: {}, judges: {}, worked: {}, recalls: {}, tutor: { sessions: [], daily: {} }, problemSets: {}, settings: { showDrafts: true, parentOverride: false }, lastBackup: null, createdAt: Date.now()
  };
}

export function migrateV4(obj) {
  const base = emptyV4();
  if (!obj || typeof obj !== 'object') return base;
  const o = { ...base, ...obj };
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
