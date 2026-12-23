// v4 learner data: one record per learner profile, kept in IndexedDB (database "pocket-uni"),
// with a localStorage fallback where IndexedDB is unavailable. Loaded once at start-up into memory;
// every change is written back (debounced).
import { migrateV4, emptyV4, V4_VERSION, G9_ORDER } from './migrate.js';

const DB = 'pocket-uni', STORE = 'learners', BLOBS = 'files';
let db = null, data = emptyV4(), profileId = 'main', ready = false, timer = null;
const listeners = [];

function openDb() {
  return new Promise((resolve) => {
    try {
      if (!('indexedDB' in window)) return resolve(null);
      const req = indexedDB.open(DB, 2);
      req.onupgradeneeded = () => {
        const d = req.result;
        if (!d.objectStoreNames.contains(STORE)) d.createObjectStore(STORE);
        if (!d.objectStoreNames.contains(BLOBS)) d.createObjectStore(BLOBS);
      };
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => resolve(null);
      req.onblocked = () => resolve(null);
    } catch (e) { resolve(null); }
  });
}
function idb(store, mode, fn) {
  return new Promise((resolve) => {
    if (!db) return resolve(undefined);
    try {
      const tx = db.transaction(store, mode), s = tx.objectStore(store), req = fn(s);
      req.onsuccess = () => resolve(req.result); req.onerror = () => resolve(undefined);
    } catch (e) { resolve(undefined); }
  });
}
const lsKey = () => 'pu-v4:' + profileId;

export async function initStore(pid) {
  profileId = pid || 'main';
  db = await openDb();
  let raw = db ? await idb(STORE, 'readonly', s => s.get(profileId)) : undefined;
  if (raw === undefined) { try { raw = JSON.parse(localStorage.getItem(lsKey()) || 'null'); } catch (e) { raw = null; } }
  // A copy written while the page was closing wins if it is newer (the database write may have been cut off).
  let pending = null; try { pending = JSON.parse(localStorage.getItem(pendingKey()) || 'null'); } catch (e) { pending = null; }
  if (pending && typeof pending === 'object' && (pending.updatedAt || 0) > ((raw && raw.updatedAt) || 0)) raw = pending;
  if (raw && typeof raw === 'object' && (raw.schemaVersion || 0) < V4_VERSION) {
    await keepSafetyCopy('v4-data', { fromVersion: raw.schemaVersion || 0, data: raw });
  }
  // Grade 9's new week order moves records keyed by week (see migrate.js); keep the data as it was first.
  const from = raw && typeof raw === 'object' ? Number(raw.g9Order) || 1 : G9_ORDER, reordered = from < G9_ORDER;
  // (Data from before v4 already has its own copy, the same data, so no second one.)
  if (reordered && (raw.schemaVersion || 0) >= V4_VERSION) await keepSafetyCopy(from > 1 ? 'pre-reorder-v4-' + from : 'pre-reorder-v4', { fromVersion: raw.schemaVersion || 0, data: raw });
  data = migrateV4(raw);
  if (reordered) await flush();
  ready = true;
  if (pending) { await flush(); try { localStorage.removeItem(pendingKey()); } catch (e) { /* ignore */ } }
  try { if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {}); } catch (e) { /* ignore */ }
  listeners.forEach(f => f());
  return data;
}
export const onReady = f => { if (ready) f(); else listeners.push(f); };
export const isReady = () => ready;
export const get = () => data;
export const usingIndexedDb = () => !!db;

export function save() {
  if (data) data.updatedAt = Date.now();
  clearTimeout(timer);
  timer = setTimeout(flush, 250);
}
export async function flush() {
  clearTimeout(timer); timer = null;
  const copy = JSON.parse(JSON.stringify(data));
  if (db) { await idb(STORE, 'readwrite', s => s.put(copy, profileId)); }
  else { try { localStorage.setItem(lsKey(), JSON.stringify(copy)); } catch (e) { console.warn('Could not save learner data', e); } }
}
export function update(fn) { fn(data); save(); return data; }

export function exportData() { return JSON.parse(JSON.stringify(data)); }
export function importData(obj) { data = migrateV4(obj); return flush(); }
// Clears answers and records. The settings stay, and so do the learner's board and the order a parent chose for it.
export function resetData() {
  const { settings, course } = data;
  data = emptyV4(); data.settings = { ...data.settings, ...settings };
  for (const [y, c] of Object.entries(course || {})) if (c && c.orders) data.course[y] = { orders: c.orders };
  return flush();
}
export async function deleteProfileData(pid) {
  if (db) await idb(STORE, 'readwrite', s => s.delete(pid));
  try { localStorage.removeItem('pu-v4:' + pid); } catch (e) { /* ignore */ }
  for (const kind of SAFETY_KINDS) {
    if (db) await idb(BLOBS, 'readwrite', s => s.delete(pid + ':premigrate:' + kind));
    try { localStorage.removeItem('pu-premigrate:' + pid + ':' + kind); } catch (e) { /* ignore */ }
  }
}

// Safety copies: before a save is migrated to a newer format, the untouched old save is kept,
// so an upgrade can never lose progress. Only the first copy of each kind is kept.
export const SAFETY_KINDS = ['v3.6-save', 'v4-data', 'pre-reorder', 'pre-reorder-v4', 'pre-reorder-2', 'pre-reorder-v4-2'];
export async function keepSafetyCopy(kind, copy) {
  const rec = { kind, at: new Date().toISOString(), ...copy };
  if (db) {
    const key = profileId + ':premigrate:' + kind;
    if (await idb(BLOBS, 'readonly', s => s.get(key))) return false;
    await idb(BLOBS, 'readwrite', s => s.put(rec, key));
    return true;
  }
  try {
    const k = 'pu-premigrate:' + profileId + ':' + kind;
    if (localStorage.getItem(k)) return false;
    localStorage.setItem(k, JSON.stringify(rec)); return true;
  } catch (e) { return false; }
}
export async function getSafetyCopies() {
  const out = [];
  for (const kind of SAFETY_KINDS) {
    let rec;
    if (db) rec = await idb(BLOBS, 'readonly', s => s.get(profileId + ':premigrate:' + kind));
    else { try { rec = JSON.parse(localStorage.getItem('pu-premigrate:' + profileId + ':' + kind) || 'null'); } catch (e) { rec = null; } }
    if (rec) out.push(rec);
  }
  return out;
}

// Files attached to thesis milestones (kept in IndexedDB only).
export async function putFile(key, blob) { if (!db) return false; await idb(BLOBS, 'readwrite', s => s.put(blob, profileId + ':' + key)); return true; }
export async function getFile(key) { return db ? idb(BLOBS, 'readonly', s => s.get(profileId + ':' + key)) : undefined; }
export async function deleteFile(key) { if (db) await idb(BLOBS, 'readwrite', s => s.delete(profileId + ':' + key)); }

const pendingKey = () => 'pu-v4-pending:' + profileId;
// When the page is closed or hidden with a save still waiting, write it at once: a quick synchronous copy
// plus the normal database write.
function flushNow() { if (!timer || !data) return; try { localStorage.setItem(pendingKey(), JSON.stringify(data)); } catch (e) { /* too large or blocked */ } flush(); }
window.addEventListener('pagehide', flushNow);
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') flushNow(); });
