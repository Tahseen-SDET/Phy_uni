// The class and textbook pages for weeks that have a written week pack.
import { esc, rich, para, tex, toast } from '../core/dom.js';
import { pack, visibleIndexed, yearReady, yearLoading } from '../core/content.js';
import * as store from '../core/store.js';
import { problemList, renderProblem } from '../engine/problems.js';
import { exitResult, topicMastery } from '../engine/mastery.js';
import { predictionCard } from './predictLab.js';
import { warmupHtml } from './review.js';
import { openDatasetFor } from './notebook.js';
import { graphName } from './atlasMap.js';
import { problemSetHtml } from './problemSets.js';

const DAY_PLAN = {
  1: { label: 'Explore and learn', practice: [0, 2] },
  2: { label: 'Worked examples and problems', practice: [2, 5] },
  3: { label: 'Predict and test with the animation', practice: [5, 7] },
  4: { label: 'Investigate and argue', practice: [7, 99] },
  5: { label: 'Exit check and reflection', practice: [0, 0] }
};

export const currentPack = () => pack(state.year, state.week);
export const isDraft = p => !p.review || p.review.status !== 'published';
export const draftBadge = p => isDraft(p) ? '<span class="pill warn" title="Written with AI help; a physics teacher has not reviewed it yet.">Draft · awaiting teacher review</span>' : '<span class="pill good">Teacher-reviewed</span>';

export function exitStatus(p) {
  return exitResult(store.get().attempts, p.id, p.exit.map(e => e.id));
}

function header(p) {
  const y = currentYear(), c = currentWeek(), day = state.day, dates = dateSequence(), nextIndex = (state.week - 1) * 5 + day;
  const ex = exitStatus(p);
  const dayBtns = [1, 2, 3, 4, 5].map(d => `<button class="day ${day === d ? 'active' : ''} ${state.done[key(state.week, d)] ? 'done' : ''}" data-jump="${state.week}:${d}"><span class="emoji">${DAY_EMOJI[d - 1]}</span><b>DAY ${d} ${state.done[key(state.week, d)] ? '✓' : ''}</b><small>${prettyDate(dates[(state.week - 1) * 5 + d - 1])}</small><span class="small">${esc(DAY_PLAN[d].label)}</span></button>`).join('');
  const mastery = p.covers.map(t => { const m = topicMastery(store.get().attempts, t); return `<span class="pu-mchip ${m.mastered ? 'ok' : m.value !== null && m.value < 0.5 ? 'low' : ''}" title="Mastery of ${esc(graphName(t))}">${esc(graphName(t))}: ${m.value === null ? 'not started' : Math.round(m.value * 100) + '%'}${m.mastered ? ' ✓' : ''}</span>`; }).join('');
  return `<div class="eyebrow">${termName(state.week)} · UNIT ${c.unitNumber}</div><div class="between"><div><h1>${esc(p.title)}</h1><p class="muted">${esc(DAY_PLAN[day].label)} · ${prettyDate(dates[nextIndex - 1])} · suggested class time ${y.minutes} min</p></div><div class="row"><button class="btn outline sm" data-move="-1" ${nextIndex === 1 ? 'disabled' : ''}>← Previous</button><button class="btn secondary sm" data-move="1" ${nextIndex === 180 ? 'disabled' : ''}>Next class →</button></div></div>
  <div class="pu-status">${draftBadge(p)}<span class="pill ${ex.passed ? 'good' : ''}">Exit check: ${ex.answered ? `${ex.correct}/${ex.total}${ex.passed ? ' · passed' : ''}` : 'not taken'}</span>${mastery}</div>
  <div class="days" style="margin:14px 0 16px">${dayBtns}</div>`;
}

function outcomesHtml(p) {
  return `<div class="card pad section"><h3>By the end of this week</h3><ul class="pu-outcomes">${p.outcomes.map(o => `<li>${rich(o.text)}</li>`).join('')}</ul>${p.prerequisites.length ? `<p class="small muted">Builds on: ${p.prerequisites.map(t => esc(graphName(t))).join(' · ')}</p>` : ''}</div>`;
}

function hookHtml(p) {
  const saved = store.get().hooks[p.id];
  return `<div class="card pad section pu-hook"><div class="eyebrow">START WITH YOUR OWN IDEA</div><p class="question">${rich(p.hook.question)}</p>${saved ? `<div class="note-box"><strong>Your first idea</strong><p>${esc(saved.text)}</p></div>${p.hook.reveal ? `<div class="callout green"><strong>What physics says</strong>${para(p.hook.reveal)}</div>` : ''}` : `<textarea class="pu-text" id="puHookText" placeholder="I think… because…" aria-label="Your first idea"></textarea><div class="row"><button class="btn" data-pu-hook="${esc(p.id)}">Lock in my idea</button><span class="small muted">The explanation opens once you have written your guess. A wrong first idea is fine: it is how physicists start.</span></div>`}</div>`;
}

function conceptHtml(p) {
  const locked = !store.get().hooks[p.id];
  if (locked) return `<div class="card pad section pu-locked"><h3>The explanation</h3><p class="muted">Write and lock in your first idea above to open the explanation.</p></div>`;
  return `<div class="card pad section reading"><div class="eyebrow">THE IDEA</div><h2>${esc(p.title)}</h2>${para(p.coreIdea)}<h3>How it works, step by step</h3><ol class="pu-steps">${p.explanation.map(s => `<li>${rich(s)}</li>`).join('')}</ol>${(p.keyEquations || []).length ? `<h3>Key equations</h3><div class="pu-eqs">${p.keyEquations.map(e => `<div class="pu-eq"><div>${tex(e.tex, true)}</div><p class="small">${rich(e.meaning)}</p></div>`).join('')}</div>` : ''}</div>`;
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

function workedHtml(p) {
  const seen = store.get().worked[p.id] || {};
  return `<div class="card pad section"><div class="eyebrow">WORKED EXAMPLES · TRY FIRST</div><h2>Three worked examples</h2><p class="small muted">Read the situation and attempt it in your notebook. Then reveal the solution one step at a time.</p>${p.workedExamples.map((w, i) => {
    const shown = seen[i] || 0;
    return `<div class="pu-worked"><h3>${i + 1}. ${esc(w.title)}</h3>${para(w.situation)}<ol class="pu-steps">${w.steps.slice(0, shown).map(s => `<li>${rich(s)}</li>`).join('')}</ol>${shown >= w.steps.length ? `<p><strong>Answer:</strong> ${rich(w.answer)}</p>${w.commonSlip ? `<p class="small"><span class="pill warn">Common slip</span> ${rich(w.commonSlip)}</p>` : ''}` : `<button class="btn sm secondary" data-pu-step="${esc(p.id)}:${i}">${shown ? 'Show the next step' : 'I have tried it: show step 1'}</button>`}</div>`;
  }).join('')}</div>`;
}

function practiceHtml(p, day) {
  const [a, b] = DAY_PLAN[day].practice;
  const list = p.problems.slice(a, b);
  if (!list.length) return '';
  return `<div class="card pad section"><div class="eyebrow">PROBLEM SET · DAY ${day}</div><h2>Practice problems</h2><p class="small muted">Check your answer, say how sure you are, and use hints only after a real attempt. Each hint unlocks after another try or a minute of thinking.</p>${problemList(list, { mode: 'practice', ctx: { packId: p.id }, start: a })}</div>`;
}

function investigationHtml(p) {
  const inv = p.investigation;
  return `<div class="card pad section"><div class="eyebrow">INVESTIGATION</div><h2>${rich(inv.question)}</h2><div class="pu-vars"><div><strong>Change</strong><p>${rich(inv.independent)}</p></div><div><strong>Measure</strong><p>${rich(inv.dependent)}</p></div><div><strong>Keep the same</strong><ul>${inv.controlled.map(c => `<li>${rich(c)}</li>`).join('')}</ul></div></div><h3>Method</h3><ol>${inv.method.map(m => `<li>${rich(m)}</li>`).join('')}</ol><div class="alert"><strong>Safety:</strong> ${rich(inv.safety)}</div><h3>Analysis</h3>${para(inv.analysis)}<div class="row"><button class="btn" data-pu-notebook="${esc(p.id)}">📈 Open this investigation in the data notebook</button>${inv.sensorLab ? `<button class="btn outline" data-pu-sensorlab="${esc(inv.sensorLab)}">📱 Use a phone-sensor tool</button>` : ''}</div></div>`;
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
  return `<div class="card pad section"><div class="eyebrow">OPEN PUZZLE OF THE WEEK</div><p class="question">${rich(p.puzzle.question)}</p><p class="small muted">There is no single right answer. Write how you would attack it.</p><textarea class="pu-text" id="puPuzzleText" aria-label="Your approach">${esc(saved ? saved.text : '')}</textarea><div class="row"><button class="btn sm" data-pu-puzzle="${esc(p.id)}">Save my approach</button></div>${saved && saved.text && saved.text.length > 20 ? `<div class="callout green"><strong>One way a physicist might approach it</strong>${para(p.puzzle.approach)}</div>` : '<p class="small muted">A physicist\'s approach appears after you save at least a sentence of your own.</p>'}</div>`;
}

function simHtml(p) {
  return `<div class="section">${predictionCard('class', p)}${renderSimulation(currentWeek().sim)}<div class="card pad section"><h3>After the run</h3>${para(p.prediction.explain)}</div></div>`;
}

// While a year's packs are still downloading (hosted site), show a short holding card instead of the template.
function pendingHtml() {
  const e = visibleIndexed(state.year, state.week);
  const offline = !navigator.onLine && !yearLoading(state.year);
  return `<div class="card pad section pu-pending"><div class="eyebrow">WEEK ${state.week}</div><h2>${esc(e ? e.title : '')}</h2><p>${offline ? 'This year\'s lessons have not been downloaded to this device yet. Connect to the internet once and they will be kept for offline use.' : 'Loading this week\'s lessons…'}</p>${offline ? '<button class="btn sm" data-pu-retry-year>Try again</button>' : ''}</div>`;
}
const isPending = () => !yearReady(state.year) && !!visibleIndexed(state.year, state.week);
document.addEventListener('click', e => { if (e.target.closest && e.target.closest('[data-pu-retry-year]')) { pack(state.year, state.week); draw(); } });

export function renderPackClass() {
  const p = currentPack();
  if (!p) { if (isPending()) { $('#view-class').innerHTML = pendingHtml(); return true; } return false; }
  const day = state.day, c = currentWeek(), l = companion(currentYear(), state.week);
  let body = '';
  if (day === 1) body = hookHtml(p) + outcomesHtml(p) + conceptHtml(p) + misconceptionsHtml(p) + vocabHtml(p) + practiceHtml(p, 1);
  if (day === 2) body = workedHtml(p) + practiceHtml(p, 2);
  if (day === 3) body = simHtml(p) + practiceHtml(p, 3);
  if (day === 4) body = investigationHtml(p) + judgeHtml(p) + practiceHtml(p, 4);
  if (day === 5) body = exitHtml(p) + problemSetHtml(p) + puzzleHtml(p) + `<div class="card pad section"><h3>Reflect</h3><p>Which outcome do you feel least sure about? Write one question you would ask a teacher, then look at your report card for this week.</p><button class="btn outline sm" data-nav="grades">Open my report card →</button></div>`;
  $('#view-class').innerHTML = header(p) + warmupHtml(3) + body + `<div class="section">${renderExercise(c, l)}</div>`;
  return true;
}

// Textbook view for a pack week: the whole week on one page.
export function renderPackBook() {
  const p = currentPack();
  if (!p && isPending() && state.bookTab === 'read') { $('#view-book').innerHTML = pendingHtml(); return true; }
  if (!p || state.bookTab !== 'read') return false;
  const y = currentYear();
  const contents = y.units.map((u, i) => `<h4>UNIT ${i + 1}: ${esc(u.title)}</h4>${u.weeks.map((t, j) => { const w = i * 4 + j + 1; return `<button class="${w === state.week ? 'active' : ''}" data-chapter="${w}"><span>${w}</span>${esc(t)}${pack(state.year, w) ? ' <span class="pu-dot" title="Full week pack"></span>' : ''}</button>`; }).join('')}`).join('');
  const tabs = [['read', '📖 Chapter'], ['listen', '🔊 Audio lesson'], ['animate', '🎬 Visual animation'], ['examples', '✏️ Worked examples'], ['study', '🧠 Study companion'], ['present', '🖥️ Presentation']];
  const hooked = !!store.get().hooks[p.id];
  $('#view-book').innerHTML = `<div class="eyebrow">THE PHYSICS TEXTBOOK · ${esc(y.name)}</div><h1>${esc(p.title)}</h1><div class="pu-status">${draftBadge(p)}</div><div class="reader"><aside class="chapters card"><div class="between"><h3>📚 Contents</h3><span class="pill">36 weeks</span></div>${contents}</aside><div><div class="booktabs row" style="margin-bottom:12px">${tabs.map(([id, lab]) => `<button class="btn sm ${state.bookTab === id ? '' : 'outline'}" data-booktab="${id}">${lab}</button>`).join('')}</div>${hookHtml(p)}${conceptHtml(p)}${hooked ? `<div class="card pad section"><h3>Common misconceptions</h3>${p.misconceptions.map(m => `<div class="pu-claim"><p><strong>“${rich(m.claim)}”</strong></p><div class="callout gold">${para(m.whyWrong)}</div></div>`).join('')}</div>${workedHtml(p)}` : ''}${vocabHtml(p)}<div class="card pad section"><h3>This week's practice</h3><p class="small muted">The problems are spread across the five class days. Open the class to work through them in order.</p><button class="btn secondary" data-jump="${state.week}:2">Go to Day 2 problems →</button></div></div></div>`;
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
  if (b.dataset.puStep) { const [pid, i] = b.dataset.puStep.split(':'); store.update(d => { d.worked[pid] = d.worked[pid] || {}; d.worked[pid][i] = (d.worked[pid][i] || 0) + 1; }); const y = window.scrollY; draw(); window.scrollTo(0, y); return; }
  if (b.dataset.puJudge) { const [pid, ch] = b.dataset.puJudge.split(':'); const reason = (document.getElementById('puJudgeReason') || {}).value || ''; store.update(d => { d.judges[pid] = { choice: ch, reason: reason.trim(), at: Date.now() }; }); const y = window.scrollY; draw(); window.scrollTo(0, y); return; }
  if (b.dataset.puPuzzle) { const t = (document.getElementById('puPuzzleText') || {}).value || ''; store.update(d => { d.puzzles[b.dataset.puPuzzle] = { text: t.trim(), at: Date.now() }; }); toast('Approach saved.'); const y = window.scrollY; draw(); window.scrollTo(0, y); return; }
  if (b.dataset.puNotebook) { const p = currentPack(); if (p) openDatasetFor(p); return; }
  if (b.dataset.puRetakeExit) { window.__puExitRetake = (window.__puExitRetake || 0) + 1; import('../engine/problems.js').then(m => m.resetInstances('exit:' + b.dataset.puRetakeExit)); draw(); setTimeout(() => document.getElementById('puExit')?.scrollIntoView({ behavior: 'smooth' }), 50); return; }
});

// Completing Day 5 needs the exit check (unless a parent override is on for young learners).
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-mark]');
  if (!b || state.view !== 'class') return;
  const p = currentPack();
  if (!p || state.day !== 5 || state.done[key()]) return;
  if (store.get().settings.parentOverride) return;
  if (!exitStatus(p).passed) {
    e.stopImmediatePropagation(); e.preventDefault();
    toast('Pass the exit check (80%) to complete this week.');
    document.getElementById('puExit')?.scrollIntoView({ behavior: 'smooth' });
  }
}, true);

// Re-render the exit status pill when an exit question is resolved.
document.addEventListener('pu:resolved', ev => {
  if (ev.detail.mode !== 'exit') return;
  const p = currentPack(); if (!p) return;
  const ex = exitStatus(p);
  if (ex.answered === ex.total) {
    toast(ex.passed ? `Exit check passed: ${ex.correct}/${ex.total}. You can mark the week complete.` : `Exit check: ${ex.correct}/${ex.total}. Review the solutions, then retake it.`);
    setTimeout(() => { const y = window.scrollY; draw(); window.scrollTo(0, y); }, 900);
  }
});
