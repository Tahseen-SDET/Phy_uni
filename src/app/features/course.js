// Where the learner is in a year (J2, J3): the starting week, units tested out of, open weeks skipped, and the next
// class. Shared by the Today page, the course map, unit pages and exams. It follows the learner's path (the board switch).
// store.course[year] = { start, startAt, known: [CBSE unit numbers], knownWeeks: [weeks], skipped: { <week>: ms }, orders: { <board>: { units, at } },
//   tests: { <id of the pack that holds the unit's set, or board:unit>: { at, pct, passedAt, weeks } } }
import * as store from '../core/store.js';
import { content, indexed, pack, packById, flatParts, yearReady } from '../core/content.js';
import { unitsOf, slotOf, termsOf, isOpenWeek, isWaiting, pathOf, boardOf, boardList, posOf, weekAtPos, isExtraWeek, goFurther, optionalOf, retiredOf, weekOfCode } from '../core/yearplan.js';
import { yearInfo, subject, isTrial } from '../core/subjects.js';
import { nextClass, unitProgress } from '../engine/path.js';
import { dayStages } from '../engine/dayplan.js';
import { exitResult, seededShuffle } from '../engine/mastery.js';

export const PASS_UNIT = 0.8;
export const RETRY_DAYS = 1;
const own = year => (store.get().course || {})[year] || {};
export const courseOf = own;
export function updateCourse(year, fn) { store.update(d => { d.course = d.course || {}; const c = d.course[year] = d.course[year] || {}; fn(c); }); }
export const isDone = year => (w, d) => !!state.done[`${year}:${w}:${d}`];
export const outlineOf = year => (content().outlines || {})[year] || null;
const onMain = year => boardOf(year) === 'cbse';
// A unit's opening page. A board's own unit has its own, or borrows a CBSE unit's (`page`) and may change parts of it.
export function unitOutline(year, number) {
  const o = outlineOf(year); if (!o) return null;
  if (onMain(year)) return o.units[number - 1] || null;
  const u = pathOf(year).units[number - 1], b = boardList(year).find(x => x.id === boardOf(year)), own = u && b.units.find(x => x.key === u.key);
  return own ? { ...(own.page ? o.units[own.page - 1] : {}), ...own } : null;
}
export const hasUnitPages = year => !!outlineOf(year);

// ---------- open weeks ----------
// CBSE's open weeks have their own day plans (g9-units.json). On another board's path those marked `everywhere` keep
// theirs, with that path's units and the words under `elsewhere`; the others get a plan built from their place in the year.
const lookBack = year => ({ ask: `Which week of ${subject(year).study} has been the hardest so far? What made it make sense in the end, or what would help?`, listen: 'They name one topic, not "all of it", and one thing they will do about it.' });
export function openPlan(year, week) {
  const o = (outlineOf(year) || {}).open; if (!o) return null;
  if (!isOpenWeek(year, week)) return null;
  if (onMain(year)) return o[week] || null;
  const n = posOf(year, week); if (!n) return o[week] || null;
  const us = pathOf(year).units.filter(u => setWeek(year, u)), before = us.filter(u => posOf(year, u.weeks[0].week) < n).map(u => u.number), half = Math.ceil(us.length / 2), all = us.map(u => u.number);
  if (o[week] && o[week].everywhere) {
    const sets = [all.slice(0, half), all.slice(half)], end = week === Math.max(...Object.keys(o).map(Number)); let i = 0;
    return { ...o[week], days: o[week].days.map(d => ({ ...d, ...d.elsewhere, ...(d.kind === 'sets' ? { units: end ? all : sets[i++] || all } : {}) })) };
  }
  const T = termsOf(year), here = T.findIndex(([a, b]) => n >= a && n <= b), next = here + 1, last = before.slice(-3), term = here >= 0 && next < T.length && T[here][1] === n ? next : 0, names = last.length ? ` revise Unit${last.length > 1 ? 's' : ''} ${last.length > 1 ? `${last[0]} ${last.length > 2 ? 'to' : 'and'} ${last[last.length - 1]}` : last[0]}` : ' revise';
  const more = [...pathOf(year).weeks.filter(w => posOf(year, w) < n).flatMap(w => goFurther(year, w).map(a => a.week)), ...optionalOf(year).map(x => x.week)];
  return {
    purpose: `Catch up, then${names}${term ? `, and sit the Term ${term} exam` : next && next < T.length ? ` before the Term ${next} exam, which comes after week ${T[here][1]}` : ''}.`,
    days: [{ title: 'Catch up', kind: 'catchup' }, { title: 'Fix your weakest topics', kind: 'weak' }, { title: 'Mixed practice', kind: 'sets', units: last }, { title: 'Go beyond your path', kind: 'extras', weeks: [...new Set(more)].slice(0, 5) },
      term ? { title: `Term ${term} exam`, kind: 'exam', term } : { title: 'Look back', kind: 'look', ask: 'Which idea from these units could you teach to someone else? Which one still feels shaky, and what will you do about it?' }],
    talk: lookBack(year)
  };
}

// ---------- a unit's mixed set and test ----------
// The week that holds a unit's mixed set: its last week that is not Toolkit, open or still being written (as tools/validate.mjs checks).
// A lesson still to be written. In a trial the open weeks wait too, but they hold no lesson.
const unwritten = (year, week) => isWaiting(year, week) && (slotOf(year, week) || {}).track !== 'open';
export function setWeek(year, unit) {
  if (isTrial(year) && unit.weeks.some(x => unwritten(year, x.week))) return null;   // in a trial, a unit gets its mixed set and its test once all of it is written
  const ws = unit.weeks.filter(x => { const s = slotOf(year, x.week); return s && !['toolkit', 'open'].includes(s.track) && !isWaiting(year, x.week) && !isExtraWeek(year, x.week); });
  return ws.length ? ws[ws.length - 1].week : null;
}
export const setPackId = (year, unit) => { const w = setWeek(year, unit), e = w && indexed(year, w); return e ? e.id : null; };
const testKey = (year, unit) => { const id = setPackId(year, unit); return id && !onMain(year) ? `${boardOf(year)}:${unit.key}` : id; };
// Everything in the unit is written, so its test can stand for all of it.
export const canTestOut = (year, unit) => !!setWeek(year, unit) && !unit.weeks.some(x => unwritten(year, x.week));
const machineMarked = x => x.type !== 'explain' && !(x.answer && x.answer.fromData);
// The unit's mixed set. CBSE units have one written for them. On another board's path the unit may hold other weeks,
// so the set keeps the written problems on topics this path has taught, and is made up from the unit's own practice.
export function unitSet(year, unit) {
  const holder = packById(setPackId(year, unit)); if (!holder) return null;
  if (onMain(year)) return holder.unitSet || null;
  const p = pathOf(year), here = unit.weeks.map(x => pack(year, x.week)).filter(Boolean), last = Math.max(...unit.weeks.map(x => posOf(year, x.week)));
  const taught = new Set(p.weeks.filter((w, i) => i < last).flatMap(w => (indexed(year, w) || {}).covers || [])), mine = new Set(here.flatMap(q => q.covers));
  const main = yearInfo(year).units, codes = new Set(unit.weeks.map(x => x.week)); let w = 0;
  const written = main.flatMap(u => { const ws = u.weeks.map(() => ++w); return ws.some(x => codes.has(x)) ? ws : []; }).map(x => pack(year, x)).filter(q => q && q.unitSet)
    .flatMap(q => q.unitSet.problems).filter(q => (q.type === 'multi' ? q.parts.map(r => r.topic || q.topic) : [q.topic]).every(t => taught.has(t)) && (q.type === 'multi' ? q.parts.map(r => r.topic || q.topic) : [q.topic]).some(t => mine.has(t)));
  const out = written.slice(0, 7), pools = here.filter(q => (slotOf(year, q.week) || {}).track !== 'toolkit').map(q => seededShuffle(q.problems.filter(x => ['numeric', 'choice', 'multi'].includes(x.type) && x.difficulty === 2 && !x.challenge && !x.usesModel && machineMarked(x)), q.id));
  for (let i = 0; out.length < 7 && pools.some(l => l.length); i++) { const x = pools[i % pools.length].shift(); if (x) out.push(x); }
  return { title: `${unit.title}: mixed problems`, problems: out };
}
export const unitSetReady = (year, unit) => onMain(year) ? !!packById(setPackId(year, unit)) : yearReady(year);
export const unitTestProblems = (year, unit) => { const s = unitSet(year, unit); return s ? flatParts(s.problems).filter(machineMarked) : []; };

const tests = year => own(year).tests || {};
export const unitTest = (year, unit) => { const id = testKey(year, unit); return (id && tests(year)[id]) || null; };
export function recordTest(year, number, r) {
  const u = unitsOf(year).find(x => x.number === number), id = u && testKey(year, u); if (!id) return;
  updateCourse(year, c => {
    c.tests = c.tests || {}; const was = c.tests[id];
    c.tests[id] = { at: r.at, pct: r.pct, correct: r.correct, total: r.total, n: r.n, weeks: u.weeks.map(x => x.week), ...(was && was.passedAt ? { passedAt: was.passedAt } : r.pct >= PASS_UNIT ? { passedAt: r.at } : {}) };
  });
}
// A CBSE unit, by its number: its weeks on the main path, whichever board is chosen now.
function mainWeeks(year, number) {
  const y = yearInfo(year); let w = 0;
  return y ? (y.units.map(u => u.weeks.map(() => ++w))[number - 1] || []) : [];
}
// Weeks a passed test stands for. Tests from before the board switch carry no list: they are CBSE units.
function testedWeeks(year) {
  const out = new Set(), y = yearInfo(year);
  for (const [id, t] of Object.entries(tests(year))) {
    if (!t || !t.passedAt) continue;
    if (Array.isArray(t.weeks)) { t.weeks.forEach(w => out.add(w)); continue; }
    const e = (content().weekIndex || []).find(x => x.id === id); if (!e || !y) continue;
    y.units.forEach((u, i) => { const ws = mainWeeks(year, i + 1); if (ws.includes(e.week)) ws.forEach(w => out.add(w)); });
  }
  return out;
}
const taughtWeeks = (year, u) => u.weeks.map(x => x.week).filter(w => !isOpenWeek(year, w) && !isWaiting(year, w));
export function isTested(year, unit) {
  if ((unitTest(year, unit) || {}).passedAt) return true;
  if (onMain(year) && !Object.values(tests(year)).some(t => t && t.weeks)) return false;
  const t = testedWeeks(year), ws = taughtWeeks(year, unit); return t.size > 0 && ws.length > 0 && ws.every(w => t.has(w));
}
// Weeks the starting-week check found the learner knows already.
const knownWeeks = year => new Set([...(own(year).known || []).flatMap(n => mainWeeks(year, n)), ...(own(year).knownWeeks || [])]);

export function skipped(year) {
  const s = new Set(Object.entries(own(year).skipped || {}).filter(([, at]) => at).map(([w]) => Number(w)));
  testedWeeks(year).forEach(w => s.add(w)); knownWeeks(year).forEach(w => s.add(w));
  for (const u of unitsOf(year)) if (isTested(year, u)) u.weeks.forEach(x => s.add(x.week));
  // Finished work on an old lesson that has been deleted still counts, for the newer lesson that replaced it.
  const done = isDone(year);
  for (const r of retiredOf(year)) if (r.counts && [1, 2, 3, 4, 5].every(d => done(r.week, d))) s.add(weekOfCode(year, r.counts));
  return s;
}
const waiting = year => new Set(pathOf(year).weeks.filter(w => isWaiting(year, w)));
// The week the year starts from. If none was chosen, or the path doesn't have it, the path's first week.
export const startWeek = year => { const w = own(year).start; return w && posOf(year, w) ? w : weekAtPos(year, 1); };
export const nextFor = year => { const x = nextClass({ isDone: isDone(year), start: startWeek(year), skip: new Set([...skipped(year), ...waiting(year)]), order: pathOf(year).weeks }); return x && { ...x, n: posOf(year, x.week) }; };
export function setStart(year, week, knownUnits = []) {
  const ws = unitsOf(year).filter(u => knownUnits.includes(u.number)).flatMap(u => u.weeks.map(x => x.week));
  updateCourse(year, c => { c.start = week; c.startAt = Date.now(); c.known = onMain(year) ? knownUnits : []; c.knownWeeks = onMain(year) ? [] : ws; });
}
// Classes done on the path, of those it has (weeks still being written are not counted).
export function classCount(year) {
  const done = isDone(year), ws = pathOf(year).weeks.filter(w => !isWaiting(year, w));
  return { done: ws.reduce((n, w) => n + [1, 2, 3, 4, 5].filter(d => done(w, d)).length, 0), total: ws.length * 5 };
}

export function units(year) {
  const skip = skipped(year), nx = nextFor(year), done = isDone(year), knows = knownWeeks(year), wait = waiting(year);
  return unitsOf(year).map(u => {
    const tested = isTested(year, u), known = !tested && knows.size > 0 && taughtWeeks(year, u).length > 0 && taughtWeeks(year, u).every(w => knows.has(w));   // passed in the starting-week check, not tested out
    const x = unitProgress(u, { isDone: done, skip: known ? new Set() : skip, waiting: wait, tested, now: nx && nx.week }), a = u.weeks[0].week, z = u.weeks[u.weeks.length - 1].week;
    return { ...u, first: a, last: z, from: posOf(year, a), to: posOf(year, z), ...x, state: known && !x.finished && !x.done ? 'known' : x.state };
  });
}
export const unitOfWeek = (year, week) => unitsOf(year).find(u => u.weeks.some(x => x.week === week)) || null;

// How far one class has got: its four steps, from the saved records (without opening it).
export function classSteps(p, day) {
  if (!p) return null;
  const d = store.get(), k = `${p.year}:${p.week}`, tested = (d.predictions || []).some(x => x.key === k + ':class');
  return dayStages(p, day, { hooks: d.hooks, recalls: d.recalls || {}, votes: d.misconceptionVotes, worked: d.worked, judges: d.judges, puzzles: d.puzzles, attempts: d.attempts, note: state.notes[`${k}:${day}`] || '', locked: false, predicted: tested, exit: exitResult(d.attempts, p.id, p.exit.map(e => e.id)) });
}
// The class to offer on the Today page: the one the learner has begun, or else the next on their path.
export function currentClass(year) {
  // Another subject is where the learner left it.
  const nx = nextFor(year), left = (state.places || {})[year], here = year === state.year ? { week: state.week, day: state.day } : left ? { week: left.week, day: left.day } : null, p = here && pack(year, here.week);
  if (p && !isDone(year)(here.week, here.day) && !(nx && nx.week === here.week && nx.day === here.day)) {
    const st = classSteps(p, here.day);
    if (st && st.some(s => s.done)) return { ...here, n: posOf(year, here.week), begun: true, path: nx };
  }
  return nx ? { ...nx, begun: false, path: nx } : null;
}
export const openWeek = (year, week) => isOpenWeek(year, week);
