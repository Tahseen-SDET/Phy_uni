// Settings additions (draft packs, parent override, storage status, placement) and backup reminders.
import { esc, toast } from '../core/dom.js';
import * as store from '../core/store.js';

const BACKUP_EVERY = 14 * 86400000;
export function backupDue() {
  const d = store.get();
  if (!d.attempts.length && !Object.keys(state.done).length) return false;
  return !d.lastBackup || Date.now() - d.lastBackup > BACKUP_EVERY;
}
export function backupCardHtml() {
  if (!store.isReady() || !backupDue()) return '';
  const d = store.get();
  return `<div class="alert section pu-backup"><strong>Back up your progress.</strong> ${d.lastBackup ? `Your last backup was ${Math.floor((Date.now() - d.lastBackup) / 86400000)} days ago.` : 'You have not exported a backup yet.'} Progress lives only in this browser; clearing browser data would erase it. <button class="btn sm" data-export>⬇ Export a backup now</button></div>`;
}
export function backupHooks() {
  document.addEventListener('click', e => { if (e.target.closest && e.target.closest('[data-export]')) { store.update(d => { d.lastBackup = Date.now(); }); setTimeout(() => document.querySelectorAll('.pu-backup').forEach(x => x.remove()), 300); } });
}

export function enhanceSettings(v) {
  if (v.querySelector('.pu-settings')) return;
  const d = store.get(), s = d.settings;
  const persisted = navigator.storage && navigator.storage.persisted ? '…' : 'unknown';
  const sec = document.createElement('section');
  sec.className = 'card pad section pu-settings';
  sec.innerHTML = `<div class="eyebrow">POCKET UNI v${esc(window.PU.version)}</div><h2>Course settings</h2>
  <label class="pu-tick"><input type="checkbox" data-pu-set="showDrafts" ${s.showDrafts !== false ? 'checked' : ''}> <span><strong>Show draft week packs</strong><br><span class="small muted">Drafts were written with AI help and are awaiting a physics teacher's review. Turn this off to show only reviewed packs.</span></span></label>
  <label class="pu-tick"><input type="checkbox" data-pu-set="parentOverride" ${s.parentOverride ? 'checked' : ''}> <span><strong>Parent override for completing weeks</strong><br><span class="small muted">Normally a week is complete only after its exit check reaches 80%. Turn this on for young children (Nursery to Grade 2), where a parent judges progress instead.</span></span></label>
  <div class="row section"><button class="btn sm outline" data-pu-placement>Retake the placement check</button><button class="btn sm outline" data-export>⬇ Export a backup</button></div>
  <p class="small muted">Learner data: ${store.usingIndexedDb() ? 'stored in this browser\'s IndexedDB' : 'stored in this browser\'s local storage'} · protected from automatic clearing: <span id="puPersisted">${persisted}</span> · last backup: ${d.lastBackup ? new Date(d.lastBackup).toLocaleDateString() : 'never'}.</p>
  <div class="alert"><strong>Reset problem-set data</strong><p class="small" style="margin:6px 0">Deletes this learner's answers, mastery, review queue, exams, predictions, notebook and research studio. Day completion and notes are kept.</p><button class="btn sm outline" data-pu-reset>Reset problem-set data</button></div>`;
  const first = v.querySelector('.card');
  if (first) first.insertAdjacentElement('beforebegin', sec); else v.appendChild(sec);
  if (navigator.storage && navigator.storage.persisted) navigator.storage.persisted().then(p => { const el = document.getElementById('puPersisted'); if (el) el.textContent = p ? 'yes' : 'not yet (export backups regularly)'; });
}

document.addEventListener('change', e => {
  const t = e.target; if (!t || !t.dataset || !t.dataset.puSet) return;
  store.update(d => { d.settings[t.dataset.puSet] = t.checked; });
  toast('Setting saved.');
});
document.addEventListener('click', async e => {
  const b = e.target.closest && e.target.closest('[data-pu-reset]'); if (!b) return;
  if (!confirm('Delete all problem-set data for this learner? Export a backup first if unsure.')) return;
  await store.resetData(); toast('Problem-set data reset.'); draw();
});
