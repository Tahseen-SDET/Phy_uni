// Mastery scoring from the attempt log, and spaced-review scheduling. Pure functions.
// An attempt: { pid, topic, at (ms), correct, score, mode: 'practice'|'exit'|'review'|'exam'|'placement'|'bridge', hints, attemptNo, solutionViewed, confidence }

export const DAY = 86400000;
export const REVIEW_INTERVALS = [1, 3, 7, 21, 60];
export const MASTERED = 0.8;

// Score a resolved attempt per the plan: 1.0 right first time without hints, 0.6 right otherwise, 0.2 after seeing the solution, 0 wrong.
export function attemptScore({ correct, attemptNo, hints, solutionViewed, selfScore }) {
  if (typeof selfScore === 'number') return Math.max(0, Math.min(1, selfScore));
  if (solutionViewed) return 0.2;
  if (!correct) return 0;
  return attemptNo === 1 && !hints ? 1 : 0.6;
}

// Weighted average of the most recent scored events for a topic (newer count more).
export function topicMastery(attempts, topic, { window = 8, decay = 0.75 } = {}) {
  const ev = attempts.filter(a => a.topic === topic && typeof a.score === 'number').sort((a, b) => b.at - a.at).slice(0, window);
  if (!ev.length) return { value: null, events: 0, days: 0, mastered: false };
  let num = 0, den = 0;
  ev.forEach((a, i) => { const w = Math.pow(decay, i); num += w * a.score; den += w; });
  const value = num / den;
  const days = new Set(ev.map(a => Math.floor(a.at / DAY))).size;
  return { value, events: ev.length, days, mastered: value >= MASTERED && days >= 2 };
}

export function allMastery(attempts) {
  const topics = [...new Set(attempts.map(a => a.topic).filter(Boolean))];
  return Object.fromEntries(topics.map(t => [t, topicMastery(attempts, t)]));
}

// Exit check result: share of the week's exit problems resolved correctly in the latest exit sitting.
export function exitResult(attempts, packId, exitIds) {
  const latest = {};
  for (const a of attempts) {
    if (a.mode !== 'exit' || !exitIds.includes(a.pid)) continue;
    if (!latest[a.pid] || a.at > latest[a.pid].at) latest[a.pid] = a;
  }
  const done = Object.values(latest).filter(a => typeof a.score === 'number');
  const correct = done.filter(a => a.score >= 0.6).length;
  return { answered: done.length, total: exitIds.length, correct, pct: exitIds.length ? correct / exitIds.length : 0, passed: exitIds.length > 0 && correct / exitIds.length >= 0.8 };
}

// Review queue: { [pid]: { box, due, last } }
export function scheduleReview(queue, pid, { correct, firstTime = false, review = false }, now = Date.now()) {
  const q = { ...queue };
  const cur = q[pid];
  // A question that was "sure but wrong" joins the queue when it comes up in a daily review, right or wrong.
  if (!cur && review) { q[pid] = { box: 0, due: now + REVIEW_INTERVALS[0] * DAY, last: now }; return q; }
  if (!cur) {
    if (!firstTime || !correct) return q; // only mastered-ish items enter review
    q[pid] = { box: 0, due: now + REVIEW_INTERVALS[0] * DAY, last: now };
    return q;
  }
  const box = correct ? Math.min(REVIEW_INTERVALS.length - 1, cur.box + 1) : 0;
  const days = correct ? REVIEW_INTERVALS[box] : REVIEW_INTERVALS[0];
  q[pid] = { box, due: now + days * DAY, last: now, graduated: correct && cur.box === REVIEW_INTERVALS.length - 1 };
  return q;
}

export function dueReviews(queue, now = Date.now(), limit = 3) {
  return Object.entries(queue).filter(([, v]) => v.due <= now).sort((a, b) => a[1].due - b[1].due).slice(0, limit).map(([pid]) => pid);
}

// The day's review (J4): 3 to 5 questions. First the ones the learner was sure about and got wrong, until they are
// right on a later day; then what the review queue says is due; then, if that makes fewer than three, other
// questions still wrong. Nothing answered today comes back today.
export function pickDaily({ queue = {}, attempts = [], known = () => true, dayStart, now = Date.now(), min = 3, max = 5 }) {
  const by = {};
  for (const a of attempts) if (a && a.pid) (by[a.pid] = by[a.pid] || []).push(a);
  const old = Object.entries(by).filter(([, l]) => l.every(a => a.at < dayStart)).map(([pid, l]) => [pid, l.slice().sort((x, y) => x.at - y.at)]);
  const sure = [], weak = [];
  for (const [pid, list] of old) {
    const miss = list.filter(a => a.sureWrong).pop();
    if (miss && !list.some(a => a.at > miss.at && a.score >= 0.6)) sure.push([miss.at, pid]);
    else { const last = list[list.length - 1]; if (typeof last.score === 'number' && last.score < 0.6) weak.push([last.at, pid]); }
  }
  const newest = l => l.sort((a, b) => b[0] - a[0]).map(x => x[1]).filter(known), today = new Set(Object.keys(by).filter(pid => by[pid].some(a => a.at >= dayStart)));
  const s = newest(sure), due = dueReviews(queue, now, 999).filter(pid => known(pid) && !today.has(pid) && !s.includes(pid));
  const out = [...s, ...due].slice(0, max);
  for (const pid of newest(weak)) if (out.length < min && !out.includes(pid)) out.push(pid);
  return { pids: out, sure: out.filter(p => s.includes(p)), waiting: s.length + due.length };
}

// Seeded shuffle for repeatable exams.
export function seededShuffle(arr, seed) {
  let s = 0; for (const c of String(seed)) s = (s * 31 + c.charCodeAt(0)) >>> 0;
  const rnd = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  return arr.map(x => [rnd(), x]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
}
