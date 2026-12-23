// The animations built for the review of 23 December 2026, for weeks that shared another week's animation or had none
// that fitted: two units at once, plotting readings, a roller coaster, gears, repeated timings, and the four about heat.
// Two panels of 440 × 296 units each; the numbers agree with src/app/engine/predict.js.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';
import { G, PI, BLUE, ORANGE, TEAL, PURPLE, GROUND, SLATE, RED, C1, C2, C3, C4, C5, at, dot, shape2, say, key, span, bars, thermo, ball } from './kit.js';
import { SCREEN, shadowScene } from './scenes6.js';

const INK2 = '#b5562a', clamp = (v, a, b) => Math.max(a, Math.min(b, v)), ease = q => { const k = clamp(q, 0, 1); return k * k * (3 - 2 * k); };

// ---------- week 2: one speed in two units ----------
const mps = p => p.kmh / 3.6;
export const unitsPlay = p => Math.max(1, Math.ceil(p.dist / mps(p) / 8));   // long trips are played faster
export const units = twoPanels('units', {
  chips: p => [[`${p.kmh} km/h`, `${p.kmh} km/h`, C1], [`= ${mps(p).toFixed(1)} m/s`, `${mps(p).toFixed(1)} m/s`, C4], [`${p.dist} m takes ${(p.dist / mps(p)).toPrecision(3)} s`, `${(p.dist / mps(p)).toPrecision(3)} s for ${p.dist} m`, C5]],
  a(g, p, t) {
    const T = p.dist / mps(p), k = unitsPlay(p), u = t === 0 ? T * 0.45 : Math.min(T, (t * k) % (T + 1.2 * k)), x0 = 40, x1 = 400, X = m => x0 + (x1 - x0) * m / p.dist, y = 214, x = X(mps(p) * u), step = p.dist <= 100 ? 25 : p.dist <= 200 ? 50 : 100;
    rect(g, 0, 0, 440, y - 8, '#e8f3fd'); rect(g, 0, y - 8, 440, 40, '#8f9bb0'); for (let i = 0; i < 12; i++) rect(g, 8 + i * 38, y + 10, 20, 4, '#ffffff', 1);
    for (let m = 0; m <= p.dist; m += step) { line(g, X(m), y - 34, X(m), y - 8, SLATE, 2.5); say(g, m, X(m), y - 44, ink, 'center', 13, '850'); } say(g, 'metres', x0, y - 64, muted, 'center', 12.5);
    rect(g, x - 36, y - 10, 40, 13, '#e05a4f', 5); shape2(g, [[x - 29, y - 10], [x - 23, y - 21], [x - 10, y - 21], [x - 3, y - 10]], '#f08d84'); circ(g, x - 27, y + 4, 6, '#2b3850', '#ffffff'); circ(g, x - 6, y + 4, 6, '#2b3850', '#ffffff');
    rect(g, 20, 20, 190, 66, '#ffffff', 10); say(g, 'speedometer', 34, 38, muted, 'left', 12.5); say(g, `${p.kmh} km/h`, 34, 64, ink, 'left', 22, '900'); rect(g, 230, 20, 190, 66, '#ffffff', 10); say(g, 'timer', 244, 38, muted, 'left', 12.5); say(g, `${u.toFixed(1)} s`, 244, 64, ink, 'left', 22, '900');
    say(g, k > 1 ? `played at ${k}× speed` : 'played in real time', 428, 270, muted, 'right', 12.5); say(g, `${p.dist} m ÷ ${mps(p).toFixed(1)} m/s = ${T.toPrecision(3)} s`, 14, 270, ink, 'left', 14, '850');
  },
  b(g, p) {
    const x0 = 34, w = 372, X = k => x0 + w * k / 144, y = 74; say(g, 'km/h', x0 - 6, 22, BLUE, 'left', 14, '900'); say(g, 'm/s', x0 - 6, 128, TEAL, 'left', 14, '900');
    rect(g, x0, y - 9, w, 18, '#e6edf8', 9); rect(g, x0, y - 9, X(p.kmh) - x0, 18, '#bcd0fa', 9);
    for (let k = 0; k <= 144; k += 18) { line(g, X(k), y - 18, X(k), y - 9, BLUE, k % 36 ? 1.5 : 2.5); line(g, X(k), y + 9, X(k), y + 18, TEAL, k % 36 ? 1.5 : 2.5); if (k % 36 === 0) { say(g, k, X(k), y - 28, BLUE, 'center', 13); say(g, k / 3.6, X(k), y + 30, TEAL, 'center', 13); } }
    line(g, X(p.kmh), y - 20, X(p.kmh), y + 20, RED, 4); circ(g, X(p.kmh), y, 7, RED, '#ffffff');
    const rows = [[`${p.kmh} km`, `= ${p.kmh} × 1000 m = ${(p.kmh * 1000).toLocaleString('en').replace(/,/g, ' ')} m`], ['1 h', '= 60 × 60 s = 3600 s'], [`${p.kmh} km/h`, `= ${(p.kmh * 1000).toLocaleString('en').replace(/,/g, ' ')} ÷ 3600`], ['', `= ${mps(p).toFixed(1)} m/s`]];
    rows.forEach(([a, b], i) => { say(g, a, 112, 168 + i * 30, ink, 'right', 15, '850'); say(g, b, 122, 168 + i * 30, i === 3 ? TEAL : ink, 'left', i === 3 ? 18 : 15, i === 3 ? '900' : '750'); });
  },
  msg: () => 'One speed, two units. To turn km/h into m/s, multiply by 1000 m and divide by 3600 s: divide by 3.6.'
});

// ---------- week 13: readings, a best-fit line and its gradient ----------
const HEIGHTS = [2, 4, 6, 8, 10, 12], WOBBLE = [0.7, -0.9, 0.5, 0.9, -0.8, 0.4], STEP = 1.5;
const readingsOf = p => HEIGHTS.map((h, i) => Math.max(0, h * SCREEN / p.distance + p.error * WOBBLE[i]));
const fit = ys => HEIGHTS.reduce((s, h, i) => s + h * ys[i], 0) / HEIGHTS.reduce((s, h) => s + h * h, 0);
const taken = t => t === 0 ? 6 : Math.min(6, Math.floor((t % (6 * STEP + 5)) / STEP + 1e-9) + 1);
export const readings = twoPanels('readings', {
  chips: (p, t) => [[`${p.distance} cm from the lamp`, `${p.distance} cm away`, C5], [`Each reading within ${p.error.toFixed(1)} cm`, `± ${p.error.toFixed(1)} cm`, C3], taken(t) === 6 ? [`Gradient ${fit(readingsOf(p)).toFixed(2)}`, `Gradient ${fit(readingsOf(p)).toFixed(2)}`, C4] : [`Reading ${taken(t)} of 6`, `${taken(t)} of 6`, C1]],
  a: (g, p, t) => shadowScene(g, p.distance, HEIGHTS[taken(t) - 1]),
  b(g, p, t) {
    const ys = readingsOf(p), n = taken(t), k = fit(ys), top = 12 * SCREEN / p.distance + p.error, [X, Y] = axes(g, [46, 40, 370, 210], [0, 2, 4, 6, 8, 10, 12], ticks(top), 'height of the object (cm)', 'height of the shadow (cm)');
    if (n === 6) {
      line(g, X(0), Y(0), X(12), Y(12 * k), BLUE, 3); path(g, [[X(4), Y(4 * k)], [X(10), Y(4 * k)], [X(10), Y(10 * k)]], INK2, 2.5, [6, 4]);
      say(g, 'run 6 cm', X(7), Y(4 * k) + 14, INK2, 'center', 13, '850'); say(g, 'rise', X(10) + 8, Y(7 * k) - 8, INK2, 'left', 13, '850'); say(g, `${(6 * k).toFixed(1)} cm`, X(10) + 8, Y(7 * k) + 9, INK2, 'left', 13, '850'); say(g, `gradient = ${(6 * k).toFixed(1)} ÷ 6`, 60, 58, ink, 'left', 13.5, '850'); say(g, `= ${k.toFixed(2)}`, 60, 78, BLUE, 'left', 16, '900');
    }
    for (let i = 0; i < n; i++) { if (p.error) { line(g, X(HEIGHTS[i]), Y(ys[i] + p.error), X(HEIGHTS[i]), Y(Math.max(0, ys[i] - p.error)), '#9aa7b8', 2); } circ(g, X(HEIGHTS[i]), Y(ys[i]), 5, i === n - 1 && n < 6 ? RED : ink, '#ffffff'); }
  },
  msg: (p, t) => taken(t) < 6 ? ['Change the object, measure its shadow, and plot the reading. The other things stay the same.', true] : 'The best-fit line follows the trend through all six readings; its gradient is the rise divided by the run.'
});

// ---------- week 19: a roller coaster ----------
// The car starts from rest on the first hill. Going down or up, `loss` % of the change in potential energy goes to heat, so
// by the bottom of the first hill the car has lost `loss` % of the energy it started with.
const TX = [0, 60, 200, 330, 440];   // hill top, start of the drop, valley, second hill, end (pixels)
const swing = (a, b, q) => a + (b - a) * (0.5 - 0.5 * Math.cos(PI * clamp(q, 0, 1)));
const trackY = (p, x) => x < TX[1] ? p.first : x < TX[2] ? swing(p.first, 0, (x - TX[1]) / 140) : x < TX[3] ? swing(0, p.second, (x - TX[2]) / 130) : swing(p.second, 0, (x - TX[3]) / 110);
const climbed = (p, x) => x < TX[2] ? p.first - trackY(p, x) : x < TX[3] ? p.first + trackY(p, x) : p.first + 2 * p.second - trackY(p, x);   // metres down and up so far, going forwards
let ride = { k: '' };
export const coasterRide = p => {
  const k = p.first + '/' + p.second + '/' + p.loss; if (ride.k === k) return ride;
  const pts = [], S = 5.2, dt = 0.01; let x = TX[1] + 3, y = trackY(p, x), d = p.first - y, dir = 1, u = 0, turned = 0;   // S: pixels for each metre
  for (let i = 0; i < 1600; i++) {
    const ke = p.first - p.loss / 100 * d - y; if (i % 3 === 0) pts.push([u, x, d]);
    if (ke <= 0.01 && u > 0.5) { dir = -dir; turned++; if (turned > 7 || y < 0.6) break; }
    const v = Math.sqrt(2 * G * Math.max(ke, 0.05)), sl = (trackY(p, x + 1) - trackY(p, x - 1)) / 2 * S; x += dir * v * S * dt / Math.sqrt(1 + sl * sl); u += dt; if (x > 438) break;
    const y2 = trackY(p, x); d += Math.abs(y2 - y); y = y2;
  }
  pts.push([u, x, d]); return ride = { k, pts, T: u, over: x > TX[3] + 20 };
};
export const rideAt = (p, t) => {
  const r = coasterRide(p), u = t === 0 ? r.T * (r.over ? 0.42 : 0.2) : Math.min(r.T, (t * 0.9) % (r.T + 1.6)); let i = 1; while (i < r.pts.length - 1 && r.pts[i][0] < u) i++;
  const a = r.pts[i - 1], b = r.pts[i], q = clamp((u - a[0]) / Math.max(1e-6, b[0] - a[0]), 0, 1), x = a[1] + (b[1] - a[1]) * q, d = a[2] + (b[2] - a[2]) * q, y = trackY(p, x), heat = Math.min(p.first - y, p.loss / 100 * d);
  return { x, y, heat, ke: Math.max(0, p.first - y - heat), end: u >= r.T, over: r.over };
};
export const coaster = twoPanels('coaster', {
  chips: p => [[`Speed at the bottom ${Math.sqrt(2 * G * p.first * (1 - p.loss / 100)).toFixed(1)} m/s`, `Bottom ${Math.sqrt(2 * G * p.first * (1 - p.loss / 100)).toFixed(1)} m/s`, C4], [`First hill ${p.first} m, second ${p.second} m`, `${p.first} m, then ${p.second} m`, C1], [coasterRide(p).over ? 'Clears the second hill' : 'Doesn’t clear the second hill', coasterRide(p).over ? 'Clears it' : 'Rolls back', coasterRide(p).over ? C5 : '#fdeaea']],
  a(g, p, t) {
    const r = rideAt(p, t), Y = m => 262 - m * 5.2, xs = Array.from({ length: 111 }, (_, i) => i * 4); rect(g, 0, 0, 440, 268, '#e8f3fd'); rect(g, 0, 268, 440, 28, '#cfe0c3');
    for (let m = 10; m <= 40; m += 10) { line(g, 0, Y(m), 440, Y(m), '#d3e2f2', 1); say(g, m + ' m', 434, Y(m) - 9, muted, 'right', 12.5, '700'); } for (let x = 20; x < 440; x += 30) line(g, x, Y(trackY(p, x)) + 6, x, 268, '#b9c6d8', 2);
    line(g, 0, Y(p.first), 440, Y(p.first), orange, 1.5, [6, 5]); path(g, xs.map(x => [x, Y(trackY(p, x)) + 5]), '#5a6f95', 7);
    const sl = Math.atan((trackY(p, r.x + 1) - trackY(p, r.x - 1)) / 2 * 5.2); at(g, r.x, Y(r.y) + 1, -sl, () => { rect(g, -19, -19, 38, 13, '#e05a4f', 5); for (const k of [-9, 6]) { circ(g, k, -26, 5, '#ffd9b8', '#c47a45'); } circ(g, -11, -4, 5, '#2b3850'); circ(g, 11, -4, 5, '#2b3850'); });
    say(g, 'starting height', 250, Y(p.first) - 11, INK2, 'center', 12.5); say(g, `speed ${Math.sqrt(2 * G * r.ke).toFixed(1)} m/s`, 12, 284, ink, 'left', 14, '900'); if (r.end && !r.over) say(g, 'not enough energy to get over', 428, 284, RED, 'right', 13, '850');
  },
  b(g, p, t) {
    // Energy for each kilogram along the first trip, stacked: potential, kinetic and heat always add up to the same total.
    const r = rideAt(p, t), [X, Y] = axes(g, [50, 40, 366, 210], [0, 1], [0, 100, 200, 300, 400], '', 'energy of each kilogram (J)'), P = x => X(0) + x / 440 * 366, E = m => Y(G * m), heat = x => p.loss / 100 * climbed(p, x), stop = x => x > TX[2] && p.first - heat(x) < trackY(p, x);
    rect(g, 46, 252, 380, 20, '#ffffff'); let end = 440; for (let x = TX[2]; x < 440; x += 1) if (stop(x)) { end = x; break; } const xs = []; for (let x = 0; x <= end; x += 4) xs.push(x); xs.push(end);
    const band = (lo, hi, c) => shape2(g, [...xs.map(x => [P(x), E(lo(x))]), ...[...xs].reverse().map(x => [P(x), E(hi(x))])], c), pe = x => trackY(p, x), top = () => p.first;
    band(() => 0, pe, '#f5c3a3'); band(pe, x => p.first - heat(x), '#a9c0f8'); band(x => p.first - heat(x), top, '#c3ccd8'); line(g, P(0), E(p.first), P(end), E(p.first), TEAL, 3.5); line(g, P(r.x), Y(0), P(r.x), E(p.first), RED, 2.5);
    say(g, `total ${(G * p.first).toFixed(0)} J, always`, 408, E(p.first) - 13, TEAL, 'right', 13.5, '900');
    [['potential', '#e08a55'], ['kinetic', '#5b80ee'], ['heat', '#8f9db0']].forEach(([n, c], i) => { circ(g, 60 + i * 122, 268, 5, c); say(g, `${n} ${(G * [r.y, r.ke, r.heat][i]).toFixed(0)}`, 70 + i * 122, 268, ink, 'left', 13, '800'); });
  },
  msg: p => coasterRide(p).over ? 'Potential energy turns into kinetic energy and back, and a little into heat. The total never changes.' : [p.second >= p.first ? 'The second hill is as high as the first or higher, so the car can’t get over it. The total is still the same.' : 'Too much energy has gone to heat to climb the second hill, so the car rolls back. The total is still the same.', true]
});

// ---------- week 25: two gears ----------
function gear(g, x, y, r, n, a, c, edge) {
  const t = Math.min(r * 0.4, r * 2.6 / n), st = 2 * PI / n; g.beginPath();
  for (let i = 0; i < n; i++) for (const [f, q] of [[-0.29, -1], [-0.16, 1], [0.16, 1], [0.29, -1]]) { const b = a + (i + f) * st, d = r + q * t * 0.8; g.lineTo(x + d * Math.cos(b), y + d * Math.sin(b)); }
  g.closePath(); g.fillStyle = c; g.fill(); g.strokeStyle = edge; g.lineWidth = 2; g.stroke(); circ(g, x, y, r * 0.22, '#ffffff', edge); circ(g, x + (r - t * 2.4) * Math.cos(a), y + (r - t * 2.4) * Math.sin(a), clamp(r * 0.09, 3.5, 7), '#c0455a');
}
export const gears = twoPanels('gears', {
  chips: p => [[`Driven gear ${fmt(p.rpm * p.driver / p.driven)} turns a minute`, `${fmt(p.rpm * p.driver / p.driven)} turns/min`, C2], [`Driver ${p.driver} teeth, driven ${p.driven} teeth`, `${p.driver} : ${p.driven} teeth`, C1], [`Turning effect ${fmt(p.driven / p.driver)}×`, `Effect ${fmt(p.driven / p.driver)}×`, C4]],
  a(g, p, t) {
    // Radii go with the number of teeth, so the teeth are the same size and mesh; the driven gear starts half a tooth round.
    const s = Math.min(3.3, 190 / (p.driver + p.driven), 104 / Math.max(p.driver, p.driven)), r1 = s * p.driver, r2 = s * p.driven, x1 = 220 - (r1 + r2) + r1, x2 = x1 + r1 + r2, y = 128, a = t * p.rpm / 60 * 2 * PI * 0.5;
    gear(g, x1, y, r1, p.driver, a, '#c9d8fb', BLUE); gear(g, x2, y, r2, p.driven, PI - a * p.driver / p.driven + PI / p.driven, '#f8d6c0', ORANGE);
    say(g, 'driver', x1, 272, BLUE, 'center', 14, '900'); say(g, `${p.driver} teeth`, x1, 288, BLUE, 'center', 12.5); say(g, 'driven', x2, 272, INK2, 'center', 14, '900'); say(g, `${p.driven} teeth`, x2, 288, INK2, 'center', 12.5); say(g, 'half speed', 428, 14, muted, 'right', 12.5);
  },
  b(g, p) {
    const w2 = p.rpm * p.driver / p.driven, e = p.driven / p.driver, m = Math.max(p.rpm, w2), row = (y, n, v, max, s, c) => { say(g, n, 72, y, ink, 'right', 13, '750'); rect(g, 82, y - 10, 250, 20, '#e6edf8', 5); rect(g, 82, y - 10, Math.max(4, 250 * v / max), 20, c, 5); say(g, s, 340, y + 1, ink, 'left', 13.5, '850'); };
    say(g, 'Turns in one minute', 14, 20, muted, 'left', 12.5); row(44, 'driver', p.rpm, m, fmt(p.rpm), BLUE); row(70, 'driven', w2, m, fmt(w2), ORANGE);
    say(g, 'Turning effect (driver = 1)', 14, 110, muted, 'left', 12.5); row(134, 'driver', 1, Math.max(1, e), '1', BLUE); row(160, 'driven', e, Math.max(1, e), `${fmt(e)}×`, ORANGE);
    say(g, 'Teeth passing the meeting point each minute:', 220, 206, muted, 'center', 12.5); say(g, `${p.driver} × ${fmt(p.rpm)} = ${p.driven} × ${fmt(w2)} = ${fmt(p.driver * p.rpm)}`, 220, 230, ink, 'center', 16, '900');
    say(g, e > 1.001 ? 'slower, but a stronger turn' : e < 0.999 ? 'faster, but a weaker turn' : 'same speed, same turning effect', 220, 268, e > 1.001 ? INK2 : BLUE, 'center', 15, '900');
  },
  msg: () => 'The teeth can’t slip, so the bigger gear turns more slowly, and with a bigger turning effect. The two turn opposite ways.'
});

// ---------- week 26: timing the same swing again and again ----------
export const TRUE_T = 1.6;
const chance = i => { const v = Math.sin(i * 12.9898 + 4.1) * 43758.5453; return 2 * (v - Math.floor(v)) - 1; };
const timingAt = t => t === 0 ? 99 : Math.max(0, Math.floor((t % 16) / 0.8)) + 1;
const timesOf = p => Array.from({ length: p.repeats }, (_, i) => TRUE_T + chance(i + 1) * p.error / p.swings);
export const timing = twoPanels('timing', {
  chips: (p, t) => { const xs = timesOf(p).slice(0, timingAt(t)), m = xs.reduce((a, b) => a + b, 0) / xs.length; return [[`${p.swings} swing${p.swings === 1 ? '' : 's'} timed together`, `${p.swings} swing${p.swings === 1 ? '' : 's'}`, C1], [`Mean of ${xs.length}: ${m.toFixed(3)} s`, `Mean ${m.toFixed(3)} s`, C4], [`Uncertainty ${(100 * p.error / (p.swings * TRUE_T)).toPrecision(2)}%`, `± ${(100 * p.error / (p.swings * TRUE_T)).toPrecision(2)}%`, C2]]; },
  a(g, p, t) {
    const all = timesOf(p), n = Math.min(all.length, timingAt(t)), xs = all.slice(0, n), m = xs.reduce((a, b) => a + b, 0) / n, u = p.error / p.swings, X = v => 220 + (v - TRUE_T) * 560, y = 216, th = 0.4 * Math.cos(2 * PI * t / TRUE_T);
    line(g, 40, 14, 100, 14, GROUND, 6); line(g, 70, 14, 70 + 56 * Math.sin(th), 14 + 56 * Math.cos(th), '#405a87', 2.5); ball(g, 70 + 56 * Math.sin(th), 14 + 56 * Math.cos(th), 9);
    say(g, 'latest result', 160, 24, muted, 'left', 12.5); say(g, p.swings > 1 ? `${(xs[n - 1] * p.swings).toFixed(2)} s ÷ ${p.swings} = ${xs[n - 1].toFixed(3)} s` : `${xs[n - 1].toFixed(2)} s`, 160, 48, ink, 'left', 18, '900'); say(g, `timing ${n} of ${p.repeats}`, 160, 72, muted, 'left', 12.5);
    rect(g, X(TRUE_T - u), 112, X(TRUE_T + u) - X(TRUE_T - u), y - 112, 'rgba(217,119,59,0.16)'); line(g, X(TRUE_T), 104, X(TRUE_T), y, TEAL, 2.5, [6, 4]); say(g, 'true value', X(TRUE_T), 95, TEAL, 'center', 12.5);
    line(g, 26, y, 414, y, GROUND, 3); for (let v = 1.3; v < 1.91; v += 0.1) { line(g, X(v), y - 5, X(v), y + 5, GROUND, 2); say(g, v.toFixed(1), X(v), y + 17, muted, 'center', 12.5, '700'); } say(g, 'time for one swing (s)', 414, 250, ink, 'right', 12.5);
    const col = {}; xs.forEach((v, i) => { const c = Math.round(X(v) / 13), k = col[c] = (col[c] || 0) + 1; circ(g, c * 13, y - 5 - (k - 1) * 13 - 4, 6, i === n - 1 ? RED : ink, '#ffffff'); });
    shape2(g, [[X(m), 262], [X(m) - 8, 276], [X(m) + 8, 276]], BLUE); say(g, `mean ${m.toFixed(3)} s`, clamp(X(m), 60, 380), 286, BLUE, 'center', 13.5, '900');
  },
  b(g, p) {
    const f = n => 100 * p.error / (n * TRUE_T), ys = ticks(f(1)), [X, Y] = axes(g, [50, 40, 366, 210], [1, 5, 10, 15, 20], ys, 'swings timed together', 'uncertainty in the period (%)'); curve(g, f, X, Y, 1, 20, ORANGE, 4);
    if (ys[ys.length - 1] > 1.6) { line(g, X(1), Y(1), X(20), Y(1), TEAL, 2, [5, 5]); say(g, '1%', p.swings > 16 ? X(13) : 412, Y(1) - 11, TEAL, 'right', 13, '850'); } path(g, [[X(p.swings), Y(0)], [X(p.swings), Y(f(p.swings))]], '#f2b58a', 2, [4, 5]); dot(g, X(p.swings), Y(f(p.swings)), ORANGE); say(g, `${f(p.swings).toPrecision(2)}%`, X(p.swings) + (p.swings > 16 ? 0 : 13), Math.max(64, Math.abs(Y(f(p.swings)) - 14 - Y(1)) < 16 ? Y(1) - 18 : Y(f(p.swings)) - 14), INK2, p.swings > 16 ? 'center' : 'left', 15, '900');
  },
  msg: () => 'Your thumb is late by a different amount each time. Timing many swings together shrinks the scatter.'
});

// ---------- week 125: heating something up ----------
const nameOf = c => c >= 4100 ? 'water' : c >= 2300 && c <= 2700 ? 'alcohol' : c >= 1800 && c <= 2200 ? 'cooking oil' : c >= 800 && c <= 1000 ? 'aluminium' : c >= 700 && c < 800 ? 'glass or sand' : c < 600 ? 'iron or copper' : 'something else';
const liquid = c => c >= 1800, rate = p => p.power / (p.mass * p.c);   // °C a second
export const heating = twoPanels('heating', {
  chips: p => [[`Rises ${fmt(120 * rate(p))} °C in 2 minutes`, `+${fmt(120 * rate(p))} °C in 2 min`, C2], [`${p.mass.toFixed(1)} kg, c = ${p.c} J/(kg °C)`, `${p.mass.toFixed(1)} kg, c = ${p.c}`, C1], [`Heater ${p.power} W`, `${p.power} W`, C5]],
  a(g, p, t) {
    const u = t === 0 ? 120 : Math.min(120, (t * 15) % 150), T = 20 + rate(p) * u, hi = 20 + Math.max(40, 120 * rate(p)), w = 90 + 30 * p.mass, cx = 156, base = 232, h = 66 + 18 * p.mass;
    rect(g, 30, base + 12, 260, 18, '#4d5c75', 6); rect(g, cx - 80, base + 2, 160, 10, `rgb(${190 + Math.round(50 * p.power / 1000)},${110 - Math.round(50 * p.power / 1000)},70)`, 4); for (let i = 0; i < 3 + p.power / 250; i++) { const q = (t * 26 + i * 37) % 60, x = cx - 60 + (i * 47) % 120; circ(g, x, base - 4 - q, 3.5, `rgba(237,150,96,${(1 - q / 60).toFixed(2)})`); }
    if (liquid(p.c)) { rect(g, cx - w / 2 - 5, base - h - 16, w + 10, h + 18, '#cdd8e6', 8); rect(g, cx - w / 2, base - h - 16, w, h + 13, '#ffffff', 6); rect(g, cx - w / 2, base - h, w, h - 3, p.c >= 4100 ? '#bbe0f6' : '#f6e2a8', 6); } else rect(g, cx - w / 2, base - h, w, h, p.c < 600 ? '#e0a884' : '#c9d2de', 6);
    thermo(g, cx + 14, base - 24, 172, T, 0, hi); say(g, `${T.toFixed(0)} °C`, cx + 32, base - 176, '#c2473d', 'left', 20, '900'); say(g, `${p.mass.toFixed(1)} kg`, cx - w / 2 + 12, base - h + 20, ink, 'left', 14, '900');
    say(g, nameOf(p.c), 306, 196, ink, 'left', 14, '900'); say(g, 'time', 306, 226, muted, 'left', 12.5); say(g, `${u.toFixed(0)} s`, 428, 226, ink, 'right', 16, '900'); say(g, 'energy in', 302, 254, muted, 'left', 12.5); say(g, `${(p.power * u / 1000).toFixed(1)} kJ`, 430, 254, INK2, 'right', 15, '900'); say(g, 'played at 15× speed', 428, 284, muted, 'right', 12.5);
  },
  b(g, p, t) {
    const u = t === 0 ? 120 : Math.min(120, (t * 15) % 150), f = s => rate(p) * s, wat = s => p.power * s / (p.mass * 4200), [X, Y] = axes(g, [50, 40, 366, 210], [0, 30, 60, 90, 120], ticks(Math.max(10, f(120))), 'time (s)', 'temperature rise (°C)');
    if (p.c < 4000) { curve(g, wat, X, Y, 0, 120, '#7fb6df', 3, [7, 6]); say(g, 'the same mass of water', 412, Y(wat(120)) - 12, '#2f6f9f', 'right', 12.5); } else { const iron = s => p.power * s / (p.mass * 450), xe = ticks(Math.max(10, f(120))).at(-1) / iron(1); curve(g, iron, X, Y, 0, xe, '#d9a184', 3, [7, 6]); say(g, 'the same mass of iron', X(xe) + 8, 56, INK2, 'left', 12.5); }
    curve(g, f, X, Y, 0, 120, '#f2c3a5', 3, [7, 6]); curve(g, f, X, Y, 0, Math.max(0.01, u), RED, 4); dot(g, X(u), Y(f(u)), RED); if (u > 60) say(g, `+${fmt(f(u))} °C`, X(u) - 10, Y(f(u)) - 16, '#a93246', 'right', 14, '900');
  },
  msg: () => 'Q = mcΔT: the same energy warms a small mass, or a material with a small c, by more degrees.'
});

// ---------- week 126: ice to water to steam ----------
const L_ICE = 334000, L_STEAM = 2260000, C_ICE = 2100, C_WATER = 4200;
export const meltTimes = p => { const a = p.mass * C_ICE * 20 / p.power, b = a + p.mass * L_ICE / p.power, c = b + p.mass * C_WATER * 100 / p.power; return { a, b, c, end: c * 1.3 }; };   // starts at −20 °C
export const heatCurve = (p, s) => { const m = meltTimes(p); return s < m.a ? -20 + 20 * s / m.a : s < m.b ? 0 : s < m.c ? 100 * (s - m.b) / (m.c - m.b) : 100; };
export const meltAt = (p, t) => { const m = meltTimes(p); return t === 0 ? (m.a + m.b) / 2 : Math.min(m.end, m.end * ((t / 16) % 1.12)); };
const clock = s => s < 90 ? `${s.toFixed(0)} s` : `${(s / 60).toFixed(1)} min`;
export const melting = twoPanels('melting', {
  chips: p => { const m = meltTimes(p); return [[`Melting takes ${clock(m.b - m.a)}`, `Melts in ${clock(m.b - m.a)}`, C4], [`Ice ${p.mass.toFixed(1)} kg`, `${p.mass.toFixed(1)} kg`, C1], [`Heater ${p.power} W`, `${p.power} W`, C5]]; },
  a(g, p, t) {
    const m = meltTimes(p), s = meltAt(p, t), T = heatCurve(p, s), melted = clamp((s - m.a) / (m.b - m.a), 0, 1), boil = s >= m.c, cx = 138, base = 232, w = 150, full = 60 + 70 * p.mass, h = full * (0.35 + 0.65 * melted) * (boil ? 1 - 0.12 * (s - m.c) / (m.end - m.c) : 1), top = base - h;
    rect(g, 30, base + 14, 216, 16, '#4d5c75', 6); rect(g, cx - 70, base + 4, 140, 10, '#d9683f', 4); rect(g, cx - w / 2 - 5, 70, w + 10, base - 66, '#cdd8e6', 8); rect(g, cx - w / 2, 66, w, base - 66, '#ffffff', 4); if (melted > 0) rect(g, cx - w / 2, top, w, h, '#bbe0f6', 4);
    const N = 6, sz = 34 * Math.sqrt(0.5 + p.mass / 2); for (let i = 0; i < N; i++) { const k = clamp(1 - melted * 1.02, 0, 1), z = sz * Math.cbrt(k); if (z > 4) { const x = cx - 50 + (i % 3) * 50, y = (melted > 0 ? Math.min(base - 6, top + z * 0.8) : base) - (Math.floor(i / 3)) * z * 0.7 - z / 2; at(g, x, y, (i * 0.7) % 1 - 0.4, () => { rect(g, -z / 2, -z / 2, z, z, '#e3f3ff', 5); g.strokeStyle = '#7fb6df'; g.lineWidth = 2; g.strokeRect(-z / 2, -z / 2, z, z); }); } }
    if (boil) for (let i = 0; i < 9; i++) { const q = (t * 46 + i * 31) % (h + 40); circ(g, cx - 60 + (i * 53) % 122, base - q, q > h ? 6 : 4, q > h ? 'rgba(170,185,205,0.6)' : '#ffffff', q > h ? undefined : '#8cc0e8'); }
    thermo(g, cx + 56, base - 18, 178, T, -20, 110); say(g, `${T.toFixed(0).replace('-', '−')} °C`, 268, 66, '#c2473d', 'left', 26, '900');
    const what = s < m.a ? ['ice, warming up'] : s < m.b ? ['melting: the temperature', 'stays at 0 °C'] : s < m.c ? ['water, warming up'] : ['boiling: the temperature', 'stays at 100 °C']; what.forEach((x, i) => say(g, x, 268, 100 + i * 18, ink, 'left', 13.5, '850'));
    say(g, 'time', 268, 170, muted, 'left', 12.5); say(g, clock(s), 428, 170, ink, 'right', 16, '900'); say(g, 'energy in', 268, 198, muted, 'left', 12.5); say(g, `${(p.power * s / 1000).toFixed(0)} kJ`, 428, 198, INK2, 'right', 16, '900'); if (s >= m.a && s < m.b) { say(g, `melted ${(100 * melted).toFixed(0)}%`, 268, 230, BLUE, 'left', 14, '900'); }
  },
  b(g, p, t) {
    const m = meltTimes(p), s = meltAt(p, t), mins = m.end / 60, xs = ticks(mins), [X, Y] = axes(g, [50, 40, 366, 210], xs, [-20, 0, 20, 40, 60, 80, 100, 120], 'time (minutes)', 'temperature (°C)'), Q = q => [X(q / 60), Y(heatCurve(p, q))], all = [0, m.a, m.b, m.c, m.end];
    line(g, X(0), Y(0), X(xs.at(-1)), Y(0), '#b7c4d8', 1.5); path(g, all.map(Q), '#f2c3a5', 3, [7, 6]); path(g, [...all.filter(q => q < s), s].map(Q), RED, 4); dot(g, ...Q(s), RED);
    line(g, X(m.a / 60), Y(0) + 12, X(m.b / 60), Y(0) + 12, BLUE, 5); say(g, 'melting', X(m.b / 60) + 8, Y(0) + 13, BLUE, 'left', 13.5, '900'); say(g, 'boiling', Math.min(X((m.c + m.end) / 120), 384), Y(100) - 14, INK2, 'center', 13.5, '900'); say(g, 'water warms', X((m.b + m.c) / 120) + 14, Y(44), muted, 'left', 12.5);
  },
  msg: () => 'While ice melts, the energy separates its particles instead of warming it: the temperature waits at 0 °C.'
});

// ---------- week 127: rails that grow ----------
const growth = p => p.alpha * 1e-3 * p.length * p.rise, GAP = 20;   // mm
const metal = a => a <= 9 ? 'glass or concrete' : a <= 13 ? 'steel' : a <= 18 ? 'copper' : a <= 20 ? 'brass' : 'aluminium';
export const expansion = twoPanels('expansion', {
  chips: p => [[`Grows by ${growth(p).toFixed(1)} mm`, `+${growth(p).toFixed(1)} mm`, C2], [`${p.length} m of ${metal(p.alpha)}`, `${p.length} m, ${metal(p.alpha)}`, C1], [`Warmed by ${p.rise} °C`, `+${p.rise} °C`, C5]],
  a(g, p, t) {
    const e = t === 0 ? 1 : ease((t % 7) / 3.2), now = growth(p) * e, warm = p.rise / 80 * e, shut = now >= GAP, S = 5.6, half = Math.min(GAP, now) * S / 2, xL = 220 - GAP * S / 2 + half, xR = 220 + GAP * S / 2 - half, y = 96, c = `rgb(${120 + Math.round(110 * warm)},${138 - Math.round(20 * warm)},${165 - Math.round(80 * warm)})`;
    for (let i = 0; i < 9; i++) rect(g, 12 + i * 48, y + 24, 30, 14, '#b08a5e', 3); const lift = shut ? Math.min(26, (now - GAP) * 1.6) : 0;
    if (shut && lift > 1) { shape2(g, [[0, y], [150, y], [220, y - lift], [220, y - lift + 24], [150, y + 24], [0, y + 24]], c); shape2(g, [[440, y], [290, y], [220, y - lift], [220, y - lift + 24], [290, y + 24], [440, y + 24]], c); } else { rect(g, 0, y, xL, 24, c, 2); rect(g, xR, y, 440 - xR, 24, c, 2); }
    say(g, 'the gap between two rails, much enlarged', 220, 22, muted, 'center', 12.5); if (!shut) { span(g, xL, y - 16, xR, y - 16, `gap ${(GAP - now).toFixed(1)} mm`, ink, -13); } else say(g, 'the gap has closed: the rails push up and buckle', 220, 48, RED, 'center', 14, '900');
    // particles: they shake more and sit a little farther apart; they don't grow
    const k = 1 + 0.16 * warm, py = 218; say(g, 'particles in the metal', 220, 166, muted, 'center', 12.5); for (let r = 0; r < 4; r++) for (let q = 0; q < 14; q++) { const j = 0.6 + 3 * warm; circ(g, 220 + (q - 6.5) * 25 * k + j * Math.sin(t * 17 + q * 5 + r * 3), py + (r - 1.5) * 24 * k * 0.92 + j * Math.cos(t * 19 + q * 3 + r * 7), 8, warm > 0.02 ? '#e58f6a' : '#8fa6cf', '#ffffff'); }
    say(g, `${(p.rise * e).toFixed(0)} °C warmer`, 220, 286, '#c2473d', 'center', 15, '900');
  },
  b(g, p, t) {
    const f = r => p.alpha * 1e-3 * p.length * r, al = r => 23e-3 * p.length * r, st = r => 12e-3 * p.length * r, other = p.alpha <= 17 ? [al, 'aluminium'] : [st, 'steel'], ys = ticks(Math.max(f(80), other[0](80))), [X, Y] = axes(g, [50, 40, 366, 210], [0, 20, 40, 60, 80], ys, 'temperature rise (°C)', 'extra length (mm)');
    if (ys.at(-1) > GAP) { line(g, X(0), Y(GAP), X(80), Y(GAP), '#c0455a', 2, [4, 5]); say(g, 'gap closed', 60, Y(GAP) + (Math.abs(Y(f(p.rise)) - Y(GAP) + 11) < 10 ? 12 : -11), RED, 'left', 12.5); } curve(g, other[0], X, Y, 0, 80, '#b8c2d2', 3, [7, 6]); other[1] === 'steel' ? say(g, 'steel', 412, Y(st(80)) + 22, muted, 'right', 12.5) : say(g, 'aluminium', X(50) - 8, Y(al(50)) - 12, muted, 'right', 12.5); curve(g, f, X, Y, 0, 80, ORANGE, 4);
    path(g, [[X(p.rise), Y(0)], [X(p.rise), Y(f(p.rise))], [X(0), Y(f(p.rise))]], '#f2b58a', 2, [4, 5]); dot(g, X(p.rise), Y(f(p.rise)), ORANGE); p.rise > 62 ? say(g, `${f(p.rise).toFixed(1)} mm`, X(p.rise) - 14, Math.max(52, Y(f(p.rise)) - 14), INK2, 'right', 14, '900') : say(g, `${f(p.rise).toFixed(1)} mm`, X(Math.max(p.rise, 22)) + 10, Math.min(Y(0) - 9, Y(f(p.rise)) + 17), INK2, 'left', 14, '900');
  },
  msg: p => growth(p) >= GAP ? [`Warmed by ${p.rise} °C, the rails grow by more than the 20 mm gap: they push against each other and buckle.`, true] : 'The particles don’t grow. They shake more and sit farther apart, so the whole rail gets longer.'
});

// ---------- week 128: mixing hot and cold water ----------
export const mixT = p => (p.m1 * p.t1 + p.m2 * p.t2) / (p.m1 + p.m2);
const tint = T => { const q = clamp(T / 100, 0, 1), m = (a, b) => Math.round(a + (b - a) * q); return `rgb(${m(150, 244)},${m(200, 150)},${m(245, 130)})`; };
export const mixing = twoPanels('mixing', {
  chips: p => [[`Final temperature ${mixT(p).toFixed(1)} °C`, `Final ${mixT(p).toFixed(1)} °C`, C4], [`Hot ${p.m1.toFixed(1)} kg at ${p.t1} °C`, `${p.m1.toFixed(1)} kg, ${p.t1} °C`, C2], [`Cold ${p.m2.toFixed(1)} kg at ${p.t2} °C`, `${p.m2.toFixed(1)} kg, ${p.t2} °C`, C1]],
  a(g, p, t) {
    const u = t === 0 ? 8 : t % 9, q = ease((u - 1.4) / 2.2), Tf = mixT(p), k = Math.exp(-Math.max(0, u - 1.4) / 1.4), W = 92, h1 = 38 * p.m1, h2 = 38 * p.m2, tub = (x, w, h, T, name) => { rect(g, x - 4, 92, w + 8, 154, '#cdd8e6', 8); rect(g, x, 88, w, 154, '#ffffff', 5); if (h > 1) rect(g, x, 242 - h, w, h, tint(T), 5); say(g, name, x + w / 2, 262, ink, 'center', 13, '850'); };
    tub(16, W, h1 * (1 - q), p.t1, 'hot'); tub(332, W, h2 * (1 - q), p.t2, 'cold'); const Tm = q > 0 ? Tf + (u < 3.6 ? (p.t1 - Tf) * k * 0.5 : 0) : Tf; tub(146, 148, (h1 + h2) * q * 92 / 148, Tm, 'mixed');
    if (q > 0.02 && q < 0.98) { path(g, [[108, 84], [150, 60], [186, 84], [190, 200]], tint(p.t1), 9); path(g, [[332, 84], [290, 60], [254, 84], [250, 200]], tint(p.t2), 9); }
    say(g, `${p.t1} °C`, 62, 70, '#c2473d', 'center', 18, '900'); say(g, `${p.t2} °C`, 378, 70, '#2f6f9f', 'center', 18, '900'); say(g, `${p.m1.toFixed(1)} kg`, 62, 282, muted, 'center', 12.5); say(g, `${p.m2.toFixed(1)} kg`, 378, 282, muted, 'center', 12.5);
    if (q >= 0.98) { say(g, `${Tf.toFixed(1)} °C`, 220, 36, ink, 'center', 24, '900'); say(g, 'everywhere the same', 220, 62, muted, 'center', 12.5); }
  },
  b(g, p, t) {
    const u = t === 0 ? 8 : t % 9, s = Math.max(0, u - 1.4), Tf = mixT(p), Q = 4.2 * p.m1 * (p.t1 - Tf), hot = v => Tf + (p.t1 - Tf) * Math.exp(-v / 1.4), cold = v => Tf + (p.t2 - Tf) * Math.exp(-v / 1.4), [X, Y] = axes(g, [50, 40, 366, 150], [0, 2, 4, 6], [0, 25, 50, 75, 100], 'time (minutes)', 'temperature (°C)'), e = Math.min(6, s);
    curve(g, hot, X, Y, 0, 6, '#f2c3a5', 3, [7, 6]); curve(g, cold, X, Y, 0, 6, '#b3cdf5', 3, [7, 6]); if (e > 0) { curve(g, hot, X, Y, 0, e, RED, 4); curve(g, cold, X, Y, 0, e, BLUE, 4); } dot(g, X(e), Y(hot(e)), RED); dot(g, X(e), Y(cold(e)), BLUE); line(g, X(0), Y(Tf), X(6), Y(Tf), TEAL, 1.5, [4, 5]); say(g, `${Tf.toFixed(1)} °C`, 412, Y(Tf) - 12, TEAL, 'right', 13.5, '900');
    say(g, `the hot water loses ${Q.toFixed(0)} kJ`, 14, 256, '#c2473d', 'left', 14, '850'); say(g, `the cold water gains ${Q.toFixed(0)} kJ`, 14, 278, BLUE, 'left', 14, '850');
  },
  msg: p => p.t1 <= p.t2 ? ['Both start at the same temperature, so no energy flows.', true] : 'Energy flows from hot to cold until the temperatures are equal: energy lost by the hot = energy gained by the cold.'
});
