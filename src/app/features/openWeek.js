// The open weeks: five planned days each, built from the learner's own records: classes to catch up on, weak topics,
// unit sets, optional lessons to explore, a term exam, equations to balance or a step of the capstone (content/years/g9-units.json).
import { esc, toast } from '../core/dom.js';
import { allPacks, visibleIndexed, graphNode, yearReady, ensureYear, flatParts } from '../core/content.js';
import * as store from '../core/store.js';
import { subjectOf } from '../core/subjects.js';
import { optionalOf, pathOf, pathLength, posOf, weekRef, isWaiting, boardInfo, boardOf } from '../core/yearplan.js';
import { chipsHtml } from './optional.js';
import { allMastery } from '../engine/mastery.js';
import { problemList } from '../engine/problems.js';
import { figureHtml } from './figures.js';
import { openPlan, units, isDone, skipped, updateCourse, courseOf, setWeek, unitTest, startWeek } from './course.js';

const ICON = { catchup: '🧹', weak: '🩹', sets: '🧩', extras: '🧭', exam: '📝', equations: '⚖️', capstone: '🚀', look: '🪞' };

function catchup() {
  const y = state.year, done = isDone(y), skip = skipped(y), left = [];
  const path = pathOf(y).weeks;
  for (const w of path.slice(path.indexOf(startWeek(y)), path.indexOf(state.week))) if (!skip.has(w) && !isWaiting(y, w)) for (let d = 1; d <= 5; d++) if (!done(w, d)) left.push([w, d]);
  if (!left.length) return '<p><strong>You are up to date.</strong> Every class before this week is done. Use the day to read ahead, or rest.</p>';
  return `<p>${left.length} class${left.length > 1 ? 'es' : ''} before this week ${left.length > 1 ? 'are' : 'is'} unfinished. Start with the earliest.</p><div class="row">${left.slice(0, 6).map(([w, d]) => `<button class="btn sm outline" data-jump="${w}:${d}">Week ${posOf(y, w)}, day ${d}</button>`).join('')}</div>${left.length > 6 ? `<p class="small muted">And ${left.length - 6} more on the course map.</p>` : ''}`;
}
function weak() {
  const m = Object.entries(allMastery(store.get().attempts)).filter(([t, x]) => x.value !== null && !x.mastered && graphNode(t) && (graphNode(t).subject || 'physics') === subjectOf(state.year)).sort((a, b) => a[1].value - b[1].value).slice(0, 3);
  if (!m.length) return '<p>No weak topic shows up in your answers yet. Pick any unit set and see how it goes.</p><button class="btn sm outline" data-nav="exams">Practice and exams</button>';
  if (!yearReady(state.year)) { ensureYear(state.year).then(ok => { if (ok && state.view === 'class') draw(); }); return '<p class="muted">Finding questions…</p>'; }
  const solved = new Set(store.get().attempts.filter(a => a.score >= 0.6).map(a => a.pid));
  return m.map(([t, x]) => {
    const p = allPacks().find(q => q.year === state.year && q.covers.includes(t)), pool = p ? flatParts(p.problems).filter(q => q.topic === t && q.type !== 'explain' && !q.usesModel && !(q.answer && q.answer.fromData)) : [];
    const set = [...pool.filter(q => !solved.has(q.id)), ...pool.filter(q => solved.has(q.id))].slice(0, 3);
    return `<div class="pu-weak"><div class="between"><h3>${esc(graphNode(t).name)}</h3><span class="pill warn">${Math.round(x.value * 100)}%</span></div>${p ? `<p class="small muted">Taught in ${esc(weekRef(p.year, p.week))}. <button type="button" class="pu-linkbtn" data-jump="${p.week}:2">Read its worked examples again</button></p>` : ''}${set.length ? problemList(set, { mode: 'practice', ctx: { packId: p.id }, iidPrefix: 'weak' }) : ''}</div>`;
  }).join('');
}
function sets(day) {
  const us = units(state.year).filter(u => (day.units || []).includes(u.number) && setWeek(state.year, u));
  return `<p>Each unit has a set of mixed problems. Mixing topics is harder than doing one at a time, and it works better.</p><ul class="pu-plain">${us.map(u => { const t = unitTest(state.year, u); return `<li><span><strong>Unit ${u.number}: ${esc(u.title)}</strong>${t ? `<br><span class="small muted">Best test: ${Math.round(t.pct * 100)}%</span>` : ''}</span><button class="btn sm outline" data-pu-set="${u.number}">Open the set</button></li>`; }).join('')}</ul>`;
}
function extras(day) {
  const y = state.year, all = optionalOf(y), list = (day.weeks || []).map(w => all.find(e => e.week === w)).filter(Boolean), name = esc(boardInfo(y).name);
  if (!list.length) return '<p>Every lesson that is written is on your path already. Use the day to catch up, or read ahead.</p>';
  return `<p>${list.length === 1 ? `This lesson is not on the ${name} path. Do` : `These lessons are not on the ${name} path. Choose one, and do`} as many of its days as you like.</p><ul class="pu-plain">${list.map(e => `<li><span><strong>${esc(e.code)} · ${esc(e.title)}</strong>${chipsHtml(y, e.week)}</span><button class="btn sm outline" data-jump="${e.week}:1">Open</button></li>`).join('')}</ul><p class="small muted">All the optional lessons are at the foot of the <button type="button" class="pu-linkbtn" data-nav="year">course map</button>.</p>`;
}
function exam(day) {
  const name = day.term === 5 ? 'the year-end final' : `the Term ${day.term} exam`;
  const best = Object.values(store.get().exams).filter(x => x.year === state.year && x.term === day.term).reduce((m, x) => Math.max(m, x.pct), 0);
  return `<p>Sit ${name}. No hints, and mixed questions from every week you have done.${best ? ` Your best so far is ${Math.round(best * 100)}%.` : ''}</p><button class="btn sm" data-nav="exams">Go to the exams</button>`;
}
const STEP = { plan: 'Choose a question and write your plan.', data: 'Take your measurements in the data notebook.', report: 'Write what you found, your answer and how sure you are.', mark: 'Mark your work with the rubric, ask someone else to mark it too, then make it better.', viva: 'Answer five questions out loud, without notes.' };
const capstone = day => `<p>${esc(day.tip || STEP[day.step])}</p><button class="btn sm" data-pu-capstone="${esc(day.step)}">Open my capstone</button>`;
const look = day => `<label class="question" for="puLook">${esc(day.ask)}</label><textarea class="pu-text" id="puLook" placeholder="Write a few sentences.">${esc(state.notes[key()] || '')}</textarea><button class="btn sm" data-pu-look>Save</button>`;
// Balancing equations, on the Lab's page (a chemistry year).
const equations = day => `<p>${esc(day.tip)}</p><button class="btn sm" data-pu-equations>Open the equations</button>`;
const BODY = { catchup, weak, sets, extras, exam, equations, capstone, look };

// An open week's revision picture. The pictures come with the later file (main.js, ensureLate).
export function openPage(year, week) {
  if (window.PU_PAGES) { const f = window.PU_PAGES[`${year}:${week}`]; return f ? figureHtml(f) : ''; }
  window.PU.ensureLate(); return '<p class="muted" role="status" data-pu-openpage>Loading the picture…</p>';
}
export function openWeekHtml(eyebrow) {
  const y = state.year, w = state.week, plan = openPlan(y, w), day = plan.days[state.day - 1], k = key(), done = !!state.done[k], skip = (courseOf(y).skipped || {})[w];
  const ds = dateSequence();
  return `<div class="pu-slot-page"><div class="eyebrow">${eyebrow}</div><div class="between"><div><h1>Open week</h1><p class="muted">${esc(plan.purpose)}</p></div><div class="row"><button class="btn outline sm" data-move="-1">← Previous</button>${posOf(y, w) < pathLength(y) || state.day < 5 ? '<button class="btn secondary sm" data-move="1">Next →</button>' : ''}</div></div>
  <div class="days" style="margin:14px 0 16px">${plan.days.map((d, i) => `<button class="day ${state.day === i + 1 ? 'active' : ''} ${state.done[key(w, i + 1)] ? 'done' : ''}" data-jump="${w}:${i + 1}"><span class="emoji" aria-hidden="true">${ICON[d.kind]}</span><b>DAY ${i + 1} ${state.done[key(w, i + 1)] ? '✓' : ''}</b><small>${posOf(y, w) ? prettyDate(ds[(posOf(y, w) - 1) * 5 + i]) : ''}</small><span class="small">${esc(d.title)}</span></button>`).join('')}</div>
  <section class="card pad section"><h2>${esc(day.title)}</h2>${BODY[day.kind](day)}<div class="row pu-openend">${done ? `<span class="pill good">✓ Day done</span><button class="btn sm outline" data-mark="${k}">Mark unfinished</button>` : `<button class="btn mint" data-mark="${k}">✓ Mark this day done</button>`}</div></section>
  ${boardOf(y) === 'cbse' ? `<section class="card pad section"><h2>Revise from one page</h2>${openPage(y, w)}</section>` : ''}
  <p class="small muted section">Open weeks are yours to use. ${skip ? 'You have chosen to pass over this one.' : 'If you don\'t need this one, pass over it and your next class moves on.'} <button type="button" class="pu-linkbtn" data-pu-skipweek="${w}">${skip ? 'Bring it back' : 'Pass over this week'}</button></p></div>`;
}

function saveLook() { const t = document.getElementById('puLook'); if (t) { state.notes[key()] = t.value.trim(); persist(); } }
// Marking the day done, or leaving the box, keeps what was written.
document.addEventListener('click', e => { if (e.target.closest && e.target.closest('[data-mark]')) saveLook(); }, true);
document.addEventListener('change', e => { if (e.target && e.target.id === 'puLook') saveLook(); });
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button'); if (!b) return;
  if (b.hasAttribute('data-pu-equations')) { window.PU.labsTab = 'equations'; navigate('labs'); return; }
  if (b.hasAttribute('data-pu-look')) { saveLook(); toast('Saved.'); return; }
  if (b.dataset.puSkipweek) {
    const w = Number(b.dataset.puSkipweek);
    updateCourse(state.year, c => { c.skipped = c.skipped || {}; if (c.skipped[w]) c.skipped[w] = 0; else c.skipped[w] = Date.now(); });
    draw();
  }
});
