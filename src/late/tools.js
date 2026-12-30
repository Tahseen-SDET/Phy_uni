// The tools of an experiment, under every animation (plan A4): slow motion, single steps, readings on screen, a live
// graph, "Record this reading" into the data notebook, a stopwatch for swings and turns, and a note to listen to.
// The animation's state is also put into words for screen readers (plan A7, describe.js).
import { TRACES, STILL } from './traces.js';
import { SAY } from './describe.js';
import { values, fmt, ticks } from './frame.js';
import { inkFor } from './dark.js';
import { watchHtml, watchClick, watchReset, WATCHED } from './stopwatch.js';

const RATES = [[1, 'normal'], [0.5, '½ speed'], [0.25, '¼ speed']];
const STEP = 0.1;
// Results that only mean something while another slider is on show.
const NEEDS = { graphs: { rel: 'obs' }, collide: { lost: 'bounce' } };
const toast = m => toastUi(m);
const up = s => /^[a-z][A-Z]/.test(s) ? s : s.charAt(0).toUpperCase() + s.slice(1);
const q = s => document.querySelector(s);
const P = () => window.PU.predict;
const three = v => Number(Number(v).toPrecision(Math.abs(v) >= 1000 && Math.abs(v) < 10000 ? 4 : 3));   // 1013 hPa, not 1010
const unitOf = u => (u === 'relative' ? '(relative)' : u || '');

let T = null;   // the state of the tools under the animation on the page
const simNow = () => (state.view === 'lab' ? state.labSim : currentWeek().sim);
const shown = sim => (SIM_CONTROLS[sim] || []).filter(r => PU.simShows(sim, r[0]));
const sliders = sim => shown(sim).filter(r => !['switch', 'steps'].includes(r[7]));   // a slider with named stops has no scale to plot on
const results = sim => {
  const main = P().outputFor(sim, null), more = Object.keys(P().OUTPUTS[sim] || {}).filter(id => { const need = (NEEDS[sim] || {})[id]; return !need || PU.simShows(sim, need); });
  return [{ ...main, id: '' }, ...more.map(id => P().outputFor(sim, id))];
};
const row = id => SIM_CONTROLS[T.sim].find(r => r[0] === id);
const out = id => results(T.sim).find(o => o.id === id) || results(T.sim)[0];
const withUnit = (v, u) => `${fmt(v)}${u ? (/^[°%]/.test(u.trim()) ? u.trim() : ' ' + u.trim()) : ''}`;
const label = r => r[1].replace(/\s*\(.*\)\s*$/, '').replace(/:.*$/, '');

// ---------- the row of buttons ----------
export function mountTools() {
  const canvas = q('#simCanvas'); if (!canvas) { state.simRate = 1; return; }
  const shell = canvas.closest('.sim-shell'), sim = simNow();
  if (!shell || !sim || !P().MODELS[sim] || shell.querySelector('.pu-tools')) return;
  const pr = PU.simPrediction ? PU.simPrediction(sim) : null, where = `${state.view}:${state.view === 'lab' ? '' : state.year + ':' + state.week}:${sim}`;
  if (!T || T.where !== where) {
    T = { where, sim, rate: 1, open: null, mode: 'slider', x: (pr && pr.control) || P().MODELS[sim].control, y: (pr && pr.output) || '', trail: {}, buf: [], last: null, key: '', said: '', saidAt: 0, warn: null, picked: false };
    if (!sliders(sim).some(r => r[0] === T.x)) T.x = sliders(sim)[0][0];
    watchReset();
  }
  state.simRate = T.rate;
  const el = document.createElement('div'); el.className = 'pu-tools';
  const still = STILL.includes(sim), b = (id, text, extra = '') => `<button type="button" class="btn sm outline" data-tool="${id}" ${extra}>${text}</button>`;
  el.innerHTML = `<div class="row" role="group" aria-label="Experiment tools">${still ? '' : b('slow', '') + b('step', `⏭ Step ${STEP} s`)}${b('graph', '📈 Live graph', 'aria-expanded="false"')}${WATCHED[sim] ? b('watch', '⏱ Stopwatch', 'aria-expanded="false"') : ''}${sim === 'sound' ? b('hear', '') : ''}${b('record', '✚ Record this reading')}</div><p class="small pu-readings" id="simReadings"></p><div class="pu-toolpanel" id="simPanel" hidden></div><p class="sr-only" id="simState" role="status"></p>`;
  const after = shell.querySelector('.controls') || canvas; after.insertAdjacentElement('afterend', el);
  canvas.setAttribute('aria-describedby', 'simState');
  T.key = ''; buttons(); panel();
}
function buttons() {
  const s = q('[data-tool="slow"]'); if (s) { s.textContent = `🐢 Speed: ${RATES.find(r => r[0] === T.rate)[1]}`; s.setAttribute('aria-pressed', String(T.rate !== 1)); }
  const h = q('[data-tool="hear"]'); if (h) h.textContent = `🔊 Hear it 100 times faster: ${fmt(100 * param('sound', 'freq'))} Hz`;
  for (const id of ['graph', 'watch']) { const b = q(`[data-tool="${id}"]`); if (b) { b.setAttribute('aria-expanded', String(T.open === id)); b.classList.toggle('outline', T.open !== id); } }
}
const setPlaying = on => { state.playing = on; document.querySelectorAll('[data-animation="toggle"]').forEach(t => { t.textContent = on ? '⏸ Pause' : '▶ Play'; }); };

// ---------- every frame ----------
export function simFrame(sim, t) {
  if (!T || T.sim !== sim || !q('.pu-tools')) return;
  const p = values(sim), key = JSON.stringify(p), now = performance.now();
  if (key !== T.key) { moved(p); T.key = key; T.changedAt = now; readings(); buttons(); if (T.warn) { T.warn = null; panel(); } }
  if (T.open === 'graph') {
    if (T.mode === 'time') { const [v, run] = TRACES[sim].f(p, t), end = T.buf[T.buf.length - 1]; if (!end || t !== end.t) { if (end && t < end.t) T.buf = []; T.buf.push({ t, v, run }); while (T.buf.length && T.buf[0].t < t - 8) T.buf.shift(); timeGraph(t); } }
    else if (T.dirty) { T.dirty = false; sliderGraph(p); }
  }
  // In words: after a change has settled, or when the animation is paused or stepped.
  if (now - (T.changedAt || 0) > 700) {
    const paused = !state.playing && TRACES[sim] ? TRACES[sim].f(p, t) : null, extra = paused && paused[0] !== null ? ` Paused at ${t.toFixed(1)} seconds: ${TRACES[sim].name.toLowerCase()} ${fmt(paused[0])} ${unitOf(TRACES[sim].unit)}.` : '';
    const words = SAY[sim](p) + extra; if (words !== T.said) { T.said = words; const el = q('#simState'); if (el) el.textContent = words; }
  }
}
function readings() {
  const el = q('#simReadings'); if (!el) return;
  // The quantity a week's prediction is about already has its own line above (predictLab.js, readoutFor).
  const pr = PU.simPrediction ? PU.simPrediction(T.sim) : null, skip = pr ? pr.output || '' : null;
  const items = results(T.sim).filter(o => o.id !== skip).map(o => { const v = o.f(values(T.sim)); return `<span>${esc(up(o.name))} <strong>${Number.isFinite(v) ? esc(fmt(v) + (o.unit ? (/^[°%]/.test(o.unit) ? '' : ' ') + unitOf(o.unit) : '')) : 'no limit'}</strong></span>`; });
  el.innerHTML = items.join(''); el.hidden = !items.length;
}

// ---------- the live graph ----------
// Against a slider, the graph is drawn by the learner: it shows only the settings they have moved the slider through.
function moved(p) {
  const y = out(T.y), before = T.last; T.last = { ...p }; T.dirty = true;
  if (!before) { T.trail = { [p[T.x]]: y.f(p) }; return; }
  const changed = sliders(T.sim).map(r => r[0]).filter(k => p[k] !== before[k]), others = Object.keys(p).filter(k => k !== T.x && p[k] !== before[k]);
  // Until a reading has been recorded, the graph follows whichever slider is being moved.
  if (!T.picked && changed.length === 1 && changed[0] !== T.x) { T.x = changed[0]; T.trail = { [before[T.x]]: y.f(before) }; panel(); }
  else if (others.length) T.trail = {};
  const r = row(T.x), a = before[T.x], b = p[T.x], n = Math.round(Math.abs(b - a) / r[5]);
  for (let i = 0; i <= n; i++) { const v = Number((a + (b - a) * (n ? i / n : 0)).toFixed(6)); T.trail[v] = y.f({ ...p, [T.x]: v }); }
}
function graphCanvas() {
  const c = q('#simGraph'); if (!c || !c.clientWidth) return null;
  const dpr = Math.min(2, window.devicePixelRatio || 1), w = c.clientWidth, h = 230;
  if (c.width !== Math.round(w * dpr) || c.height !== h * dpr) { c.width = Math.round(w * dpr); c.height = h * dpr; }
  const g = c.getContext('2d'); inkFor(g); g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, w, h); g.lineJoin = 'round'; g.lineCap = 'round'; rect(g, 0, 0, w, h, '#fbfdff');
  return { g, w, h };
}
function frameAxes(G, xs, lo, hi, xl, yl) {
  const { g, w, h } = G, L = 52, R = 14, Tp = 30, B = 42;
  const pos = ticks(Math.max(hi, 0) || (lo < 0 ? 0 : 1)), step = Math.max(pos[1], lo < 0 ? ticks(-lo)[1] : 0) || 1;
  const y0 = lo < 0 ? -Math.ceil(-lo / step - 1e-9) * step : 0, y1 = Math.max(Math.ceil(Math.max(hi, 0) / step - 1e-9) * step, y0 + step), x0 = xs[0], x1 = xs[xs.length - 1];
  const X = v => L + (v - x0) / (x1 - x0) * (w - L - R), Y = v => h - B - (v - y0) / (y1 - y0) * (h - B - Tp);
  for (let v = y0; v <= y1 + step / 2; v += step) { line(g, L, Y(v), w - R, Y(v), Math.abs(v) < 1e-9 ? '#8a9bb8' : '#dce8f8', Math.abs(v) < 1e-9 ? 2 : 1); text(g, fmt(three(v)), L - 7, Y(v), 11, '#4d5f7a', '700', 'right'); }
  for (const v of xs) { line(g, X(v), Tp, X(v), h - B, '#e4ecf8', 1); text(g, fmt(three(v)), X(v), h - B + 14, 11, '#4d5f7a', '700', 'center'); }
  text(g, xl, w - R, h - 10, 12, ink, '800', 'right'); text(g, yl, 8, 13, 12, ink, '800', 'left');
  return [X, Y];
}
const axisName = (name, unit) => `${name}${unit ? ` (${unit === 'relative' ? 'relative' : unit})` : ''}`;
const xAxis = r => { const span = r[3] - r[2], n = [4, 5, 3, 6].find(k => Math.abs(span / k / r[5] - Math.round(span / k / r[5])) < 1e-6) || 4; return Array.from({ length: n + 1 }, (_, i) => three(r[2] + span * i / n)); };
function sliderGraph(p) {
  const G = graphCanvas(); if (!G) return;
  const r = row(T.x), y = out(T.y), pts = Object.entries(T.trail).map(([a, b]) => [Number(a), b]).filter(a => Number.isFinite(a[1])).sort((a, b) => a[0] - b[0]);
  const saved = table() ? table().rows.map(a => a.map(Number)).filter(a => a.every(Number.isFinite)) : [], all = pts.concat(saved).map(a => a[1]), here = y.f(p);
  const [X, Y] = frameAxes(G, xAxis(r), Math.min(0, ...all), Math.max(0, ...all), axisName(label(r), r[6].trim()), axisName(up(y.name), y.unit));
  path(G.g, pts.map(a => [X(a[0]), Y(a[1])]), '#3f6deb', 3);
  for (const a of saved) circ(G.g, X(a[0]), Y(a[1]), 5, '#d9773b', '#fff');
  if (Number.isFinite(here)) { circ(G.g, X(p[T.x]), Y(here), 7, '#fff', '#3f6deb'); circ(G.g, X(p[T.x]), Y(here), 3, '#3f6deb'); }
}
function timeGraph(t) {
  const G = graphCanvas(); if (!G) return;
  const tr = TRACES[T.sim], t1 = Math.max(8, t), vs = T.buf.map(b => b.v).filter(v => v !== null && Number.isFinite(v)); T.lo = Math.min(T.lo || 0, 0, ...vs); T.hi = Math.max(T.hi || 0, 0, ...vs);
  const xs = Array.from({ length: 5 }, (_, i) => t1 - 8 + 2 * i), [X, Y] = frameAxes(G, xs, T.lo, T.hi, 'time (s)', axisName(tr.name, tr.unit));
  let seg = []; const flush = () => { if (seg.length > 1) path(G.g, seg, '#7a5fc0', 3); seg = []; }; let prev = null;
  for (const b of T.buf) { if (b.v === null || (prev && (b.run !== prev.run || (tr.jumps && b.v < prev.v - (T.hi - T.lo) * 0.3)))) flush(); if (b.v !== null) seg.push([X(b.t), Y(b.v)]); prev = b; }
  flush(); if (prev && prev.v !== null) circ(G.g, X(prev.t), Y(prev.v), 5, '#7a5fc0', '#fff');
}

// ---------- recording ----------
const fixedNow = () => Object.fromEntries(shown(T.sim).filter(r => r[0] !== T.x).map(r => [r[0], Number(param(T.sim, r[0]))]));
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const saidFixed = f => Object.entries(f).map(([k, v]) => { const r = row(k); return r[7] === 'switch' ? `${r[1].toLowerCase()} ${(v ? r[8] || 'closed' : r[9] || 'open').toLowerCase()}` : r[7] === 'steps' ? `${label(r).toLowerCase()} ${r[8][v]}` : `${label(r).toLowerCase()} ${withUnit(v, r[6])}`; }).join(', ');
const tables = () => Object.values(PU.store.get().notebook.datasets).filter(d => d.source && d.source.kind === 'model' && d.source.sim === T.sim && d.source.x === T.x && d.source.y === T.y);
// The table this setting belongs to: same slider, same result, everything else the same.
const table = () => tables().find(d => same(d.source.fixed, fixedNow())) || null;
function record(anyway) {
  const p = values(T.sim), y = out(T.y), v = y.f(p), fixed = fixedNow();
  if (!Number.isFinite(v)) { toast('This result has no limit, so there is no number to record.'); return; }
  T.picked = true; T.open = 'graph'; T.mode = 'slider'; T.dirty = true;
  const last = T.recorded;
  if (last && last.x === T.x && last.y === T.y && !anyway && !same(last.fixed, fixed) && !table()) {
    const changed = Object.keys(fixed).filter(k => fixed[k] !== last.fixed[k]), xMoved = p[T.x] !== last.at;
    T.warn = { changed, back: last.fixed, xMoved }; buttons(); panel(); const w = q('.pu-fairtest'); if (w) w.focus(); return;
  }
  const r = row(T.x), t = table(), x = p[T.x];
  if (t && t.rows.some(a => Number(a[0]) === x)) toast(`You already have a reading at ${withUnit(x, r[6])}. Move the slider and record another.`);
  else {
    PU.modelReading({ id: t && t.id, title: `${SIM_NAMES[T.sim]}: ${y.name} against ${label(r).toLowerCase()}${Object.keys(fixed).length ? ` (${saidFixed(fixed)})` : ''}`, columns: [{ name: label(r), unit: r[6].trim() }, { name: up(y.name), unit: y.unit === 'relative' ? '' : y.unit }], row: [x, three(v)], source: { kind: 'model', sim: T.sim, x: T.x, y: T.y, fixed }, note: Object.keys(fixed).length ? `Kept the same: ${saidFixed(fixed)}.` : '' });
    // The table under the graph shows every reading, so one message is enough; screen readers hear each one.
    if (!T.told) { T.told = true; toast('Reading saved in your data notebook.'); }
    else T.heardRow = `Reading saved: ${label(r).toLowerCase()} ${withUnit(x, r[6])}, ${y.name} ${withUnit(three(v), y.unit === 'relative' ? '' : y.unit)}.`;
  }
  T.recorded = { x: T.x, y: T.y, at: x, fixed }; T.warn = null; buttons(); panel();
  if (T.heardRow) { const el = q('#simState'); if (el) el.textContent = T.heardRow; T.heardRow = ''; }
}
function setSliders(p) {
  for (const [k, v] of Object.entries(p)) { const i = q(`.sim-shell [data-param="${k}"]`); if (!i) continue; if (i.type === 'checkbox') i.checked = !!v; else i.value = v; i.dispatchEvent(new Event('input', { bubbles: true })); }
}

// ---------- the panel ----------
function panel() {
  const el = q('#simPanel'), canvas = q('#simCanvas'); if (!el || !T) return;
  // The stopwatch sits right under the picture, so the learner can watch the swing while timing it (on a phone the
  // sliders come between them otherwise, and an animation scrolled out of sight stops). A tap on the picture works too.
  const home = T.open === 'watch' ? canvas : q('#simReadings'); if (home && el.previousElementSibling !== home) home.insertAdjacentElement('afterend', el);
  if (canvas) canvas.classList.toggle('pu-tappable', T.open === 'watch');
  el.hidden = !T.open; if (!T.open) { el.innerHTML = ''; return; }
  if (T.open === 'watch') { el.innerHTML = watchHtml(T.sim); return; }
  const timed = !!TRACES[T.sim]; if (!timed) T.mode = 'slider';
  const opts = (list, on) => list.map(([v, l]) => `<option value="${esc(v)}" ${v === on ? 'selected' : ''}>${esc(l)}</option>`).join('');
  const pick = timed ? `<div class="row" role="group" aria-label="What the graph is drawn against">${[['slider', 'Against a slider'], ['time', 'Against time']].map(([m, l]) => `<button type="button" class="btn sm ${T.mode === m ? '' : 'outline'}" data-tool="mode" data-mode="${m}" aria-pressed="${T.mode === m}">${l}</button>`).join('')}</div>` : '';
  if (T.mode === 'time') { T.lo = T.hi = 0; T.buf = []; el.innerHTML = `${pick}<canvas id="simGraph" class="pu-simgraph" role="img" aria-label="${esc(up(TRACES[T.sim].name))} against time, drawn as the animation plays"></canvas><p class="small muted">Drawn as the animation plays. Slow it down, or pause and step through it.</p>`; return; }
  const t = table(), r = row(T.x), y = out(T.y), many = results(T.sim).length > 1, xs = sliders(T.sim);
  const w = T.warn, names = w ? w.changed.map(k => `<strong>${esc(label(row(k)).toLowerCase())}</strong>`).join(' and ') : '';
  const warn = !w ? '' : `<div class="callout pu-fairtest" tabindex="-1" role="alert"><strong>${w.xMoved ? 'Not a fair test' : 'You changed a different slider'}</strong><p>${w.xMoved ? `Since your last reading you changed ${names} as well as the ${esc(label(r).toLowerCase())}. If the result is different, you can’t tell which change caused it.` : `Your graph is against the ${esc(label(r).toLowerCase())}, but you changed ${names}.`}</p><div class="row"><button type="button" class="btn sm" data-tool="putback">Put ${w.changed.length > 1 ? 'them' : 'it'} back</button>${!w.xMoved && w.changed.length === 1 && row(w.changed[0])[7] !== 'switch' ? `<button type="button" class="btn sm outline" data-tool="switchx" data-x="${esc(w.changed[0])}">Plot against ${esc(label(row(w.changed[0])).toLowerCase())}</button>` : ''}<button type="button" class="btn sm outline" data-tool="newtable">Start a new table</button></div></div>`;
  const saved = t && t.rows.length ? `<table class="pu-table pu-modeltable"><caption class="sr-only">Recorded readings</caption><thead><tr>${t.columns.map(c => `<th scope="col">${esc(c.name)}${c.unit ? ` (${esc(c.unit)})` : ''}</th>`).join('')}</tr></thead><tbody>${t.rows.slice(-6).map(a => `<tr>${a.map(v => `<td>${esc(fmt(v))}</td>`).join('')}</tr>`).join('')}</tbody></table><div class="row"><button type="button" class="btn sm secondary" data-tool="notebook" data-id="${esc(t.id)}">Open ${t.rows.length === 1 ? 'this reading' : `these ${t.rows.length} readings`} in the data notebook</button></div>` : '<p class="small muted">Record a few readings at different settings. They are kept in your data notebook, where you can fit a line to them.</p>';
  el.innerHTML = `${pick}${warn}<div class="row pu-axespick">${many ? `<label>Plot <select data-tool-pick="y">${opts(results(T.sim).map(o => [o.id, up(o.name)]), T.y)}</select></label>` : `<span>${esc(up(y.name))}</span>`}${xs.length > 1 ? `<label>against <select data-tool-pick="x">${opts(xs.map(a => [a[0], label(a)]), T.x)}</select></label>` : `<span>against ${esc(label(r).toLowerCase())}</span>`}</div><canvas id="simGraph" class="pu-simgraph" role="img" aria-label="${esc(up(y.name))} against ${esc(label(r).toLowerCase())}: the settings you have tried, with recorded readings as dots"></canvas><p class="small muted">Move the ${esc(label(r).toLowerCase())} slider: the line shows only the settings you have tried. Recorded readings are orange dots.</p>${saved}`;
  T.dirty = true;
}
function hear() {
  const f = 100 * param('sound', 'freq'), AC = window.AudioContext || window.webkitAudioContext; if (!AC) { toast('This browser can’t play the note.'); return; }
  const ac = T.ac || (T.ac = new AC()), osc = ac.createOscillator(), vol = ac.createGain(), t = ac.currentTime, loud = 0.05 * param('sound', 'amp'); if (ac.resume) ac.resume();
  osc.frequency.value = f; vol.gain.setValueAtTime(0, t); vol.gain.linearRampToValueAtTime(loud, t + 0.05); vol.gain.setValueAtTime(loud, t + 1.4); vol.gain.linearRampToValueAtTime(0, t + 1.6);
  osc.connect(vol).connect(ac.destination); osc.start(t); osc.stop(t + 1.65); T.heard = f;
}
// Bring the picture and the stopwatch under it on to the screen together.
function showPicture() {
  const c = q('#simCanvas'), w = q('#simPanel'); if (!c || !w) return;
  const bar = s => { const e = q(s), st = e && getComputedStyle(e); return st && st.position === 'sticky' ? (parseFloat(st.top) || 0) + e.offsetHeight : 0; };
  const a = c.getBoundingClientRect(), b = w.getBoundingClientRect(), top = Math.max(bar('.topbar'), bar('.view.active .pu-daybar')) + 10;
  if (a.top < top || b.bottom > innerHeight) window.scrollBy({ top: a.top - top, behavior: 'instant' });
}
document.addEventListener('click', e => {
  const onPicture = T && T.open === 'watch' && e.target.id === 'simCanvas';
  const b = onPicture ? q('[data-tool="tap"]:not([disabled])') : e.target.closest && e.target.closest('[data-tool]'); if (!b || !T) return;
  const a = b.dataset.tool, i = RATES.findIndex(r => r[0] === T.rate);
  if (a === 'slow') { T.rate = RATES[(i + 1) % RATES.length][0]; state.simRate = T.rate; buttons(); }
  else if (a === 'step') { setPlaying(false); state.time += STEP; }
  else if (a === 'graph' || a === 'watch') { T.open = T.open === a ? null : a; T.warn = null; buttons(); panel(); if (T.open === 'watch') showPicture(); }
  else if (a === 'mode') { T.mode = b.dataset.mode; panel(); }
  else if (a === 'record') record(false);
  else if (a === 'newtable') record(true);
  else if (a === 'putback') { const back = T.warn.back; T.warn = null; setSliders(back); panel(); toast('Put back. Now record the reading again.'); }
  else if (a === 'switchx') { T.x = b.dataset.x; T.trail = {}; T.warn = null; T.recorded = null; panel(); record(false); }
  else if (a === 'notebook') PU.openDataset(b.dataset.id);
  else if (a === 'hear') hear();
  else if (watchClick(a, b, T.sim, setPlaying)) panel();
});
document.addEventListener('change', e => {
  const k = e.target.dataset && e.target.dataset.toolPick; if (!k || !T) return;
  T[k] = e.target.value; T.picked = true; T.warn = null; T.recorded = null; const p = values(T.sim); T.trail = { [p[T.x]]: out(T.y).f(p) }; panel();
  const again = q(`[data-tool-pick="${k}"]`); if (again) again.focus();
});
