// Google Drive sync (plan 4.5, family version). Each learner's progress is kept in a private file in the
// family's own Google Drive (the hidden app-data folder that only LampLite can see). Every device signed in
// to the same Google account stays in step, and a parent can view any learner's progress read-only.
// No server: the browser talks to Google directly with a short-lived token.
import { esc, rich, toast, pct } from '../core/dom.js';
import * as store from '../core/store.js';
import { yearInfo, yearName } from '../core/subjects.js';
import { weekSummary } from '../engine/parent.js';
import { hoursText } from '../engine/study.js';
import { graphName } from './atlasMap.js';
import { talkFor } from './parents.js';
import { G9_ORDER } from '../core/migrate.js';
import * as family from '../core/family.js';
import { content, ensureYear } from '../core/content.js';
import { placeOn, weekRef } from '../core/yearplan.js';
import { mergeDocs, sameContent } from '../engine/syncmerge.js';

export const GIS_URL = 'https://accounts.google.com/gsi/client';
export const SCOPE = 'https://www.googleapis.com/auth/drive.appdata';
const DRIVE = 'https://www.googleapis.com/drive/v3';
const UPLOAD = 'https://www.googleapis.com/upload/drive/v3';
const AUTO_MS = 5 * 60000;
const TOKEN_KEY = 'pu-gtoken';

export const syncSettings = () => ({ clientId: '', connected: false, lastSyncAt: 0, files: {}, ...(family.get().sync || {}) });
export const clientId = () => syncSettings().clientId || ((content().config || {}).googleClientId) || '';
export const supported = () => location.protocol === 'https:' || ['localhost', '127.0.0.1'].includes(location.hostname);
const fileName = pid => `learner-${pid}.json`;

// ---------- token ----------
let token = null;
try { const t = JSON.parse(sessionStorage.getItem(TOKEN_KEY) || 'null'); if (t && t.exp > Date.now() + 60000) token = t; } catch (e) { /* no session storage */ }
export const hasToken = () => !!(token && token.exp > Date.now() + 30000);
function keepToken(t) { token = t; try { if (t) sessionStorage.setItem(TOKEN_KEY, JSON.stringify(t)); else sessionStorage.removeItem(TOKEN_KEY); } catch (e) { /* ignore */ } }

function loadGis() {
  if (window.google && google.accounts && google.accounts.oauth2) return Promise.resolve();
  return new Promise((res, rej) => {
    const s = document.createElement('script'); s.src = GIS_URL; s.async = true;
    s.onload = () => res(); s.onerror = () => rej(Object.assign(new Error('Could not load Google sign-in'), { kind: 'network' }));
    document.head.appendChild(s);
  });
}
// Must be called from a tap or click (browsers block the Google pop-up otherwise).
export async function signIn() {
  if (!supported()) throw Object.assign(new Error('Sync works in the installed web app, not in a downloaded file.'), { kind: 'origin' });
  if (!clientId()) throw Object.assign(new Error('No Google client ID set'), { kind: 'setup' });
  await loadGis();
  return new Promise((resolve, reject) => {
    const client = google.accounts.oauth2.initTokenClient({
      client_id: clientId(), scope: SCOPE,
      callback: r => {
        if (!r || r.error || !r.access_token) { reject(Object.assign(new Error((r && r.error) || 'Sign-in failed'), { kind: 'auth' })); return; }
        if (google.accounts.oauth2.hasGrantedAllScopes && !google.accounts.oauth2.hasGrantedAllScopes(r, SCOPE)) { reject(Object.assign(new Error('Drive access was not allowed'), { kind: 'scope' })); return; }
        keepToken({ access_token: r.access_token, exp: Date.now() + (Number(r.expires_in) || 3600) * 1000 });
        family.setPart('sync', { connected: true });
        resolve();
      },
      error_callback: e => reject(Object.assign(new Error((e && e.type) || 'Sign-in closed'), { kind: 'closed' }))
    });
    client.requestAccessToken({ prompt: syncSettings().connected ? '' : 'consent' });
  });
}
export function disconnect() {
  try { if (token && window.google && google.accounts && google.accounts.oauth2) google.accounts.oauth2.revoke(token.access_token, () => {}); } catch (e) { /* ignore */ }
  keepToken(null);
  family.setPart('sync', { connected: false, files: {} });
}

// ---------- Drive REST ----------
async function drive(url, opts = {}) {
  if (!hasToken()) throw Object.assign(new Error('Not signed in'), { kind: 'auth' });
  let r;
  try { r = await fetch(url, { ...opts, headers: { Authorization: 'Bearer ' + token.access_token, ...(opts.headers || {}) } }); }
  catch (e) { throw Object.assign(new Error('Offline'), { kind: 'network' }); }
  if (r.status === 401) { keepToken(null); throw Object.assign(new Error('Google sign-in expired'), { kind: 'auth' }); }
  if (!r.ok) throw Object.assign(new Error('Google Drive error ' + r.status), { kind: 'drive' });
  return r;
}
export async function listFiles() {
  const r = await drive(`${DRIVE}/files?spaces=appDataFolder&pageSize=100&fields=${encodeURIComponent('files(id,name,modifiedTime,appProperties)')}`);
  return ((await r.json()).files || []).filter(f => /^learner-.+\.json$/.test(f.name));
}
async function findFile(name) {
  const q = encodeURIComponent(`name='${name.replace(/'/g, "\\'")}'`);
  const r = await drive(`${DRIVE}/files?spaces=appDataFolder&q=${q}&fields=${encodeURIComponent('files(id,name,modifiedTime)')}`);
  return ((await r.json()).files || [])[0] || null;
}
export async function download(id) { return (await drive(`${DRIVE}/files/${encodeURIComponent(id)}?alt=media`)).json(); }
async function upload(name, doc, id) {
  const body = JSON.stringify(doc);
  if (id) { await drive(`${UPLOAD}/files/${encodeURIComponent(id)}?uploadType=media`, { method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body }); return id; }
  const boundary = 'pu' + Math.random().toString(36).slice(2);
  const meta = { name, parents: ['appDataFolder'], mimeType: 'application/json', appProperties: { learner: (doc.profile && doc.profile.name || '').slice(0, 60) } };
  const multipart = `--${boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n${JSON.stringify(meta)}\r\n--${boundary}\r\nContent-Type: application/json\r\n\r\n${body}\r\n--${boundary}--`;
  const r = await drive(`${UPLOAD}/files?uploadType=multipart&fields=id`, { method: 'POST', headers: { 'Content-Type': 'multipart/related; boundary=' + boundary }, body: multipart });
  return (await r.json()).id;
}

// ---------- this learner's document ----------
export function localDoc() {
  const p = currentProfile();
  return {
    format: 'pocket-uni-sync', version: 1, profile: { id: PROFILES.active, name: p.name },
    updatedAt: store.get().updatedAt || 0,
    legacy: { g9Order: G9_ORDER, year: state.year, week: state.week, day: state.day, start: state.start, done: state.done, notes: state.notes, ratings: state.ratings, attendance: state.attendance, places: state.places, skip: XS.skip, quiz: XS.quiz, lab: XS.lab },
    v4: store.exportData()
  };
}
async function applyDoc(doc) {
  const L = doc.legacy || {};
  // A year this version doesn't know (a subject added later) leaves this device where it is.
  const known = !L.year || !!yearInfo(L.year);
  if (L.year && known) state.year = L.year;
  for (const k of ['week', 'day', 'start']) if (L[k] !== undefined && (known || k === 'start')) state[k] = L[k];
  for (const k of ['done', 'notes', 'ratings', 'attendance', 'places']) if (L[k] && typeof L[k] === 'object') state[k] = L[k];
  if (typeof L.skip === 'string') XS.skip = L.skip;
  if (L.quiz && typeof L.quiz === 'object') XS.quiz = L.quiz;
  if (L.lab && typeof L.lab === 'object') XS.lab = L.lab;
  legacyPersist();
  await store.importData(doc.v4);
  if (typeof draw === 'function') draw();
}

// ---------- sync ----------
let busy = null, status = '';
export const syncStatus = () => status;
export function syncNow({ quiet = false } = {}) {
  if (busy) return busy;
  busy = (async () => {
    try {
      if (!navigator.onLine) throw Object.assign(new Error('Offline'), { kind: 'network' });
      const pid = PROFILES.active, name = fileName(pid);
      const files = syncSettings().files || {};
      let id = files[pid];
      let remote = null;
      if (id) { try { remote = await download(id); } catch (e) { if (e.kind !== 'drive') throw e; id = null; } }
      if (!id) { const f = await findFile(name); if (f) { id = f.id; remote = await download(id); } }
      await store.flush();
      const local = localDoc();
      // First sync of this learner on this device, and Drive holds someone with a different name: ask first.
      if (!files[pid] && remote && remote.profile && remote.profile.name !== local.profile.name && hasProgress(local)) {
        if (quiet || !confirm(`Google Drive already has progress for "${remote.profile.name}" under this learner slot. Combine it with ${local.profile.name}'s progress on this device?\n\nChoose Cancel if they are different people, then create a separate learner on one device first.`)) throw Object.assign(new Error('Not combined'), { kind: 'confirm' });
      }
      // A device with no progress yet always takes its position and settings from Drive.
      if (remote && !hasProgress(local)) local.updatedAt = 0;
      const merged = mergeDocs(local, remote && remote.format === 'pocket-uni-sync' ? remote : null);
      merged.profile = { id: pid, name: currentProfile().name };
      const changedHere = !sameContent(merged, local), changedThere = !remote || !sameContent(merged, remote);
      if (changedHere) await applyDoc(merged);
      if (changedThere) id = await upload(name, merged, id);
      family.setPart('sync', { lastSyncAt: Date.now(), files: { ...files, [pid]: id } });
      status = 'ok';
      if (!quiet) toast(changedHere ? 'Synced: progress from your other devices has been added.' : 'Synced with Google Drive.');
      return { changedHere, changedThere };
    } catch (e) {
      status = e.kind || 'error';
      if (!quiet) toast(SYNC_ERR[e.kind] || ('Sync failed: ' + e.message));
      return { error: e.kind || 'error' };
    } finally { busy = null; refreshCards(); }
  })();
  return busy;
}
const hasProgress = d => Object.values((d.legacy && d.legacy.done) || {}).some(Boolean) || ((d.v4 && d.v4.attempts) || []).length > 0;
const SYNC_ERR = {
  confirm: 'Sync stopped so two different learners are not combined.',
  network: 'You are offline. Progress is safe on this device and will sync later.',
  auth: 'Google sign-in has expired. Tap "Sync now" to sign in again.',
  scope: 'Google Drive access was not allowed, so sync cannot work.',
  origin: 'Sync works in the installed web app (tahseen-sdet.github.io/Phy_uni), not in a downloaded file.',
  setup: 'Sync is not set up yet. A parent needs to add the Google client ID in Settings.',
  closed: 'Google sign-in was closed before finishing.',
  drive: 'Google Drive had a problem. Try again in a minute.'
};

// Sign in if needed, then sync. For buttons.
export async function connectAndSync() {
  try { if (!hasToken()) await signIn(); }
  catch (e) { toast(SYNC_ERR[e.kind] || e.message); refreshCards(); return { error: e.kind }; }
  return syncNow();
}

// Automatic sync while signed in: every few minutes, and when the app is put in the background.
let autoTimer = null;
export function startAutoSync() {
  if (autoTimer) return;
  autoTimer = setInterval(() => { if (hasToken() && navigator.onLine && document.visibilityState === 'visible') syncNow({ quiet: true }); }, AUTO_MS);
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden' && hasToken()) syncNow({ quiet: true }); });
  if (hasToken()) setTimeout(() => syncNow({ quiet: true }), 1500);
}

// ---------- parent view: every learner in this family's Drive ----------
function summarise(doc) {
  const L = doc.legacy || {}, V = doc.v4 || {};
  const days = Object.values(L.done || {}).filter(Boolean).length;
  const atts = (V.attempts || []).filter(a => a.mode !== 'exam');
  const last = Math.max(0, ...atts.map(a => a.resolvedAt || a.at || 0), doc.updatedAt || 0);
  const exams = Object.entries(V.exams || {}).map(([k, r]) => ({ k, score: r && (r.score ?? (r.total ? r.correct / r.total : null)), at: r && r.at }));
  const sessions = ((V.tutor && V.tutor.sessions) || []).slice(-5).reverse();
  return { year: L.year ? yearName(L.year) : '—', week: L.week, day: L.day, days, last, exams, sessions, tutorTotal: ((V.tutor && V.tutor.sessions) || []).length };
}
// The week so far, from the synced copy: the same figures as the learner's own "For parents" page.
// The lesson whose question a parent can ask: the last class finished this week, in any subject, or else where they are.
function talkAt(doc) {
  const s = weekSummary(doc.v4 || {}), L = doc.legacy || {}, k = s.finished[s.finished.length - 1];
  return k ? { year: k.split(':')[0], week: Number(k.split(':')[1]) } : { year: L.year, week: Number(L.week) };
}
function weekBlock(doc) {
  const s = weekSummary(doc.v4 || {}), talk = talkFor(talkAt(doc));
  const names = l => l.map(graphName).join(', ');
  return `<p class="small"><strong>This week:</strong> ${hoursText(s.minutes.total)} studied, ${s.finished.length} class${s.finished.length === 1 ? '' : 'es'} finished, ${s.right} of ${s.answered} problems solved.${s.mastered.length ? ` Mastered: ${esc(names(s.mastered))}.` : ''}${s.struggled.length ? ` Found hard: ${esc(names(s.struggled.map(x => x.topic)))}.` : ''}</p>${talk ? `<p class="small"><strong>Ask this week:</strong> “${esc(talk.ask)}” <span class="muted">Listen for: ${esc(talk.listen)}</span></p>` : ''}`;
}
let parentList = null;
export async function loadParentView() {
  const files = await listFiles();
  parentList = [];
  for (const f of files) { try { const doc = await download(f.id); parentList.push({ file: f, doc, sum: summarise(doc) }); } catch (e) { /* skip unreadable */ } }
  // Their lessons first, so that nothing redraws the list while a parent is reading it.
  await Promise.all(parentList.map(({ doc }) => { const at = talkAt(doc); return at.year ? ensureYear(at.year, at.week) : null; }));
  return parentList;
}
// Where that learner is, on their own board's path.
function placeOf(doc, sum) {
  const y = (doc.legacy || {}).year, V = doc.v4 || {}, b = (V.settings || {}).board, n = sum.week ? placeOn(y, Number(sum.week), b, (((V.course || {})[y] || {}).orders || {})[b]) : 0;
  return n ? `week ${n}` : sum.week ? weekRef(y, Number(sum.week)) : 'week —';
}
function parentViewHtml() {
  if (!parentList) return '';
  if (!parentList.length) return '<p class="small muted">No learners have synced to this Google account yet.</p>';
  return parentList.map(({ doc, sum }, i) => {
    const local = PROFILES.list.some(p => p.id === doc.profile.id);
    return `<div class="note-box section pu-parent-learner"><div class="between"><strong>${esc(doc.profile.name)}</strong><span class="small muted">Last active ${sum.last ? esc(new Date(sum.last).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' })) : '—'}</span></div>
      <p class="small">${esc(sum.year)} · ${esc(placeOf(doc, sum))}, day ${esc(sum.day ?? '—')} · ${sum.days} class days completed</p>
      ${weekBlock(doc)}
      ${sum.exams.length ? `<p class="small">Exams: ${sum.exams.map(x => `${esc(x.k)} ${x.score != null ? pct(x.score) : ''}`).join(' · ')}</p>` : ''}
      <details class="pu-convo"><summary>Tutor conversations (${sum.tutorTotal})</summary>${sum.sessions.length ? sum.sessions.map(s => `<div class="section small"><strong>${esc(new Date(s.startedAt).toLocaleDateString())}</strong> · ${rich(s.prompt)}${(s.messages || []).map(m => `<div class="pu-msg ${m.role === 'user' ? 'me' : 'ai'}"><span class="muted">${m.role === 'user' ? 'Learner' : m.role === 'assistant' ? 'Tutor' : 'Note'}:</span> ${m.role === 'user' ? esc(m.text) : rich(m.text)}</div>`).join('')}</div>`).join('') : '<p class="small muted">None yet.</p>'}</details>
      ${local ? '' : `<button class="btn sm outline" data-sync-add="${i}">Add ${esc(doc.profile.name)} to this device</button>`}</div>`;
  }).join('');
}
function addLearnerHere(i) {
  const item = parentList && parentList[i]; if (!item) return;
  const { id, name } = item.doc.profile;
  if (!PROFILES.list.some(p => p.id === id)) PROFILES.list.push({ id, name: String(name || 'Learner').slice(0, 30) });
  family.setPart('sync', { files: { ...syncSettings().files, [id]: item.file.id }, pendingFirstSync: id });
  switchProfile(id);
}

// ---------- the Sync card in Settings ----------
function syncCardHtml() {
  const s = syncSettings(), unlocked = family.isUnlocked();
  const last = s.lastSyncAt ? new Date(s.lastSyncAt).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' }) : 'never';
  if (!supported()) return `<div class="eyebrow">SYNC</div><h2>Sync with Google Drive</h2><p class="small muted">Sync works in the installed web app at <strong>tahseen-sdet.github.io/Phy_uni</strong>, not in a downloaded file. Use Export and Import to move progress from here.</p>`;
  const setup = unlocked ? `<details class="pu-convo" ${clientId() ? '' : 'open'}><summary>Parent setup</summary>
      <p class="small muted">Progress is saved to a private LampLite folder in your own Google Drive, which only this app can see. Sign in with the same Google account on every device. You need a Google client ID once; see FAMILY_SETUP.md in the project.</p>
      <label class="small">Google client ID <input data-sync-client value="${esc(s.clientId || '')}" placeholder="${esc(clientId() || '…apps.googleusercontent.com')}" style="width:100%"></label>
      <div class="row section"><button class="btn sm" data-sync-saveclient>Save client ID</button>${s.connected ? '<button class="btn sm outline" data-sync-disconnect>Disconnect Google Drive</button>' : ''}<button class="btn sm outline" data-sync-parent ${s.connected || hasToken() ? '' : 'disabled'}>Parent view: all learners</button></div>
      <div id="puParentView">${parentViewHtml()}</div></details>` : '<p class="small muted">Unlock the parent controls above to set up sync or open the parent view.</p>';
  return `<div class="eyebrow">SYNC</div><h2>Sync with Google Drive</h2>
    <p class="small">${s.connected ? `Connected${hasToken() ? '' : ' (sign in again to sync)'}` : 'Not connected'} · ${esc(currentProfile().name)} last synced: ${esc(last)}</p>
    <div class="row"><button class="btn sm" data-sync-now ${clientId() ? '' : 'disabled'}>${s.connected ? '🔄 Sync now' : 'Connect Google Drive'}</button></div>
    ${setup}`;
}
export function enhanceSyncSettings(v) {
  let sec = v.querySelector('.pu-sync');
  if (!sec) { sec = document.createElement('section'); sec.className = 'card pad section pu-sync'; const after = v.querySelector('.pu-family') || v.querySelector('.pu-settings'); if (after) after.after(sec); else v.appendChild(sec); }
  sec.innerHTML = syncCardHtml();
}
function refreshCards() { const v = document.getElementById('view-settings'); if (v && v.classList.contains('active')) enhanceSyncSettings(v); }
document.addEventListener('click', async e => {
  const t = e.target.closest && e.target.closest('[data-sync-now],[data-sync-saveclient],[data-sync-disconnect],[data-sync-parent],[data-sync-add]');
  if (!t) return;
  if (t.hasAttribute('data-sync-now')) { t.disabled = true; t.textContent = 'Syncing…'; await connectAndSync(); startAutoSync(); return; }
  if (!family.isUnlocked()) { refreshCards(); return; }
  if (t.hasAttribute('data-sync-saveclient')) {
    const v = t.closest('.pu-sync').querySelector('[data-sync-client]').value.trim();
    if (v && !/\.apps\.googleusercontent\.com$/.test(v)) { toast('A Google client ID ends in .apps.googleusercontent.com'); return; }
    family.setPart('sync', { clientId: v }); toast(v ? 'Client ID saved.' : 'Client ID cleared.'); refreshCards(); return;
  }
  if (t.hasAttribute('data-sync-disconnect')) { if (confirm('Disconnect Google Drive on this device? Your Drive copy is kept.')) { disconnect(); parentList = null; refreshCards(); } return; }
  if (t.hasAttribute('data-sync-parent')) {
    t.disabled = true; t.textContent = 'Loading…';
    try { if (!hasToken()) await signIn(); await loadParentView(); } catch (err) { toast(SYNC_ERR[err.kind] || err.message); }
    refreshCards(); const pv = document.querySelector('.pu-sync details'); if (pv) pv.open = true; return;
  }
  if (t.hasAttribute('data-sync-add')) { addLearnerHere(+t.dataset.syncAdd); return; }
});

document.addEventListener('pu:family-changed', () => refreshCards());

// Stamp every legacy save, so sync knows which copy changed last.
let legacyPersist = () => {};
export function installSyncHooks() {
  legacyPersist = window.persist;
  window.persist = function () { legacyPersist.apply(this, arguments); if (store.isReady()) { store.get().updatedAt = Date.now(); store.save(); } };
  const s = syncSettings();
  if (s.pendingFirstSync === PROFILES.active) { family.setPart('sync', { pendingFirstSync: null }); if (hasToken()) setTimeout(() => syncNow(), 800); }
  if (s.connected) startAutoSync();
}
