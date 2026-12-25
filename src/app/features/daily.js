// The day's review on the Today page (J4): 3 to 5 questions, chosen once a day, "sure but wrong" ones first.
import { esc } from '../core/dom.js';
import { problemIndex, yearReady, ensureYears } from '../core/content.js';
import * as store from '../core/store.js';
import { yearOfId } from '../core/subjects.js';
import { pickDaily } from '../engine/mastery.js';
import { isoDay, dayStart } from '../engine/study.js';
import { problemList } from '../engine/problems.js';

const yearsOf = () => { const d = store.get(); return [...new Set([...Object.keys(d.reviewQueue || {}), ...(d.attempts || []).slice(-400).map(a => a.pid)].map(yearOfId))].filter(y => YEAR_BY_ID[y]); };
export const reviewReady = () => store.isReady() && yearsOf().every(y => yearReady(y));
export const loadReviewYears = () => ensureYears(yearsOf());
// Questions that need something else on the page (the week's own measurements, or its animation) are left out.
function known(pid) {
  const e = problemIndex()[pid], p = e && e.problem;
  return !!p && !p.usesModel && !(p.answer && p.answer.fromData);
}
const pick = () => { const d = store.get(); return pickDaily({ queue: d.reviewQueue, attempts: d.attempts, known, dayStart: dayStart(isoDay(Date.now())) }); };

// { pids, sure, doneIds, left, waiting, ready }
export function dailyState() {
  const d = store.get(), day = isoDay(Date.now()), ready = reviewReady();
  let rec = d.daily && d.daily.day === day ? d.daily : null;
  if (!rec) {
    const p = pick();
    rec = { day, pids: p.pids, sure: p.sure };
    if (ready && p.pids.length) store.update(x => { x.daily = rec; });
  }
  const pids = rec.pids.filter(known), t0 = dayStart(day);
  const doneIds = new Set((d.attempts || []).filter(a => a.mode === 'review' && a.at >= t0 && (a.resolvedAt || a.score > 0)).map(a => a.pid));
  const done = pids.filter(p => doneIds.has(p));
  return { day, pids, sure: (rec.sure || []).filter(p => pids.includes(p)), done, left: pids.filter(p => !doneIds.has(p)), waiting: ready ? pick().waiting : 0, ready };
}
export function addMore() {
  const s = dailyState(), p = pick(), more = p.pids.filter(x => !s.pids.includes(x));
  if (more.length) store.update(d => { d.daily = { day: s.day, pids: [...s.pids, ...more], sure: [...(s.sure || []), ...p.sure.filter(x => more.includes(x))] }; });
  return more.length;
}
export function dailyProblemsHtml() {
  const s = dailyState(), idx = problemIndex(), items = s.left.map(p => idx[p].problem);
  return items.length ? problemList(items, { mode: 'review', iidPrefix: 'daily' + s.day }) : '';
}
// One line at the top of a class, instead of the questions themselves: the review lives on the Today page.
export function reviewLineHtml() {
  if (!store.isReady()) return '';
  const s = dailyState();
  if (!s.left.length) return '';
  return `<div class="pu-reviewline"><span aria-hidden="true">🔁</span><span><strong>${s.left.length} review question${s.left.length > 1 ? 's' : ''}</strong> for today${s.sure.length ? ', from answers you were sure about' : ''}. A good warm-up before this class.</span><button class="btn sm outline" data-pu-daily-go>${esc(s.done.length ? 'Carry on' : 'Do them first')}</button></div>`;
}
