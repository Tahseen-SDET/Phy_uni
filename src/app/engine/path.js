// The learner's way through a year: which class comes next, how far each unit is, and a short check that finds a
// starting week (J2, J3). Pure functions.

// The first unfinished class from the starting week on, passing over weeks the learner has tested out of or skipped.
// When the rest of the year is done, earlier unfinished weeks come up. `order` is the learner's path, a list of week
// numbers (1 to 36 when left out); `start` is one of them.
export function nextClass({ isDone, start = 1, skip = new Set(), order = Array.from({ length: 36 }, (_, i) => i + 1) }) {
  const from = Math.max(0, order.indexOf(start));
  for (const list of [order.slice(from), order.slice(0, from)])
    for (const w of list) if (!skip.has(w)) for (let d = 1; d <= 5; d++) if (!isDone(w, d)) return { week: w, day: d };
  return null;
}
export const firstOpenDay = (isDone, w) => [1, 2, 3, 4, 5].find(d => !isDone(w, d)) || 1;

// unit = { number, weeks: [{ week }] }. A week counts as covered when its five days are done, or it was tested out or
// skipped. Weeks still being written (`waiting`) are not counted.
export function unitProgress(unit, { isDone, skip = new Set(), waiting = new Set(), tested = false, now }) {
  const weeks = unit.weeks.map(x => { const n = [1, 2, 3, 4, 5].filter(d => isDone(x.week, d)).length; return { ...x, done: n, covered: n === 5 || skip.has(x.week), waiting: waiting.has(x.week) }; });
  const taught = weeks.filter(w => !w.waiting), done = taught.reduce((n, w) => n + w.done, 0), total = taught.length * 5, finished = taught.length > 0 && taught.every(w => w.covered);
  const state = tested ? 'tested' : finished ? 'done' : weeks.some(w => w.week === now) ? 'now' : done ? 'started' : 'todo';
  return { weeks, done, total, finished: tested || finished, state };
}

// ---------- finding a starting week ----------
// Up to three questions a unit, from different weeks. Two right: on to the next unit. Two wrong: start here, at the
// week of the first wrong answer. units = [{ number, first, items: [{ week, problem }] }].
export const createFinder = units => ({ units: units.filter(u => u.items.length >= 2), u: 0, log: [], passed: [], done: false });
export function finderNext(st) {
  if (st.done) return null;
  const unit = st.units[st.u]; if (!unit) { st.done = true; return null; }
  const asked = st.log.filter(x => x.unit === unit.number).length;
  return unit.items[asked] ? { unit, ...unit.items[asked] } : null;
}
export function finderAnswer(st, correct) {
  const it = finderNext(st); if (!it) return st;
  st.log.push({ unit: it.unit.number, week: it.week, pid: it.problem.id, topic: it.problem.topic, correct: !!correct });
  const mine = st.log.filter(x => x.unit === it.unit.number), right = mine.filter(x => x.correct).length, wrong = mine.length - right;
  if (right >= 2) { st.passed.push(it.unit.number); st.u++; if (st.u >= st.units.length) st.done = true; }
  else if (wrong >= 2 || mine.length >= it.unit.items.length) st.done = true;
  return st;
}
// { week, passed: [unit numbers], all } — `after` is where to start when every unit was passed.
export function finderResult(st, after) {
  const stopped = st.units[st.u];
  if (!stopped) return { week: after, passed: st.passed, all: true };
  const miss = st.log.find(x => x.unit === stopped.number && !x.correct);
  return { week: miss ? miss.week : stopped.first, passed: st.passed, all: false };
}

// ---------- terms ----------
// A path's terms as [first, last] places. A full year (36 weeks) has four of nine; a shorter subject has two halves; a
// few lessons have none, and so no term exams. A path can name the last week of each term itself (`ends`), so that a term
// is made of whole units and its open week stands just before the exam.
export function termRanges(n, ends) {
  if (ends && ends[ends.length - 1] === n) return ends.map((to, i) => [i ? ends[i - 1] + 1 : 1, to]);
  const k = n >= 24 ? 4 : n >= 8 ? 2 : 0, out = [];
  for (let i = 0, from = 1; i < k; i++) { const to = Math.round(n * (i + 1) / k); out.push([from, to]); from = to + 1; }
  return out;
}
