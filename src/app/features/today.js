// The Today page (U5): the next class with a Start button, minutes this week, the streak, today's review and the
// latest badge. A grade with more than one subject has a class card for each (see timetable.js).
import { esc } from '../core/dom.js';
import { pack, coverage, graphNode } from '../core/content.js';
import * as store from '../core/store.js';
import { yearInfo, yearName, gradeName, gradeOf, yearIn, isTrial } from '../core/subjects.js';
import { isOpenWeek, slotOf, posOf, weekLabel, weekRef, pathLength } from '../core/yearplan.js';
import { weekMinutes, hoursText, isoDay } from '../engine/study.js';
import { figureHtml } from './figures.js';
import { classSteps, units, hasUnitPages, startWeek, openPlan, classCount } from './course.js';
import { dayPlan, gradeSubjects, comingSubjects, myYears, setAside, weekGoal } from './timetable.js';
import { dailyState, dailyProblemsHtml, addMore, loadReviewYears } from './daily.js';
import { currentStreak, badgeState, checkBadges } from './badges.js';
import { setReviewing } from './studyClock.js';
import { backupCardHtml } from './settingsExtra.js';
import { whoFieldsHtml, saveWhoFrom } from './placement.js';

let open = false;        // the review questions are showing
const DAY_NAME = { 1: 'Explore and learn', 2: 'Worked examples and problems', 3: 'Predict and test with the animation', 4: 'Investigate and argue', 5: 'Exit check and reflection' };
const greeting = () => { const h = new Date().getHours(); return h < 5 ? 'Good evening' : h < 12 ? 'Good morning' : h < 17 ? 'Good afternoon' : 'Good evening'; };

const HERO = { physics: '', chemistry: 'pu-s-chem', biology: 'pu-s-bio', maths: 'pu-s-math', science: 'pu-s-sci' };
// What a class is called on its card: { title, sub, where, pic, steps, begun, minutes }.
function classInfo(year, c) {
  const y = yearInfo(year), w = getWeek(y, c.week), p = pack(year, c.week), isOpen = isOpenWeek(year, c.week), slot = slotOf(year, c.week);
  const plan = isOpen && openPlan(year, c.week), day = plan ? plan.days[c.day - 1] : null, steps = p && classSteps(p, c.day);
  return {
    title: isOpen ? `Open week: ${day ? day.title.toLowerCase() : 'catch up and revise'}` : w.weekTitle,
    sub: day ? plan.purpose : `${isResearch(year) ? RESEARCH_DAYS[c.day - 1] : DAY_NAME[c.day]}. About ${y.minutes} minutes.`,
    where: `${weekLabel({ year, week: c.week, code: slot && slot.code })} · Day ${c.day}`.toUpperCase(),
    pic: p && (p.hook.scene || p.hook.figure), steps, begun: !!steps && steps.some(x => x.done)
  };
}
// One subject's class for today. `many`: the grade has more than one subject, so each card names its own.
function nextCard({ subject, year, next, done, aside }, many) {
  const y = yearInfo(year), tag = many ? `${subject.icon} ${esc(subject.name.toUpperCase())}${isTrial(year) ? ' · TRIAL' : ''} · ` : '', go = `data-pu-year="${esc(year)}"`, look = HERO[subject.id] || '';
  if (!next) return `<section class="hero pu-next ${look}"><div><div class="eyebrow">${tag}${esc(gradeName(year))}</div><h2>${isTrial(year) ? `You've finished the trial lesson${coverage(year).written === 1 ? '' : 's'}.` : `You've finished every class of the year.`}</h2><p>${isTrial(year) ? `More ${esc(subject.study)} is on its way. The questions come back in your review.` : 'Revise with the unit sets, sit the final, or move on to the next year.'}</p><div class="row">${isTrial(year) ? `<button class="btn white" ${go} data-nav="year">Look back at ${coverage(year).written === 1 ? 'it' : 'them'}</button>` : `<button class="btn white" ${go} data-nav="exams">Practice and exams</button><button class="btn pu-ghost" data-nav="catalog">Choose the next year</button>`}</div></div></section>`;
  const x = classInfo(year, next), jump = `${go} data-jump="${next.week}:${next.day}"`;
  if (many && done.length && !x.begun) {
    const [, w, d] = done[done.length - 1].split(':'), was = getWeek(y, Number(w));
    return `<section class="card pad pu-classdone ${look}" aria-label="${esc(subject.name)}, done for today"><div><div class="eyebrow">${tag}DONE FOR TODAY</div><h2><span aria-hidden="true">✓</span> ${esc(was.weekTitle)}, day ${d}</h2><p class="small muted">Next in ${esc(subject.study)} is ${esc(weekRef(year, next.week))}, day ${next.day}${Number(w) === next.week ? '' : `: ${esc(x.title)}`}.</p></div><button class="btn sm outline" ${jump}>Take the next one now</button></section>`;
  }
  if (many && aside && !x.begun) return `<section class="card pad pu-classdone aside ${look}" aria-label="${esc(subject.name)}, not today"><div><div class="eyebrow">${tag}NOT TODAY</div><h2>${esc(x.title)}, day ${next.day}</h2><p class="small muted">It stays your next ${esc(subject.study)} class.</p></div><button class="btn sm outline" data-pu-aside="${subject.id}:off">Bring it back</button></section>`;
  return `<section class="hero pu-next ${look} ${x.pic ? 'has-pic' : ''} ${x.begun ? 'begun' : ''}" aria-label="${many ? esc(subject.name) + ', next class' : 'Next class'}"><div><div class="eyebrow">${tag}${x.begun ? 'CARRY ON' : 'NEXT CLASS'} · ${esc(x.where)}</div><h2>${esc(x.title)}</h2><p>${esc(x.sub)}</p>${x.steps ? `<ol class="pu-nsteps" aria-label="Steps in this class">${x.steps.map(s => `<li class="${s.done ? 'done' : ''}">${s.done ? '✓ ' : ''}${esc(s.name)}<span class="sr-only">${s.done ? ', done' : ', to do'}</span></li>`).join('')}</ol>` : ''}<div class="row"><button class="btn white pu-start" ${jump}>▶ ${x.begun ? 'Continue' : 'Start'}${many ? `<span class="sr-only"> ${esc(subject.study)}</span>` : ''}</button><button class="btn pu-ghost" ${go} data-nav="year">Course map</button>${many && !x.begun ? `<button class="btn pu-ghost" data-pu-aside="${subject.id}:on">Not today</button>` : ''}</div></div>${x.pic ? `<div class="pu-nextpic" aria-hidden="true">${figureHtml({ ...x.pic, caption: undefined, alt: '' })}</div>` : ''}</section>`;
}
// Today's classes: one card in a grade with one subject; in a grade with more, one for each, to take in any order.
function classesHtml() {
  const plan = dayPlan(), many = gradeSubjects().length > 1;
  if (!many) return `<div class="pu-nextwrap">${nextCard(plan[0], false)}</div>`;
  const did = plan.filter(p => p.done.length).length, soon = comingSubjects().map(s => s.name);
  return `<div class="pu-nextwrap"><div class="between pu-classhead"><h2>Today's classes</h2><span class="pill ${did === plan.length ? 'good' : ''}">${did} of ${plan.length} done</span></div>
  <p class="small muted">${plan.length > 1 ? 'One class a day in each subject. Take them in any order, or leave one: it stays next until you come back to it.' : 'You can add more subjects in Settings.'}</p>
  <div class="pu-classes n${plan.length}">${plan.map(p => nextCard(p, true)).join('')}</div>${soon.length ? `<p class="small muted">${soon.length > 1 ? soon.slice(0, -1).join(', ') + ' and ' + soon[soon.length - 1] : soon[0]} will join once ${soon.length > 1 ? 'their' : 'its'} lessons are written.</p>` : ''}</div>`;
}

function weekCard() {
  const wk = weekMinutes(store.get().study || {}), goal = weekGoal(), s = currentStreak(), today = isoDay(Date.now()), L = ['M', 'T', 'W', 'T', 'F', 'S', 'S'], N = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
  const top = Math.max(30, ...wk.days.map(d => d.min)), pc = Math.min(100, Math.round(wk.total / goal * 100));
  const words = wk.days.map((d, i) => d.min ? `${N[i]} ${d.min} minutes` : '').filter(Boolean).join(', ') || 'no study time yet';
  const say = !s.days ? 'Study today to start a streak.' : s.today ? (s.days === 1 ? 'You studied today. That\'s day 1.' : 'You studied today. Well done.') : `Study today to make it ${s.days + 1}.`;
  return `<section class="card pad pu-weekcard"><h2>This week</h2><div class="pu-bignum">${hoursText(wk.total)} <small>of ${hoursText(goal)}</small></div><div class="bar" role="progressbar" aria-label="Weekly goal" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${pc}"><i style="width:${pc}%"></i></div>
  <div class="pu-bars" role="img" aria-label="Minutes each day this week: ${esc(words)}">${wk.days.map((d, i) => `<span class="${d.iso === today ? 'today' : ''}"><i style="height:${d.min ? Math.max(8, Math.round(d.min / top * 100)) : 0}%"></i><b>${L[i]}</b></span>`).join('')}</div>
  <p class="pu-streak"><span aria-hidden="true">🔥</span> <span><strong>${s.days ? `${s.days} study day${s.days > 1 ? 's' : ''} in a row` : 'No streak yet'}</strong><br><span class="small muted">${say}</span></span></p></section>`;
}

function reviewCard() {
  if (!store.isReady()) return '<section class="card pad pu-reviewcard"><h2>Review</h2><p class="muted">Opening your records…</p></section>';
  const r = dailyState(), n = r.pids.length, k = r.left.length;
  if (!r.ready) { loadReviewYears().then(ok => { if (ok.length && state.view === 'home' && !open) draw(); }); }
  if (!n) return `<section class="card pad pu-reviewcard"><h2>Review</h2><p><strong>Nothing to review today.</strong></p><p class="small muted">Questions you solve come back after 1, 3, 7, 21 and 60 days, and ones you were sure about but got wrong come back the next day.</p></section>`;
  if (!k) return `<section class="card pad pu-reviewcard done"><h2>Review</h2><p><strong>✓ Today's ${n} question${n > 1 ? 's are' : ' is'} done.</strong></p><p class="small muted">${r.waiting ? `${r.waiting} more ${r.waiting > 1 ? 'are' : 'is'} waiting for the next days.` : 'Nothing else is waiting.'}</p>${r.waiting ? '<button class="btn sm outline" data-pu-daily-more>Do a few more now</button>' : ''}</section>`;
  return `<section class="card pad pu-reviewcard"><h2>Review</h2><div class="pu-bignum">${k} <small>question${k > 1 ? 's' : ''} ${r.done.length ? 'left' : 'for today'}</small></div>${r.sure.length ? `<p class="small">${r.sure.length === n ? 'Answers you were sure about and got wrong.' : `Starts with ${r.sure.length === 1 ? 'one' : r.sure.length} you were sure about and got wrong.`}</p>` : '<p class="small muted">From weeks you have finished. Remembering them now is what makes them stick.</p>'}<button class="btn sm" data-pu-daily>${open ? 'Hide the questions' : r.done.length ? 'Carry on' : 'Start the review'}</button></section>`;
}

function badgeCard() {
  const b = badgeState();
  return `<section class="card pad pu-badgecard"><h2>Latest badge</h2>${b.latest ? `<p class="pu-badgeline"><span class="pu-badge-icon" aria-hidden="true">${b.latest.icon}</span><span><strong>${esc(b.latest.name)}</strong><br><span class="small muted">${new Date(b.latest.at).toLocaleDateString(undefined, { day: 'numeric', month: 'long' })}</span></span></p>` : '<p class="muted">None yet.</p>'}${b.next ? `<p class="small"><strong>Next: ${esc(b.next.name)}.</strong> ${esc(b.next.how)}</p>` : ''}<button class="btn sm outline" data-nav="badges">All badges (${b.count} of ${b.total})</button></section>`;
}

const STATE_WORD = { done: 'finished', tested: 'tested out', now: 'you are here', started: 'started', known: 'known already', todo: 'not started' };
// Where the school calendar (Settings) puts today, for families that follow it.
function calendarLine(year) {
  const today = isoDay(Date.now()); if (state.start > today) return `<p class="small muted">Your school year starts on ${prettyDate(dateSequence()[0])}. You can begin sooner.</p>`;
  const n = Math.min(todaySlot(), pathLength(year) * 5), w = Math.floor((n - 1) / 5) + 1, d = (n - 1) % 5 + 1;
  return `<p class="small muted">By your calendar, today is week ${w}, day ${d}. <button type="button" class="pu-linkbtn small" data-pu-year="${esc(year)}" data-today>Go there</button></p>`;
}
// The road through each subject's year. A trial lesson has none.
const roadsHtml = () => myYears().map(roadHtml).join('');
function roadHtml(year) {
  const y = yearInfo(year), go = `data-pu-year="${esc(year)}"`;
  if (!hasUnitPages(y.id) || isTrial(y.id)) return '';
  const us = units(y.id), here = us.find(u => u.state === 'now') || us[0], count = classCount(y.id);
  return `<section class="card pad section pu-road"><div class="between"><h2>Your road through ${esc(yearName(y.id))}</h2><span class="small muted">${count.done} of ${count.total} classes done</span></div><ol>${us.map(u => { const pc = u.state === 'tested' ? 100 : Math.round(u.done / (u.total || 1) * 100); return `<li style="flex-grow:${u.weeks.length}"><button type="button" class="pu-seg-${u.state}" ${go} data-pu-unit="${u.number}" aria-label="Unit ${u.number}, ${esc(u.title)}: ${STATE_WORD[u.state]}, ${u.total ? `${u.done} of ${u.total} classes` : 'being written'}"><span class="bar"><i style="width:${pc}%"></i></span><b>${u.finished ? '✓' : u.number}</b></button></li>`; }).join('')}</ol><p class="small"><strong>Unit ${here.number}: ${esc(here.title)}</strong> · weeks ${here.from}–${here.to} · <button type="button" class="pu-linkbtn" ${go} data-pu-unit="${here.number}">Open the unit page</button></p>${calendarLine(y.id)}</section>`;
}

// What the placement check found: where to start, and what to patch first (J2).
function placementHtml() {
  // The check asks about physics, so it speaks of the grade's physics year.
  const d = store.get(), pl = d.placement, y = yearInfo(yearIn('physics', state.year)), go = `data-pu-year="${esc(y.id)}"`, cov = coverage(y.id), start = posOf(y.id, startWeek(y.id)) || 1;
  if (!pl) return countDone() > 0 || start > 1 ? '' : `<section class="card pad section pu-slim"><div><h2>Not sure where to start?</h2><p class="small muted">A short check finds your year${hasUnitPages(y.id) ? ' and your starting week' : ''}, so you skip what you already know.</p></div><button class="btn sm outline" data-pu-placement>Find my start</button></section>`;
  if (Date.now() - pl.at > 14 * 86400000 && countDone() > 0) return '';
  const name = YEAR_BY_ID[pl.year] ? YEAR_BY_ID[pl.year].name : pl.year, gaps = (pl.gaps || []).map(t => graphNode(t)).filter(Boolean).map(n => n.name);
  return `<section class="card pad section pu-slim"><div><h2>Suggested start: ${esc(name)}${pl.year === y.id && start > 1 ? `, week ${start}` : ''}</h2><p class="small muted">From your check on ${new Date(pl.at).toLocaleDateString(undefined, { day: 'numeric', month: 'long' })}.${gaps.length ? ` Topics to patch first: ${esc(gaps.slice(0, 4).join(', '))}. Find them under Course, Topics.` : ''}</p></div><div class="row">${pl.year === y.id && hasUnitPages(y.id) && start === 1 && cov.written ? `<button class="btn sm outline" ${go} data-pu-findweek>Find my starting week</button>` : ''}<button class="btn sm outline" data-pu-placement>Take it again</button></div></section>`;
}

export function renderToday(v) {
  const y = yearInfo(gradeOf(state.year)) || currentYear(), pr = currentProfile(), name = isDefaultLearnerName(pr.name) ? '' : pr.name, cov = coverage(y.id);
  if (store.isReady()) checkBadges({ quiet: true });
  const daily = open && store.isReady() ? dailyProblemsHtml() : '';
  if (!daily) open = false;
  setReviewing(open);
  const firstRun = typeof IS_FIRST_RUN !== 'undefined' && IS_FIRST_RUN;   // the welcome already asks for the name
  const who = !firstRun && isDefaultLearnerName(pr.name) && !pr.noName ? `<section class="card pad section pu-who-card"><h2>Make LampLite yours</h2><p class="small muted">Add your name and pick an avatar. They show at the top of every page.</p>${whoFieldsHtml('puHome')}<div class="row"><button type="button" class="btn sm" data-pu-who-save>Save</button><button type="button" class="btn sm outline" data-pu-who-skip>Not now</button></div></section>` : '';
  v.innerHTML = `<div class="pu-today"><div class="eyebrow">${new Date().toLocaleDateString(undefined, { weekday: 'long', day: 'numeric', month: 'long' })} · ${esc(gradeName(state.year))}</div><h1>${greeting()}${name ? ', ' + esc(name) : ''}</h1>${cov.written ? '' : `<p class="muted">${esc(y.name)} shows its syllabus so far: its titles, animations and resources are here, and its full lessons are still to be written.</p>`}
  <div class="pu-today-grid">${classesHtml()}${reviewCard()}${weekCard()}${badgeCard()}</div>
  <div id="puDaily" ${daily ? '' : 'hidden'}>${daily ? `<section class="card pad section pu-warmup"><h2>Today's review</h2><p class="small muted">Try each one before you look anything up.</p>${daily}</section>` : ''}</div>
  ${who}${placementHtml()}${roadsHtml()}${backupCardHtml()}</div>`;
}

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button'); if (!b) return;
  if (b.hasAttribute('data-pu-daily') || b.hasAttribute('data-pu-daily-go')) {
    open = b.hasAttribute('data-pu-daily-go') ? true : !open;
    if (state.view !== 'home') navigate('home'); else draw();
    if (open) { const el = document.getElementById('puDaily'); if (el) { el.scrollIntoView({ block: 'start' }); const f = el.querySelector('input, button.pu-opt, textarea'); if (f) f.focus({ preventScroll: true }); } }
    return;
  }
  if (b.dataset.puAside) { const [id, how] = b.dataset.puAside.split(':'); setAside(id, how === 'on'); draw(); return; }
  if (b.hasAttribute('data-pu-daily-more')) { if (addMore()) open = true; draw(); return; }
  if (b.hasAttribute('data-pu-who-save') || b.hasAttribute('data-pu-who-skip')) {
    if (b.hasAttribute('data-pu-who-save')) saveWhoFrom(b.closest('.pu-who-card'), 'puHome');
    const pr = currentProfile(); if (pr && !pr.noName) { pr.noName = true; saveProfiles(); }
    if (state.view === 'home') draw();
  }
});
// Answered in the open review: update the card beside it without redrawing the questions.
document.addEventListener('pu:resolved', ev => {
  if (state.view !== 'home' || ev.detail.mode !== 'review') return;
  setTimeout(() => {
    const card = document.querySelector('#view-home .pu-reviewcard'); if (card) card.outerHTML = reviewCard();
    const w = document.querySelector('#view-home .pu-weekcard'); if (w) w.outerHTML = weekCard();
  }, 0);
});
