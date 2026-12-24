// The class and textbook pages for weeks that have a written week pack.
import { esc, rich, para, tex, toast } from '../core/dom.js';
import { pack, packById, indexed, visibleIndexed, unwrittenSlot, yearReady, yearLoading, ensureYear } from '../core/content.js';
import { slotOf, isExtraWeek, isAdditional, unitsOf, extrasOf, additionalOf, slotLine, trackName, posOf, onPath, stepClass, isWaiting, goFurther, weekLabel, boardList, boardOf } from '../core/yearplan.js';
import * as store from '../core/store.js';
import { problemList, renderProblem, setDataProvider, tableHtml } from '../engine/problems.js';
import { exitResult, topicMastery } from '../engine/mastery.js';
import { predictionCard, predictionLocked, predictionTested, classKey, predictionInfo } from './predictLab.js';
import { outputFor } from '../engine/predict.js';
import { dayStages, finishCheck, words, MIN_IDEA_WORDS, MIN_REFLECTION_WORDS, DAY_PRACTICE, dayProblems, dayChallenges, hasDays } from '../engine/dayplan.js';
import { figureHtml, exploreBlock } from './figures.js';
import { speakable } from '../engine/speech.js';
import { reviewLineHtml } from './daily.js';
import { openWeekHtml } from './openWeek.js';
import { openPlan, unitOfWeek, hasUnitPages, setWeek, unitSet, unitSetReady, nextFor } from './course.js';
import { weekTags, tagsHtml } from '../core/boards.js';
import { openDatasetFor } from './notebook.js';
import { graphName } from './atlasMap.js';
import { problemSetHtml } from './problemSets.js';

// Day 4 analysis problems are checked against the learner's own measurements (two or more rows in the
// week's notebook table), or the pack's sample results until there are some.
setDataProvider(packId => {
  const pk = packById(packId);   // by id: a pack's week number can change (Grade 9's new order), its id cannot
  const own = (((store.get() || {}).notebook || {}).datasets || {})['pack-' + packId];
  const rows = own ? own.rows.filter(r => r.filter(v => Number.isFinite(parseFloat(v))).length >= 2) : [];
  if (rows.length >= 2) return { rows, sample: false };
  if (pk && pk.investigation && pk.investigation.sample) return { rows: pk.investigation.sample.map(r => r.map(String)), sample: true };
  return null;
});

const DAY_PLAN = {
  1: { label: 'Explore and learn' },
  2: { label: 'Worked examples and problems' },
  3: { label: 'Predict and test with the animation' },
  4: { label: 'Investigate and argue' },
  5: { label: 'Exit check and reflection' }
};

export const currentPack = () => pack(state.year, state.week);
export const isDraft = p => !p.review || p.review.status !== 'published';
export const draftBadge = p => isDraft(p) ? '<span class="pill warn" title="Written with AI help; a physics teacher has not reviewed it yet.">Draft · awaiting teacher review</span>' : '<span class="pill good">Teacher-reviewed</span>';

export function exitStatus(p) {
  return exitResult(store.get().attempts, p.id, p.exit.map(e => e.id));
}

// The line above a week's title: its term and unit, and for Grade 9 its slot (code, track, CBSE chapter).
function eyebrowFor(p, brief) {
  const s = slotOf(state.year, state.week), u = unitOfWeek(state.year, state.week);
  if (!u) return isExtraWeek(state.year, state.week) ? `EXTRA WEEK · ${esc(p ? p.unit : '')}` : isAdditional(state.year, state.week) ? `ADDITIONAL UNIT · ${esc(s.code)} · ${esc(p ? p.unit : '')}` : `OFF YOUR PATH · ${esc([s && s.code, s && trackName(s.track)].filter(Boolean).join(' · '))}`;
  return `${termName(state.week)} · UNIT ${u.number}${s ? ' · ' + esc(brief ? [s.code, trackName(s.track)].filter(Boolean).join(' · ') : slotLine(s)) : ''}`;
}
// An Extra week whose lessons were rewritten as Additional units says where the newer ones are.
function newerHtml(p) {
  const list = isExtraWeek(p.year, p.week) ? additionalOf(p.year).filter(a => (a.reworks || []).includes(p.week) && visibleIndexed(p.year, a.week)) : [];
  return list.length ? `<p class="small">These are the older lessons. The newer, fuller ones: ${list.map(a => `<button type="button" class="pu-linkbtn" data-jump="${a.week}:1">${esc(a.code)} · ${esc(a.title)}</button>`).join(', ')}</p>` : '';
}
function header(p) {
  const y = currentYear(), day = state.day, dates = dateSequence(), n = posOf(p.year, p.week), off = !n, dateOf = d => n ? prettyDate(dates[(n - 1) * 5 + d - 1]) : '', slot = slotOf(p.year, p.week);
  const first = !stepClass(p.year, p.week, day, -1), last = !stepClass(p.year, p.week, day, 1);
  const ex = exitStatus(p);
  const dayBtns = [1, 2, 3, 4, 5].map(d => `<button class="day ${day === d ? 'active' : ''} ${state.done[key(state.week, d)] ? 'done' : ''}" data-jump="${state.week}:${d}"><span class="emoji">${DAY_EMOJI[d - 1]}</span><b>DAY ${d} ${state.done[key(state.week, d)] ? '✓' : ''}</b><small>${dateOf(d)}</small><span class="small">${esc(DAY_PLAN[d].label)}</span></button>`).join('');
  const mastery = p.covers.map(t => { const m = topicMastery(store.get().attempts, t); return `<span class="pu-mchip ${m.mastered ? 'ok' : m.value !== null && m.value < 0.5 ? 'low' : ''}" title="Mastery of ${esc(graphName(t))}">${esc(graphName(t))}: ${m.value === null ? 'not started' : Math.round(m.value * 100) + '%'}${m.mastered ? ' ✓' : ''}</span>`; }).join('');
  return `<div class="eyebrow">${eyebrowFor(p, true)}</div><div class="between"><div><h1>${esc(p.title)}</h1><p class="muted">${esc(DAY_PLAN[day].label)}${off ? isExtraWeek(p.year, p.week) ? ' · an Extra week, off your path' : isAdditional(p.year, p.week) ? ' · an optional unit, off your path' : ' · off your path' : ' · ' + dateOf(day)} · suggested class time ${y.minutes} min</p></div><div class="row"><button class="btn outline sm" data-move="-1" ${first ? 'disabled' : ''}>← Previous</button><button class="btn secondary sm" data-move="1" ${last ? 'disabled' : ''}>Next class →</button></div></div>
  <div class="pu-status">${draftBadge(p)}<span class="pill ${ex.passed ? 'good' : ''}">Exit check: ${ex.answered ? `${ex.correct}/${ex.total}${ex.passed ? ' · passed' : ''}` : 'not taken'}</span>${mastery}</div>
  <div class="pu-tagrow">${tagsHtml(weekTags(p.year, p.week))}${!off && hasUnitPages(p.year) ? `<button type="button" class="pu-linkbtn small" data-pu-unit="${unitOfWeek(p.year, p.week).number}">About this unit</button>` : ''}</div>
  ${slot && slot.standIn ? `<p class="small muted">These are older lessons, standing in for ${esc(slot.code)} (${esc((additionalOf(p.year).find(a => a.code === slot.code) || {}).title || '')}) until its own are written.</p>` : ''}
  ${newerHtml(p)}
  <div class="days" style="margin:14px 0 16px">${dayBtns}</div>`;
}

function outcomesHtml(p) {
  return `<div class="card pad section"><h3>By the end of this week</h3><ul class="pu-outcomes">${p.outcomes.map(o => `<li>${rich(o.text)}</li>`).join('')}</ul>${p.prerequisites.length ? `<p class="small muted">Builds on: ${p.prerequisites.map(t => esc(graphName(t))).join(' · ')}</p>` : ''}</div>`;
}

function hookHtml(p) {
  const saved = store.get().hooks[p.id];
  return `<div class="card pad section pu-hook"><div class="eyebrow">START WITH YOUR OWN IDEA</div><p class="question">${rich(p.hook.question)}</p>${p.hook.scene ? figureHtml(p.hook.scene) : ''}${saved ? `<div class="note-box"><strong>Your first idea</strong><p>${esc(saved.text)}</p></div>${p.hook.reveal ? `<div class="callout green"><strong>What physics says</strong>${para(p.hook.reveal)}${p.hook.figure ? figureHtml(p.hook.figure) : ''}</div>` : ''}` : `<textarea class="pu-text" id="puHookText" placeholder="I think… because…" aria-label="Your first idea"></textarea><div class="row"><button class="btn" data-pu-hook="${esc(p.id)}">Lock in my idea</button><span class="small muted">The explanation opens once you have written your guess. A wrong first idea is fine: it is how physicists start.</span></div>`}</div>`;
}

const eqsHtml = p => (p.keyEquations || []).length ? `<h3>Key equations</h3><div class="pu-eqs">${p.keyEquations.map(e => `<div class="pu-eq"><div>${tex(e.tex, true)}</div><p class="small">${rich(e.meaning)}</p></div>`).join('')}</div>` : '';
// Version 2: an illustrated chapter (sections with figures and explorable figures), then the key points.
function chapterHtml(p) {
  const secs = p.chapter.map((c, i) => `${c.heading ? `<h3>${esc(c.heading)}</h3>` : ''}${para(c.text)}${c.figure ? figureHtml(c.figure) : ''}${c.explore ? exploreBlock(c.explore, p.id + ':x' + i) : ''}${c.after ? para(c.after) : ''}`).join('');
  return `<div class="card pad section reading pu-chapter"><div class="eyebrow">THE CHAPTER</div><h2>${esc(p.title)}</h2>${secs}${eqsHtml(p)}<div class="callout"><strong>In short</strong><ul class="pu-outcomes">${p.explanation.map(s => `<li>${rich(s)}</li>`).join('')}</ul></div>${additionalHtml(p)}</div>`;
}
// Additional sections (ICSE and IGCSE topics CBSE leaves out): folded, and never needed to finish a day. One that the
// learner's own board teaches this year is open, and says so.
function additionalHtml(p) {
  const b = boardOf(p.year), asks = { icse: /(^|; )ICSE 9\b/, igcse: /(^|; )IGCSE\b/ }[b];
  return (p.additional || []).map(a => { const mine = !!asks && asks.test(a.from); return `<details class="pu-additional" ${mine ? 'open' : ''}><summary><strong>${mine ? '' : 'Additional: '}${esc(a.title)}</strong> <span class="small muted">· ${esc(a.from)} · ${mine ? 'part of your course' : 'optional'}</span></summary>${para(a.body)}${a.figure ? figureHtml(a.figure) : ''}${a.problems && a.problems.length ? `<h4>Try it</h4>${problemList(a.problems, { mode: 'practice', ctx: { packId: p.id } })}` : ''}</details>`; }).join('');
}
// Day 4: the week's Toolkit skill, practised by the problems marked 🧰.
const toolkitHtml = p => p.toolkit ? `<div class="callout pu-toolkit"><strong>🧰 Toolkit skill: ${esc(p.toolkit.skill)}</strong>${para(p.toolkit.text)}</div>` : '';
function conceptHtml(p) {
  const locked = !store.get().hooks[p.id];
  if (locked) return `<div class="card pad section pu-locked"><h3>${p.chapter ? 'The chapter' : 'The explanation'}</h3><p class="muted">Write and lock in your first idea above to open the ${p.chapter ? 'chapter' : 'explanation'}.</p></div>`;
  if (p.chapter) return chapterHtml(p);
  return `<div class="card pad section reading"><div class="eyebrow">THE IDEA</div><h2>${esc(p.title)}</h2>${para(p.coreIdea)}${p.picture ? figureHtml(p.picture) : ''}<h3>How it works, step by step</h3><ol class="pu-steps">${p.explanation.map(s => `<li>${rich(s)}</li>`).join('')}</ol>${(p.keyEquations || []).length ? `<h3>Key equations</h3><div class="pu-eqs">${p.keyEquations.map(e => `<div class="pu-eq"><div>${tex(e.tex, true)}</div><p class="small">${rich(e.meaning)}</p></div>`).join('')}</div>` : ''}</div>`;
}

function misconceptionsHtml(p) {
  const votes = store.get().misconceptionVotes;
  return `<div class="card pad section"><div class="eyebrow">AGREE OR DISAGREE?</div><h3>Three claims people often believe</h3><p class="small muted">Decide first. The explanation appears after you vote.</p>${p.misconceptions.map(m => {
    const v = votes[p.id + ':' + m.id];
    return `<div class="pu-claim"><p><strong>“${rich(m.claim)}”</strong></p>${v ? `<p class="small">You said: <strong>${v === 'agree' ? 'Agree' : 'Disagree'}</strong>${v === 'agree' ? ' <span class="pill warn">a common trap</span>' : ' <span class="pill good">well spotted</span>'}</p><div class="callout gold">${para(m.whyWrong)}</div>` : `<div class="row"><button class="btn sm outline" data-pu-vote="${esc(p.id + ':' + m.id)}:agree">Agree</button><button class="btn sm outline" data-pu-vote="${esc(p.id + ':' + m.id)}:disagree">Disagree</button></div>`}</div>`;
  }).join('')}</div>`;
}

function vocabHtml(p) {
  return `<details class="card pad section study-depth"><summary><strong>Vocabulary: six terms</strong></summary><div class="pu-vocab">${p.vocabulary.map(([t, d]) => `<div class="pu-vcard"><strong>${rich(t)}</strong><p class="small">${rich(d)}</p></div>`).join('')}</div></details>`;
}

// Worked examples. Version 2 steps think aloud: each is marked plan, draw, choose, solve or check, and may
// carry a figure. One example may stop part-way with "your turn": a problem for the learner, after which
// the rest of the solution can be shown.
const KIND = { plan: 'Plan', draw: 'Draw', choose: 'Choose', solve: 'Solve', check: 'Check' };
export const stepText = s => typeof s === 'string' ? s : s.text;
const stepHtml = s => typeof s === 'string' ? `<li>${rich(s)}</li>` : `<li><span class="pu-wkind">${esc(KIND[s.kind] || s.kind || '')}</span><div>${rich(s.text)}${s.figure ? figureHtml(s.figure) : ''}</div></li>`;
const triedTurn = pr => store.get().attempts.some(a => a.pid === pr.id);
function workedHtml(p) {
  const seen = store.get().worked[p.id] || {}, n = p.workedExamples.length;
  const words = ['', 'One', 'Two', 'Three', 'Four', 'Five'];
  return `<div class="card pad section"><div class="eyebrow">WORKED EXAMPLES · TRY FIRST</div><h2>${words[n] || n} worked example${n === 1 ? '' : 's'}</h2><p class="small muted">Read the situation and attempt it in your notebook. Then reveal the solution one step at a time.</p>${p.workedExamples.map((w, i) => {
    const shown = seen[i] || 0, v2 = typeof w.steps[0] !== 'string', yt = w.yourTurn;
    const list = `<ol class="${v2 ? 'pu-wsteps' : 'pu-steps'}">${w.steps.slice(0, shown).map(stepHtml).join('')}</ol>`;
    let more;
    if (shown >= w.steps.length) more = `<p><strong>Answer:</strong> ${rich(w.answer)}</p>${w.commonSlip ? `<p class="small"><span class="pill warn">Common slip</span> ${rich(w.commonSlip)}</p>` : ''}`;
    else if (yt && shown >= yt.after) more = `<div class="pu-yourturn"><div class="eyebrow">YOUR TURN</div><p class="small">Finish the solution yourself, then compare with the rest of it.</p>${renderProblem(yt.problem, { mode: 'practice', ctx: { packId: p.id } })}${triedTurn(yt.problem) ? `<button class="btn sm secondary" data-pu-step="${esc(p.id)}:${i}">Show the rest of the solution</button>` : ''}</div>`;
    else more = `<button class="btn sm secondary" data-pu-step="${esc(p.id)}:${i}">${shown ? 'Show the next step' : 'I have tried it: show step 1'}</button>`;
    return `<div class="pu-worked"><h3>${i + 1}. ${esc(w.title)}${yt ? ' <span class="pill">Finish it yourself</span>' : ''}</h3>${para(w.situation)}${w.figure ? figureHtml(w.figure) : ''}${list}${more}</div>`;
  }).join('')}</div>`;
}

function practiceHtml(p, day) {
  const intro = '<p class="small muted">Check your answer, say how sure you are, and use hints only after a real attempt. Each hint unlocks after another try or a minute of thinking.</p>';
  if (!hasDays(p)) {
    const [a, b] = DAY_PRACTICE[day];
    const list = p.problems.slice(a, b);
    if (!list.length) return '';
    return `<div class="card pad section"><div class="eyebrow">PROBLEM SET · DAY ${day}</div><h2>Practice problems</h2>${intro}${problemList(list, { mode: 'practice', ctx: { packId: p.id }, start: a })}</div>`;
  }
  const list = dayProblems(p, day), ch = dayChallenges(p, day);
  if (!list.length && !ch.length) return '';
  const start = [1, 2, 3, 4].filter(d => d < day).reduce((n, d) => n + dayProblems(p, d).length + dayChallenges(p, d).length, 0);
  return `<div class="card pad section"><div class="eyebrow">PROBLEM SET · DAY ${day}</div><h2>Practice problems</h2>${intro}${day === 4 ? toolkitHtml(p) : ''}${problemList(list, { mode: 'practice', ctx: { packId: p.id }, start })}${ch.length ? `<div class="pu-challenge"><h3>Challenge</h3><p class="small muted">Harder, and not needed to finish the day. Try it if you have time.</p>${problemList(ch, { mode: 'practice', ctx: { packId: p.id }, start: start + list.length })}</div>` : ''}</div>`;
}

// The last week of a unit: an optional mixed set that connects the unit's weeks (C8).
function unitSetHtml(p) {
  const unit = unitOfWeek(p.year, p.week); if (!unit || setWeek(p.year, unit) !== p.week) return '';
  if (!unitSetReady(p.year, unit)) { ensureYear(p.year).then(ok => { if (ok && state.view === 'class') draw(); }); return '<div class="card pad section pu-unitset"><p class="muted">Getting the unit\'s mixed problems ready…</p></div>'; }
  const u = unitSet(p.year, unit);
  if (!u || !u.problems.length) return '';
  return `<div class="card pad section pu-unitset"><div class="eyebrow">UNIT ${unit.number} · MIXED PROBLEM SET</div><h2>${esc(u.title)}</h2>${u.intro ? para(u.intro) : ''}<p class="small muted">Optional, and not needed to finish the week. The problems mix the whole unit, so they are good practice before a term exam.</p>${problemList(u.problems, { mode: 'practice', ctx: { packId: p.id } })}</div>`;
}

function investigationHtml(p) {
  const inv = p.investigation;
  return `<div class="card pad section"><div class="eyebrow">INVESTIGATION</div><h2>${rich(inv.question)}</h2><div class="pu-vars"><div><strong>Change</strong><p>${rich(inv.independent)}</p></div><div><strong>Measure</strong><p>${rich(inv.dependent)}</p></div><div><strong>Keep the same</strong><ul>${inv.controlled.map(c => `<li>${rich(c)}</li>`).join('')}</ul></div></div>${inv.figure ? `<h3>The set-up</h3>${figureHtml(inv.figure)}` : ''}<h3>Method</h3><ol>${inv.method.map(m => `<li>${rich(m)}</li>`).join('')}</ol><div class="alert"><strong>Safety:</strong> ${rich(inv.safety)}</div><h3>Analysis</h3>${para(inv.analysis)}${inv.sample ? `<details class="pu-sample"><summary>Sample results, if you could not measure</summary>${tableHtml({ columns: inv.columns.map(c => [c.name, c.unit]), rows: inv.sample })}<p class="small muted">Today's analysis problems use your own measurements once you have entered at least two rows; until then they use these.</p></details>` : ''}<div class="row"><button class="btn" data-pu-notebook="${esc(p.id)}">📈 Open this investigation in the data notebook</button>${inv.sensorLab ? `<button class="btn outline" data-pu-sensorlab="${esc(inv.sensorLab)}">📱 Use a phone-sensor tool</button>` : ''}</div></div>`;
}

function judgeHtml(p) {
  const j = p.judge, pick = store.get().judges[p.id];
  return `<div class="card pad section"><div class="eyebrow">JUDGE THE EXPLANATION</div><h3>${rich(j.situation)}</h3><div class="pu-judge"><div class="note-box ${pick ? (j.better === 'a' ? 'pu-better' : '') : ''}">${rich(j.a)}</div><div class="note-box ${pick ? (j.better === 'b' ? 'pu-better' : '') : ''}">${rich(j.b)}</div></div>${pick ? `<p>You chose <strong>${pick.choice === 'a' ? 'the first' : 'the second'}</strong> explanation${pick.choice === j.better ? ' <span class="pill good">agreed</span>' : ' <span class="pill warn">look again</span>'}.</p>${pick.reason ? `<p class="small">Your reason: ${esc(pick.reason)}</p>` : ''}<div class="callout green">${para(j.why)}</div>` : `<textarea class="pu-text" id="puJudgeReason" placeholder="Which is better, and why? Name the physics." aria-label="Your reason"></textarea><div class="row"><button class="btn sm" data-pu-judge="${esc(p.id)}:a">The first is better</button><button class="btn sm" data-pu-judge="${esc(p.id)}:b">The second is better</button></div>`}</div>`;
}

function exitHtml(p) {
  const ex = exitStatus(p);
  return `<div class="card pad section" id="puExit"><div class="eyebrow">EXIT CHECK · ${p.exit.length} QUESTIONS</div><h2>Show what you can do</h2><p>Score 80% or more to complete the week. Hints are allowed, but a hint or a second try lowers the mastery score for that question.</p><p>${ex.answered ? `Latest result: <strong>${ex.correct} of ${ex.total}</strong> ${ex.passed ? '<span class="pill good">Week complete</span>' : '<span class="pill warn">Not yet 80%</span>'}` : '<span class="pill">Not taken yet</span>'}</p>${problemList(p.exit, { mode: 'exit', ctx: { packId: p.id } })}${ex.answered && !ex.passed ? `<button class="btn outline sm" data-pu-retake-exit="${esc(p.id)}">Retake the exit check</button>` : ''}</div>`;
}

function puzzleHtml(p) {
  const saved = store.get().puzzles[p.id];
  return `<div class="card pad section"><div class="eyebrow">OPEN PUZZLE OF THE WEEK</div><p class="question">${rich(p.puzzle.question)}</p>${p.puzzle.figure ? figureHtml(p.puzzle.figure) : ''}<p class="small muted">There is no single right answer. Write how you would attack it.</p><textarea class="pu-text" id="puPuzzleText" aria-label="Your approach">${esc(saved ? saved.text : '')}</textarea><div class="row"><button class="btn sm" data-pu-puzzle="${esc(p.id)}">Lock in my approach</button></div>${saved && saved.text && saved.text.length > 20 ? `<div class="callout green"><strong>One way a physicist might approach it</strong>${para(p.puzzle.approach)}</div>` : '<p class="small muted">A physicist\'s approach appears after you lock in at least a sentence of your own.</p>'}</div>`;
}

// While a year's packs are still downloading (hosted site), show a short holding card instead of the template.
function pendingHtml() {
  const e = visibleIndexed(state.year, state.week);
  const offline = !navigator.onLine && !yearLoading(state.year);
  return `<div class="card pad section pu-pending"><div class="eyebrow">${esc(weekLabel({ year: state.year, week: state.week })).toUpperCase()}</div><h2>${esc(e ? e.title : '')}</h2><p>${offline ? 'This year\'s lessons have not been downloaded to this device yet. Connect to the internet once and they will be kept for offline use.' : 'Loading this week\'s lessons…'}</p>${offline ? '<button class="btn sm" data-pu-retry-year>Try again</button>' : ''}</div>`;
}
const isPending = () => !yearReady(state.year, state.week) && !!visibleIndexed(state.year, state.week);
document.addEventListener('click', e => { if (e.target.closest && e.target.closest('[data-pu-retry-year]')) { pack(state.year, state.week); draw(); } });

// ---------- Grade 9 weeks without a pack: still being written, or open ----------
// Learners can still move on: the page links to the weeks around it, revision and the Extra weeks.
function slotPageHtml() {
  if (state.view === 'class' && openPlan(state.year, state.week)) return openWeekHtml(eyebrowFor(null));
  const y = state.year, w = state.week, s = slotOf(y, w), open = s.track === 'open', n = posOf(y, w), unit = unitOfWeek(y, w);
  const partly = ((boardList(y).find(b => b.id === boardOf(y)) || {}).partly || {})[s.code], older = !open && partly && visibleIndexed(y, partly);
  const written = (unit ? unit.weeks : []).filter(x => x.week !== w && visibleIndexed(state.year, x.week));
  const weekBtn = x => `<button class="btn sm outline" data-jump="${x.week}:1">${esc(weekLabel({ year: y, week: x.week }))}: ${esc(x.title)}</button>`;
  const extras = extrasOf(y).filter(e => visibleIndexed(y, e.week) && !onPath(y, e.week)), back = n && stepClass(y, w, 1, -1), on = n && stepClass(y, w, 5, 1);
  const nav = `<div class="row" style="margin-top:14px">${back ? `<button class="btn outline sm" data-jump="${back.week}:1">← Week ${posOf(y, back.week)}</button>` : ''}${on ? `<button class="btn secondary sm" data-jump="${on.week}:1">Week ${posOf(y, on.week)} →</button>` : ''}</div>`;
  const body = open
    ? `<p>This week is left open on purpose. Use it to catch up on unfinished days, revise before the term check, or try an Extra week.</p>${s.figure ? figureHtml(s.figure) : ''}<div class="row"><button class="btn sm" data-nav="exams">Practice and exams</button><button class="btn sm outline" data-nav="grades">My report card</button></div>`
    : `<p><strong>This week is being written.</strong> It will cover: ${esc((s.covers || s.title).replace(/\.$/, ''))}.</p>${older ? `<p>Part of it is in ${esc(older.title)}, from the old course. <button type="button" class="pu-linkbtn" data-jump="${partly}:1">Open those lessons</button></p>` : ''}<p class="small muted">Your next class passes over it. Until it is ready, revise the weeks around it, or move on.</p>`;
  return `<div class="card pad section pu-slot-page"><div class="eyebrow">${eyebrowFor(null)}</div><h1>${esc(open ? 'Open week' : s.code && isAdditional(y, w) ? additionalOf(y).find(a => a.week === w).title : currentWeek().weekTitle)}</h1>${body}${written.length ? `<h3>${open ? 'Revise this unit' : 'Other weeks in this unit'}</h3><div class="row">${written.map(weekBtn).join('')}</div>` : ''}${open && extras.length ? `<h3>Extra weeks</h3><p class="small muted">Weeks from the old course that left the main path. They stay here until they are rebuilt as optional units.</p><div class="row">${extras.map(e => `<button class="btn sm outline" data-jump="${e.week}:1">${esc(e.title)}</button>`).join('')}</div>` : ''}${nav}</div>`;
}

// ---------- Day 3: one prediction, then the model (no storyboard, no template scenes) ----------
export function packSimHtml(p, opts = {}) {
  const sim = currentWeek().sim;
  return `<div class="card sim-shell pu-packsim"><div class="between"><h3>🔬 The model · ${esc(SIM_NAMES[sim])}</h3>${opts.badge || ''}</div>${opts.look && p.prediction.look ? `<p class="small">${rich(p.prediction.look)}</p>` : ''}<canvas id="simCanvas" class="sim-canvas" width="960" height="480" role="img" aria-label="Animated model: ${esc(SIM_NAMES[sim])}"></canvas><div class="between" style="margin:11px 0"><div class="row"><button class="btn sm secondary" data-animation="toggle">${state.playing ? '⏸ Pause' : '▶ Play'}</button><button class="btn sm outline" data-animation="restart">↺ Replay</button><button class="btn sm outline" data-animation="reset">⟲ Reset values</button></div><span class="small pu-readout" id="simReadout"></span></div><div class="controls">${controlMarkup(sim)}</div><p class="stage-note">A simplified model: it shows the main idea and leaves out smaller real-world effects.</p>${(p.prediction.more || []).length ? `<div class="pu-more"><strong>More to try</strong>${p.prediction.more.map(m => `<p>${rich(m.text)} <button type="button" class="btn sm outline" data-pu-lab="${esc(m.sim)}">Open ${esc(SIM_NAMES[m.sim])} →</button></p>`).join('')}</div>` : ''}</div>`;
}

// ---------- Day 2, 4 and 5 hooks: write from memory first, then compare ----------
const RECALL = {
  2: { eyebrow: 'WARM UP YOUR MEMORY', prompt: p => `Without looking back: what is the key idea of “${p.title}”? Write it in one or two sentences.`, label: 'What you remember', placeholder: 'The key idea is…', note: 'Recalling from memory, even imperfectly, is what makes it stick. Then compare.', title: 'Compare with the book', reveal: p => para(p.coreIdea) },
  4: { eyebrow: 'BEFORE YOU INVESTIGATE', prompt: p => `${p.investigation.question} What do you expect to find, and why?`, label: 'Your hypothesis', placeholder: 'I expect… because…', note: 'A hypothesis is a prediction with a reason. Today you test it.', title: 'Now test it', reveal: () => '<p>Carry out the investigation below and record your results in the data notebook. Was your hypothesis right?</p>' },
  5: { eyebrow: 'RECALL THE WEEK', prompt: () => 'Without looking back: what are the two or three most important things you learned this week?', label: 'What you remember', placeholder: 'This week I learned…', note: "Then check against the week's goals.", title: "This week's goals", reveal: p => `<ul class="pu-outcomes">${p.outcomes.map(o => `<li>${rich(o.text)}</li>`).join('')}</ul>` }
};
function recallHtml(p, day) {
  const cfg = RECALL[day], r = (store.get().recalls || {})[p.id + ':' + day];
  return `<div class="card pad section pu-recall"><div class="eyebrow">${cfg.eyebrow}</div><p class="question">${rich(cfg.prompt(p))}</p>${r ? `<div class="note-box"><strong>You wrote</strong><p>${esc(r.text)}</p></div><div class="callout green"><strong>${esc(cfg.title)}</strong>${cfg.reveal(p)}</div>` : `<textarea class="pu-text" id="puRecallText" placeholder="${esc(cfg.placeholder)}" aria-label="${esc(cfg.label)}"></textarea><div class="row"><button class="btn" data-pu-recall="${esc(p.id)}:${day}">Lock it in</button><span class="small muted">${esc(cfg.note)}</span></div>`}</div>`;
}

// ---------- Reflect: the day's one Save, then "Mark class complete" once the work is done ----------
const REFLECT = {
  1: p => `In your own words, what is the key idea of “${p.title}”? Which of the three claims surprised you most?`,
  2: () => 'Which step in the worked examples are you most likely to get wrong, and how will you remember it?',
  3: () => "Was your prediction right? Explain what the model showed, using this week's physics.",
  4: () => 'What would you change to make the investigation fairer or more accurate, and why?',
  5: () => 'Which of this week’s goals are you least sure about? Write one question you would ask a teacher.'
};
function dayRecord(p, day) {
  const d = store.get(), k = classKey();
  return { hooks: d.hooks, recalls: d.recalls || {}, votes: d.misconceptionVotes, worked: d.worked, judges: d.judges, puzzles: d.puzzles, attempts: d.attempts, note: state.notes[key()] || '', locked: predictionLocked(k), predicted: predictionTested(k), exit: exitStatus(p) };
}
// The last day of a week off the path leads back to it.
function backToPath() {
  const nx = onPath(state.year, state.week) ? null : nextFor(state.year);
  return nx ? `<button class="btn" data-jump="${nx.week}:${nx.day}">Back to your path: week ${nx.n}, day ${nx.day} →</button>` : '';
}
// Finished a week that Additional units build on: offer them (momentum, after Newton's second and third laws).
function furtherHtml(p) {
  const s = slotOf(p.year, p.week); if (!s) return '';
  const list = goFurther(p.year, p.week).filter(a => a.after === s.code && visibleIndexed(p.year, a.week) && ![1, 2, 3, 4, 5].every(d => state.done[key(a.week, d)]));
  return list.length ? `<div class="callout pu-offer">${list.map((a, i) => `<strong>${i ? 'Or' : 'Want to go further?'} ${esc(a.code)}: ${esc(a.title)}</strong><p class="small">An optional unit of five days that builds on this week. It covers ${esc(a.covers)}.</p><button class="btn sm outline" data-jump="${a.week}:1">Open ${esc(a.code)}</button>`).join('')}</div>` : '';
}
function finishHtml(p, day) {
  const k = key();
  if (state.done[k]) return `<div class="callout green pu-done"><strong>✓ Class complete.</strong><div class="row" style="margin-top:8px">${stepClass(state.year, state.week, day, 1) ? '<button class="btn" data-move="1">Next class →</button>' : backToPath()}<button class="btn sm outline" data-mark="${k}">↶ Mark unfinished</button></div></div>${day === 5 ? furtherHtml(p) : ''}`;
  const chk = finishCheck(p, day, dayRecord(p, day)), override = store.get().settings.parentOverride;
  if (chk.ready || override) return `<div class="row"><button class="btn mint" data-mark="${k}">✓ Mark class complete</button>${chk.ready ? '<span class="small muted">All four steps are done.</span>' : '<span class="small muted">Parent override is on, so the work checks are skipped.</span>'}</div>`;
  return `<div class="pu-todo"><strong>To finish this class:</strong><ul>${chk.missing.map(m => `<li><button type="button" class="pu-linkbtn" data-pu-goto="${m.stage}">${esc(m.text)}</button></li>`).join('')}</ul><p class="small muted">“Mark class complete” appears here when these are done.</p></div>`;
}
function reflectHtml(p, day) {
  const k = key(), note = state.notes[k] || '', rate = state.ratings[k] || '';
  return `<div class="card pad section pu-reflect"><div class="eyebrow">REFLECT · BEFORE YOU FINISH</div><label for="puReflect" class="question">${esc(REFLECT[day](p))}</label><textarea class="pu-text" id="puReflect" placeholder="Write two or three sentences.">${esc(note)}</textarea><div class="row"><button class="btn" data-pu-reflect>💾 Save my reflection</button><span class="small muted" id="puReflectState">${note ? 'Saved.' : `At least ${MIN_REFLECTION_WORDS} words.`}</span></div><fieldset class="pu-conf"><legend><strong>How well could you explain today's idea to a friend?</strong></legend><div class="row">${[['retry', '🌱 Not yet'], ['growing', '🌤️ Partly'], ['confident', '⭐ Yes, clearly']].map(([id, lab]) => `<button type="button" class="btn sm ${rate === id ? 'mint' : 'outline'}" data-rating="${id}" aria-pressed="${rate === id}">${lab}</button>`).join('')}</div></fieldset><div id="puFinish">${finishHtml(p, day)}</div>${day === 5 ? '<div class="row" style="margin-top:12px"><button class="btn outline sm" data-nav="grades">Open my report card →</button></div>' : ''}</div>`;
}

// ---------- the four steps of a day (U3) ----------
// Steps already done when the learner arrives fold away; steps finished during this visit stay open.
// Steps already done when the learner arrives start folded. A step finished during the visit stays open
// until the learner starts a later step, then folds (unless they opened it themselves).
const visit = { key: null, foldable: new Set(), folded: new Set(), user: {} };
let lastStages = [];
function noteVisit(stages) {
  const k = key();
  if (visit.key !== k) { visit.key = k; visit.foldable = new Set(stages.filter(s => s.done).map(s => s.id)); visit.folded = new Set(); visit.user = {}; }
}
const isOpen = s => s.id in visit.user ? visit.user[s.id] : visit.folded.has(s.id) ? false : !(s.done && visit.foldable.has(s.id));
// Fold the finished steps above the one the learner is now working in, keeping what they touched in place.
function foldBefore(stageEl, anchor) {
  const all = [...document.querySelectorAll('#view-class details.pu-stage')];
  const j = all.indexOf(stageEl);
  if (j <= 0) return;
  const done = id => (lastStages.find(s => s.id === id) || {}).done;
  const fold = all.slice(0, j).filter(d => d.open && visit.user[d.dataset.puStage] !== true && done(d.dataset.puStage));
  if (!fold.length) return;
  const before = anchor.getBoundingClientRect().top;
  fold.forEach(d => { visit.folded.add(d.dataset.puStage); d.open = false; });
  const shift = anchor.getBoundingClientRect().top - before;
  if (Math.abs(shift) > 1) window.scrollBy(0, shift);
}
function onStageWork(e) {
  if (state.view !== 'class' || !e.target || !e.target.closest) return;
  const body = e.target.closest('#view-class .pu-stage-body');
  if (body) foldBefore(body.closest('details.pu-stage'), e.target);
}
// Fold after a click has landed (never on mouse-down, which would move the button away from the pointer);
// keyboard users trigger it when Tab moves focus into a later step.
let lastPointer = 0;
document.addEventListener('pointerdown', () => { lastPointer = Date.now(); }, true);
document.addEventListener('click', onStageWork, true);
document.addEventListener('focusin', e => { if (Date.now() - lastPointer > 800) onStageWork(e); });
// The learner's own open/close of a step is remembered for the rest of the visit.
document.addEventListener('click', e => {
  const sum = e.target.closest && e.target.closest('#view-class details.pu-stage > summary');
  if (sum) { const d = sum.parentElement; visit.user[d.dataset.puStage] = !d.open; }
});
function dayBar(stages) {
  const cur = stages.findIndex(s => !s.done), n = stages.filter(s => s.done).length;
  return `<nav class="pu-daybar" aria-label="Steps in this class"><ol>${stages.map((s, i) => `<li><button type="button" class="pu-step ${s.done ? 'done' : ''} ${i === cur ? 'current' : ''}" data-pu-goto="${s.id}"${i === cur ? ' aria-current="step"' : ''}><span class="pu-step-dot" aria-hidden="true">${s.done ? '✓' : i + 1}</span><span class="pu-step-text"><b>${s.name}</b><small>${esc(s.sub)}</small></span><span class="sr-only">${s.done ? ', done' : ', to do'}</span></button></li>`).join('')}</ol><span class="pu-daybar-count small" aria-live="polite">${n} of ${stages.length} done</span></nav>`;
}
function stageSection(s, i, inner) {
  return `<details class="pu-stage ${s.done ? 'done' : ''}" id="puStage-${s.id}" data-pu-stage="${s.id}" ${isOpen(s) ? 'open' : ''}><summary><span class="pu-stage-num" aria-hidden="true">${s.done ? '✓' : i + 1}</span><span class="pu-stage-name">${s.name}</span><span class="pu-stage-sub">${esc(s.sub)}</span><span class="pu-stage-state">${s.done ? 'Done' : ''}</span></summary><div class="pu-stage-body">${inner}</div></details>`;
}
function predictionSummaryHtml(p) {
  const info = predictionInfo(classKey()) || {}, o = outputFor(currentWeek().sim, p.prediction.output);
  const said = { up: 'increase', down: 'decrease', same: 'stay the same' }[info.choice];
  return `<div class="card pad section pu-psummary"><div class="eyebrow">YOUR PREDICTION</div><p>${said ? `You predicted the ${esc(o ? o.name : 'result')} would <strong>${said}</strong>${info.reason ? `, because “${esc(info.reason)}”` : ''}.` : 'You made a prediction.'} Test it with the model in the next step.</p></div>`;
}
function stageBodies(p, day) {
  if (day === 1) return { hook: hookHtml(p), learn: outcomesHtml(p) + conceptHtml(p) + (store.get().hooks[p.id] ? `<div class="row section"><button class="btn sm secondary" data-pu-speak="all">🔊 Listen to the explanation</button><button class="btn sm outline" data-speak="stop">■ Stop</button></div>` : '') + misconceptionsHtml(p) + vocabHtml(p), practise: practiceHtml(p, 1) };
  if (day === 2) return { hook: recallHtml(p, 2), learn: workedHtml(p), practise: practiceHtml(p, 2) };
  if (day === 3) {
    const info = predictionInfo(classKey()), moved = !!info && (info.phase !== 'predict' || info.free);
    const card = `<div class="section">${predictionCard('class', p)}</div>`, sim = `<div class="section">${packSimHtml(p)}</div>`;
    return moved ? { hook: predictionSummaryHtml(p), learn: card + sim, practise: practiceHtml(p, 3) } : { hook: card, learn: sim, practise: practiceHtml(p, 3) };
  }
  if (day === 4) return { hook: recallHtml(p, 4), learn: investigationHtml(p) + judgeHtml(p), practise: practiceHtml(p, 4) };
  return { hook: recallHtml(p, 5), learn: exitHtml(p), practise: problemSetHtml(p) + puzzleHtml(p) + unitSetHtml(p) };
}

export function renderPackClass() {
  const p = currentPack();
  if (!p && isPending()) { $('#view-class').innerHTML = pendingHtml(); return true; }
  if (!p && unwrittenSlot(state.year, state.week)) { $('#view-class').innerHTML = slotPageHtml(); return true; }
  if (!p) return false;
  const day = state.day;
  const bodies = stageBodies(p, day);          // builds the prediction state before the steps are counted
  const stages = dayStages(p, day, dayRecord(p, day));
  noteVisit(stages); lastStages = stages;
  bodies.reflect = reflectHtml(p, day);
  $('#view-class').innerHTML = header(p) + dayBar(stages) + reviewLineHtml() + stages.map((s, i) => stageSection(s, i, bodies[s.id])).join('');
  return true;
}

// Update the step bar, the step headings and the finish box without redrawing the page (keeps typing and scroll).
function refreshDayChrome() {
  if (state.view !== 'class') return;
  const p = currentPack(), v = document.getElementById('view-class');
  if (!p || !v) return;
  const bar = v.querySelector('.pu-daybar'); if (!bar) return;
  const stages = dayStages(p, state.day, dayRecord(p, state.day));
  lastStages = stages;
  bar.outerHTML = dayBar(stages);
  stages.forEach((s, i) => {
    const d = v.querySelector(`#puStage-${s.id}`); if (!d) return;
    d.classList.toggle('done', s.done);
    const n = d.querySelector('.pu-stage-num'); if (n) n.textContent = s.done ? '✓' : String(i + 1);
    const t = d.querySelector('.pu-stage-state'); if (t) t.textContent = s.done ? 'Done' : '';
  });
  const fin = v.querySelector('#puFinish'); if (fin) fin.innerHTML = finishHtml(p, state.day);
}
let chromeTimer = null;
const queueChrome = () => { clearTimeout(chromeTimer); chromeTimer = setTimeout(refreshDayChrome, 30); };
['pu:attempt', 'pu:resolved', 'pu:daychange'].forEach(ev => document.addEventListener(ev, queueChrome));
// Day 3: once the prediction is locked in, the card moves down beside the model (Learn); the Hook keeps a summary.
document.addEventListener('pu:daychange', () => {
  if (state.view !== 'class' || state.day !== 3 || !currentPack()) return;
  const card = document.querySelector('#view-class .pu-predict'), info = predictionInfo(classKey());
  if (!card || !card.closest('#puStage-hook') || !info || (info.phase === 'predict' && !info.free)) return;
  const before = card.getBoundingClientRect().top;
  draw();
  const neu = document.querySelector('#view-class .pu-predict');
  if (neu) window.scrollBy(0, neu.getBoundingClientRect().top - before);
});

// ---------- textbook (U2): every tab built from the week pack ----------
function audioParts(p) {
  const parts = [{ show: `<strong>${esc(p.title)}.</strong> ${rich(p.coreIdea)}`, say: `${p.title}. ${speakable(p.coreIdea)}` }];
  if (p.chapter) p.chapter.forEach(c => parts.push({ show: `${c.heading ? `<strong>${esc(c.heading)}.</strong> ` : ''}${rich(c.text)}`, say: `${c.heading ? c.heading + '. ' : ''}${speakable(c.text)}` }));
  else p.explanation.forEach((t, i) => parts.push({ show: `<strong>Step ${i + 1}.</strong> ${rich(t)}`, say: `Step ${i + 1}. ${speakable(t)}` }));
  (p.keyEquations || []).forEach(e => parts.push({ show: `<strong>Key equation.</strong> ${tex(e.tex)} ${rich(e.meaning)}`, say: `Key equation. ${speakable('$' + e.tex + '$')}. ${speakable(e.meaning)}` }));
  p.misconceptions.forEach(m => parts.push({ show: `<strong>A common mistake:</strong> “${rich(m.claim)}” ${rich(m.whyWrong)}`, say: `A common mistake: ${speakable(m.claim)} ${speakable(m.whyWrong)}` }));
  parts.push({ show: "<strong>Your turn.</strong> Pause the audio and say this week's key idea out loud, in your own words.", say: "Your turn. Pause the audio and say this week's key idea out loud, in your own words." });
  return parts;
}
function audioHtml(p) {
  const parts = audioParts(p);
  return `<div class="card pad section"><div class="eyebrow">AUDIO LESSON · ${parts.length} PARTS</div><h2>Listen to “${esc(p.title)}”</h2><p class="small muted">Your device reads this week's explanation aloud with its own voice. Follow the text as you listen.</p><div class="row"><button class="btn" data-pu-speak="all">▶ Listen from the start</button><button class="btn outline" data-speak="pause">⏯ Pause or resume</button><button class="btn outline" data-speak="stop">■ Stop</button></div>${parts.map((t, i) => `<div class="note-box pu-apart"><div class="between"><span class="pill">PART ${i + 1}</span><button class="btn sm outline" data-pu-speak="${i}" aria-label="Play part ${i + 1}">▶ Play</button></div><p>${t.show}</p></div>`).join('')}</div>`;
}
function bookAnimHtml(p) {
  return `<div class="section">${packSimHtml(p, { look: true })}</div><div class="card pad section"><h3>Test an idea</h3><p>${rich(p.prediction.setup)}</p><p class="small muted">On Day 3 you predict what will happen first, then test it with this model.</p><button class="btn secondary" data-jump="${state.week}:3">Go to the Day 3 prediction →</button></div>`;
}
function studyHtml(p) {
  return `<div class="card pad section"><div class="eyebrow">STUDY COMPANION</div><h2>Revise “${esc(p.title)}”</h2><p class="small muted">Test yourself: say the answer before you reveal it. Getting it wrong first and then checking still helps you remember.</p>
  <h3>Vocabulary flashcards</h3><div class="pu-flips">${p.vocabulary.map(([t, d]) => `<button type="button" class="pu-flip" data-pu-flip aria-expanded="false"><span class="pu-flip-term">${rich(t)}</span><span class="pu-flip-def" hidden>${rich(d)}</span><span class="pu-flip-hint small">Say the meaning, then tap</span></button>`).join('')}</div>
  ${(p.keyEquations || []).length ? `<h3>Key equations</h3><div class="pu-eqs">${p.keyEquations.map(e => `<div class="pu-eq"><div>${tex(e.tex, true)}</div><p class="small">${rich(e.meaning)}</p></div>`).join('')}</div>` : ''}
  <h3>Spot the mistake</h3><p class="small muted">Each claim is a common mistake. Say what is wrong with it, then reveal.</p>${p.misconceptions.map(m => `<div class="pu-claim"><p><strong>“${rich(m.claim)}”</strong></p><details class="pu-reveal"><summary>Reveal</summary><div class="callout gold">${para(m.whyWrong)}</div></details></div>`).join('')}
  <h3>Can you…?</h3><ul class="pu-outcomes">${p.outcomes.map(o => `<li>${rich(o.text)}</li>`).join('')}</ul><p class="small muted">If any of these feels shaky, reread the chapter or redo that day's problems.</p></div>`;
}
function slides(p) {
  const S = [{ kicker: `${weekLabel(p)} · ${(unitOfWeek(p.year, p.week) || { title: p.unit }).title}`, title: p.title, body: `<p class="pu-slide-q">${rich(p.hook.question)}</p>` }, { kicker: 'The big idea', title: '', body: para(p.coreIdea) }];
  if (p.chapter) p.chapter.forEach((c, i) => S.push({ kicker: `The chapter · ${i + 1} of ${p.chapter.length}`, title: c.heading || '', body: `${c.figure ? figureHtml(c.figure) : ''}<p>${rich(String(c.text).split(/\n\n/)[0])}</p>` }));
  else p.explanation.forEach((t, i) => S.push({ kicker: `How it works · step ${i + 1} of ${p.explanation.length}`, title: '', body: `<p class="pu-slide-big">${rich(t)}</p>` }));
  if ((p.keyEquations || []).length) S.push({ kicker: 'Key equations', title: '', body: `<div class="pu-eqs">${p.keyEquations.map(e => `<div class="pu-eq"><div>${tex(e.tex, true)}</div><p class="small">${rich(e.meaning)}</p></div>`).join('')}</div>` });
  const m = p.misconceptions[0];
  S.push({ kicker: 'Watch out', title: 'A common mistake', body: `<p><strong>“${rich(m.claim)}”</strong></p>${para(m.whyWrong)}` });
  const w = p.workedExamples[0];
  S.push({ kicker: 'Worked example', title: w.title, body: `${para(w.situation)}${w.figure ? figureHtml(w.figure) : ''}<details class="pu-reveal"><summary>Show the solution</summary><ol class="pu-steps">${w.steps.map(t => `<li>${rich(stepText(t))}</li>`).join('')}</ol><p><strong>Answer:</strong> ${rich(w.answer)}</p></details>` });
  S.push({ kicker: 'Your turn', title: 'Explain it back', body: `<ul class="pu-outcomes">${p.outcomes.map(o => `<li>${rich(o.text)}</li>`).join('')}</ul><p class="small muted">Present these slides to someone at home. Teaching an idea is the best test of understanding it.</p>` });
  return S;
}
const deck = { pack: null, i: 0 };
function slidesHtml(p) {
  const S = slides(p);
  if (deck.pack !== p.id) { deck.pack = p.id; deck.i = 0; }
  deck.i = Math.min(deck.i, S.length - 1);
  return `<div class="card pad section"><div class="eyebrow">PRESENTATION · ${S.length} SLIDES</div><div class="pu-slides" id="puSlides" tabindex="0" aria-roledescription="slide deck" aria-label="Slides for ${esc(p.title)}">${S.map((x, i) => `<section class="pu-slide ${i === deck.i ? 'on' : ''}" aria-roledescription="slide" aria-label="Slide ${i + 1} of ${S.length}" ${i === deck.i ? '' : 'hidden'}><div class="eyebrow">${esc(x.kicker)}</div>${x.title ? `<h2>${esc(x.title)}</h2>` : ''}${x.body}</section>`).join('')}</div><div class="between pu-slidenav"><button class="btn outline sm" data-pu-slide="prev">← Previous</button><span class="small" id="puSlideNo" aria-live="polite">Slide ${deck.i + 1} of ${S.length}</span><div class="row"><button class="btn secondary sm" data-pu-slide="next">Next →</button><button class="btn outline sm" data-pu-slide="full">⛶ Full screen</button></div></div><p class="small muted">Tip: the arrow keys move between slides.</p></div>`;
}
function showSlide(i) {
  const box = document.getElementById('puSlides'); if (!box) return;
  const all = [...box.querySelectorAll('.pu-slide')];
  deck.i = Math.max(0, Math.min(all.length - 1, i));
  all.forEach((el, j) => { el.classList.toggle('on', j === deck.i); el.hidden = j !== deck.i; });
  const n = document.getElementById('puSlideNo'); if (n) n.textContent = `Slide ${deck.i + 1} of ${all.length}`;
}
function readHtml(p) {
  const hooked = !!store.get().hooks[p.id];
  return `${hookHtml(p)}${conceptHtml(p)}${hooked ? `<div class="card pad section"><h3>Common misconceptions</h3>${p.misconceptions.map(m => `<div class="pu-claim"><p><strong>“${rich(m.claim)}”</strong></p><div class="callout gold">${para(m.whyWrong)}</div></div>`).join('')}</div>${workedHtml(p)}` : ''}${vocabHtml(p)}<div class="card pad section"><h3>This week's practice</h3><p class="small muted">The problems are spread across the five class days. Open the class to work through them in order.</p><button class="btn secondary" data-jump="${state.week}:2">Go to Day 2 problems →</button></div>`;
}

// Textbook view for a pack week: the chapter plus five study tabs, all from the pack.
export function renderPackBook() {
  const p = currentPack();
  if (!p && isPending()) { $('#view-book').innerHTML = pendingHtml(); return true; }
  const slotOnly = !p && unwrittenSlot(state.year, state.week);
  if (!p && !slotOnly) return false;
  const y = currentYear();
  const chapter = (w, title, slot) => `<button class="${w === state.week ? 'active' : ''}" data-chapter="${w}"><span>${posOf(state.year, w) || '+'}</span>${slot && slot.code ? `<b class="pu-code">${esc(slot.code)}</b> ` : ''}${esc(title)}${pack(state.year, w) ? ' <span class="pu-dot" title="Full week pack"></span>' : slot && slot.track === 'open' ? ' <span class="small muted">· open</span>' : slot && !indexed(state.year, w) ? ' <span class="small muted">· being written</span>' : ''}</button>`;
  const extras = extrasOf(state.year).filter(e => !onPath(state.year, e.week)), more = additionalOf(state.year).filter(a => indexed(state.year, a.week) && !onPath(state.year, a.week));
  const contents = unitsOf(state.year).map(u => `<h4>UNIT ${u.number}: ${esc(u.title)}</h4>${u.weeks.map(x => chapter(x.week, x.title, x.slot)).join('')}`).join('')
    + (more.length ? `<h4>ADDITIONAL UNITS</h4>${more.map(a => chapter(a.week, a.title, { code: a.code })).join('')}` : '') + (extras.length ? `<h4>EXTRA WEEKS</h4>${extras.map(e => chapter(e.week, e.title, null)).join('')}` : '');
  if (slotOnly) {
    $('#view-book').innerHTML = `<div class="eyebrow">THE PHYSICS TEXTBOOK · ${esc(y.name)}</div><div class="reader"><aside class="chapters card"><div class="between"><h3>📚 Contents</h3><span class="pill">36 weeks</span></div>${contents}</aside><div>${slotPageHtml()}</div></div>`;
    return true;
  }
  const tabs = [['read', '📖 Chapter'], ['listen', '🔊 Audio lesson'], ['animate', '🎬 Visual animation'], ['examples', '✏️ Worked examples'], ['study', '🧠 Study companion'], ['present', '🖥️ Presentation']];
  const tab = tabs.some(t => t[0] === state.bookTab) ? state.bookTab : 'read';
  const body = tab === 'listen' ? audioHtml(p) : tab === 'animate' ? bookAnimHtml(p) : tab === 'examples' ? workedHtml(p) + `<div class="card pad section"><h3>Now practise</h3><p class="small muted">The Day 2 problems use the same ideas as these examples.</p><button class="btn secondary" data-jump="${state.week}:2">Go to Day 2 problems →</button></div>` : tab === 'study' ? studyHtml(p) : tab === 'present' ? slidesHtml(p) : readHtml(p);
  $('#view-book').innerHTML = `<div class="eyebrow">THE PHYSICS TEXTBOOK · ${esc(y.name)}</div><h1>${esc(p.title)}</h1><div class="pu-status">${draftBadge(p)}</div><div class="reader"><aside class="chapters card"><div class="between"><h3>📚 Contents</h3><span class="pill">36 weeks</span></div>${contents}</aside><div><div class="booktabs row" style="margin-bottom:12px">${tabs.map(([id, lab]) => `<button class="btn sm ${tab === id ? '' : 'outline'}" data-booktab="${id}" aria-pressed="${tab === id}">${lab}</button>`).join('')}</div>${body}</div></div>`;
  return true;
}

// ---------- events ----------
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button');
  if (!b) return;
  if (b.dataset.puHook) {
    const t = (document.getElementById('puHookText') || {}).value || '';
    if (t.trim().split(/\s+/).length < 4) { toast('Write a few words about your guess first.'); return; }
    store.update(d => { d.hooks[b.dataset.puHook] = { text: t.trim(), at: Date.now() }; }); draw(); return;
  }
  if (b.dataset.puVote) { const parts = b.dataset.puVote.split(':'); const v = parts.pop(); store.update(d => { d.misconceptionVotes[parts.join(':')] = v; }); draw(); return; }
  if (b.dataset.puStep) {
    const [pid, i] = b.dataset.puStep.split(':'), w = (currentPack() || { workedExamples: [] }).workedExamples[i];
    // After "your turn", the rest of the solution opens at once.
    store.update(d => { d.worked[pid] = d.worked[pid] || {}; const cur = d.worked[pid][i] || 0; d.worked[pid][i] = w && w.yourTurn && cur >= w.yourTurn.after ? w.steps.length : cur + 1; });
    const y = window.scrollY; draw(); window.scrollTo(0, y); return;
  }
  if (b.dataset.puJudge) { const [pid, ch] = b.dataset.puJudge.split(':'); const reason = (document.getElementById('puJudgeReason') || {}).value || ''; store.update(d => { d.judges[pid] = { choice: ch, reason: reason.trim(), at: Date.now() }; }); const y = window.scrollY; draw(); window.scrollTo(0, y); return; }
  if (b.dataset.puPuzzle) { const t = (document.getElementById('puPuzzleText') || {}).value || ''; store.update(d => { d.puzzles[b.dataset.puPuzzle] = { text: t.trim(), at: Date.now() }; }); toast('Approach locked in.'); const y = window.scrollY; draw(); window.scrollTo(0, y); return; }
  if (b.dataset.puNotebook) { const p = currentPack(); if (p) openDatasetFor(p); return; }
  if (b.dataset.puRecall) {
    const [pid, d] = b.dataset.puRecall.split(':');
    const t = (document.getElementById('puRecallText') || {}).value || '';
    if (words(t) < MIN_IDEA_WORDS) { toast('Write a few words first: a rough idea is fine.'); return; }
    store.update(x => { x.recalls = x.recalls || {}; x.recalls[pid + ':' + d] = { text: t.trim(), at: Date.now() }; }); const y = window.scrollY; draw(); window.scrollTo(0, y); return;
  }
  if (b.hasAttribute('data-pu-reflect')) {
    const t = (document.getElementById('puReflect') || {}).value || '';
    const st = document.getElementById('puReflectState');
    if (words(t) < MIN_REFLECTION_WORDS) { toast(`Write a little more: at least ${MIN_REFLECTION_WORDS} words.`); if (st) st.textContent = `At least ${MIN_REFLECTION_WORDS} words, please.`; return; }
    state.notes[key()] = t.trim(); persist(); if (st) st.textContent = 'Saved.'; toast('Reflection saved.'); refreshDayChrome(); return;
  }
  if (b.dataset.puGoto) {
    const d = document.getElementById('puStage-' + b.dataset.puGoto); if (!d) return;
    d.open = true; visit.user[b.dataset.puGoto] = true;
    d.scrollIntoView({ behavior: 'smooth', block: 'start' });
    setTimeout(() => { const f = d.querySelector('textarea:not([disabled]), input:not([disabled]), .pu-stage-body button:not([disabled])'); if (f) f.focus({ preventScroll: true }); }, 400);
    return;
  }
  if (b.hasAttribute('data-pu-flip')) { const def = b.querySelector('.pu-flip-def'), on = def.hidden; def.hidden = !on; b.classList.toggle('flipped', on); b.setAttribute('aria-expanded', String(on)); return; }
  if (b.dataset.puSlide) {
    if (b.dataset.puSlide === 'full') { const box = document.getElementById('puSlides'); if (box && box.requestFullscreen) box.requestFullscreen().catch(() => {}); return; }
    showSlide(deck.i + (b.dataset.puSlide === 'next' ? 1 : -1)); return;
  }
  if (b.dataset.puSpeak !== undefined) {
    const p = currentPack(); if (!p) return;
    const parts = audioParts(p).map(x => x.say);
    if (typeof stopVoice === 'function') stopVoice();
    speakParts(b.dataset.puSpeak === 'all' ? parts : [parts[Number(b.dataset.puSpeak)]].filter(Boolean)); return;
  }
  if (b.dataset.puRetakeExit) { window.__puExitRetake = (window.__puExitRetake || 0) + 1; import('../engine/problems.js').then(m => m.resetInstances('exit:' + b.dataset.puRetakeExit)); draw(); setTimeout(() => document.getElementById('puExit')?.scrollIntoView({ behavior: 'smooth' }), 50); return; }
});

// J1: a class is complete only when its work is done (a parent override skips the checks).
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-mark]');
  if (!b || state.view !== 'class') return;
  const p = currentPack();
  if (!p || state.done[key()]) return;
  if (store.get().settings.parentOverride) return;
  const chk = finishCheck(p, state.day, dayRecord(p, state.day));
  if (!chk.ready) {
    e.stopImmediatePropagation(); e.preventDefault();
    toast(chk.missing[0].text);
    const d = document.getElementById('puStage-' + chk.missing[0].stage); if (d) { d.open = true; d.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  }
}, true);

// Slides: arrow keys move through the presentation.
document.addEventListener('keydown', e => {
  if (state.view !== 'book' || state.bookTab !== 'present' || !document.getElementById('puSlides')) return;
  if (e.target && e.target.closest && e.target.closest('input, textarea, select, [contenteditable]')) return;
  if (e.key === 'ArrowRight' || e.key === 'PageDown') { showSlide(deck.i + 1); e.preventDefault(); }
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') { showSlide(deck.i - 1); e.preventDefault(); }
});

// A worked example's "your turn" problem: once tried, offer the rest of the solution without redrawing the page.
document.addEventListener('pu:attempt', ev => {
  const p = currentPack(); if (!p || !ev.detail) return;
  p.workedExamples.forEach((w, i) => {
    if (!w.yourTurn || w.yourTurn.problem.id !== ev.detail.pid) return;
    const card = document.querySelector(`[data-pu-prob="practice:${CSS.escape(w.yourTurn.problem.id)}"]`), box = card && card.closest('.pu-yourturn');
    if (box && !box.querySelector('[data-pu-step]')) box.insertAdjacentHTML('beforeend', `<button class="btn sm secondary" data-pu-step="${esc(p.id)}:${i}">Show the rest of the solution</button>`);
  });
});

// Re-render the exit status pill when an exit question is resolved.
document.addEventListener('pu:resolved', ev => {
  if (ev.detail.mode !== 'exit') return;
  const p = currentPack(); if (!p) return;
  const ex = exitStatus(p);
  if (ex.answered === ex.total) {
    toast(ex.passed ? `Exit check passed: ${ex.correct}/${ex.total}.` : `Exit check: ${ex.correct}/${ex.total}. Review the solutions, then retake it.`);
    // Only if the learner is still on this page and not writing: a redraw would wipe what they have just typed.
    const here = () => [state.view, state.year, state.week, state.day].join(':'), was = here();
    setTimeout(() => {
      const el = document.activeElement;
      if (here() !== was || (el && el.matches('textarea, input:not([type="range"]):not([type="checkbox"])'))) return;
      const y = window.scrollY; draw(); window.scrollTo(0, y);
    }, 900);
  }
});
