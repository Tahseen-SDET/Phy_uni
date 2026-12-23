// The weekly parent summary (J7): what a learner did in one calendar week, from their own records. Pure functions,
// used by the "For parents" page and by the parent view of synced learners.
import { topicMastery } from './mastery.js';
import { weekMinutes, weekDays, dayStart, shiftDay, isoDay } from './study.js';

export function weekSummary(v4, { now = Date.now() } = {}) {
  const attempts = v4.attempts || [], study = v4.study || {}, days = weekDays(now), from = dayStart(days[0]), to = dayStart(shiftDay(days[6], 1));
  const inWeek = t => t >= from && t < to, mine = attempts.filter(a => inWeek(a.at)), solved = mine.filter(a => typeof a.score === 'number');
  const finished = Object.entries(study.finished || {}).filter(([, t]) => t && inWeek(t)).sort((a, b) => a[1] - b[1]).map(([k]) => k);
  const topics = [...new Set(mine.map(a => a.topic).filter(Boolean))];
  const upTo = attempts.filter(a => a.at < to), before = attempts.filter(a => a.at < from);
  const mastered = topics.filter(t => topicMastery(upTo, t).mastered && !topicMastery(before, t).mastered);
  // A struggle: two or more answers on a topic that average under 60%, or one the learner was sure of and got wrong.
  const hard = topics.map(t => {
    const l = solved.filter(a => a.topic === t), avg = l.length ? l.reduce((n, a) => n + a.score, 0) / l.length : 1, sure = mine.filter(a => a.topic === t && a.sureWrong);
    const mis = mine.filter(a => a.topic === t && a.misconception).pop();
    return { topic: t, avg, answers: l.length, sure: sure.length, misconception: mis ? mis.misconception : null };
  }).filter(x => (x.answers >= 2 && x.avg < 0.6) || x.sure).sort((a, b) => a.avg - b.avg || b.sure - a.sure).slice(0, 3);
  return {
    from: days[0], to: days[6], minutes: weekMinutes(study, now), studyDays: new Set([...mine.map(a => isoDay(a.at)), ...finished.map(k => isoDay(study.finished[k])), ...days.filter(d => weekMinutes(study, now).days.find(x => x.iso === d).min >= 5)]).size,
    finished, problems: new Set(mine.map(a => a.pid)).size, right: solved.filter(a => a.score >= 0.6).length, answered: solved.length,
    reviews: solved.filter(a => a.mode === 'review').length, mastered, struggled: hard, any: mine.length > 0 || finished.length > 0 || weekMinutes(study, now).total > 0
  };
}
