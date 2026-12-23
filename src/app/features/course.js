// Where the learner is in a year (J2, J3): the starting week, units tested out of, open weeks skipped, and the next
// class. Shared by the Today page, the course map, unit pages and exams.
// store.course[year] = { start, startAt, known: [unit numbers], tests: { <id of the pack that holds the unit's set>: { at, pct, passedAt } }, skipped: { <week>: ms } }
import * as store from '../core/store.js';
import { content, indexed, pack } from '../core/content.js';
import { unitsOf, slotOf, isOpenWeek } from '../core/yearplan.js';
import { nextClass, unitProgress } from '../engine/path.js';
import { dayStages } from '../engine/dayplan.js';
import { exitResult } from '../engine/mastery.js';

export const PASS_UNIT = 0.8;
export const RETRY_DAYS = 1;
const own = year => (store.get().course || {})[year] || {};
export const courseOf = own;
export function updateCourse(year, fn) { store.update(d => { d.course = d.course || {}; const c = d.course[year] = d.course[year] || {}; fn(c); }); }
export const isDone = year => (w, d) => !!state.done[`${year}:${w}:${d}`];
export const outlineOf = year => (content().outlines || {})[year] || null;
export const unitOutline = (year, number) => ((outlineOf(year) || {}).units || [])[number - 1] || null;
export const openPlan = (year, week) => ((outlineOf(year) || {}).open || {})[week] || null;
export const hasUnitPages = year => !!outlineOf(year);
// The week that holds a unit's mixed set: its last week that is not Toolkit or open (as tools/validate.mjs checks).
export function setWeek(year, unit) {
  const ws = unit.weeks.filter(x => { const s = slotOf(year, x.week); return s && !['toolkit', 'open'].includes(s.track); });
  return ws.length ? ws[ws.length - 1].week : null;
}
export const setPackId = (year, unit) => { const w = setWeek(year, unit), e = w && indexed(year, w); return e ? e.id : null; };
export const unitTest = (year, unit) => { const id = setPackId(year, unit); return (id && (own(year).tests || {})[id]) || null; };
export const isTested = (year, unit) => !!(unitTest(year, unit) || {}).passedAt;

export function skipped(year) {
  const s = new Set(Object.entries(own(year).skipped || {}).filter(([, at]) => at).map(([w]) => Number(w)));
  for (const u of unitsOf(year)) if (isTested(year, u) || (own(year).known || []).includes(u.number)) u.weeks.forEach(x => s.add(x.week));
  return s;
}
export const startWeek = year => own(year).start || 1;
export const nextFor = year => nextClass({ isDone: isDone(year), start: startWeek(year), skip: skipped(year) });
export function setStart(year, week, known = []) { updateCourse(year, c => { c.start = week; c.startAt = Date.now(); c.known = known; }); }

export function units(year) {
  const skip = skipped(year), nx = nextFor(year), done = isDone(year);
  return unitsOf(year).map(u => {
    const known = (own(year).known || []).includes(u.number) && !isTested(year, u);   // passed in the starting-week check, not tested out
    const x = unitProgress(u, { isDone: done, skip: known ? new Set() : skip, tested: isTested(year, u), now: nx && nx.week });
    return { ...u, first: u.weeks[0].week, last: u.weeks[u.weeks.length - 1].week, ...x, state: known && !x.finished && !x.done ? 'known' : x.state };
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
  const nx = nextFor(year), here = { week: state.week, day: state.day }, p = pack(year, here.week);
  if (year === state.year && p && !isDone(year)(here.week, here.day) && !(nx && nx.week === here.week && nx.day === here.day)) {
    const st = classSteps(p, here.day);
    if (st && st.some(s => s.done)) return { ...here, begun: true, path: nx };
  }
  return nx ? { ...nx, begun: false, path: nx } : null;
}
export const openWeek = (year, week) => isOpenWeek(year, week);
