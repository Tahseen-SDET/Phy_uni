// Locked-in predictions: the animation's sliders stay locked until the learner commits a prediction,
// then the app compares the prediction with the model's measured result.
import { esc, rich, toast } from '../core/dom.js';
import * as store from '../core/store.js';
import { MODELS, CHOICES, params, controlRow, actualDirection } from '../engine/predict.js';
import { fmt } from '../engine/checkers.js';

// In-memory state for the visible prediction (per page key).
const live = {};
const keyFor = where => where === 'lab' ? 'lab:' + state.labSim : `${state.year}:${state.week}:class`;
const simFor = where => where === 'lab' ? state.labSim : currentWeek().sim;

function targetValue(row, from) {
  const [, , min, max, , step] = row;
  const span = max - min;
  let to = from + span * 0.3;
  if (to > max) to = from - span * 0.3;
  to = Math.round(to / step) * step;
  return Math.max(min, Math.min(max, Number(to.toFixed(6))));
}

export function predictionCard(where, pk) {
  const sim = simFor(where), m = MODELS[sim];
  if (!m) return '';
  const k = keyFor(where);
  const controlId = (pk && pk.prediction && pk.prediction.control) || m.control;
  const row = controlRow(sim, controlId);
  const st = live[k];
  const unit = row[6] || '';
  if (!st) {
    const from = Number(params(sim)[row[0]]), to = targetValue(row, from);
    live[k] = { phase: 'predict', sim, control: row[0], from, to };
    return predictionCard(where, pk);
  }
  const label = esc(row[1]);
  const out = esc(m.output);
  if (st.phase === 'predict') {
    return `<div class="card pad pu-predict" data-pu-predict="${esc(k)}"><div class="eyebrow">PREDICT FIRST · THE SLIDERS UNLOCK AFTER YOU COMMIT</div>${pk && pk.prediction ? `<p>${rich(pk.prediction.setup)}</p>` : ''}<p class="question">If you change <strong>${label}</strong> from <strong>${fmt(st.from)}${esc(unit)}</strong> to <strong>${fmt(st.to)}${esc(unit)}</strong>, what happens to the <strong>${out.toLowerCase()}</strong>?</p><div class="row">${CHOICES.map(([id, txt]) => `<button type="button" class="btn sm ${st.choice === id ? '' : 'outline'}" data-pu-pchoice="${id}">${txt}</button>`).join('')}</div><textarea class="pu-text" data-pu-preason placeholder="Because… (optional, but it helps you learn)" aria-label="Your reason">${esc(st.reason || '')}</textarea><div class="row"><button type="button" class="btn" data-pu-plock ${st.choice ? '' : 'disabled'}>Lock in my prediction</button></div></div>`;
  }
  if (st.phase === 'test') {
    return `<div class="card pad pu-predict" data-pu-predict="${esc(k)}"><div class="eyebrow">NOW TEST IT</div><p>You predicted: <strong>${esc(CHOICES.find(c => c[0] === st.choice)[1].toLowerCase())}</strong>. Set <strong>${label}</strong> to <strong>${fmt(st.to)}${esc(unit)}</strong> with its slider below, watch the animation, then check.</p><div class="row"><button type="button" class="btn" data-pu-pcheck>Check my prediction</button></div></div>`;
  }
  const r = st.result;
  const right = r.dir === st.choice;
  return `<div class="card pad pu-predict" data-pu-predict="${esc(k)}"><div class="eyebrow">PREDICTION VS RESULT</div><p>${right ? '✅' : '❌'} You predicted the ${out.toLowerCase()} would <strong>${esc({ up: 'increase', down: 'decrease', same: 'stay the same' }[st.choice])}</strong>. When ${label.toLowerCase()} went from ${fmt(r.a)}${esc(unit)} to ${fmt(r.b)}${esc(unit)}, the model's ${out.toLowerCase()} went from <strong>${fmt(r.from)}</strong> to <strong>${fmt(r.to)}</strong>${m.unit && m.unit !== 'relative' ? ' ' + esc(m.unit) : m.unit === 'relative' ? ' (relative units)' : ''}: it <strong>${esc({ up: 'increased', down: 'decreased', same: 'stayed the same' }[r.dir])}</strong>.</p><label for="puSurprise"><strong>${right ? 'Explain why it happened, in one or two sentences.' : 'What surprised you? What would you now say instead?'}</strong></label><textarea class="pu-text" id="puSurprise" data-pu-psurprise>${esc(st.note || '')}</textarea><div class="row"><button type="button" class="btn sm" data-pu-psave>Save to my predictions</button><button type="button" class="btn sm outline" data-pu-pagain>Predict another change</button></div></div>`;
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

function rerenderCard(k) {
  const el = document.querySelector(`[data-pu-predict="${CSS.escape(k)}"]`);
  if (!el) return;
  const where = k.startsWith('lab:') ? 'lab' : 'class';
  const pk = where === 'class' ? window.PU && window.PU.currentPack && window.PU.currentPack() : null;
  const wrap = document.createElement('div'); wrap.innerHTML = predictionCard(where, pk);
  el.replaceWith(wrap.firstElementChild);
  applyLock(where);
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
    if (Math.sign(now - st.from) !== Math.sign(st.to - st.from)) { toast(`Move the slider the other way, towards ${fmt(st.to)}, to test your prediction.`); return; }
    const r = actualDirection(st.sim, st.control, st.from, now);
    st.result = { ...r, a: st.from, b: now };
    st.phase = 'result';
    store.update(d => d.predictions.push({ key: k, sim: st.sim, control: st.control, from: st.from, to: now, choice: st.choice, reason: st.reason, actual: r.dir, correct: r.dir === st.choice, at: Date.now() }));
    rerenderCard(k); return;
  }
  if (b.hasAttribute('data-pu-psave')) {
    const note = card.querySelector('[data-pu-psurprise]')?.value || '';
    st.note = note;
    store.update(d => { const last = [...d.predictions].reverse().find(x => x.key === k); if (last) last.note = note; });
    toast('Saved to your prediction log.'); return;
  }
  if (b.hasAttribute('data-pu-pagain')) { delete live[k]; rerenderCard(k); }
});

export function predictionStats() {
  const ps = store.get().predictions;
  const byMonth = {};
  for (const p of ps) { const m = new Date(p.at).toISOString().slice(0, 7); (byMonth[m] = byMonth[m] || []).push(p.correct); }
  return { total: ps.length, correct: ps.filter(p => p.correct).length, byMonth };
}
