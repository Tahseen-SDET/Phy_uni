// Problem cards: rendering, checking, the four-rung hint ladder, confidence, model answers after an attempt,
// the attempt log, review scheduling and bridge (gap-repair) offers.
import { esc, rich, toast } from '../core/dom.js';
import * as store from '../core/store.js';
import { check, expectedValue, fmt } from './checkers.js';
import { attemptScore, scheduleReview, seededShuffle } from './mastery.js';
import { SHAPES, SHAPE_NAME } from './shapes.js';

const INST = new Map();
// Other features (the AI tutor) add buttons to a problem card's actions: each hook returns HTML for an instance.
export const ACTION_HOOKS = [];
const hookHtml = inst => inst.mode === 'exam' ? '' : ACTION_HOOKS.map(f => { try { return f(inst) || ''; } catch (e) { return ''; } }).join('');
const HINT_WAIT = 60000;
const TYPE_LABEL = { numeric: 'Calculate', estimate: 'Estimate', choice: 'Choose', order: 'Put in order', spot: 'Spot the error', sketch: 'Sketch the graph', explain: 'Explain' };

export const shapeSvg = id => `<svg viewBox="0 0 80 60" width="80" height="60" aria-hidden="true"><path d="M8 4 V52 H76" fill="none" stroke="currentColor" stroke-opacity=".35"/><path d="${SHAPES[id] || ''}" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>`;

export function renderProblem(problem, opts = {}) {
  const mode = opts.mode || 'practice';
  const iid = (opts.iidPrefix || mode) + ':' + problem.id;
  const prev = INST.get(iid);
  const inst = prev && prev.problem === problem ? prev : {
    iid, problem, mode, ctx: opts.ctx || {}, attempts: 0, hints: 0, sinceHint: 0, lastHintAt: Date.now(), startedAt: Date.now(),
    solved: false, solutionViewed: false, eventId: null, selected: null, order: null, wrong: 0, ticked: [], explainOpen: false, text: '', history: []
  };
  if (problem.type === 'order' && !inst.order) {
    const idx = problem.items.map((_, i) => i);
    let sh = seededShuffle(idx, problem.id);
    if (sh.every((v, i) => v === i)) sh = idx.slice().reverse();
    inst.order = sh;
  }
  INST.set(iid, inst);
  const exam = mode === 'exam';
  const head = `<div class="pu-prob-head"><span class="pill">${opts.number ? 'Q' + opts.number + ' · ' : ''}${esc(TYPE_LABEL[problem.type] || 'Problem')}</span>${problem.difficulty ? `<span class="pu-diff" title="Difficulty ${problem.difficulty} of 3">${'●'.repeat(problem.difficulty)}${'○'.repeat(3 - problem.difficulty)}</span>` : ''}${inst.solved ? '<span class="pill good">Solved</span>' : prevPill(problem, mode, inst.startedAt)}</div>`;
  return `<div class="pu-prob ${inst.solved ? 'is-solved' : ''}" data-pu-prob="${esc(iid)}" data-type="${esc(problem.type)}">${head}<div class="pu-prompt">${rich(problem.prompt)}</div>${inputHtml(inst)}${exam ? '' : actionsHtml(inst)}<div class="pu-feedback" aria-live="polite"></div>${exam ? '' : `<ol class="pu-hints">${(problem.hints || []).slice(0, inst.hints).map(h => `<li>${rich(h)}</li>`).join('')}</ol><div class="pu-solution" ${inst.solved || inst.solutionViewed ? '' : 'hidden'}>${solutionHtml(problem)}</div><div class="pu-bridge"></div>`}</div>`;
}

function prevPill(problem, mode, before) {
  if (mode === 'exam' || mode === 'placement') return '';
  const ev = previously(problem, mode, before);
  if (!ev) return '';
  const d = new Date(ev.resolvedAt || ev.at);
  return `<span class="pill" title="Your earlier result counts towards mastery; trying again adds a new result.">Done ${d.toLocaleDateString(undefined, { day: 'numeric', month: 'short' })} · ${ev.score >= 1 ? 'first try' : ev.score >= 0.6 ? 'solved' : ev.score > 0 ? 'with solution' : 'not solved'}</span>`;
}

function inputHtml(inst) {
  const p = inst.problem, iid = esc(inst.iid);
  switch (p.type) {
    case 'numeric': case 'estimate':
      return `<div class="pu-input-row"><input class="pu-num" data-pu-input="${iid}" inputmode="decimal" autocomplete="off" placeholder="${p.type === 'estimate' ? 'Rough value and unit, e.g. 2000 kg' : 'Number and unit, e.g. 36 m'}" aria-label="Your answer" value="${esc(inst.text)}">${p.answer && p.answer.unit ? `<span class="small muted">Give your answer in ${esc(p.answer.unit)} or another unit for the same quantity${p.type === 'numeric' ? ', rounded to 2 or 3 significant figures' : ''}.</span>` : ''}</div>`;
    case 'choice':
      return `<div class="pu-opts" role="group" aria-label="Options">${p.options.map((o, i) => `<button type="button" class="pu-opt ${inst.selected === i ? 'sel' : ''}" aria-pressed="${inst.selected === i}" data-pu-opt="${i}">${rich(o.text)}</button>`).join('')}</div>`;
    case 'order':
      return `<ol class="pu-order">${inst.order.map((ix, pos) => `<li><span>${rich(p.items[ix])}</span><span class="pu-order-btns"><button type="button" class="pf-btn" data-pu-move="${pos}:-1" aria-label="Move up" ${pos === 0 ? 'disabled' : ''}>↑</button><button type="button" class="pf-btn" data-pu-move="${pos}:1" aria-label="Move down" ${pos === inst.order.length - 1 ? 'disabled' : ''}>↓</button></span></li>`).join('')}</ol>`;
    case 'spot':
      return `<div class="pu-lines">${p.lines.map((l, i) => `<button type="button" class="pu-line ${inst.selected === i ? 'sel' : ''}" aria-pressed="${inst.selected === i}" data-pu-line="${i}"><span class="pu-line-no">${i + 1}</span>${rich(l)}</button>`).join('')}</div>`;
    case 'sketch':
      return `<div class="pu-shapes">${p.shapes.map(s => `<button type="button" class="pu-shape ${inst.selected === s ? 'sel' : ''}" aria-pressed="${inst.selected === s}" data-pu-shape="${esc(s)}">${shapeSvg(s)}<span>${esc(SHAPE_NAME[s] || s)}</span></button>`).join('')}</div>${p.axes ? `<p class="small muted">Axes: ${esc(p.axes)}</p>` : ''}`;
    case 'explain':
      return `<textarea class="pu-text" data-pu-text="${iid}" placeholder="Write your explanation in full sentences before comparing." aria-label="Your explanation">${esc(inst.text)}</textarea>${inst.explainOpen ? rubricHtml(inst) : ''}`;
    default: return '';
  }
}

function rubricHtml(inst) {
  const p = inst.problem;
  return `<div class="pu-rubric"><div class="callout green"><strong>Model answer</strong>${rich(p.model)}</div><p><strong>Tick each point your answer made clearly:</strong></p>${p.rubric.map((r, i) => `<label class="pu-tick"><input type="checkbox" data-pu-tick="${i}" ${inst.ticked.includes(i) ? 'checked' : ''} ${inst.solved ? 'disabled' : ''}> ${rich(r)}</label>`).join('')}${inst.solved ? '' : '<button type="button" class="btn sm" data-pu-selfmark>Score my answer</button>'}</div>`;
}

// The confidence control appears once there is an answer to check (U4).
function answered(inst) {
  const p = inst.problem;
  if (p.type === 'numeric' || p.type === 'estimate') return !!String(inst.text || '').trim();
  if (p.type === 'choice' || p.type === 'spot' || p.type === 'sketch') return inst.selected !== undefined && inst.selected !== null;
  return true;
}

function actionsHtml(inst) {
  const p = inst.problem;
  if (inst.solved) return `<div class="pu-actions"><span class="small muted">${inst.mode === 'review' ? 'Review done.' : 'Solved. Try the next one.'}</span>${hookHtml(inst)}</div>`;
  if (p.type === 'explain') {
    return `<div class="pu-actions">${inst.explainOpen ? '' : `<button type="button" class="btn sm" data-pu-compare>Compare with the model answer</button><span class="small muted">The model answer opens only after you have written at least two sentences.</span>`}${hintBtn(inst)}${hookHtml(inst)}</div>`;
  }
  const ready = answered(inst);
  return `<div class="pu-actions"><div class="pu-confseg${ready ? '' : ' pu-wait'}" role="group" aria-label="Check your answer and say how sure you are"><span class="pu-sure"><span class="pu-sure-long">Check · how sure?</span><span class="pu-sure-short">How sure?</span></span><button type="button" class="pu-seg" data-pu-check="sure">Sure</button><button type="button" class="pu-seg" data-pu-check="unsure">Unsure</button><button type="button" class="pu-seg" data-pu-check="guess">Guessing</button></div>${ready ? '' : '<span class="small muted pu-typefirst">Type or choose an answer, then check it.</span>'}${hintBtn(inst)}${inst.wrong >= 2 && !inst.solutionViewed ? '<button type="button" class="btn sm outline" data-pu-stuck>I\'m stuck: show the solution</button>' : ''}${hookHtml(inst)}</div>`;
}

function hintState(inst) {
  const total = (inst.problem.hints || []).length;
  if (!total || inst.hints >= total) return { show: false };
  const waitLeft = Math.max(0, HINT_WAIT - (Date.now() - inst.lastHintAt));
  const unlocked = inst.sinceHint >= 1 || waitLeft === 0;
  return { show: true, n: inst.hints + 1, total, unlocked, wait: Math.ceil(waitLeft / 1000) };
}
function hintBtn(inst) {
  const h = hintState(inst);
  if (!h.show || inst.mode === 'exam') return '';
  const last = h.n === h.total;
  return `<button type="button" class="btn sm outline pu-hint-btn" data-pu-hint ${h.unlocked ? '' : 'disabled'}>💡 ${last ? 'Full solution' : 'Hint'} ${h.n} of ${h.total}${h.unlocked ? '' : ` <span class="small">(try once more or wait ${h.wait}s)</span>`}</button>`;
}

// Plain-text answer facts for teacher-only use (the AI tutor's private notes).
export function answerFacts(p) {
  if (p.type === 'numeric' || p.type === 'estimate') return `${fmt(expectedValue(p))} ${(p.answer && p.answer.unit) || ''}`.trim();
  if (p.type === 'choice') return 'Correct option: ' + ((p.options.find(o => o.correct) || {}).text || '');
  if (p.type === 'order') return 'Correct order: ' + p.items.join(' → ');
  if (p.type === 'spot') return `Faulty line: ${p.wrong + 1} (${p.lines[p.wrong]})`;
  if (p.type === 'sketch') return 'Correct shape: ' + (SHAPE_NAME[p.answer] || p.answer);
  if (p.type === 'explain') return 'Model answer: ' + p.model;
  return '';
}

// Precision policy (C6): show the answer to 3 significant figures, with the rounding step when it matters.
function sfShow(v, k) {
  if (!Number.isFinite(v)) return String(v);
  const r = Number(v.toPrecision(k)), a = Math.abs(r);
  if (a !== 0 && (a >= 1e5 || a < 1e-3)) { const [m, e] = r.toExponential().split('e'); return `${m} × 10^${Number(e)}`; }
  return String(r);
}
function numericAnswerHtml(p) {
  const v = expectedValue(p), unit = esc((p.answer && p.answer.unit) || '');
  const digits = Number.isFinite(v) ? String(Number(Math.abs(v).toPrecision(12))).replace(/e.*$/, '').replace('.', '').replace(/^0+/, '').replace(/0+$/, '').length : 0;
  const more = Number.isFinite(v) && Number(v.toPrecision(6)) !== v ? '…' : '';
  const note = digits > 3 ? ` <span class="small muted">(${esc(sfShow(v, 6))}${more} rounded to 3 significant figures; answers to 2 or 3 significant figures are marked right)</span>` : '';
  return `<p><strong>Answer:</strong> ${esc(sfShow(v, 3))} ${unit}${note}</p>`;
}

function solutionHtml(p) {
  let ans = '';
  if (p.type === 'numeric') ans = numericAnswerHtml(p);
  if (p.type === 'estimate') ans = `<p><strong>Answer:</strong> ${esc(fmt(expectedValue(p)))} ${esc((p.answer && p.answer.unit) || '')}</p>`;
  if (p.type === 'choice') ans = `<p><strong>Answer:</strong> ${rich((p.options.find(o => o.correct) || {}).text)}</p>`;
  if (p.type === 'order') ans = `<p><strong>Correct order:</strong></p><ol>${p.items.map(i => `<li>${rich(i)}</li>`).join('')}</ol>`;
  if (p.type === 'spot') ans = `<p><strong>Faulty line:</strong> ${p.wrong + 1}. ${rich(p.feedback || '')}</p>`;
  if (p.type === 'sketch') ans = `<p><strong>Shape:</strong> ${esc(SHAPE_NAME[p.answer] || p.answer)}</p>`;
  if (p.type === 'explain') return `<div class="callout green"><strong>Model answer</strong>${rich(p.model)}</div>`;
  return `<div class="callout green"><strong>Worked solution</strong>${ans}${p.solution ? `<div>${rich(p.solution)}</div>` : ''}</div>`;
}

// ---------- recording ----------
function logEvent(inst, fields) {
  const p = inst.problem;
  const ev = { id: 'a' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), pid: p.id, topic: p.topic || null, mode: inst.mode, at: Date.now(), packId: inst.ctx.packId || null, outcome: p.outcome || null, ...fields };
  store.update(d => d.attempts.push(ev));
  setTimeout(() => document.dispatchEvent(new CustomEvent('pu:attempt', { detail: { pid: ev.pid, mode: ev.mode } })), 0);
  return ev;
}
function findEvent(id) { return store.get().attempts.find(a => a.id === id); }

function resolve(inst, { correct, solutionViewed, selfScore }) {
  const score = attemptScore({ correct, attemptNo: inst.attempts, hints: inst.hints, solutionViewed, selfScore });
  const ev = inst.eventId && findEvent(inst.eventId);
  if (ev) { ev.score = score; ev.resolvedAt = Date.now(); ev.hints = inst.hints; ev.solutionViewed = !!solutionViewed; store.save(); }
  else inst.eventId = logEvent(inst, { correct, score, attemptNo: inst.attempts, hints: inst.hints, solutionViewed: !!solutionViewed }).id;
  if (inst.mode === 'review') store.update(d => { d.reviewQueue = scheduleReview(d.reviewQueue, inst.problem.id, { correct: score >= 0.6 }); });
  else if (['practice', 'exit', 'bridge'].includes(inst.mode) && score === 1) store.update(d => { d.reviewQueue = scheduleReview(d.reviewQueue, inst.problem.id, { correct: true, firstTime: true }); });
  document.dispatchEvent(new CustomEvent('pu:resolved', { detail: { iid: inst.iid, problem: inst.problem, score, mode: inst.mode } }));
}

function refresh(inst, feedback, kind) {
  const el = document.querySelector(`[data-pu-prob="${CSS.escape(inst.iid)}"]`);
  if (!el) return;
  const wrap = document.createElement('div');
  wrap.innerHTML = renderProblem(inst.problem, { mode: inst.mode, ctx: inst.ctx, iidPrefix: inst.iid.split(':')[0], number: el.dataset.number });
  const neu = wrap.firstElementChild;
  neu.dataset.number = el.dataset.number || '';
  el.replaceWith(neu);
  if (feedback) { const f = neu.querySelector('.pu-feedback'); f.innerHTML = feedback; f.className = 'pu-feedback ' + (kind || ''); }
}

export function responseOf(inst) {
  const p = inst.problem;
  if (p.type === 'numeric' || p.type === 'estimate') return inst.text;
  if (p.type === 'order') return inst.order;
  if (p.type === 'explain') return inst.ticked;
  return inst.selected;
}
export const instance = iid => INST.get(iid);
export function resetInstances(prefix) { for (const k of [...INST.keys()]) if (k.startsWith(prefix)) INST.delete(k); }
function previously(problem, mode, before) {
  const ev = store.get().attempts.filter(a => a.pid === problem.id && a.at < before && typeof a.score === 'number' && (mode === 'review' || a.mode === mode)).sort((a, b) => b.at - a.at)[0];
  return ev ? ev : null;
}

function doCheck(inst, confidence) {
  const p = inst.problem;
  const resp = responseOf(inst);
  const res = check(p, resp);
  if (res.status === 'format') { refresh(inst, esc(res.feedback), 'warn'); return; }
  inst.attempts++; inst.sinceHint++;
  (inst.history || (inst.history = [])).push({ response: shortResp(p, resp), status: res.status, correct: !!res.correct, feedback: String(res.feedback || ''), confidence });
  const flagged = confidence === 'sure' && !res.correct && !['nounit', 'unit'].includes(res.status);
  if (!inst.eventId) {
    const ev = logEvent(inst, { correct: res.correct, attemptNo: 1, confidence, status: res.status, response: shortResp(p, resp), misconception: res.misconception || null, sureWrong: flagged, score: res.correct ? undefined : 0 });
    inst.eventId = ev.id;
  } else {
    const ev = findEvent(inst.eventId);
    if (ev) { ev.tries = inst.attempts; ev.lastStatus = res.status; if (res.misconception) ev.misconception = res.misconception; store.save(); }
  }
  if (res.correct) { inst.solved = true; resolve(inst, { correct: true }); refresh(inst, `✅ ${rich(res.feedback)}`, 'good'); return; }
  inst.wrong++;
  let fb = esc(res.feedback);
  if (flagged) fb += ' <span class="pill warn">You were sure: worth a closer look</span>';
  refresh(inst, '❌ ' + fb, 'bad');
  if (inst.wrong >= 2) document.dispatchEvent(new CustomEvent('pu:struggling', { detail: { iid: inst.iid, problem: p } }));
}
function shortResp(p, r) { if (p.type === 'choice') return 'option ' + r; if (Array.isArray(r)) return r.join(','); return String(r ?? '').slice(0, 60); }

// ---------- events ----------
document.addEventListener('click', e => {
  const card = e.target.closest && e.target.closest('[data-pu-prob]');
  if (!card) return;
  const inst = INST.get(card.dataset.puProb);
  if (!inst) return;
  const t = e.target.closest('button,input');
  if (!t) return;
  if (t.dataset.puOpt !== undefined) { if (inst.solved) return; inst.selected = Number(t.dataset.puOpt); refresh(inst); return; }
  if (t.dataset.puLine !== undefined) { if (inst.solved) return; inst.selected = Number(t.dataset.puLine); refresh(inst); return; }
  if (t.dataset.puShape !== undefined) { if (inst.solved) return; inst.selected = t.dataset.puShape; refresh(inst); return; }
  if (t.dataset.puMove) { const [pos, dir] = t.dataset.puMove.split(':').map(Number); const o = inst.order, q = pos + dir; if (q < 0 || q >= o.length) return; [o[pos], o[q]] = [o[q], o[pos]]; refresh(inst); return; }
  if (t.dataset.puCheck) { doCheck(inst, t.dataset.puCheck); return; }
  if (t.hasAttribute('data-pu-hint')) {
    const h = hintState(inst); if (!h.show || !h.unlocked) return;
    inst.hints++; inst.sinceHint = 0; inst.lastHintAt = Date.now();
    if (inst.hints === (inst.problem.hints || []).length) { inst.solutionViewed = true; if (!inst.solved) { inst.solved = true; resolve(inst, { correct: false, solutionViewed: true }); } }
    refresh(inst); return;
  }
  if (t.hasAttribute('data-pu-stuck')) { inst.solutionViewed = true; inst.solved = true; resolve(inst, { correct: false, solutionViewed: true }); refresh(inst, 'Here is the full solution. Read it, then try a similar problem without looking.', 'warn'); return; }
  if (t.hasAttribute('data-pu-compare')) {
    const words = inst.text.trim().split(/\s+/).filter(Boolean).length;
    if (words < 12 || !/[.!?]/.test(inst.text)) { refresh(inst, 'Write at least two full sentences (about 12 words or more) before comparing.', 'warn'); return; }
    inst.explainOpen = true; inst.attempts = 1; refresh(inst); return;
  }
  if (t.dataset.puTick !== undefined) { const i = Number(t.dataset.puTick); inst.ticked = t.checked ? [...new Set([...inst.ticked, i])] : inst.ticked.filter(x => x !== i); return; }
  if (t.hasAttribute('data-pu-selfmark')) {
    const res = check(inst.problem, inst.ticked);
    inst.solved = true;
    logEvent(inst, { correct: res.correct, attemptNo: 1, selfMarked: true, response: inst.text.slice(0, 400) });
    const ev = store.get().attempts[store.get().attempts.length - 1]; inst.eventId = ev.id;
    resolve(inst, { correct: res.correct, selfScore: res.score });
    refresh(inst, esc(res.feedback) + (res.score < 1 ? ' Rewrite the missing points in your notebook in your own words.' : ' Excellent.'), res.correct ? 'good' : 'warn');
  }
});
document.addEventListener('input', e => {
  const t = e.target;
  if (!t || !t.dataset) return;
  const iid = t.dataset.puInput || t.dataset.puText;
  if (!iid) return;
  const inst = INST.get(iid);
  if (inst) {
    inst.text = t.value;
    const card = t.closest('[data-pu-prob]');
    const seg = card && card.querySelector('.pu-confseg');
    if (seg) { const ready = answered(inst); seg.classList.toggle('pu-wait', !ready); const tip = card.querySelector('.pu-typefirst'); if (tip) tip.hidden = ready; }
  }
});
document.addEventListener('keydown', e => {
  if (e.key !== 'Enter' || !e.target.dataset || !e.target.dataset.puInput) return;
  const inst = INST.get(e.target.dataset.puInput); if (inst && !inst.solved) { e.preventDefault(); doCheck(inst, 'unsure'); }
});
// Update hint countdowns once a second.
setInterval(() => {
  document.querySelectorAll('.pu-hint-btn[disabled]').forEach(b => {
    const card = b.closest('[data-pu-prob]'); const inst = card && INST.get(card.dataset.puProb); if (!inst) return;
    const tmp = document.createElement('div'); tmp.innerHTML = hintBtn(inst); const nb = tmp.firstElementChild;
    if (nb) b.replaceWith(nb);
  });
}, 1000);

export function problemList(problems, opts = {}) {
  return `<div class="pu-problems">${problems.map((p, i) => renderProblem(p, { ...opts, number: (opts.start || 0) + i + 1 }).replace('data-pu-prob=', `data-number="${(opts.start || 0) + i + 1}" data-pu-prob=`)).join('')}</div>`;
}
export function grade(inst) { return check(inst.problem, responseOf(inst)); }
export function logExamAnswer(inst, res, examId) {
  return logEvent(inst, { correct: res.correct, attemptNo: 1, hints: 0, score: res.correct ? 1 : 0, examId, response: shortResp(inst.problem, responseOf(inst)) });
}
export function toastSolved(msg) { toast(msg); }
