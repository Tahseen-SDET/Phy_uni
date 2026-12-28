// Settings additions (draft packs, parent override, storage status, placement) and backup reminders.
import { esc, toast, download } from '../core/dom.js';
import * as store from '../core/store.js';
import { G9_ORDER } from '../core/migrate.js';
import { hoursText } from '../engine/study.js';
import { hasBoards } from '../core/yearplan.js';
import { boardPickHtml } from './board.js';
import { weekGoal as goal, gradeSubjects, mySubjects, setSubjectOn, comingSubjects } from './timetable.js';
import { isTrial, yearIn, gradeName } from '../core/subjects.js';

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

const list = l => l.length > 1 ? l.slice(0, -1).join(', ') + ' and ' + l[l.length - 1] : l[0] || '';
// Which subjects show on the Today page. A subject that is switched off keeps its progress.
function subjectsHtml() {
  const all = gradeSubjects(); if (all.length < 2) return '';
  const on = mySubjects(), soon = comingSubjects();
  return `<fieldset class="pu-subjectset"><legend><strong>My subjects in ${esc(gradeName(state.year))}</strong></legend><p class="small muted">The Today page shows one class a day in each. Switching one off keeps its progress.</p>${all.map(s => `<label class="pu-tick"><input type="checkbox" data-pu-subject-on="${s.id}" ${on.includes(s) ? 'checked' : ''}> <span><strong><span aria-hidden="true">${s.icon}</span> ${esc(s.name)}</strong>${isTrial(yearIn(s.id, state.year)) ? ' <span class="small muted">trial lesson</span>' : ''}</span></label>`).join('')}${soon.length ? `<p class="small muted">${esc(list(soon.map(s => s.name)))} ${soon.length > 1 ? 'are' : 'is'} still to be written.</p>` : ''}</fieldset>`;
}
const goals = () => [...new Set([60, 120, 180, 240, 300, 420, 600, goal()])].sort((a, b) => a - b);
export function enhanceSettings(v) {
  if (v.querySelector('.pu-settings')) return;
  const d = store.get(), s = d.settings;
  const persisted = navigator.storage && navigator.storage.persisted ? '…' : 'unknown';
  const sec = document.createElement('section');
  sec.className = 'card pad section pu-settings';
  sec.innerHTML = `<div class="eyebrow">LAMPLITE v${esc(window.PU.version)}</div><h2>Course settings</h2>
  <label class="pu-tick"><input type="checkbox" data-pu-set="showDrafts" ${s.showDrafts !== false ? 'checked' : ''}> <span><strong>Show draft week packs</strong><br><span class="small muted">Drafts were written with AI help and are awaiting a teacher's review. Turn this off to show only reviewed packs.</span></span></label>
  <label class="pu-tick"><input type="checkbox" data-pu-set="parentOverride" ${s.parentOverride ? 'checked' : ''}> <span><strong>Parent override for completing weeks</strong><br><span class="small muted">Normally a week is complete only after its exit check reaches 80%. Turn this on for young children (Nursery to Grade 2), where a parent judges progress instead.</span></span></label>
  ${hasBoards(state.year) ? `<div class="pu-boardset">${boardPickHtml(state.year)}<button type="button" class="pu-linkbtn small" data-nav="board">What each board covers</button></div>` : ''}
  ${subjectsHtml()}
  <label class="pu-field" style="max-width:320px"><strong>Weekly goal</strong><span class="small muted">Study time to aim for each week. It shows on the Today page.</span><select data-pu-goal>${goals().map(m => `<option value="${m}" ${m === goal() ? 'selected' : ''}>${hoursText(m)}</option>`).join('')}</select></label>
  <div class="row section"><button class="btn sm outline" data-pu-placement>Retake the placement check</button><button class="btn sm outline" data-export>⬇ Export a backup</button></div>
  <p class="small muted">Learner data: ${store.usingIndexedDb() ? 'stored in this browser\'s IndexedDB' : 'stored in this browser\'s local storage'} · protected from automatic clearing: <span id="puPersisted">${persisted}</span> · last backup: ${d.lastBackup ? new Date(d.lastBackup).toLocaleDateString() : 'never'}.</p>
  <div id="puSafety"></div>
  <div class="alert"><strong>Reset problem-set data</strong><p class="small" style="margin:6px 0">Deletes this learner's answers, mastery, review queue, exams, predictions, study time, badges, capstone, notebook and research studio. Day completion, notes, settings and the learner's board are kept.</p><button class="btn sm outline" data-pu-reset>Reset problem-set data</button></div>`;
  const first = v.querySelector('.card');
  if (first) first.insertAdjacentElement('beforebegin', sec); else v.appendChild(sec);
  if (navigator.storage && navigator.storage.persisted) navigator.storage.persisted().then(p => { const el = document.getElementById('puPersisted'); if (el) el.textContent = p ? 'yes' : 'not yet (export backups regularly)'; });
  showSafetyCopies();
}

const SAFETY_LABEL = { 'v3.6-save': 'Your progress as it was in v3.6', 'v4-data': 'Problem-set data before its last format upgrade', 'pre-reorder': 'Your progress before Grade 9’s new week order', 'pre-reorder-v4': 'Problem-set data before Grade 9’s new week order', 'pre-reorder-2': 'Your progress before A3 moved after Newton’s laws', 'pre-reorder-v4-2': 'Problem-set data before A3 moved after Newton’s laws' };
let safetyCopies = [];
async function showSafetyCopies() {
  safetyCopies = await store.getSafetyCopies();
  const el = document.getElementById('puSafety');
  if (!el || !safetyCopies.length) return;
  el.innerHTML = `<div class="note-box section"><strong>Copies saved before upgrades</strong><p class="small muted" style="margin:6px 0">LampLite kept these automatically before converting your saved progress to a newer format. Each downloads as a normal backup file that Import can restore.</p>${safetyCopies.map((c, i) => `<div class="row"><span class="small">${esc(SAFETY_LABEL[c.kind] || c.kind)} · saved ${esc(new Date(c.at).toLocaleDateString())}</span><button class="btn sm outline" data-pu-safety="${i}">⬇ Download</button></div>`).join('')}</div>`;
}

// Turn a safety copy into a backup file in the same format as Export, so Import accepts it.
export function safetyCopyAsBackup(c) {
  const legacy = c.kind === 'v3.6-save' || c.kind === 'pre-reorder' || c.kind === 'pre-reorder-2' ? c.data : { year: state.year, week: state.week, day: state.day, start: state.start, done: state.done, notes: state.notes, ratings: state.ratings, attendance: state.attendance, places: state.places, skip: XS.skip, quiz: XS.quiz, lab: XS.lab };
  const obj = k => (legacy[k] && typeof legacy[k] === 'object' ? legacy[k] : {});
  return {
    app: 'Physics Universe Academy', version: c.kind === 'v3.6-save' ? 2 : 3, exported: c.at, learner: currentProfile().name,
    // Today's progress is already in Grade 9's new week order; a copied save is not, so Import moves it.
    ...(legacy === c.data ? {} : { g9Order: G9_ORDER }),
    year: legacy.year || state.year, week: legacy.week || 1, day: legacy.day || 1, start: legacy.start || state.start,
    done: obj('done'), notes: obj('notes'), ratings: obj('ratings'), attendance: obj('attendance'), places: obj('places'),
    skip: typeof legacy.skip === 'string' ? legacy.skip : '', quiz: obj('quiz'), lab: obj('lab'),
    ...(c.kind === 'v4-data' || c.kind === 'pre-reorder-v4' || c.kind === 'pre-reorder-v4-2' ? { v4: c.data } : {})
  };
}
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-pu-safety]'); if (!b) return;
  const c = safetyCopies[+b.dataset.puSafety]; if (!c) return;
  download('LampLite_' + currentProfile().name.replace(/[^\w-]+/g, '_') + '_before_upgrade_' + c.at.slice(0, 10) + '.json', JSON.stringify(safetyCopyAsBackup(c), null, 2), 'application/json');
});

document.addEventListener('change', e => {
  const t = e.target; if (!t || !t.dataset) return;
  if (t.hasAttribute('data-pu-goal')) { store.update(d => { d.settings.weekGoal = Number(t.value); }); toast('Weekly goal saved.'); return; }
  if (t.dataset.puSubjectOn) {
    if (!t.checked && mySubjects().length < 2) { t.checked = true; toast('Keep at least one subject.'); return; }
    setSubjectOn(t.dataset.puSubjectOn, t.checked); toast(t.checked ? 'Subject added to your Today page.' : 'Subject taken off your Today page. Its progress is kept.'); return;
  }
  if (!t.dataset.puSet) return;
  store.update(d => { d.settings[t.dataset.puSet] = t.checked; });
  toast('Setting saved.');
});
document.addEventListener('click', async e => {
  const b = e.target.closest && e.target.closest('[data-pu-reset]'); if (!b) return;
  if (!confirm('Delete all problem-set data for this learner? Export a backup first if unsure.')) return;
  await store.resetData(); toast('Problem-set data reset.'); draw();
});
