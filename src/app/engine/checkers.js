// Answer checkers for every problem type. Pure functions: (problem, response) -> result.
// result = { correct: bool, status: 'right'|'wrong'|'unit'|'nounit'|'format'|'close', feedback: string, misconception?: string }
import { checkRay } from './raydiag.js';
import { checkEquation } from './equation.js';
import { checkShells } from './shells.js';
import { checkLabels } from './labels.js';
import { checkDots } from './lewis.js';
import { splitQuantity, parseUnit, sameDims, convert } from './units.js';
import { tryEvaluate } from './expr.js';

export function expectedValue(problem) {
  const a = problem.answer || {};
  if (typeof a.value === 'number') return a.value;
  if (problem.check) return tryEvaluate(problem.check);
  return null;
}

function readNumber(input, expectedUnit) {
  const raw = String(input ?? '').trim();
  if (!raw) return { error: 'empty' };
  let q = splitQuantity(raw);
  if (!q) {
    // allow a small expression like "5*4+0.5*2*16"
    const v = tryEvaluate(raw);
    if (v === null) return { error: 'format' };
    q = { value: v, unit: '' };
  }
  if (q.unit && /^[-+*/^()\d.\s]/.test(q.unit)) {
    const v = tryEvaluate(raw.replace(/[a-zA-Zµμ°Ω%/·⁻²³ ]+$/, ''));
    if (v === null) return { error: 'format' };
    q = { value: v, unit: '' };
  }
  if (!expectedUnit) return { value: q.value, unit: q.unit };
  if (!q.unit) {
    const pe0 = parseUnit(expectedUnit);
    // Dimensionless answers (%, degrees, plain ratios with a unit label): a bare number is read in the expected unit.
    if (pe0 && pe0.dims.every(d => d === 0)) return { value: q.value, unit: expectedUnit };
    return { value: q.value, unit: '', missingUnit: true };
  }
  const pu = parseUnit(q.unit), pe = parseUnit(expectedUnit);
  if (!pu) return { value: q.value, unit: q.unit, unknownUnit: true };
  if (!sameDims(pu, pe)) return { value: q.value, unit: q.unit, wrongDims: true };
  return { value: convert(q.value, q.unit, expectedUnit), unit: expectedUnit, given: q.value };
}

const within = (v, target, rel, abs) => Math.abs(v - target) <= Math.max(Math.abs(target) * rel, abs || 0);

// Significant figures in the number the learner typed (leading zeros never count; trailing zeros of a whole number don't).
export function sigFigs(input) {
  const m = String(input ?? '').trim().match(/^[-+\u2212]?(\d+(?:\.\d*)?|\.\d+)/);
  if (!m) return 0;
  let s = m[1];
  if (s.includes('.')) return s.replace('.', '').replace(/^0+/, '').length;
  return s.replace(/^0+/, '').replace(/0+$/, '').length;
}

// A rounded answer is right when the true value rounds to it: within half a unit of the learner's last figure.
// Needs at least 2 significant figures, so "3" never passes for 3.4.
export function roundsTo(given, target, k) {
  if (!(k >= 2) || !Number.isFinite(given) || !Number.isFinite(target) || given === 0) return false;
  const place = Math.pow(10, Math.floor(Math.log10(Math.abs(given))) - k + 1);
  return Math.abs(given - target) <= place / 2 * (1 + 1e-9);
}

export function checkNumeric(problem, input) {
  const a = problem.answer || {};
  const target = expectedValue(problem);
  const unit = a.unit || '';
  const rel = typeof a.tolerance === 'number' ? a.tolerance : 0.02;
  // Temperature differences: °C and K steps are the same size, so no 273.15 offset applies.
  const fixDelta = u => a.delta ? String(u).replace(/°\s*C|degC/g, 'K') : u;
  const r = readNumber(a.delta ? fixDelta(input) : input, fixDelta(unit));
  if (r.error === 'empty') return { correct: false, status: 'format', feedback: 'Type an answer first.' };
  if (r.error) return { correct: false, status: 'format', feedback: 'Write a number, then its unit, for example "36 m".' };
  if (r.unknownUnit) return { correct: false, status: 'unit', feedback: `I don't recognise the unit "${r.unit}". Try a standard SI unit such as ${unit || 'm, s, kg'}.` };
  if (r.wrongDims) return { correct: false, status: 'unit', feedback: `"${r.unit}" measures a different kind of quantity from the answer. Which quantity is the question asking for?` };
  let ok = within(r.value, target, rel, a.abs);
  // Precision policy: a correct value rounded to 2 or more significant figures is accepted, even when
  // the stored answer carries more digits than the 2% tolerance allows for.
  // An `exact` answer, such as a reading from a scale, needs every digit the instrument shows.
  if (!ok && Number.isFinite(target)) {
    const given = typeof r.given === 'number' ? r.given : r.value;
    const factor = typeof r.given === 'number' && r.given !== 0 ? r.value / r.given : 1;
    if (roundsTo(given, target / factor, sigFigs(input))) {
      if (a.exact) return { correct: false, status: 'close', feedback: 'Nearly: that is right as far as it goes. Give every digit that the scale shows.' };
      ok = true;
    }
  }
  if (r.missingUnit) {
    return ok ? { correct: false, status: 'nounit', feedback: `Right number, but an answer needs its unit. Add the unit (${unit}).` }
      : { correct: false, status: 'wrong', feedback: 'Not yet. Also remember to include a unit.' };
  }
  if (ok) return { correct: true, status: 'right', feedback: 'Correct.' };
  // common slips: off by factor 10^n, sign error, forgot to halve/double
  const ratio = r.value / target;
  if (target !== 0 && Math.abs(Math.abs(ratio) - 1) < rel * 1.5 && ratio < 0) return { correct: false, status: 'close', feedback: 'The size is right but the sign is not. Which direction did you choose as positive?' };
  if (target !== 0 && [10, 100, 1000, 0.1, 0.01, 0.001].some(f => within(ratio, f, 0.02))) return { correct: false, status: 'close', feedback: 'Your answer is off by a power of ten. Check your unit conversions.' };
  if (target !== 0 && [2, 0.5].some(f => within(ratio, f, 0.02))) return { correct: false, status: 'close', feedback: 'You are out by a factor of 2. Check for a missing ½ or a doubled quantity.' };
  return { correct: false, status: 'wrong', feedback: 'Not yet. Re-read what the question asks for and check each step.' };
}

export function checkEstimate(problem, input) {
  const a = problem.answer || {};
  const target = expectedValue(problem);
  const factor = a.factor || 10;
  const r = readNumber(input, a.unit || '');
  if (r.error) return { correct: false, status: 'format', feedback: 'Give a rough number and a unit, for example "2000 kg".' };
  if (r.wrongDims || r.unknownUnit) return { correct: false, status: 'unit', feedback: 'Check the unit: it should measure the same kind of quantity as the question.' };
  if (r.missingUnit) return { correct: false, status: 'nounit', feedback: `Add a unit (${a.unit}).` };
  if (r.value <= 0 || target <= 0) return { correct: false, status: 'wrong', feedback: 'An estimate of this quantity should be positive.' };
  const ratio = r.value / target;
  if (ratio <= factor && ratio >= 1 / factor) return { correct: true, status: 'right', feedback: `Good estimate: within a factor of ${factor} of a careful value (about ${fmt(target)} ${a.unit}).` };
  return { correct: false, status: 'wrong', feedback: ratio > 1 ? 'Too large. Which of your assumed values could be smaller?' : 'Too small. Which of your assumed values could be larger?' };
}

export function checkChoice(problem, index) {
  const opt = (problem.options || [])[index];
  if (!opt) return { correct: false, status: 'format', feedback: 'Choose an option.' };
  if (opt.correct) return { correct: true, status: 'right', feedback: opt.feedback || 'Correct.' };
  return { correct: false, status: 'wrong', feedback: opt.feedback || 'Not this one. Think about why it is tempting, then try again.', misconception: opt.misconception };
}

export function checkOrder(problem, order) {
  const n = (problem.items || []).length;
  if (!Array.isArray(order) || order.length !== n) return { correct: false, status: 'format', feedback: 'Put every step in order.' };
  const ok = order.every((v, i) => v === i);
  if (ok) return { correct: true, status: 'right', feedback: 'Correct order.' };
  const right = order.filter((v, i) => v === i).length;
  return { correct: false, status: 'wrong', feedback: `${right} of ${n} steps are in the right place. Which step must come first, and why?` };
}

export function checkSpot(problem, index) {
  if (index === problem.wrong) return { correct: true, status: 'right', feedback: problem.feedback || 'Yes, that is the faulty line.' };
  return { correct: false, status: 'wrong', feedback: 'That line is fine. Check each step against the one before it.' };
}

export function checkSketch(problem, shape) {
  if (!shape) return { correct: false, status: 'format', feedback: 'Pick a graph shape.' };
  if (shape === problem.answer) return { correct: true, status: 'right', feedback: problem.feedback || 'Correct shape.' };
  const fb = (problem.shapeFeedback || {})[shape];
  return { correct: false, status: 'wrong', feedback: fb || 'Not that shape. Think about how the quantity changes at the start compared with later.' };
}

// Explanations are self-marked against the marking guide: score = ticked points / total.
export function scoreExplain(problem, ticked) {
  const total = (problem.rubric || []).length || 1;
  const got = (ticked || []).length;
  const score = got / total;
  return { correct: score >= 0.75, status: score >= 0.75 ? 'right' : 'wrong', score, feedback: `You covered ${got} of ${total} key points.` };
}

// Vector problems: the response is the arrow's [sideways, up-down] parts; answer { x, y, tol } in grid units.
// Optional `wrongs` give feedback for expected mistakes: [{ x, y, feedback, misconception }].
export function checkVector(problem, r) {
  const a = problem.answer || {}, tol = a.tol ?? 0.01;
  if (!Array.isArray(r) || (r[0] === 0 && r[1] === 0)) return { correct: false, status: 'format', feedback: 'Drag the arrow tip (or use the arrow keys) to draw your arrow first.' };
  const near = (u, v) => Math.abs(u - v) <= tol + 1e-9;
  if (near(r[0], a.x) && near(r[1], a.y)) return { correct: true, status: 'right', feedback: problem.feedbackRight || 'Right: the arrow has the correct size and direction.' };
  const w = (problem.wrongs || []).find(x => near(r[0], x.x) && near(r[1], x.y));
  if (w) return { correct: false, status: 'wrong', feedback: w.feedback, misconception: w.misconception };
  if (near(r[0], -a.x) && near(r[1], -a.y)) return { correct: false, status: 'wrong', feedback: 'Your arrow is the right length but points the opposite way. Which way does it act?' };
  if (near(r[0], a.x)) return { correct: false, status: 'wrong', feedback: 'The sideways part is right. Check how far up or down the arrow should go.' };
  if (near(r[1], a.y)) return { correct: false, status: 'wrong', feedback: 'The up-down part is right. Check the sideways part.' };
  if (Math.abs(Math.hypot(r[0], r[1]) - Math.hypot(a.x, a.y)) <= tol * 1.5) return { correct: false, status: 'wrong', feedback: 'The length is right, but the direction is not.' };
  return { correct: false, status: 'wrong', feedback: 'Not quite. Check each part of the arrow: how far across, and how far up or down?' };
}

// Free-body diagrams. The response is { [forceId]: { dir, size } } for each force the learner added.
// problem.forces: the forces that act [{ id, label, dir, size }] (size: a reference size that satisfies `sizes`);
// problem.distractors: forces offered that do not act [{ id, label, why, misconception }];
// problem.sizes: how the right forces compare [[a, '=', b], [a, '>', b]] (each arrow's size runs 1–5).
export const FBD_DIRS = ['up', 'down', 'left', 'right', 'up-left', 'up-right', 'down-left', 'down-right'];
export function checkFbd(problem, r) {
  const forces = problem.forces || [], offered = forces.concat(problem.distractors || []);
  const name = id => String((offered.find(f => f.id === id) || {}).label || id).toLowerCase();
  const on = r && typeof r === 'object' ? Object.keys(r).filter(id => r[id] && r[id].dir) : [];
  if (!on.length) return { correct: false, status: 'format', feedback: 'Add the forces that act on the object first: choose each force, then its direction.' };
  const extra = on.find(id => !forces.some(f => f.id === id));
  if (extra) {
    const d = (problem.distractors || []).find(x => x.id === extra);
    return { correct: false, status: 'wrong', feedback: (d && d.why) || `The ${name(extra)} does not act on this object.`, misconception: d && d.misconception };
  }
  const missing = forces.filter(f => !(r[f.id] && r[f.id].dir));
  if (missing.length) return { correct: false, status: 'wrong', feedback: missing.length === 1 ? 'One force is missing. Think about everything that touches the object, and about gravity.' : `${missing.length} forces are missing. Think about everything that touches the object, and about gravity.` };
  const turned = forces.find(f => r[f.id].dir !== f.dir);
  if (turned) return { correct: false, status: 'wrong', feedback: `You have the right forces. Check which way the ${name(turned.id)} points.` };
  for (const [a, op, b] of problem.sizes || []) {
    const A = Number(r[a].size), B = Number(r[b].size), ok = op === '=' ? A === B : op === '>' ? A > B : A < B;
    if (!ok) return { correct: false, status: 'wrong', feedback: `The forces and directions are right. Now compare the ${name(a)} with the ${name(b)}: is there a resultant force, and which way?` };
  }
  return { correct: true, status: 'right', feedback: problem.feedbackRight || `Right: all ${forces.length} forces, each pointing the right way${(problem.sizes || []).length ? ', with the right sizes' : ''}.` };
}

export function check(problem, response) {
  switch (problem.type) {
    case 'fbd': return checkFbd(problem, response);
    case 'ray': return checkRay(problem, response);
    case 'equation': return checkEquation(problem, response);
    case 'shells': return checkShells(problem, response);
    case 'dots': return checkDots(problem, response);
    case 'label': return checkLabels(problem, response);
    case 'vector': return checkVector(problem, response);
    case 'numeric': return checkNumeric(problem, response);
    case 'estimate': return checkEstimate(problem, response);
    case 'choice': return checkChoice(problem, response);
    case 'order': return checkOrder(problem, response);
    case 'spot': return checkSpot(problem, response);
    case 'sketch': return checkSketch(problem, response);
    case 'explain': return scoreExplain(problem, response);
    default: return { correct: false, status: 'format', feedback: 'Unknown problem type.' };
  }
}

export function fmt(v) {
  if (v === null || v === undefined || !Number.isFinite(v)) return String(v);
  const a = Math.abs(v);
  if (a !== 0 && (a >= 1e5 || a < 1e-3)) return v.toExponential(2).replace('e+', ' × 10^').replace('e-', ' × 10^-');
  return String(Math.round(v * 1000) / 1000);
}
