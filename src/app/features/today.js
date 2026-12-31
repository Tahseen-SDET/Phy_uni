// The Today page: the next class on the stage, in the theme's own setting, with a Start button; the week as a string
// of lamps, with the streak; today's review; the road through the year; and the latest badge.
import { esc, fitFormulas } from '../core/dom.js';
import { pack, coverage, graphNode } from '../core/content.js';
import * as store from '../core/store.js';
import { yearInfo, yearName, gradeName, gradeOf, yearIn, isTrial } from '../core/subjects.js';
import { isOpenWeek, slotOf, posOf, weekLabel, weekRef, pathLength } from '../core/yearplan.js';
import { weekMinutes, hoursText, isoDay } from '../engine/study.js';
import { figureHtml } from './figures.js';
import { sceneHtml } from './scenes.js';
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

// ---------- the stage: the next class of one subject, in the theme's own setting ----------
const ICON = {
  physics: '<circle cx="12" cy="12" r="1.5"/><ellipse cx="12" cy="12" rx="9.5" ry="4"/><ellipse cx="12" cy="12" rx="9.5" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="4" transform="rotate(120 12 12)"/>',
  chemistry: '<path d="M9 3h6M10 3v6L4.8 18a2 2 0 0 0 1.7 3h11a2 2 0 0 0 1.7-3L14 9V3M7.5 14h9"/>',
  biology: '<path d="M5 19C4 10 10 4 20 4c0 10-6 16-15 15zM5 19l8-8"/>', maths: '<path d="M4 20V4l16 16zM8 16v-3l3 3z"/>'
};
const icon = id => `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">${ICON[id] || ICON.physics}</svg>`;
const PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M7 4.5l13 7.5-13 7.5z"/></svg>';
let lit = null;          // the subject on the stage, once the learner has picked one
let moved = false;       // it has just been picked: the light swings over (Movement: Full)

// What a class is called on its card: { title, sub, where, pic, steps, begun }.
function classInfo(year, c) {
  const y = yearInfo(year), w = getWeek(y, c.week), p = pack(year, c.week), isOpen = isOpenWeek(year, c.week), slot = slotOf(year, c.week);
  const plan = isOpen && openPlan(year, c.week), day = plan ? plan.days[c.day - 1] : null, steps = p && classSteps(p, c.day);
  return {
    title: isOpen ? `Open week: ${day ? day.title.toLowerCase() : 'catch up and revise'}` : w.weekTitle,
    sub: day ? plan.purpose : `${isResearch(year) ? RESEARCH_DAYS[c.day - 1] : DAY_NAME[c.day]}. About ${y.minutes} minutes.`,
    where: `${weekLabel({ year, week: c.week, code: slot && slot.code })} · Day ${c.day}`,
    pic: p && (p.hook.scene || p.hook.figure), steps, begun: !!steps && steps.some(x => x.done)
  };
}
// How a subject stands today: 'todo', 'begun', 'done' (a class of it is finished today), 'aside' or 'over' (no class left).
const standing = (p, many) => { if (!p.next) return 'over'; const x = classInfo(p.year, p.next); return x.begun ? 'begun' : many && p.done.length ? 'done' : many && p.aside ? 'aside' : 'todo'; };
const stageBox = (cls, label, words, pic, foot) => `<section class="hero ll-stage ${cls}" aria-label="${label}"><div class="ll-stage-in ${foot ? '' : 'solo'} ${moved ? 'll-swap' : ''}"><div class="ll-words">${words}</div>${sceneHtml(LOOK.p.style, pic && figureHtml({ ...pic, caption: undefined, alt: '' }))}</div>${foot || ''}</section>`;
// One subject's class for today. `many`: the grade has more than one subject, so the card names its own.
function stageCard(p, many, foot) {
  const { subject, year, next, done } = p, y = yearInfo(year), go = `data-pu-year="${esc(year)}"`, tag = many ? `${esc(subject.name)}${isTrial(year) ? ', trial' : ''} · ` : '';
  const how = standing(p, many), line = t => `<p class="ll-now">${tag ? `<span class="sr-only">${tag}</span>` : ''}${t}</p>`, cls = `pu-next ll-${how} pu-s-${esc(subject.id)}`;
  if (how === 'over') {
    const trial = isTrial(year), one = coverage(year).written === 1;
    return stageBox(cls, many ? `${esc(subject.name)}, finished` : 'Next class', `${line(esc(gradeName(year)))}<h2>${trial ? `You've finished the trial lesson${one ? '' : 's'}.` : `You've finished every class of the year.`}</h2><p>${trial ? `More ${esc(subject.study)} is on its way. The questions come back in your review.` : 'Revise with the unit sets, sit the final, or move on to the next year.'}</p><div class="row">${trial ? `<button class="btn white" ${go} data-nav="year">Look back at ${one ? 'it' : 'them'}</button>` : `<button class="btn white" ${go} data-nav="exams">Practice and exams</button><button class="btn pu-ghost" data-nav="catalog">Choose the next year</button>`}</div>`, null, foot);
  }
  const x = classInfo(year, next), jump = `${go} data-jump="${next.week}:${next.day}"`;
  if (how === 'done') {
    const [, w, d] = done[done.length - 1].split(':'), was = getWeek(y, Number(w)), p2 = pack(year, Number(w));
    return stageBox(cls + ' pu-classdone', `${esc(subject.name)}, done for today`, `${line('Done for today')}<h2><span aria-hidden="true">✓</span> ${esc(was.weekTitle)}, day ${d}</h2><p>Next in ${esc(subject.study)} is ${esc(weekRef(year, next.week))}, day ${next.day}${Number(w) === next.week ? '' : `: ${esc(x.title)}`}.</p><div class="row"><button class="btn pu-ghost" ${jump}>Take the next one now</button></div>`, p2 && (p2.hook.scene || p2.hook.figure), foot);
  }
  if (how === 'aside') return stageBox(cls + ' pu-classdone aside', `${esc(subject.name)}, not today`, `${line('Not today')}<h2>${esc(x.title)}, day ${next.day}</h2><p>It stays your next ${esc(subject.study)} class.</p><div class="row"><button class="btn pu-ghost" data-pu-aside="${subject.id}:off">Bring it back</button></div>`, x.pic, foot);
  return stageBox(cls, many ? esc(subject.name) + ', next class' : 'Next class', `${line(`${x.begun ? 'Carry on' : esc(LOOK.about().next)} · ${esc(x.where)}`)}<h2>${esc(x.title)}</h2><p>${esc(x.sub)}</p>${x.steps ? `<ol class="ll-steps" aria-label="Steps in this class">${x.steps.map(s => `<li class="${s.done ? 'done' : ''}">${esc(s.name)}<span class="sr-only">${s.done ? ', done' : ', to do'}</span></li>`).join('')}</ol>` : ''}<div class="row"><button class="btn white pu-start" ${jump}>${PLAY}${x.begun ? 'Continue' : 'Start class'}${many ? `<span class="sr-only">: ${esc(subject.study)}</span>` : ''}</button><button class="btn pu-ghost" ${go} data-nav="year">Course map</button>${many && !x.begun ? `<button class="btn pu-ghost" data-pu-aside="${subject.id}:on">Not today</button>` : ''}</div>`, x.pic, foot);
}
// Today's classes. In a grade with more than one subject, one is on the stage and the others are a tap away, in any order.
function stageHtml() {
  const plan = dayPlan(), many = gradeSubjects().length > 1;
  if (!many) return stageCard(plan[0], false);
  const how = plan.map(p => standing(p, true)), first = Math.max(0, ['begun', 'todo', 'done', 'aside', 'over'].map(h => how.indexOf(h)).find(i => i >= 0));
  const at = Math.max(0, plan.findIndex(p => p.subject.id === lit)), on = lit && plan[at].subject.id === lit ? at : first;
  const did = plan.filter(p => p.done.length).length;
  const small = (p, i) => ({ over: 'Year finished', done: 'Done for today', aside: 'Not today', begun: 'Carry on' })[how[i]] || weekRef(p.year, p.next.week).replace(/^./, c => c.toUpperCase()) + `, day ${p.next.day}`;
  const foot = `<div class="ll-subs" role="group" aria-label="Today's classes: ${did} of ${plan.length} done. Take them in any order.">${plan.map((p, i) => `<button type="button" class="ll-sub" data-ll-subj="${esc(p.subject.id)}" aria-pressed="${i === on}">${icon(p.subject.id)}<span><strong>${esc(p.subject.name)}${how[i] === 'done' ? ' <span class="tick" aria-hidden="true">✓</span>' : ''}</strong><small>${esc(small(p, i))}</small></span></button>`).join('')}${comingSubjects().map(s => `<div class="ll-sub soon">${icon(s.id)}<span><strong>${esc(s.name)}</strong><small>Lessons on the way</small></span></div>`).join('')}</div>`;
  return stageCard(plan[on], true, foot);
}

// ---------- the week: a string of lamps, one for each day with study in it ----------
let litBefore = null;     // how many lamps were on the last time the week was drawn: a new one comes on
const NUMBER = ['No', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven'], HANG = [4, 13, 19, 21, 19, 13, 4];
function weekCard() {
  const wk = weekMinutes(store.get().study || {}), goal = weekGoal(), s = currentStreak(), today = isoDay(Date.now()), N = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
  const pc = Math.min(100, Math.round(wk.total / goal * 100)), on = wk.days.filter(d => d.min).length, fresh = litBefore !== null && on > litBefore; litBefore = on;
  const say = !s.days ? 'Study today to start a streak.' : s.today ? (s.days === 1 ? 'You studied today. That\'s day 1.' : 'You studied today. Well done.') : `Study today to make it ${s.days + 1}.`;
  return `<section class="card pu-weekcard"><div class="ll-top"><h2>${on ? `${NUMBER[on]} lamp${on > 1 ? 's' : ''} lit this week` : 'This week\'s lamps'}</h2><span><b>${hoursText(wk.total)}</b> of ${hoursText(goal)}</span></div>
  <ol class="ll-week" aria-label="Study time each day this week">${wk.days.map((d, i) => `<li class="${d.iso === today ? 'today' : ''}"><i style="--d:${HANG[i]}" aria-hidden="true"></i><span class="ll-lamp ${d.min ? 'on' : ''} ${fresh && d.iso === today ? 'fresh' : ''}" aria-hidden="true"></span><b aria-hidden="true">${N[i].slice(0, 3)}</b><span class="sr-only">${N[i]}${d.iso === today ? ', today' : ''}: </span><small>${d.min ? `${d.min} min` : `<span class="sr-only">none</span>${d.iso === today ? '<span aria-hidden="true">today</span>' : ''}`}</small></li>`).join('')}</ol>
  <div class="bar" role="progressbar" aria-label="Weekly goal" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${pc}"><i style="width:${pc}%"></i></div>
  <p class="pu-streak"><span><strong>${s.days ? `${s.days} study day${s.days > 1 ? 's' : ''} in a row` : 'No streak yet'}</strong>. ${say}</span></p></section>`;
}

// ---------- the review: questions to bring back ----------
const pile = (n, title, text) => `<div class="ll-pile"><div class="ll-cards" aria-hidden="true"><i></i><i></i><b>${n}</b></div><div><h2>${title}</h2><p>${text}</p></div></div>`;
function reviewCard() {
  if (!store.isReady()) return `<section class="card pu-reviewcard">${pile('…', 'Review', 'Opening your records…')}</section>`;
  const r = dailyState(), n = r.pids.length, k = r.left.length;
  if (!r.ready) { loadReviewYears().then(ok => { if (ok.length && state.view === 'home' && !open) draw(); }); }
  if (!n) return `<section class="card pu-reviewcard">${pile('0', 'Nothing to review today', 'Questions you solve come back after 1, 3, 7, 21 and 60 days. Ones you were sure about but got wrong come back the next day.')}</section>`;
  if (!k) return `<section class="card pu-reviewcard done">${pile('✓', `Today's ${n} question${n > 1 ? 's are' : ' is'} done`, r.waiting ? `${r.waiting} more ${r.waiting > 1 ? 'are' : 'is'} waiting for the next days.` : 'Nothing else is waiting.')}${r.waiting ? '<button class="btn outline" data-pu-daily-more>Do a few more now</button>' : ''}</section>`;
  return `<section class="card pu-reviewcard">${pile(k, `Question${k > 1 ? 's' : ''} to bring back`, `<span class="sr-only">${k} ${r.done.length ? 'left' : 'for today'}. </span>${r.sure.length ? (r.sure.length === n ? 'Answers you were sure about and got wrong.' : `Starts with ${r.sure.length === 1 ? 'one' : r.sure.length} you were sure about and got wrong.`) : 'From weeks you have finished. Remembering them now is what makes them stick.'}`)}<button class="btn" data-pu-daily>${open ? 'Hide the questions' : r.done.length ? 'Carry on' : 'Start the review'}</button></section>`;
}

function badgeCard() {
  const b = badgeState();
  return `<section class="card pu-badgecard ll-badge"><span class="pu-badge-icon" aria-hidden="true">${b.latest ? b.latest.icon : '🏅'}</span><span><strong>${b.latest ? `Latest badge: ${esc(b.latest.name)}` : 'No badge yet'}</strong>${b.next ? `<br><span class="small muted">Next: ${esc(b.next.name)}. ${esc(b.next.how)}</span>` : ''}</span><button class="btn sm outline" data-nav="badges">All badges (${b.count} of ${b.total})</button></section>`;
}

const STATE_WORD = { done: 'finished', tested: 'tested out', now: 'you are here', started: 'started', known: 'known already', todo: 'not started' };
// Where the school calendar (Settings) puts today, for families that follow it.
function calendarLine(year) {
  const today = isoDay(Date.now()); if (state.start > today) return `<p class="small muted">Your school year starts on ${prettyDate(dateSequence()[0])}. You can begin sooner.</p>`;
  const n = Math.min(todaySlot(), pathLength(year) * 5), w = Math.floor((n - 1) / 5) + 1, d = (n - 1) % 5 + 1;
  return `<p class="small muted">By your calendar, today is week ${w}, day ${d}. <button type="button" class="pu-linkbtn small" data-pu-year="${esc(year)}" data-today>Go there</button></p>`;
}
const POST = '<svg class="ll-post" viewBox="0 0 64 86" aria-hidden="true" focusable="false"><path class="l" d="M20 26H44L60 86H4Z"/><path class="p" d="M32 26V86"/><path class="h" d="M16 28C16 14 24 8 32 8S48 14 48 28Z"/></svg>';
// The road through each subject's year. A trial lesson has none.
const roadsHtml = () => myYears().map(roadHtml).join('');
function roadHtml(year) {
  const y = yearInfo(year), go = `data-pu-year="${esc(year)}"`;
  if (!hasUnitPages(y.id) || isTrial(y.id)) return '';
  const us = units(y.id), here = us.find(u => u.state === 'now') || us[0], count = classCount(y.id);
  return `<section class="card section pu-road"><div class="ll-top"><h2>Your road through ${esc(yearName(y.id))}</h2><span><b>${count.done}</b> of ${count.total} classes done</span></div><ol>${us.map(u => { const pc = u.state === 'tested' ? 100 : Math.round(u.done / (u.total || 1) * 100); return `<li style="flex-grow:${u.weeks.length}"><button type="button" class="pu-seg-${u.state}" ${go} data-pu-unit="${u.number}" aria-label="Unit ${u.number}, ${esc(u.title)}: ${STATE_WORD[u.state]}, ${u.total ? `${u.done} of ${u.total} classes` : 'being written'}">${POST}<span class="bar"><i style="width:${pc}%"></i></span><b>${u.finished ? '✓' : u.number}</b></button></li>`; }).join('')}</ol><p class="small"><strong>Unit ${here.number}: ${esc(here.title)}</strong> · weeks ${here.from}–${here.to} · <button type="button" class="pu-linkbtn" ${go} data-pu-unit="${here.number}">Open the unit page</button></p>${calendarLine(y.id)}</section>`;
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
  v.innerHTML = `<div class="pu-today"><div class="ll-hello"><p class="ll-date">${new Date().toLocaleDateString(undefined, { weekday: 'long', day: 'numeric', month: 'long' })} · ${esc(gradeName(state.year))}</p><h1>${greeting()}${name ? ', ' + esc(name) : ''}</h1></div>${cov.written ? '' : `<p class="muted">${esc(y.name)} shows its syllabus so far: its titles, animations and resources are here, and its full lessons are still to be written.</p>`}
  ${stageHtml()}<div class="ll-duo">${weekCard()}${reviewCard()}</div>
  <div id="puDaily" ${daily ? '' : 'hidden'}>${daily ? `<section class="card pad section pu-warmup"><h2>Today's review</h2><p class="small muted">Try each one before you look anything up.</p>${daily}</section>` : ''}</div>
  ${who}${placementHtml()}${roadsHtml()}${badgeCard()}${backupCardHtml()}</div>`;
  moved = false;
}

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button'); if (!b) return;
  if (b.hasAttribute('data-pu-daily') || b.hasAttribute('data-pu-daily-go')) {
    open = b.hasAttribute('data-pu-daily-go') ? true : !open;
    if (state.view !== 'home') navigate('home'); else draw();
    if (open) { const el = document.getElementById('puDaily'); if (el) { el.scrollIntoView({ block: 'start' }); const f = el.querySelector('input, button.pu-opt, textarea'); if (f) f.focus({ preventScroll: true }); } }
    return;
  }
  if (b.dataset.llSubj) {
    if (lit !== b.dataset.llSubj) moved = true;
    lit = b.dataset.llSubj; const st = b.closest('.ll-stage'); st.outerHTML = stageHtml(); moved = false; fitFormulas();
    const back = document.querySelector(`[data-ll-subj="${lit}"]`); if (back) back.focus({ preventScroll: true });
    return;
  }
  if (b.dataset.puAside) { const [id, how] = b.dataset.puAside.split(':'); setAside(id, how === 'on'); lit = how === 'on' ? null : id; draw(); return; }
  if (b.hasAttribute('data-pu-daily-more')) { if (addMore()) open = true; draw(); return; }
  if (b.hasAttribute('data-pu-who-save') || b.hasAttribute('data-pu-who-skip')) {
    if (b.hasAttribute('data-pu-who-save')) saveWhoFrom(b.closest('.pu-who-card'), 'puHome');
    const pr = currentProfile(); if (pr && !pr.noName) { pr.noName = true; saveProfiles(); }
    if (state.view === 'home') draw();
  }
});
// Another theme: its own setting and words, without touching an open review.
document.addEventListener('pu:look', () => { const st = document.querySelector('#view-home.active .ll-stage'); if (st) st.outerHTML = stageHtml(); });
// Answered in the open review: update the card beside it without redrawing the questions.
document.addEventListener('pu:resolved', ev => {
  if (state.view !== 'home' || ev.detail.mode !== 'review') return;
  setTimeout(() => {
    const card = document.querySelector('#view-home .pu-reviewcard'); if (card) card.outerHTML = reviewCard();
    const w = document.querySelector('#view-home .pu-weekcard'); if (w) w.outerHTML = weekCard();
  }, 0);
});
