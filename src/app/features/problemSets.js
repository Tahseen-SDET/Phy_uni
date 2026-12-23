// Weekly problem sets for BSc and above (plan 2.6): due on the week's Friday (Day 5), submitted once,
// marked from the learner's attempts, flagged if late, and counted towards the unit grade and credits.
import { weekLabel, pathOf, posOf } from '../core/yearplan.js';
import { esc, pct } from '../core/dom.js';
import * as store from '../core/store.js';
import { pack, flatParts } from '../core/content.js';
import { problemList } from '../engine/problems.js';

export const PS_YEARS = ['ug1', 'ug2', 'ug3', 'msc1', 'msc2', 'phd1', 'phd2', 'phd3'];
export const hasProblemSets = year => PS_YEARS.includes(year);
const SET_SIZE = 6;

// The set: the pack's own "problemSet" if written; otherwise the week's harder practice problems,
// plus up to two from the week before, so earlier work keeps coming back.
export function setProblems(p) {
  if (Array.isArray(p.problemSet) && p.problemSet.length) return p.problemSet;
  const byDifficulty = list => list.slice().sort((a, b) => (b.difficulty || 1) - (a.difficulty || 1));
  const here = byDifficulty(flatParts(p.problems).filter(x => x.type !== 'explain')).slice(0, SET_SIZE - 2);
  // Two problems come from the nearest earlier written week (in Grade 9 the week before may still be being written).
  let prev = null;
  const path = pathOf(p.year).weeks;
  for (let i = path.indexOf(p.week) - 1; i >= 0 && !prev; i--) prev = pack(p.year, path[i]);
  const back = prev ? byDifficulty(flatParts(prev.problems).filter(x => x.type !== 'explain')).slice(0, 2) : [];
  const out = [...here, ...back];
  for (const x of byDifficulty(flatParts(p.problems))) if (out.length < SET_SIZE && !out.includes(x)) out.push(x);
  return out.slice(0, SET_SIZE);
}

// Friday of that week in the learner's own calendar (weekends and holidays skipped), end of day.
export function dueDate(week, year = state.year) {
  const seq = typeof dateSequence === 'function' ? dateSequence() : [];
  const at = (posOf(year, week) - 1) * 5 + 4, d = seq[at] ? new Date(seq[at]) : new Date();
  d.setHours(23, 59, 59, 999);
  return d.getTime();
}

const latestScore = (attempts, packId, pid) => {
  let best = null;
  for (const a of attempts) if (a.mode === 'pset' && a.packId === packId && a.pid === pid && (!best || a.at > best.at)) best = a;
  return best && typeof best.score === 'number' ? best.score : null;
};
export function setStatus(p) {
  const list = setProblems(p), at = store.get().attempts;
  const scores = list.map(x => latestScore(at, p.id, x.id));
  const answered = scores.filter(s => s !== null).length;
  const mark = list.length ? scores.reduce((s, v) => s + (v || 0), 0) / list.length : 0;
  const sub = (store.get().problemSets || {})[p.id] || null;
  return { list, answered, total: list.length, mark, submitted: sub, due: dueDate(p.week, p.year) };
}

export function submit(p) {
  const st = setStatus(p);
  if (st.submitted) return st.submitted;
  const now = Date.now();
  const rec = { year: p.year, week: p.week, submittedAt: now, due: st.due, late: now > st.due, score: st.mark, answered: st.answered, total: st.total, pids: st.list.map(x => x.id) };
  store.update(d => { d.problemSets = d.problemSets || {}; d.problemSets[p.id] = rec; });
  return rec;
}

const fmtDue = t => new Date(t).toLocaleDateString([], { weekday: 'long', day: 'numeric', month: 'long' });
export function problemSetHtml(p) {
  if (!hasProblemSets(p.year)) return '';
  const st = setStatus(p), sub = st.submitted;
  const overdue = !sub && Date.now() > st.due;
  const head = `<div class="eyebrow">WEEKLY PROBLEM SET · DUE ${esc(fmtDue(st.due).toUpperCase())}</div><h2>Problem set: ${esc(weekLabel(p))}</h2>`;
  if (sub) {
    return `<div class="card pad section pu-pset" id="puPset">${head}<p>Submitted ${esc(new Date(sub.submittedAt).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' }))}${sub.late ? ' <span class="pill warn">Late</span>' : ' <span class="pill good">On time</span>'}. Mark: <strong>${pct(sub.score)}</strong> (${sub.answered} of ${sub.total} answered).</p><p class="small muted">The mark counts towards this unit's grade on your transcript. You can still practise these problems in the class pages; that does not change the mark.</p></div>`;
  }
  return `<div class="card pad section pu-pset" id="puPset">${head}
    <p>Work through all ${st.total} problems, then submit once. Hints and second tries are allowed but lower the mark for that problem, as in a marked university problem sheet. ${overdue ? '<span class="pill warn">Past the due date: it will be marked late</span>' : ''}</p>
    ${problemList(st.list, { mode: 'pset', ctx: { packId: p.id }, iidPrefix: 'pset-' + p.id })}
    <div class="row section"><button class="btn" data-pu-pset-submit="${esc(p.id)}">Submit problem set</button><span class="small muted">${st.answered} of ${st.total} answered so far · current mark ${pct(st.mark)}</span></div></div>`;
}

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-pu-pset-submit]'); if (!b) return;
  const p = pack(state.year, state.week); if (!p || p.id !== b.dataset.puPsetSubmit) return;
  const st = setStatus(p);
  if (st.answered < st.total && !confirm(`You have answered ${st.answered} of ${st.total} problems. Unanswered problems score zero. Submit anyway?`)) return;
  submit(p); draw();
});
// Keep the running count up to date as problems are answered.
document.addEventListener('pu:resolved', ev => { if (ev.detail && ev.detail.mode === 'pset') { const el = document.querySelector('#puPset .row .small'); const p = pack(state.year, state.week); if (el && p) { const st = setStatus(p); el.textContent = `${st.answered} of ${st.total} answered so far · current mark ${pct(st.mark)}`; } } });

// Average mark of a unit's submitted problem sets, for the transcript. Sets not submitted are not counted,
// so a learner who joins a year part-way through is not penalised for weeks before they started.
export function unitProblemSetMark(year, weeks) {
  if (!hasProblemSets(year)) return { mark: null, submitted: 0, late: 0 };
  const sets = store.get().problemSets || {};
  const subs = weeks.map(w => pack(year, w)).filter(Boolean).map(p => sets[p.id]).filter(Boolean);
  return { mark: subs.length ? subs.reduce((a, s) => a + s.score, 0) / subs.length : null, submitted: subs.length, late: subs.filter(s => s.late).length };
}
