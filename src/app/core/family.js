// Family settings that belong to this device, not to one learner: the parent PIN, the AI tutor's API key
// and limits, and the Google Drive sync connection. Kept apart from learner data, so they never appear in
// backups, exports or synced files.
const KEY = 'pu-family-v1';
const UNLOCK_MS = 10 * 60000;
let cache = null;
let unlockedUntil = 0;

export function get() {
  if (!cache) { try { cache = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { cache = {}; } }
  return cache;
}
export function set(patch) {
  cache = { ...get(), ...patch };
  try { localStorage.setItem(KEY, JSON.stringify(cache)); } catch (e) { /* storage full or blocked */ }
  return cache;
}
export function setPart(part, patch) { return set({ [part]: { ...(get()[part] || {}), ...patch } }); }
export function clearPart(part) { const c = { ...get() }; delete c[part]; cache = null; try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) { /* ignore */ } }

// Parent PIN: a soft lock so a child does not wander into the tutor key or the parent view.
async function hash(pin, salt) {
  const text = salt + ':' + pin;
  if (window.crypto && crypto.subtle) {
    const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
    return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
  }
  let h = 0; for (const ch of text) h = (h * 31 + ch.charCodeAt(0)) | 0; return 'x' + h;
}
export const hasPin = () => !!get().pinHash;
export const isUnlocked = () => Date.now() < unlockedUntil;
export function lock() { unlockedUntil = 0; }
export const validPin = pin => /^\d{4,8}$/.test(String(pin || ''));
export async function setPin(pin) {
  if (!validPin(pin)) return false;
  const salt = Math.random().toString(36).slice(2, 10);
  set({ pinSalt: salt, pinHash: await hash(pin, salt) });
  unlockedUntil = Date.now() + UNLOCK_MS;
  return true;
}
export async function unlock(pin) {
  const f = get();
  if (!f.pinHash) return false;
  if (await hash(String(pin || ''), f.pinSalt) !== f.pinHash) return false;
  unlockedUntil = Date.now() + UNLOCK_MS;
  return true;
}
// Forgotten PIN: remove the PIN together with the tutor key, so nothing protected is exposed.
export function resetPinAndTutor() { const c = { ...get() }; delete c.pinHash; delete c.pinSalt; delete c.tutor; cache = null; try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) { /* ignore */ } unlockedUntil = 0; }
