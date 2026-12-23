// Badges (J5): a few, for things that matter. Each is worked out from the learner's own records, so none can be
// clicked for. earned() returns { id: when }.
import { isoDay } from './study.js';

export const BADGES = [
  { id: 'class', icon: '🎒', name: 'First class', how: 'Finish a class.' },
  { id: 'explain', icon: '🗣️', name: 'Clear explainer', how: 'Score 80% or more on a written explanation.' },
  { id: 'investigate', icon: '🔬', name: 'First investigation', how: 'Record three or more readings of your own in a week\'s investigation.' },
  { id: 'predict', icon: '🔮', name: 'Good prediction', how: 'Predict what a model will do, test it, and be right.' },
  { id: 'mind', icon: '💡', name: 'Changed my mind', how: 'Get a question right on a later day after being sure of a wrong answer.' },
  { id: 'week', icon: '📗', name: 'Week passed', how: 'Pass a week\'s exit check with 80% or more.' },
  { id: 'unit', icon: '🏁', name: 'Milestone', how: 'Finish a whole unit, or test out of it.' },
  { id: 'streak5', icon: '🔥', name: 'Five in a row', how: 'Study on five school days in a row.' },
  { id: 'streak20', icon: '🌟', name: 'Twenty in a row', how: 'Study on twenty school days in a row.' },
  { id: 'memory', icon: '🧠', name: 'Long memory', how: 'Get ten review questions right three weeks or more after you first solved them.' },
  { id: 'exam', icon: '🏆', name: 'Exam passed', how: 'Score 60% or more in a term exam or the final.' },
  { id: 'capstone', icon: '🚀', name: 'Capstone', how: 'Plan, carry out, report and defend your own investigation.' }
];
const DAY = 86400000;
const first = list => list.length ? Math.min(...list) : 0;
const fullRows = ds => (ds.rows || []).filter(r => r.slice(0, 2).every(v => String(v ?? '').trim() !== '' && Number.isFinite(parseFloat(v)))).length;

export function earned({ attempts = [], finished = {}, datasets = {}, predictions = [], exams = {}, capstones = {}, units = [], weeksPassed = [], best = 0, anyDone = false, now = Date.now() }) {
  const out = {}, give = (id, at) => { if (at) out[id] = at; };
  give('class', first(Object.values(finished).filter(Boolean)) || (anyDone ? now : 0));
  give('explain', first(attempts.filter(a => a.selfMarked && a.score >= 0.8).map(a => a.resolvedAt || a.at)));
  give('investigate', Object.values(datasets).some(d => d && d.source && d.source.kind === 'pack' && fullRows(d) >= 3) ? now : 0);
  give('predict', first(predictions.filter(p => p && p.correct).map(p => p.at || now)));
  const byPid = {};
  for (const a of attempts) (byPid[a.pid] = byPid[a.pid] || []).push(a);
  const mind = [], long = [];
  for (const list of Object.values(byPid)) {
    list.sort((a, b) => a.at - b.at);
    const miss = list.find(a => a.sureWrong), back = miss && list.find(a => a.score >= 0.6 && isoDay(a.at) > isoDay(miss.at));
    if (back) mind.push(back.at);
    const solved = list.find(a => a.score >= 0.6), later = solved && list.find(a => a.mode === 'review' && a.score >= 0.6 && a.at - solved.at >= 21 * DAY);
    if (later) long.push(later.at);
  }
  give('mind', first(mind));
  if (long.length >= 10) give('memory', long.sort((a, b) => a - b)[9]);
  give('week', first(weeksPassed));
  give('unit', units.length ? first(units.filter(Boolean)) || now : 0);
  if (best >= 5) give('streak5', now);
  if (best >= 20) give('streak20', now);
  give('exam', first(Object.values(exams).filter(x => x && x.pct >= 0.6).map(x => x.at)));
  give('capstone', first(Object.values(capstones).map(c => c && c.doneAt).filter(Boolean)));
  return out;
}
export const latestBadge = got => { const [id, at] = Object.entries(got || {}).sort((a, b) => b[1] - a[1])[0] || []; const b = BADGES.find(x => x.id === id); return b ? { ...b, at } : null; };
// The next badge to aim for: the first in the list not earned yet.
export const nextBadge = got => BADGES.find(b => !(got || {})[b.id]) || null;
