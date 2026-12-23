// A stopwatch for things that go to and fro or round and round. The learner starts and stops it by hand, so their own
// reaction time is in every reading, and the scatter of repeated readings shows how uncertain the result is. It runs on
// the animation's clock: in slow motion, as in a slow-motion video, the same slip of the thumb matters less.
import { fmt } from './frame.js';
import { TRUE_T } from './scenes7.js';

export const WATCHED = { pendulum: { one: 'swing', what: 'complete swing', tip: 'Start as the bob passes the same point in the same direction each time.' }, string: { one: 'turn', what: 'complete turn', tip: 'Start as the ball passes the same point each time.' }, timing: { one: 'swing', what: 'complete swing', tip: 'Start as the bob passes the same point in the same direction each time.' } };
let W = { on: null, n: 1, list: [], key: '' };
export const watchReset = () => { W = { on: null, n: W.n, list: [], key: '' }; };
const truth = sim => { if (sim === 'timing') return TRUE_T; const o = PU.predict.outputFor(sim, sim === 'string' ? 'period' : null); return o.f(PU.predict.params(sim)); };
const keyOf = sim => sim === 'timing' ? sim : JSON.stringify(PU.predict.params(sim));   // the timing animation always swings the same pendulum

function strip(sim, mean, half) {
  const ts = W.list.map(r => r.t / r.n), real = truth(sim), lo = Math.min(...ts, real), hi = Math.max(...ts, real), pad = Math.max(0.08, (hi - lo) * 0.25), a = lo - pad, b = hi + pad, X = t => 20 + (t - a) / (b - a) * 440;
  const step = [0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5].find(s => (b - a) / s <= 6) || 5, marks = []; for (let t = Math.ceil(a / step) * step; t <= b; t += step) marks.push(t);
  return `<svg class="pu-watchplot" viewBox="0 0 480 96" role="img" aria-label="Your ${ts.length} readings on a line, with their mean, ${mean.toFixed(2)} s, and a band of ${half.toFixed(2)} s on each side"><rect x="${X(mean - half)}" y="16" width="${Math.max(2, X(mean + half) - X(mean - half))}" height="40" class="band"/><line x1="${X(mean)}" x2="${X(mean)}" y1="10" y2="60" class="mean"/>${ts.length >= 3 ? `<line x1="${X(real)}" x2="${X(real)}" y1="10" y2="60" class="real"/>` : ''}${ts.map((t, i) => `<circle cx="${X(t)}" cy="${26 + (i % 3) * 10}" r="5" class="dot"/>`).join('')}<line x1="20" x2="460" y1="62" y2="62" class="axis"/>${marks.map(t => `<line x1="${X(t)}" x2="${X(t)}" y1="62" y2="67" class="axis"/><text x="${X(t)}" y="81" text-anchor="middle">${t.toFixed(step < 0.1 ? 2 : 1)}</text>`).join('')}</svg>`;
}
export function watchHtml(sim) {
  const k = keyOf(sim), D = WATCHED[sim]; if (W.key && W.key !== k) W = { on: null, n: W.n, list: [], key: k }; W.key = k;
  const ts = W.list.map(r => r.t / r.n), mean = ts.reduce((a, b) => a + b, 0) / (ts.length || 1), half = ts.length ? (Math.max(...ts) - Math.min(...ts)) / 2 : 0;
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const pick = [1, 5, 10].map(n => `<option value="${n}" ${W.n === n ? 'selected' : ''}>${n}</option>`).join('');
  const last = W.list[W.list.length - 1];
  return `<div class="pu-watch"><p class="small">${still ? 'Your device is set to reduce motion, so the animation stands still and there is nothing to time.' : `Time it by hand: press Start and Stop, or tap the picture. ${D.tip}`}</p><div class="row"><label>Count <select data-watch-n ${W.on === null ? '' : 'disabled'}>${pick}</select> ${D.one}s</label><button type="button" class="btn" data-tool="tap" ${still ? 'disabled' : ''}>${W.on === null ? 'Start' : `Stop after ${W.n} ${D.one}${W.n > 1 ? 's' : ''}`}</button>${W.list.length ? '<button type="button" class="btn sm outline" data-tool="watchclear">Clear</button>' : ''}</div>`
    + (last ? `<p role="status">Last reading: <strong>${last.t.toFixed(2)} s</strong>${last.n > 1 ? ` ÷ ${last.n} = <strong>${(last.t / last.n).toFixed(2)} s</strong> for one ${D.one}` : ''}.</p>` : '')
    + (ts.length >= 2 ? `${strip(sim, mean, half)}<p>Mean of ${ts.length} readings: <strong>${mean.toFixed(2)} ± ${half.toFixed(2)} s</strong> (half the range), an uncertainty of ${(100 * half / mean).toFixed(1)}%.</p>` : last ? '<p class="small muted">Time it again, without changing the sliders, and see how much your readings scatter.</p>' : '')
    + (ts.length >= 3 ? `<p class="small muted">The dashed line is the model’s own value, ${fmt(truth(sim))} s. ${Math.abs(mean - truth(sim)) <= Math.max(half, 0.005) ? 'It lies inside your range.' : 'It lies outside your range, so something shifted all your readings the same way, or you were unlucky.'} Then try counting more ${D.one}s at a time: does the uncertainty shrink?</p>` : '') + '</div>';
}
// Returns true when the panel needs drawing again.
export function watchClick(a, b, sim, setPlaying) {
  if (a === 'watchclear') { W.list = []; W.on = null; return true; }
  if (a !== 'tap') return false;
  if (W.on === null) { if (!state.playing) setPlaying(true); W.on = state.time; }
  else { const t = state.time - W.on; W.on = null; if (t > 0.05) W.list.push({ t, n: W.n }); if (W.list.length > 12) W.list.shift(); }
  setTimeout(() => { const x = document.querySelector('[data-tool="tap"]'); if (x) x.focus({ preventScroll: true }); }, 0);
  return true;
}
document.addEventListener('change', e => { if (e.target.matches && e.target.matches('[data-watch-n]')) { W.n = Number(e.target.value); } });
