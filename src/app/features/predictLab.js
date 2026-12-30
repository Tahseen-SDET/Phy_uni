// Locked-in predictions: the animation's sliders stay locked until the learner commits a prediction,
// then the app compares the prediction with the model's measured result.
// In a week pack (Day 3) the card is the whole guided sequence: look → predict → test → explain,
// with the week's own question, starting values and explanation.
import { esc, rich, para, toast } from '../core/dom.js';
import * as store from '../core/store.js';
import { subject, subjectOf } from '../core/subjects.js';
import { MODELS, CHOICES, params, controlRow, actualDirection, outputFor, sayValue } from '../engine/predictcore.js';
import { fmt } from '../engine/checkers.js';

// In-memory state for the visible prediction (per page key).
const live = {};
const keyFor = where => where === 'lab' ? 'lab:' + state.labSim : `${state.year}:${state.week}:class`;
const simFor = where => where === 'lab' ? state.labSim : currentWeek().sim;
const ucFirst = s => /^[a-z][A-Z]/.test(s) ? s : s.charAt(0).toUpperCase() + s.slice(1);   // so does "pH"
// Results to 3 significant figures, as the precision policy asks of answers.
const nice = v => Number.isFinite(v) ? String(Number(Number(v).toPrecision(Math.abs(v) >= 1000 && Math.abs(v) < 10000 ? 4 : 3))) : v > 0 ? 'no limit' : String(v);
const DIR = { up: 'increase', down: 'decrease', same: 'stay the same' };
const DID = { up: 'increased', down: 'decreased', same: 'stayed the same' };
const unitText = u => u && u !== 'relative' ? ' ' + esc(u) : u === 'relative' ? ' (relative units)' : '';
const changed = () => document.dispatchEvent(new CustomEvent('pu:daychange'));

function targetValue(row, from) {
  const [, , min, max, , step] = row;
  const span = max - min;
  let to = from + span * 0.3;
  if (to > max) to = from - span * 0.3;
  to = Math.round(to / step) * step;
  return Math.max(min, Math.min(max, Number(to.toFixed(6))));
}

export const predictionLocked = k => !!live[k] && live[k].phase !== 'predict';
export const predictionTested = k => store.get().predictions.some(x => x.key === k);
export const classKey = () => keyFor('class');
export const predictionInfo = k => live[k] ? { phase: live[k].phase, choice: live[k].choice, reason: live[k].reason, free: live[k].free, output: live[k].output, sim: live[k].sim } : null;

function newState(where, pk, free) {
  const sim = simFor(where), m = MODELS[sim];
  const P = pk && pk.prediction;
  const row = controlRow(sim, (P && P.control) || m.control);
  const fixed = P && !free && P.from !== undefined && P.to !== undefined;
  if (fixed && where === 'class') { state.params = {}; state.params[row[0]] = P.from; }
  const from = fixed ? P.from : Number(params(sim)[row[0]]);
  return { phase: 'predict', sim, control: row[0], from, to: fixed ? P.to : targetValue(row, from), output: (P && P.output) || null, pack: !!P, free: !!free };
}

const STEPS = ['Look', 'Predict', 'Test', 'Explain'];
function stepStrip(phase) {
  const at = { predict: 1, test: 2, result: 3 }[phase];
  return `<ol class="pu-psteps" aria-label="Steps">${STEPS.map((s, i) => `<li class="${i < at ? 'done' : ''} ${i === at ? 'now' : ''}"${i === at ? ' aria-current="step"' : ''}>${i < at ? '✓ ' : ''}${s}</li>`).join('')}</ol>`;
}

export function predictionCard(where, pk) {
  const sim = simFor(where), m = MODELS[sim];
  // The models come with the later file; the page is drawn again when it is there (PU.lateReady in main.js).
  if (!m) return window.PU_SCENES ? '' : '<div class="card pad small muted" role="status" data-pu-openpage>Getting the prediction ready…</div>';
  const k = keyFor(where);
  if (!live[k]) live[k] = newState(where, pk, false);
  const st = live[k];
  const P = pk && pk.prediction;
  const guided = st.pack && P;
  const row = controlRow(sim, st.control);
  const val = v => esc(sayValue(row, v, fmt));
  const label = esc(row[1]);
  const out = outputFor(sim, st.output);
  const outName = esc(out.name);
  const head = guided ? stepStrip(st.phase) : '';
  if (st.phase === 'predict') {
    const prev = guided && !st.free ? [...store.get().predictions].reverse().find(x => x.key === k && x.sim === sim && x.control === st.control && (x.output || null) === st.output) : null;   // only a test of this same question
    const prevNote = prev ? `<p class="small muted">You tested this on ${esc(new Date(prev.at).toLocaleDateString([], { day: 'numeric', month: 'short' }))}: you predicted it would ${esc(DIR[prev.choice])}, and it ${esc(DID[prev.actual])}. You can try it again.</p>` : '';
    const question = guided && P.question && !st.free ? rich(P.question) : `If you change <strong>${label}</strong> from <strong>${val(st.from)}</strong> to <strong>${val(st.to)}</strong>, what happens to the <strong>${outName}</strong>?`;
    return `<div class="card pad pu-predict" data-pu-predict="${esc(k)}"><div class="eyebrow">${guided ? 'PREDICT, THEN TEST · ' : ''}THE SLIDERS UNLOCK AFTER YOU COMMIT</div>${head}${guided && P.look && !st.free ? `<div class="pu-look"><strong>Look first.</strong> ${rich(P.look)}</div>` : ''}${prevNote}${guided && !st.free ? `<p>${rich(P.setup)}</p>` : ''}<p class="question">${question}</p><div class="row" role="group" aria-label="Your prediction">${CHOICES.map(([id, txt]) => `<button type="button" class="btn sm ${st.choice === id ? '' : 'outline'}" data-pu-pchoice="${id}" aria-pressed="${st.choice === id}">${txt}</button>`).join('')}</div><textarea class="pu-text" data-pu-preason placeholder="Because… (optional, but it helps you learn)" aria-label="Your reason">${esc(st.reason || '')}</textarea><div class="row"><button type="button" class="btn" data-pu-plock ${st.choice ? '' : 'disabled'}>Lock in my prediction</button></div></div>`;
  }
  if (st.phase === 'test') {
    return `<div class="card pad pu-predict" data-pu-predict="${esc(k)}"><div class="eyebrow">NOW TEST IT</div>${head}<p>You predicted the ${outName} will <strong>${esc(DIR[st.choice])}</strong>. Set <strong>${label}</strong> to <strong>${val(st.to)}</strong> with its slider ${where === 'lab' ? 'below' : 'in the model below'}, watch what happens, then check.</p><div class="row"><button type="button" class="btn" data-pu-pcheck>Check my prediction</button></div></div>`;
  }
  const r = st.result;
  const right = r.dir === st.choice;
  return `<div class="card pad pu-predict" data-pu-predict="${esc(k)}"><div class="eyebrow">PREDICTION VS RESULT</div>${head}<p>${right ? '✅' : '❌'} You predicted the ${outName} would <strong>${esc(DIR[st.choice])}</strong>. When the ${label.toLowerCase()} went from ${val(r.a)} to ${val(r.b)}, the ${outName} in the model went from <strong>${nice(r.from)}</strong> to <strong>${nice(r.to)}</strong>${Number.isFinite(r.to) ? unitText(out.unit) : ''}: it <strong>${esc(DID[r.dir])}</strong>.</p>${guided && !st.free ? `<div class="callout green"><strong>What the ${subject(state.year).study} says</strong>${para(P.explain)}</div>` : ''}<label for="puSurprise"><strong>${right ? 'Explain why it happened, in one or two sentences.' : 'What surprised you? What would you now say instead?'}</strong></label><textarea class="pu-text" id="puSurprise" data-pu-psurprise>${esc(st.note || '')}</textarea><p class="small muted" data-pu-psaved>${st.note ? 'Saved to your prediction log.' : 'What you write here is saved to your prediction log as you type.'}</p><div class="row"><button type="button" class="btn sm outline" data-pu-pagain>Predict another change</button></div></div>`;
}

// Lock or unlock the animation controls according to the prediction state.
export function applyLock(where) {
  const k = keyFor(where), st = live[k];
  const shell = document.querySelector(`#view-${state.view} .sim-shell`);
  if (!shell || !MODELS[simFor(where)]) return;
  const locked = !st || st.phase === 'predict';
  shell.querySelectorAll('[data-param]').forEach(inp => { inp.disabled = locked; inp.closest('label')?.classList.toggle('pu-locked-ctl', locked); });
  shell.classList.toggle('pu-sim-locked', locked);
}

// Lab view: insert the card above the animation.
export function enhanceLab() {
  const shell = document.querySelector('#view-lab .sim-shell');
  if (!shell || document.querySelector('#view-lab .pu-predict')) { applyLock('lab'); return; }
  const wrap = document.createElement('div');
  wrap.innerHTML = predictionCard('lab');
  const card = wrap.firstElementChild;
  if (card) shell.parentElement.insertBefore(card, shell.parentElement.querySelector('.weekly-animation, .sim-shell') || shell);
  applyLock('lab');
}

const packFor = where => where === 'class' ? window.PU && window.PU.currentPack && window.PU.currentPack() : null;
function rerenderCard(k) {
  const el = document.querySelector(`[data-pu-predict="${CSS.escape(k)}"]`);
  if (!el) return;
  const where = k.startsWith('lab:') ? 'lab' : 'class';
  const wrap = document.createElement('div'); wrap.innerHTML = predictionCard(where, packFor(where));
  el.replaceWith(wrap.firstElementChild);
  applyLock(where);
  changed();
}

document.addEventListener('click', e => {
  const card = e.target.closest && e.target.closest('[data-pu-predict]');
  if (!card) return;
  const k = card.dataset.puPredict, st = live[k];
  if (!st) return;
  const b = e.target.closest('button'); if (!b) return;
  if (b.dataset.puPchoice) { st.choice = b.dataset.puPchoice; st.reason = card.querySelector('[data-pu-preason]')?.value || st.reason; rerenderCard(k); return; }
  if (b.hasAttribute('data-pu-plock')) { st.reason = card.querySelector('[data-pu-preason]')?.value || ''; st.phase = 'test'; rerenderCard(k); toast('Prediction locked in. The sliders are unlocked.'); return; }
  if (b.hasAttribute('data-pu-pcheck')) {
    const now = Number(params(st.sim)[st.control]);
    if (Math.abs(now - st.from) < 1e-9) { toast('Move the slider first, then check.'); return; }
    if (Math.sign(now - st.from) !== Math.sign(st.to - st.from)) { toast(`Move the slider the other way, towards ${sayValue(controlRow(st.sim, st.control), st.to, fmt)}, to test your prediction.`); return; }
    const r = actualDirection(st.sim, st.control, st.from, now, st.output);
    st.result = { ...r, a: st.from, b: now };
    st.phase = 'result';
    store.update(d => d.predictions.push({ key: k, sim: st.sim, control: st.control, output: st.output, from: st.from, to: now, choice: st.choice, reason: st.reason, actual: r.dir, correct: r.dir === st.choice, at: Date.now() }));
    rerenderCard(k); return;
  }
  if (b.hasAttribute('data-pu-pagain')) {
    const where = k.startsWith('lab:') ? 'lab' : 'class';
    live[k] = newState(where, packFor(where), true);
    rerenderCard(k);
  }
});

// The explanation after a result is saved as the learner types.
let noteTimer = null;
document.addEventListener('input', e => {
  const t = e.target;
  if (!t.matches || !t.matches('[data-pu-psurprise]')) return;
  const card = t.closest('[data-pu-predict]'); if (!card) return;
  const k = card.dataset.puPredict, st = live[k]; if (!st) return;
  st.note = t.value;
  clearTimeout(noteTimer);
  noteTimer = setTimeout(() => {
    store.update(d => { const last = [...d.predictions].reverse().find(x => x.key === k); if (last) last.note = st.note; });
    const s = card.querySelector('[data-pu-psaved]'); if (s) s.textContent = 'Saved to your prediction log.';
  }, 600);
});

// A pack week's own model (Day 3, or the textbook's animation tab), or null anywhere else.
export function packModel(sim) {
  if (!((state.view === 'class' && state.day === 3) || (state.view === 'book' && state.bookTab === 'animate'))) return null;
  const pk = window.PU && window.PU.currentPack && window.PU.currentPack();
  return pk && pk.prediction && currentWeek().sim === sim ? pk.prediction : null;
}
// The week's starting value for a slider: the prediction's "from" for its own control, or a value the pack sets.
export function presetFor(sim, id) {
  const P = packModel(sim); if (!P) return undefined;
  return P.control === id && P.from !== undefined ? P.from : P.set && P.set[id];
}
// Which sliders the week shows: all of them, unless the pack lists the ones it needs.
export function showsControl(sim, id) {
  const P = packModel(sim);
  return !P || !P.show || P.show.includes(id);
}

// The live reading under a pack week's model: the quantity the week's prediction is about.
export function readoutFor(sim) {
  if (!((state.view === 'class' && state.day === 3) || (state.view === 'book' && state.bookTab === 'animate'))) return '';
  const pk = window.PU && window.PU.currentPack && window.PU.currentPack();
  if (!pk || !pk.prediction || currentWeek().sim !== sim) return '';
  const st = live[keyFor('class')];
  const o = outputFor(sim, (st && st.output) || pk.prediction.output);
  if (!o) return '';
  const v = o.f(params(sim));
  if (!Number.isFinite(v)) return `${ucFirst(o.name)}: ${nice(v)}`;
  return `${ucFirst(o.name)}: ${nice(v)}${o.unit === 'relative' ? ' (relative)' : o.unit ? ' ' + o.unit : ''}`;
}

// The caption line drawn on a pack week's animation (the animation's own warnings still show). The caption says
// what happens, so on Day 3 it waits until the learner has committed a prediction.
export function captionFor() {
  if (!((state.view === 'class' && state.day === 3) || (state.view === 'book' && state.bookTab === 'animate'))) return '';
  if (state.view === 'class' && live[classKey()] && !predictionLocked(classKey())) return 'Watch the animation, then make your prediction above. The sliders unlock when you lock it in.';
  const pk = window.PU && window.PU.currentPack && window.PU.currentPack();
  return (pk && pk.prediction && pk.prediction.caption) || '';
}

// The predictions of one subject; those made in the Animation Lab belong to none, and count with physics as they always have.
export function predictionStats(own = subjectOf(state.year)) {
  const ps = store.get().predictions.filter(p => subjectOf(p.key) === own);
  const byMonth = {};
  for (const p of ps) { const m = new Date(p.at).toISOString().slice(0, 7); (byMonth[m] = byMonth[m] || []).push(p.correct); }
  return { total: ps.length, correct: ps.filter(p => p.correct).length, byMonth };
}
