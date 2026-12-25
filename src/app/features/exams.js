// "Practice & Exams": the review queue, each unit's mixed set (to practise, or to test out of the unit), term exams
// every 9 weeks and a year-end final.
import { esc, toast } from '../core/dom.js';
import { allPacks, pack, packById, flatParts, problemIndex, ensureYear } from '../core/content.js';
import * as store from '../core/store.js';
import { yearName } from '../core/subjects.js';
import { renderProblem, instance, grade, logExamAnswer, resetInstances } from '../engine/problems.js';
import { seededShuffle, DAY } from '../engine/mastery.js';
import { warmupHtml, dueCount, resetWarmupSeed } from './review.js';
import { graphName } from './atlasMap.js';
import { units, hasUnitPages, setWeek, setPackId, unitTest, canTestOut, unitTestProblems, unitSetReady, recordTest, nextFor, PASS_UNIT } from './course.js';
import { posOf, pathLength, termsOf } from '../core/yearplan.js';
import { testWait } from './courseMap.js';
import { dailyState } from './daily.js';
import { checkBadges } from './badges.js';

const RESIT_DAYS = 3;
let sitting = null; // { id, year, term, problems, startedAt, timed, endsAt }

const termWeeks = (year, t) => t === 5 ? [1, pathLength(year)] : termsOf(year)[t - 1] || [0, 0];
const termLabel = t => t === 5 ? 'Year-end final' : `Term ${t} exam`;
function packsIn(year, [a, b]) { return allPacks().filter(p => { const n = p.year === year ? posOf(year, p.week) : 0; return n >= a && n <= b && pack(p.year, p.week); }); }   // places on the learner's path
// What an exam may ask: practice and exit problems, multi-part ones split into parts that carry their shared
// text. Not optional challenges, not "Explain" (no automatic mark), and not answers worked out from the
// learner's own Day 4 measurements, which are not in front of them in an exam.
const examPool = packs => flatParts(packs.flatMap(p => [...p.problems.filter(x => !x.challenge), ...p.exit])).filter(p => p.type !== 'explain' && !(p.answer && p.answer.fromData));

const nameOf = s => s.unit ? `Unit ${s.unit} test` : termLabel(s.term);

export function composeExam(year, term, n) {
  const range = termWeeks(year, term);
  const inTerm = examPool(packsIn(year, range));
  const earlier = term > 1 && term < 5 ? examPool(packsIn(year, [1, range[0] - 1])) : [];
  const size = term === 5 ? 30 : 24;
  const seed = `${year}:${term}:${n}`;
  const fromEarlier = Math.min(earlier.length, Math.round(size * 0.2));
  const chosen = [...seededShuffle(inTerm, seed).slice(0, size - fromEarlier), ...seededShuffle(earlier, seed + 'e').slice(0, fromEarlier)];
  return seededShuffle(chosen, seed + 'mix');
}

function history(year, term) { return Object.values(store.get().exams).filter(x => x.year === year && x.term === term).sort((a, b) => b.at - a.at); }
function canSit(year, term) {
  const h = history(year, term);
  if (!h.length) return { ok: true };
  const wait = h[0].at + RESIT_DAYS * DAY - Date.now();
  return wait > 0 ? { ok: false, why: `Resit opens in ${Math.ceil(wait / DAY)} day(s). Use the time for review.` } : { ok: true };
}

function reviewHtml() {
  const r = store.isReady() ? dailyState() : { pids: [], left: [] }, due = dueCount();
  const today = r.left.length ? `<p><strong>${r.left.length} question${r.left.length > 1 ? 's are' : ' is'} set for today.</strong></p><button class="btn sm" data-pu-daily-go>Start today's review</button>` : `<p><strong>${r.pids.length ? "Today's review is done." : 'Nothing is set for today.'}</strong></p><p class="small muted">Questions you solve on the first try come back after 1, 3, 7, 21 and 60 days.</p>`;
  return `<section class="card pad section"><h2>Review</h2>${today}${due ? `<details class="pu-reveal"><summary>Everything due now (${due})</summary>${warmupHtml(10)}</details>` : ''}</section>`;
}
// Each unit's mixed set: practise it with hints, or take it as a test and pass over the unit (J2).
function unitsHtml(y) {
  if (!hasUnitPages(y.id)) return '';
  const list = units(y.id).filter(u => setWeek(y.id, u)); if (!list.length) return '';
  return `<section class="section"><h2>Unit sets</h2><p class="muted">Seven or so mixed problems on each unit. Practise a set with hints on, or take it as a test: get ${Math.round(PASS_UNIT * 100)}% or more and the unit counts as done.</p><ul class="pu-plain card pad">${list.map(u => {
    const t = unitTest(y.id, u), wait = t && !t.passedAt && testWait(t);
    return `<li><span><strong>Unit ${u.number}: ${esc(u.title)}</strong><br><span class="small muted">${t && t.passedAt ? `Tested out with ${Math.round(t.pct * 100)}%` : t ? `Last test: ${Math.round(t.pct * 100)}%${wait ? `. Try again ${wait}` : ''}` : u.finished ? 'Unit finished' : `${u.done} of ${u.total} classes done`}</span></span><span class="row"><button class="btn sm outline" data-pu-set="${u.number}">Practise</button>${(t && t.passedAt) || wait || !canTestOut(y.id, u) ? '' : `<button class="btn sm outline" data-pu-testout="${u.number}">Test out</button>`}</span></li>`;
  }).join('')}</ul></section>`;
}

function listHtml() {
  const y = currentYear();
  const ts = termsOf(y.id), exams = !ts.length ? [] : [...ts.map((_, i) => i + 1), 5], words = { 2: 'Both', 4: 'All four' }[ts.length] || 'All';
  const terms = exams.map(t => {
    const n = packsIn(y.id, termWeeks(y.id, t)).length, h = history(y.id, t), can = canSit(y.id, t);
    const best = h.reduce((m, x) => Math.max(m, x.pct), 0);
    return `<div class="card pad"><div class="between"><h3>${termLabel(t)}</h3>${h.length ? `<span class="pill ${best >= 0.6 ? 'good' : 'warn'}">Best ${Math.round(best * 100)}%</span>` : ''}</div><p class="small muted">${t === 5 ? `${words} terms · 30 questions` : `Weeks ${termWeeks(y.id, t).join('–')} · 24 questions, 80% from this term and 20% from earlier`}</p>${n ? `<p class="small">${n} week pack${n > 1 ? 's' : ''} in range.</p>${can.ok ? `<div class="row"><button class="btn sm" data-ex-start="${t}">Start</button><button class="btn sm outline" data-ex-start="${t}" data-ex-timed="1">Start timed (${t === 5 ? 60 : 45} min)</button></div>` : `<p class="small">${esc(can.why)}</p>`}` : '<p class="small muted">No week packs in this range yet, so there is nothing to examine.</p>'}${h.length ? `<details class="small"><summary>${h.length} sitting${h.length > 1 ? 's' : ''}</summary><ul>${h.map(x => `<li>${new Date(x.at).toLocaleDateString()} · ${x.correct}/${x.total} (${Math.round(x.pct * 100)}%)${x.timed ? ' · timed' : ''}</li>`).join('')}</ul></details>` : ''}</div>`;
  }).join('');
  return `<div class="eyebrow">PRACTICE &amp; EXAMS · ${esc(yearName(y.id))}</div><h1>Review, then prove it.</h1><p class="muted">${exams.length ? 'Review brings back questions you solved before. Unit sets mix the topics of a unit. Exams mix a whole term, with no hints; their results feed your mastery and transcript.' : 'Review brings back questions you solved before, from all your subjects.'}</p>${reviewHtml()}${unitsHtml(y)}<h2 class="section">Term exams</h2>${exams.length ? `<div class="grid2">${terms}</div><p class="small muted section">A resit opens ${RESIT_DAYS} days after a sitting, as at a real university, so there is time to review first.</p>` : '<p class="muted">Exams come once this subject has more lessons. Until then, each lesson ends with its own exit check.</p>'}`;
}

function sittingHtml() {
  const s = sitting;
  const left = s.timed ? Math.max(0, Math.round((s.endsAt - Date.now()) / 1000)) : null;
  return `<div class="eyebrow">${esc(nameOf(s).toUpperCase())} · ${esc(yearName(s.year))}</div><div class="between"><h1>${esc(nameOf(s))}</h1>${s.timed ? `<span class="pill warn" id="exClock">${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')} left</span>` : ''}</div><p class="muted">${s.problems.length} questions. No hints and no checking until you submit. Answer every question you can; blanks count as wrong.</p><div class="pu-problems">${s.problems.map((p, i) => renderProblem(p, { mode: 'exam', iidPrefix: s.id, number: i + 1 })).join('')}</div><div class="row section"><button class="btn" data-ex-submit>Submit ${s.unit ? 'test' : 'exam'}</button><button class="btn outline" data-ex-abandon>Leave without submitting</button></div>`;
}

function resultHtml(r) {
  const topics = Object.entries(r.perTopic).sort((a, b) => a[1].c / a[1].n - b[1].c / b[1].n);
  const u = r.unit && units(r.year).find(x => x.number === r.unit), nx = u && nextFor(r.year);
  const verdict = !u ? '' : r.pct >= PASS_UNIT ? `<section class="card pad section callout green"><h2>You've tested out of Unit ${r.unit}</h2><p>${esc(u.title)} now counts as done. Its weeks stay open if you want them.</p>${nx ? `<button class="btn" data-jump="${nx.week}:${nx.day}">▶ Next class: week ${nx.n}, day ${nx.day}</button>` : ''}</section>` : `<section class="card pad section callout gold"><h2>Not this time</h2><p>You need ${Math.round(PASS_UNIT * 100)}% to pass over the unit. The weeks below will fill the gaps, and you can try again tomorrow.</p><button class="btn sm outline" data-pu-unit="${r.unit}">Open the unit page</button></section>`;
  return `<div class="eyebrow">RESULT</div><h1>${esc(nameOf(r))}: ${r.correct}/${r.total} (${Math.round(r.pct * 100)}%)</h1>${verdict}<div class="card pad section"><h3>By topic</h3><table class="pu-table pu-static"><thead><tr><th>Topic</th><th>Correct</th></tr></thead><tbody>${topics.map(([t, v]) => `<tr><td>${esc(graphName(t))}</td><td>${v.c}/${v.n}</td></tr>`).join('')}</tbody></table><p class="small muted">Weakest topics are listed first. Under Course, Topics shows the weeks that teach them.</p><div class="row"><button class="btn" data-ex-review="${esc(r.id)}">Review my answers with solutions</button><button class="btn outline" data-ex-back>Back to exams</button></div></div><div id="exReview"></div>`;
}

let lastResult = null;
export function renderExams(v) {
  if (sitting) { v.innerHTML = sittingHtml(); return; }
  if (lastResult) { v.innerHTML = resultHtml(lastResult); return; }
  v.innerHTML = listHtml();
}

// Start a unit's test (from its page, the course map or this page). Its packs may still have to download.
export async function startUnitTest(year, number) {
  const u = units(year).find(x => x.number === number), id = u && setPackId(year, u); if (!id) return;
  const t = unitTest(year, u); if (t && !t.passedAt && testWait(t)) { toast(`You can try this test again ${testWait(t)}.`); return; }
  if (!packById(id)) await ensureYear(year, setWeek(year, u));
  if (!unitSetReady(year, u)) await ensureYear(year);
  const problems = unitTestProblems(year, u);
  if (!problems.length) { toast('This unit\'s set could not be opened. Check the connection and try again.'); return; }
  const n = ((t || {}).n || 0) + 1, sid = `unit-${id}-n${n}`;
  resetInstances(sid);
  sitting = { id: sid, year, unit: number, n, problems: seededShuffle(problems, sid), startedAt: Date.now(), timed: false };
  lastResult = null; navigate('exams');
}

let clock = null;
function submit(auto) {
  const s = sitting; if (!s) return;
  let correct = 0; const perTopic = {}, answers = [];
  s.problems.forEach(p => {
    const inst = instance(s.id + ':' + p.id);
    let res = { correct: false };
    try { res = inst ? grade(inst) : res; } catch (e) { res = { correct: false }; }
    if (res.status === 'format') res = { correct: false };
    if (inst) logExamAnswer(inst, res, s.id);
    if (res.correct) correct++;
    const t = p.topic || 'other'; perTopic[t] = perTopic[t] || { c: 0, n: 0 }; perTopic[t].n++; if (res.correct) perTopic[t].c++;
    answers.push({ pid: p.id, correct: !!res.correct });
  });
  const r = { id: s.id, year: s.year, term: s.term, at: Date.now(), correct, total: s.problems.length, pct: correct / s.problems.length, perTopic, answers, timed: s.timed, auto: !!auto, pids: s.problems.map(p => p.id) };
  if (s.unit) {
    r.unit = s.unit;
    recordTest(s.year, s.unit, { at: r.at, pct: r.pct, correct, total: r.total, n: s.n });
  } else store.update(d => { d.exams[s.id] = r; });
  setTimeout(() => checkBadges(), 0);
  clearInterval(clock); sitting = null; lastResult = r;
  draw(); window.scrollTo(0, 0);
}

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button'); if (!b) return;
  if (b.dataset.puTestout) { startUnitTest(state.year, Number(b.dataset.puTestout)); return; }
  if (state.view !== 'exams') return;
  if (b.dataset.exStart) {
    const t = Number(b.dataset.exStart), y = state.year, n = history(y, t).length + 1;
    const problems = composeExam(y, t, n);
    if (!problems.length) { toast('No questions available yet.'); return; }
    const id = `exam${y}t${t}n${n}`;
    resetInstances(id);
    sitting = { id, year: y, term: t, problems, startedAt: Date.now(), timed: !!b.dataset.exTimed, endsAt: Date.now() + (t === 5 ? 60 : 45) * 60000 };
    if (sitting.timed) { clearInterval(clock); clock = setInterval(() => { const el = document.getElementById('exClock'); const left = Math.round((sitting.endsAt - Date.now()) / 1000); if (left <= 0) { submit(true); toast('Time is up. Your exam was submitted.'); return; } if (el) el.textContent = `${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')} left`; }, 1000); }
    lastResult = null; draw(); window.scrollTo(0, 0); return;
  }
  if (b.hasAttribute('data-ex-submit')) { if (confirm('Submit the exam now? You cannot change answers afterwards.')) submit(false); return; }
  if (b.hasAttribute('data-ex-abandon')) { if (confirm('Leave without submitting? This sitting will not count.')) { clearInterval(clock); sitting = null; draw(); } return; }
  if (b.hasAttribute('data-ex-back')) { lastResult = null; resetWarmupSeed(); draw(); return; }
  if (b.dataset.exReview) {
    const r = store.get().exams[b.dataset.exReview] || lastResult; const idx = problemIndex();
    const el = document.getElementById('exReview');
    el.innerHTML = `<div class="card pad section"><h3>Your answers</h3>${r.answers.map((a, i) => { const p = idx[a.pid] && idx[a.pid].problem; return p ? `<div class="pu-exrev"><p><strong>Q${i + 1}</strong> ${a.correct ? '<span class="pill good">correct</span>' : '<span class="pill warn">wrong</span>'}</p>${renderProblem(p, { mode: 'practice', iidPrefix: 'exrev', ctx: {} })}</div>` : ''; }).join('')}<p class="small muted">Wrong answers can be retried here as practice; they count towards mastery but not towards the exam mark.</p></div>`;
  }
});
