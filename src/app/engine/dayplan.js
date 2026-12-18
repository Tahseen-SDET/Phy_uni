// The four steps of a class day in a week pack (Hook → Learn → Practise → Reflect), what "done" means
// for each, and what is still needed before the class can be marked complete. Pure functions.
//
// rec (the learner's records for this week and day):
//   hooks, recalls, votes, worked, judges, puzzles  — maps from the v4 store
//   attempts      — the attempt log
//   note          — the saved reflection for this day
//   locked        — the Day 3 prediction is locked in (this visit)
//   predicted     — a Day 3 prediction has been tested for this week
//   exit          — { answered, total, passed } for the week's exit check

export const DAY_PRACTICE = { 1: [0, 2], 2: [2, 5], 3: [5, 7], 4: [7, 99], 5: [0, 0] };
export const MIN_IDEA_WORDS = 4;
export const MIN_REFLECTION_WORDS = 6;
export const MIN_PUZZLE_CHARS = 21;

export const words = s => String(s || '').trim().split(/\s+/).filter(Boolean).length;
// Version-2 packs give each problem its day (5–6 a day on Days 1–4) and mark optional challenges;
// older packs split their eight problems by position.
export const hasDays = p => (p.problems || []).some(x => x.day);
export const dayProblems = (p, day) => {
  if (hasDays(p)) return p.problems.filter(x => x.day === day && !x.challenge);
  const [a, b] = DAY_PRACTICE[day] || [0, 0]; return p.problems.slice(a, b);
};
export const dayChallenges = (p, day) => hasDays(p) ? p.problems.filter(x => x.day === day && x.challenge) : [];
// The parts of a multi-part problem are answered one by one.
export const flat = list => (list || []).flatMap(x => x.type === 'multi' ? x.parts : [x]);
export const attempted = (attempts, pid, mode = 'practice') => (attempts || []).some(a => a.pid === pid && a.mode === mode);
const plural = (n, one, many) => `${n} ${n === 1 ? one : many}`;

function practiseStage(p, day, rec) {
  const top = dayProblems(p, day), list = flat(top);
  const left = list.filter(x => !attempted(rec.attempts, x.id)).length;
  return {
    id: 'practise', name: 'Practise', sub: top.length ? plural(top.length, 'problem', 'problems') : 'No problems today',
    done: left === 0, todo: left === list.length ? `Try ${list.length === 1 ? 'the practice problem' : `all ${list.length} practice questions`}.` : `Try the ${plural(left, 'practice question', 'practice questions')} you have not answered yet.`
  };
}
function reflectStage(rec) {
  return { id: 'reflect', name: 'Reflect', sub: 'Your reflection', done: words(rec.note) >= MIN_REFLECTION_WORDS, todo: 'Write and save your reflection.' };
}
const recalled = (rec, p, day) => !!(rec.recalls || {})[p.id + ':' + day];

export function dayStages(p, day, rec) {
  const r = { hooks: {}, recalls: {}, votes: {}, worked: {}, judges: {}, puzzles: {}, attempts: [], note: '', exit: { answered: 0, total: p.exit.length, passed: false }, ...rec };
  let hook, learn, practise = practiseStage(p, day, r);
  if (day === 1) {
    const left = p.misconceptions.filter(m => !r.votes[p.id + ':' + m.id]).length;
    hook = { id: 'hook', name: 'Hook', sub: 'Your first idea', done: !!r.hooks[p.id], todo: 'Write and lock in your first idea.' };
    learn = { id: 'learn', name: 'Learn', sub: 'The idea and three claims', done: left === 0, todo: left === p.misconceptions.length ? 'Agree or disagree with each of the three claims.' : `Decide on the ${plural(left, 'claim', 'claims')} left.` };
  } else if (day === 2) {
    const seen = r.worked[p.id] || {};
    const left = p.workedExamples.filter((w, i) => (seen[i] || 0) < w.steps.length).length;
    hook = { id: 'hook', name: 'Hook', sub: 'What do you remember?', done: recalled(r, p, 2), todo: 'Write what you remember of the key idea.' };
    learn = { id: 'learn', name: 'Learn', sub: plural(p.workedExamples.length, 'worked example', 'worked examples'), done: left === 0, todo: `Work through ${left === p.workedExamples.length ? 'the worked examples' : `the ${plural(left, 'worked example', 'worked examples')} left`}, step by step.` };
  } else if (day === 3) {
    hook = { id: 'hook', name: 'Hook', sub: 'Predict', done: !!(r.locked || r.predicted), todo: 'Lock in your prediction.' };
    learn = { id: 'learn', name: 'Learn', sub: 'Test it in the model', done: !!r.predicted, todo: 'Test your prediction in the model, then press Check.' };
  } else if (day === 4) {
    hook = { id: 'hook', name: 'Hook', sub: 'Your hypothesis', done: recalled(r, p, 4), todo: 'Write your hypothesis for the investigation.' };
    learn = { id: 'learn', name: 'Learn', sub: 'Investigate and judge', done: !!r.judges[p.id], todo: 'Decide which of the two explanations is better.' };
  } else {
    const ex = r.exit;
    hook = { id: 'hook', name: 'Hook', sub: 'Recall the week', done: recalled(r, p, 5), todo: "Write the week's key ideas from memory." };
    learn = { id: 'learn', name: 'Learn', sub: 'Exit check', done: ex.answered >= ex.total, todo: ex.answered ? `Answer the ${plural(ex.total - ex.answered, 'exit question', 'exit questions')} left.` : `Answer all ${ex.total} exit questions.` };
    const pz = (r.puzzles[p.id] || {}).text || '';
    practise = { id: 'practise', name: 'Practise', sub: 'Open puzzle', done: pz.trim().length >= MIN_PUZZLE_CHARS, todo: 'Write how you would attack the open puzzle.' };
  }
  return [hook, learn, practise, reflectStage(r)];
}

// What is still needed before "Mark class complete" appears.
export function finishCheck(p, day, rec) {
  const stages = dayStages(p, day, rec);
  const missing = stages.filter(s => !s.done).map(s => ({ stage: s.id, text: s.todo }));
  if (day === 5 && rec.exit && rec.exit.answered >= rec.exit.total && !rec.exit.passed) missing.push({ stage: 'learn', text: 'Pass the exit check with 80% or more. Look at the solutions, then retake it.' });
  return { ready: missing.length === 0, missing, stages };
}
