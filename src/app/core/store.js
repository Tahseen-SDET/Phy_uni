// v4 learner data: one record per learner profile, kept in IndexedDB (database "pocket-uni"),
// with a localStorage fallback where IndexedDB is unavailable. Loaded once at start-up into memory;
// every change is written back (debounced).
import { migrateV4, emptyV4 } from './migrate.js';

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
  data = migrateV4(raw);
  ready = true;
  try { if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {}); } catch (e) { /* ignore */ }
  listeners.forEach(f => f());
  return data;
}
export const onReady = f => { if (ready) f(); else listeners.push(f); };
export const isReady = () => ready;
export const get = () => data;
export const usingIndexedDb = () => !!db;

export function save() {
  clearTimeout(timer);
  timer = setTimeout(flush, 250);
}
export async function flush() {
  clearTimeout(timer);
  const copy = JSON.parse(JSON.stringify(data));
  if (db) { await idb(STORE, 'readwrite', s => s.put(copy, profileId)); }
  else { try { localStorage.setItem(lsKey(), JSON.stringify(copy)); } catch (e) { console.warn('Could not save learner data', e); } }
}
export function update(fn) { fn(data); save(); return data; }

export function exportData() { return JSON.parse(JSON.stringify(data)); }
export function importData(obj) { data = migrateV4(obj); return flush(); }
export function resetData() { data = emptyV4(); return flush(); }
export async function deleteProfileData(pid) {
  if (db) await idb(STORE, 'readwrite', s => s.delete(pid));
  try { localStorage.removeItem('pu-v4:' + pid); } catch (e) { /* ignore */ }
}

// Files attached to thesis milestones (kept in IndexedDB only).
export async function putFile(key, blob) { if (!db) return false; await idb(BLOBS, 'readwrite', s => s.put(blob, profileId + ':' + key)); return true; }
export async function getFile(key) { return db ? idb(BLOBS, 'readonly', s => s.get(profileId + ':' + key)) : undefined; }
export async function deleteFile(key) { if (db) await idb(BLOBS, 'readwrite', s => s.delete(profileId + ':' + key)); }

window.addEventListener('pagehide', () => { if (timer) flush(); });
