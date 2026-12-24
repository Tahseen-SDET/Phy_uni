// The heat animations (Phase 7, X7 and X9 to X12): a gas in a cylinder, water near its freezing point, a wet cloth drying,
// heat along a metal rod, a convection current, black and shiny cans, and the Earth's energy balance. Two panels each; the
// numbers agree with src/app/engine/predict.js.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';
import { BLUE, ORANGE, TEAL, GROUND, SLATE, RED, C1, C2, C3, C4, C5, say, dot, shape2, thermo, tone } from './kit.js';
import { play } from './scenes9.js';

const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const INK = '#263c5f', SOFT = '#657d9c', HOT = '#c2473d', RUST = '#b5562a';
// Back and forth between 0 and 1, for a particle that bounces between two walls.
const bounce = v => { const u = ((v % 2) + 2) % 2; return u < 1 ? u : 2 - u; };
// The colour of something at T, from cold blue (lo) to hot red (hi).
const heatOf = (T, lo, hi) => { const q = clamp((T - lo) / (hi - lo)), m = (a, b) => Math.round(a + (b - a) * q); return `rgb(${m(140, 226)},${m(168, 92)},${m(214, 66)})`; };
// Water: blue when cold, orange when near boiling.
const waterAt = T => { const q = clamp((T - 20) / 80), m = (a, b) => Math.round(a + (b - a) * q); return `rgb(${m(165, 240)},${m(211, 146)},${m(244, 112)})`; };
const clock = min => min < 1.5 ? `${(min * 60).toFixed(0)} s` : min < 90 ? `${fmt(min)} min` : `${fmt(min / 60)} hours`;

// ---------- X7: a gas in a cylinder ----------
export const kelvin = c => c + 273;
export const gasP = p => 100 * p.amount * 60 / p.volume * kelvin(p.temp) / 300;   // kPa: 60 cm³ at 27 °C is 100 kPa
export const squeezeAt = t => play(t, 2.4, 6.6);
export const piston = twoPanels('piston', {
  chips: p => [[`Pressure ${fmt(gasP(p))} kPa`, `${fmt(gasP(p))} kPa`, C2], [`Volume ${p.volume} cm³`, `${p.volume} cm³`, C1], [`${p.temp} °C = ${kelvin(p.temp)} K`, `${kelvin(p.temp)} K`, C5]],
  a(g, p, t) {
    const V = 60 + (p.volume - 60) * squeezeAt(t).q, P = gasP({ ...p, volume: V }), K = kelvin(p.temp), x0 = 30, y0 = 92, H = 128, W = V * 4.6, n = Math.round(12 * p.amount), s = Math.sqrt(K / 300);
    rect(g, x0 - 8, y0 - 8, 318, H + 16, '#8a9bb8', 6); rect(g, x0, y0, 312, H, '#ffffff', 2); rect(g, x0, y0, W, H, K > 330 ? '#fdeee4' : K < 280 ? '#e4f0fd' : '#f0f5fc', 2);
    for (let i = 0; i < n; i++) {
      const a = 0.31 + 0.23 * ((i * 7) % 5), b = 0.27 + 0.21 * ((i * 3) % 6), x = x0 + 8 + (W - 16) * bounce(i * 0.377 + t * a * s * 60 / p.volume * 0.55), y = y0 + 8 + (H - 16) * bounce(i * 0.619 + t * b * s * 1.1);
      circ(g, x, y, 5, heatOf(K, 200, 600), '#ffffff');
    }
    rect(g, x0 + W, y0, 14, H, SLATE, 2); rect(g, x0 + W + 14, y0 + H / 2 - 5, Math.max(20, 372 - x0 - W), 10, '#a9b8cc', 3); rect(g, Math.max(x0 + W + 30, 384), y0 + H / 2 - 26, 9, 52, SLATE, 3);
    const len = Math.min(W - 16, 12 + 22 * Math.log2(1 + P / 50)); for (const y of [0.25, 0.75]) arrow(g, x0 + W - len, y0 + H * y, x0 + W - 3, y0 + H * y, ORANGE, 4);
    say(g, `${fmt(P)} kPa`, 18, 30, RUST, 'left', 20, '900'); say(g, 'pressure of the gas', 18, 54, SOFT, 'left', 12.5, '750'); say(g, `${fmt(V, 0)} cm³`, 420, 30, INK, 'right', 17, '900'); say(g, 'volume', 420, 54, SOFT, 'right', 12.5, '750');
    say(g, `${p.temp} °C`.replace('-', '−'), 18, 254, HOT, 'left', 17, '900'); say(g, `= ${K} K`, 86, 255, SOFT, 'left', 13.5, '800'); say(g, K > 300 ? 'faster particles hit harder, and more often' : K < 300 ? 'slower particles hit more gently' : 'each hit on the piston is a tiny push', 18, 280, SOFT, 'left', 12.5, '750');
  },
  b(g, p, t) {
    const V = 60 + (p.volume - 60) * squeezeAt(t).q, f = v => gasP({ ...p, volume: v }), room = v => gasP({ ...p, volume: v, temp: 27 }), [X, Y] = axes(g, [60, 40, 356, 206], [0, 10, 20, 30, 40, 50, 60], ticks(Math.max(f(15), p.temp === 27 ? 0 : room(15))), 'volume (cm³)', 'pressure (kPa)');
    if (p.temp !== 27) { curve(g, room, X, Y, 15, 60, '#9fb0c8', 2, [5, 5]); say(g, 'dashed: at 27 °C', 408, 74, SOFT, 'right', 12.5, '750'); }
    curve(g, f, X, Y, 15, 60, BLUE, 4); path(g, [[X(0), Y(f(V))], [X(V), Y(f(V))], [X(V), Y(0)]], '#b9a48c', 2, [5, 5]); dot(g, X(V), Y(f(V)), ORANGE);
    say(g, `pressure × volume = ${Math.round(f(V) * V)}`, 408, 54, INK, 'right', 13.5, '850');
  },
  msg: () => 'Squeeze the gas and its particles hit the walls more often: half the volume, twice the pressure. Warm it and they hit harder too.'
});

// ---------- X9: water near its freezing point ----------
// 1 cm³ of water at 4 °C takes 7 millionths of a cm³ more for (T − 4)², which is right to a few per cent from 0 to 12 °C.
export const extraWater = p => p.flask * 7e-3 * (p.temp - 4) ** 2;   // mm³
export const waterUp = p => extraWater(p) / (Math.PI * p.bore * p.bore / 4);   // mm in the tube
export const coolAt = t => play(t, 4.2, 3.4);
export const coldwater = twoPanels('coldwater', {
  chips: p => [[`${fmt(waterUp(p))} mm above its lowest level`, `${fmt(waterUp(p))} mm up`, C2], [`Water at ${p.temp} °C`, `${p.temp} °C`, C1], [p.temp === 4 ? 'As dense as it gets' : p.temp < 4 ? 'Below 4 °C: it swells' : 'Above 4 °C', p.temp === 4 ? 'Densest' : p.temp < 4 ? 'Swelling' : 'Above 4 °C', p.temp <= 4 ? C4 : C5]],
  a(g, p, t) {
    const T = 12 + (p.temp - 12) * coolAt(t).q, up = waterUp({ ...p, temp: T }), top = ticks(waterUp({ ...p, temp: 12 })), S = 108 / top.at(-1), cx = 146, r = 34 + 9 * Math.sqrt(p.flask / 250), base = 276, cy = base - r - 6, w = 5 + 1.6 * p.bore, y4 = 152, y = y4 - up * S, tint = T < 4 ? '#8fc0ef' : '#a5d3f4';
    rect(g, 40, 176, 212, 112, '#d7e9f8', 10); for (let i = 0; i < 9; i++) rect(g, 50 + (i * 47) % 186, 184 + (i * 31) % 84, 17, 17, '#ffffff', 4);
    line(g, cx, y4 + 6, cx, cy - r + 8, '#c5d3e4', w + 8); circ(g, cx, cy, r + 4, '#ffffff', '#b4c4d8'); circ(g, cx, cy, r, tint); rect(g, cx - w / 2 - 4, 24, w + 8, cy - r - 14, '#c5d3e4', 3); rect(g, cx - w / 2, 22, w, cy - r - 8, '#ffffff', 2); rect(g, cx - w / 2, y, w, cy - r + 6 - y, tint, 2);
    line(g, cx + 22, y4, cx + 22, y4 - 108, GROUND, 2); for (const v of top) { line(g, cx + 17, y4 - v * S, cx + 22, y4 - v * S, GROUND, 2); say(g, fmt(v), cx + 28, y4 - v * S, SOFT, 'left', 11.5, '750'); } say(g, 'mm', cx + 58, y4 - 108, SOFT, 'left', 11.5, '750');
    line(g, cx - 30, y, cx - w / 2 - 4, y, RED, 2); say(g, `${fmt(T, 1)} °C`, cx, cy + 1, INK, 'center', 17, '900'); say(g, 'ice and water', 262, 280, SOFT, 'left', 12.5, '750');
    say(g, `${fmt(up, up < 10 ? 1 : 0)} mm`, 300, 44, RUST, 'left', 20, '900'); say(g, 'above the level', 300, 68, SOFT, 'left', 12.5, '750'); say(g, 'it has at 4 °C', 300, 84, SOFT, 'left', 12.5, '750');
    const low = T < 4; [low ? 'Below 4 °C the particles' : 'Cooling: the particles', low ? 'begin to line up in the open' : 'slow down and pack', low ? 'pattern of ice: more room' : 'closer together'].forEach((s, i) => say(g, s, 282, 128 + i * 18, INK, 'left', 12.5, '750'));
    // six particles in a ring (open) or a close bunch
    const k = clamp((6 - T) / 6), px = 340, py = 216; for (let i = 0; i < 7; i++) { const a = i * Math.PI / 3, R = i === 6 ? 0 : 21 + 8 * k, j = 2.2 - 1.4 * k; if (i === 6 && k > 0.66) continue; circ(g, px + R * Math.cos(a) + j * Math.sin(t * 9 + i * 5), py + R * Math.sin(a) + j * Math.cos(t * 8 + i * 3), 9, '#8fb7ea', '#ffffff'); }
  },
  b(g, p, t) {
    const T = 12 + (p.temp - 12) * coolAt(t).q, f = x => waterUp({ ...p, temp: x }), [X, Y] = axes(g, [56, 40, 360, 206], [0, 2, 4, 6, 8, 10, 12], ticks(f(12)), 'temperature of the water (°C)', 'level above its lowest (mm)');
    curve(g, f, X, Y, 0, 12, BLUE, 4); line(g, X(4), Y(0), X(4), 96, '#b9a48c', 2, [5, 5]); say(g, 'lowest at 4 °C:', X(4), 62, TEAL, 'center', 13, '850'); say(g, 'water is densest here', X(4), 80, TEAL, 'center', 13, '850');
    dot(g, X(T), Y(f(T)), ORANGE); say(g, 'freezes', X(0) + 6, Y(f(0)) - 14, SOFT, 'left', 12, '750');
  },
  msg: p => p.temp < 4 ? 'Cooled below 4 °C, water swells again: its particles begin to line up in the open pattern of ice.' : 'Down to 4 °C water shrinks as it cools, like most liquids. Now try a temperature below 4 °C.'
});

// ---------- X10: a wet cloth on a line ----------
// The wet cloth settles where evaporation takes as much energy as the air brings: the wet-bulb temperature (Stull's formula).
export const wetTemp = p => { const T = p.temp, R = p.humid; return T * Math.atan(0.151977 * Math.sqrt(R + 8.313659)) + Math.atan(T + R) - Math.atan(R - 1.676331) + 0.00391838 * Math.pow(R, 1.5) * Math.atan(0.023101 * R) - 4.686035; };
export const dryRate = p => (25 + 19 * p.wind) * p.area * 1006 / 2.45e6 * (p.temp - wetTemp(p)) * 1000 / 60;   // g a minute
export const dryTime = p => 200 / dryRate(p);   // minutes for 200 g of water
export const dryAt = t => play(t, 7, 2);
export const drying = twoPanels('drying', {
  chips: p => [[`Dry in ${clock(dryTime(p))}`, `Dry in ${clock(dryTime(p))}`, C4], [`Wet cloth ${fmt(wetTemp(p), 1)} °C`, `Cloth ${fmt(wetTemp(p), 1)} °C`, C1], [p.wind ? `Wind ${p.wind} m/s` : 'No wind', p.wind ? `${p.wind} m/s` : 'No wind', C5]],
  a(g, p, t) {
    const s = dryAt(t), q = t === 0 ? 0.4 : s.q, left = 1 - q, w = 96 + 92 * p.area, h = 118, x = 26, y = 60, sway = p.wind ? Math.sin(t * 2.6) * (3 + 2 * p.wind) + 2 * p.wind : 0, k = Math.round(14 * left);
    line(g, 0, 58, 300, 58, '#8a7a66', 2.5); shape2(g, [[x, y], [x + w, y], [x + w + sway, y + h], [x + sway, y + h]], `rgb(${150 + 6 * (14 - k)},${190 + 3 * (14 - k)},${240 - (14 - k)})`, '#8fa9cc'); for (const xx of [x + 12, x + w - 12]) rect(g, xx - 3, 50, 7, 18, '#d9a15d', 2);
    const n = left > 0.01 ? Math.round(clamp(5 + 6 * Math.log2(1 + dryRate(p) / 2), 4, 24)) : 0;
    for (let i = 0; i < n; i++) { const u = (t * 0.45 + i * 0.137) % 1, xx = x + 10 + (i * 53) % (w - 20), yy = y + 14 + (i * 37) % (h - 24); circ(g, xx + u * (18 + 26 * p.wind), yy - u * 42, 3.6, `rgba(63,109,235,${(0.85 * (1 - u)).toFixed(2)})`); }
    if (p.wind) for (let i = 0; i < 3; i++) { const u = (t * (0.25 + 0.09 * p.wind) + i / 3) % 1, xx = 20 + 210 * u; arrow(g, xx, 206 + i * 13, xx + 18 + 7 * p.wind, 206 + i * 13, '#9fb6d4', 2.5); }
    say(g, left > 0.01 ? `${Math.round(200 * left)} g of water left` : 'dry', 26, 28, INK, 'left', 17, '900'); say(g, `after ${clock(Math.max(0.02, q * dryTime(p)))}`, 26, 262, SOFT, 'left', 13, '800');
    say(g, `the air holds ${p.humid}% of the water it could`, 26, 284, SOFT, 'left', 12.5, '750');
    thermo(g, 332, 196, 118, p.temp, 0, 45); thermo(g, 400, 196, 118, left > 0.01 ? wetTemp(p) : p.temp, 0, 45, '#5b80ee'); say(g, `${p.temp} °C`, 332, 62, HOT, 'center', 14.5, '900'); say(g, `${fmt(left > 0.01 ? wetTemp(p) : p.temp, 1)} °C`, 402, 62, BLUE, 'center', 14.5, '900'); say(g, 'the air', 332, 226, INK, 'center', 12.5); say(g, 'the cloth', 400, 226, INK, 'center', 12.5);
  },
  b(g, p, t) {
    const T = dryTime(p), alt = p.wind ? { ...p, wind: 0 } : { ...p, wind: 4 }, Ta = dryTime(alt), long = Math.max(T, Math.min(Ta, 1.6 * T)), inH = long > 240, U = inH ? 60 : 1, xs = ticks(long / U), end = xs.at(-1) * U, [X, Y] = axes(g, [56, 40, 360, 206], xs, [0, 50, 100, 150, 200], inH ? 'time (hours)' : 'time (minutes)', 'water left in the cloth (g)');
    const f = time => m => Math.max(0, 200 * (1 - m * U / time)), q = t === 0 ? 0.4 : dryAt(t).q;
    path(g, [[X(0), Y(200)], [X(Math.min(end, Ta) / U), Y(f(Ta)(Math.min(end, Ta) / U))]], '#9fb0c8', 3, [7, 6]); path(g, [[X(0), Y(200)], [X(T / U), Y(0)]], '#c9d6f8', 3); path(g, [[X(0), Y(200)], [X(q * T / U), Y(200 * (1 - q))]], BLUE, 4); dot(g, X(q * T / U), Y(200 * (1 - q)), ORANGE);
    say(g, p.wind ? 'dashed: with no wind' : 'dashed: with a 4 m/s wind', 408, 58, SOFT, 'right', 12.5, '750'); say(g, `${fmt(dryRate(p))} g every minute`, 408, 78, INK, 'right', 13.5, '850');
  },
  msg: () => 'The fastest particles escape and take energy with them, so the cloth is cooler than the air. Wind carries the vapour away.'
});

// ---------- X11: heat along a rod ----------
const WAX = 50, ROOM = 20, PINS = [0.25, 0.5, 0.75, 1];
const alphaOf = k => k / 3.5e6;   // m²/s: metals store about 3.5 million J in each cubic metre for each degree
export const dropTime = p => Math.log(4 / (Math.PI * (1 - (WAX - ROOM) / (p.hot - ROOM)))) * 4 * (p.length / 100) ** 2 / (Math.PI ** 2 * alphaOf(p.k)) / 60;   // minutes, last pin
// The temperature a fraction x along the rod after `min` minutes; no heat is lost to the air.
export const rodT = (p, x, min) => {
  const F = alphaOf(p.k) * min * 60 / (p.length / 100) ** 2; if (F <= 0) return x > 0 ? ROOM : p.hot;
  let s = 0; for (let n = 0; n < 24; n++) { const m = (2 * n + 1) * Math.PI / 2, e = Math.exp(-m * m * F); if (e < 1e-7) break; s += 2 / m * Math.sin(m * x) * e; }
  return ROOM + (p.hot - ROOM) * clamp(1 - s);
};
export const rodAt = t => play(t, 8, 2.4);
const metalOf = k => k <= 30 ? 'stainless steel' : k <= 80 ? 'iron or steel' : k <= 150 ? 'brass' : k <= 260 ? 'aluminium' : k <= 340 ? 'gold' : 'copper';
export const rod = twoPanels('rod', {
  chips: p => [[`The last pin drops after ${clock(dropTime(p))}`, `Last pin: ${clock(dropTime(p))}`, C2], [metalOf(p.k).replace(/^./, c => c.toUpperCase()), metalOf(p.k), C1], [`${p.length} cm long, ${p.hot} °C at the hot end`, `${p.length} cm, ${p.hot} °C`, C5]],
  a(g, p, t) {
    const min = (t === 0 ? 0.62 : rodAt(t).q * 1.06) * dropTime(p), x0 = 70, L = p.length * 8.4, y = 78, N = 42;
    for (let i = 0; i < N; i++) rect(g, x0 + L * i / N, y, L / N + 1, 18, heatOf(rodT(p, (i + 0.5) / N, min), 20, Math.max(100, p.hot * 0.9))); g.strokeStyle = SLATE; g.lineWidth = 1.5; g.strokeRect(x0, y, L, 18);
    const f = 1 + 0.12 * Math.sin(t * 11); shape2(g, [[34, 128], [22, 104], [30, 84 - 6 * f], [42, 66 - 10 * f], [52, 88], [58, 106], [48, 128]], '#f3a15c'); shape2(g, [[37, 128], [31, 110], [41, 90 - 5 * f], [49, 112], [45, 128]], '#fbd98a'); rect(g, 26, 128, 32, 26, '#7c8da6', 4);
    PINS.forEach(q => { const x = x0 + L * q - (q === 1 ? 5 : 0), off = rodT(p, q, min) >= WAX; if (!off) { circ(g, x, y + 21, 4, '#e9d9a8', '#c8b16a'); line(g, x, y + 23, x, y + 50, SLATE, 2.5); circ(g, x, y + 50, 4, SLATE); } else { line(g, x - 13, 158, x + 13, 158, SLATE, 2.5); circ(g, x + 13, 158, 4, SLATE); } });
    line(g, 62, 163, 430, 163, GROUND, 2); say(g, 'pins held on with wax, which melts at 50 °C', 246, 178, SOFT, 'center', 12.5, '750');
    say(g, clock(Math.max(0.01, min)), 18, 28, INK, 'left', 19, '900'); say(g, `${PINS.filter(q => rodT(p, q, min) >= WAX).length} of 4 pins have dropped`, 424, 28, RUST, 'right', 14, '900');
    // inside the metal: atoms that shake in their places, and free electrons that run between them
    rect(g, 18, 198, 404, 62, '#f3f7fd', 8); for (let r = 0; r < 2; r++) for (let i = 0; i < 12; i++) { const h = clamp(1.25 - i / 11), x = 38 + i * 33 + 3.2 * h * Math.sin(t * 15 + i * 5 + r * 2), yy = 215 + r * 28 + 3.2 * h * Math.cos(t * 13 + i * 3 + r * 5); circ(g, x, yy, 8, heatOf(100 * h, 0, 130), '#ffffff'); }
    const ne = 3 + Math.round(p.k / 28); for (let i = 0; i < ne; i++) circ(g, 24 + 392 * ((i * 0.618 + t * (0.11 + 0.03 * (i % 3))) % 1), 204 + (i * 29 + 9 * Math.sin(t * 3 + i)) % 50, 3, BLUE);
    circ(g, 26, 277, 3.4, BLUE); say(g, 'free electrons carry the energy; the atoms only shake', 36, 277, SOFT, 'left', 12.5, '750');
  },
  b(g, p, t) {
    const min = (t === 0 ? 0.62 : rodAt(t).q * 1.06) * dropTime(p), xs = p.length <= 20 ? ticks(p.length, p.length / 5) : ticks(p.length, p.length / 10 % 1 ? p.length / 5 : p.length / 10), [X, Y] = axes(g, [56, 40, 360, 206], xs, ticks(p.hot), 'distance from the hot end (cm)', 'temperature of the rod (°C)');
    line(g, X(0), Y(WAX), X(p.length), Y(WAX), TEAL, 2, [5, 5]); say(g, 'the wax melts', X(0) + 8, Y(WAX) + 13, TEAL, 'left', 12.5, '850'); curve(g, x => rodT(p, x / p.length, min), X, Y, 0, p.length, RED, 4);
    PINS.forEach(q => dot(g, X(q * p.length), Y(rodT(p, q, min)), rodT(p, q, min) >= WAX ? ORANGE : SLATE));
  },
  msg: () => 'The hot end’s atoms shake harder and pass energy on. In a good conductor free electrons rush it along, so the pins drop sooner.'
});

// ---------- X11: a convection current ----------
export const boilAt = t => t === 0 ? 150 : Math.min(300, (t * 30) % 360);   // seconds of heating
export const warmed = (p, s) => { const all = p.power * s / (p.mass * 4200), lag = 9 * p.power * s / (p.mass * 4200) / (9 + s); return p.bottom ? { top: 20 + Math.min(80, all - lag * 0.4), low: 20 + Math.min(80, all) } : { top: 20 + Math.min(80, 5 * all), low: 20 }; };
export const convection = twoPanels('convection', {
  chips: p => { const e = warmed(p, 120); return [[`Bottom of the water +${fmt(e.low - 20)} °C in 2 minutes`, `Bottom +${fmt(e.low - 20)} °C`, C1], [`Top +${fmt(p.bottom ? p.power * 120 / (p.mass * 4200) : e.top - 20)} °C`, `Top +${fmt(p.bottom ? p.power * 120 / (p.mass * 4200) : e.top - 20)} °C`, C2], [`${p.power} W at the ${p.bottom ? 'bottom' : 'top'}`, `${p.power} W, ${p.bottom ? 'bottom' : 'top'}`, C5]]; },
  a(g, p, t) {
    const s = boilAt(t), T = warmed(p, s), x = 60, w = 196, y0 = 62, h = 110 + 32 * p.mass, base = 262, top = base - h;
    rect(g, x - 7, Math.min(y0, top) - 8, w + 14, base - Math.min(y0, top) + 15, '#cfdbe8', 7); rect(g, x, Math.min(y0, top) - 8, w, base - Math.min(y0, top) + 8, '#ffffff', 3);
    const n = 14; for (let i = 0; i < n; i++) rect(g, x, top + h * i / n, w, h / n + 1, waterAt(p.bottom ? T.low + (T.top - T.low) * (1 - i / n) : i < 3 ? T.top - i * (T.top - 20) / 3.4 : 20));
    const hy = p.bottom ? base - 12 : top + 14, cx = x + w / 2; line(g, cx - 26, hy, cx + 26, hy, '#e0603c', 7); line(g, cx + 26, hy, cx + 26, Math.min(y0, top) - 22, '#7c8da6', 3);
    const v = 0.05 + 0.05 * Math.cbrt(p.power / 100);
    if (p.bottom) for (const side of [-1, 1]) for (let i = 0; i < 9; i++) { const a = 2 * Math.PI * ((i / 9 + t * v) % 1), rx = w / 4 - 14, ry = h / 2 - 20, px = cx + side * (w / 4) - side * rx * Math.cos(a), py = base - h / 2 - ry * Math.sin(a) * 1, up = Math.cos(a) > 0; circ(g, px, py, 4.5, up ? '#d9552f' : '#3f6deb', '#ffffff'); }
    else { for (let i = 0; i < 10; i++) circ(g, x + 16 + (i * 43) % (w - 30) + 5 * Math.sin(t * 2 + i), top + 10 + (i * 13) % 26, 4.5, '#d9552f', '#ffffff'); for (let i = 0; i < 12; i++) circ(g, x + 14 + (i * 61) % (w - 26), top + 66 + (i * 37) % Math.max(30, h - 100), 4.5, '#3f6deb', '#ffffff'); rect(g, cx - 13, base - 26, 26, 22, '#eef7ff', 4); g.strokeStyle = '#7fb6df'; g.lineWidth = 2; g.strokeRect(cx - 13, base - 26, 26, 22); }
    if (p.bottom) { arrow(g, cx, base - 34, cx, top + 24, '#d9552f', 3); arrow(g, x + 9, top + 34, x + 9, base - 26, BLUE, 3); arrow(g, x + w - 9, top + 34, x + w - 9, base - 26, BLUE, 3); }
    say(g, `${fmt(T.top, 0)} °C`, 280, top + 18, HOT, 'left', 18, '900'); say(g, 'near the top', 280, top + 38, SOFT, 'left', 12.5, '750'); say(g, `${fmt(T.low, 0)} °C`, 280, base - 30, p.bottom ? HOT : BLUE, 'left', 18, '900'); say(g, p.bottom ? 'near the bottom' : 'the ice stays frozen', 280, base - 10, SOFT, 'left', 12.5, '750');
    say(g, `after ${s < 60 ? `${s.toFixed(0)} s` : `${(s / 60).toFixed(1)} min`}`, 18, 26, INK, 'left', 15, '900'); say(g, 'played at 30× speed', 424, 284, SOFT, 'right', 12.5, '750');
  },
  b(g, p, t) {
    const s = boilAt(t), hi = Math.max(warmed(p, 300).top, warmed(p, 300).low), [X, Y] = axes(g, [56, 40, 360, 206], [0, 1, 2, 3, 4, 5], [0, 20, 40, 60, 80, 100].slice(0, hi > 60 ? 6 : 4), 'time (minutes)', 'temperature of the water (°C)'), top = m => warmed(p, m * 60).top, low = m => warmed(p, m * 60).low;
    curve(g, top, X, Y, 0, 5, '#f2c3a5', 3, [7, 6]); curve(g, low, X, Y, 0, 5, '#b3cdf5', 3, [7, 6]); curve(g, top, X, Y, 0, Math.max(0.01, s / 60), RED, 4); curve(g, low, X, Y, 0, Math.max(0.01, s / 60), BLUE, p.bottom ? 3 : 4); dot(g, X(s / 60), Y(top(s / 60)), RED); dot(g, X(s / 60), Y(low(s / 60)), BLUE);
    if (p.bottom) { say(g, 'top and bottom warm up together', 408, Y(8), INK, 'right', 13, '850'); } else { say(g, 'top', 408, Y(top(5)) + 16, HOT, 'right', 13, '900'); say(g, 'bottom', 408, Y(20) + 14, BLUE, 'right', 13, '900'); }
  },
  msg: p => p.bottom ? 'Warm water is less dense, so it rises. Cooler water sinks and takes its place, and the current carries the energy round.' : ['Heated at the top, the warm water stays on top. No current starts, and water conducts badly, so the bottom stays cold.', true]
});

// ---------- X12: black and shiny cans ----------
const SIG = 5.67e-8, CAN = 0.03, STILL_AIR = 5, STORE = 0.3 * 4200;   // m² of surface, W/(m² °C) taken by the air, J/°C of 300 g of water
export const glow = (p, T = p.start) => p.emit / 100 * SIG * CAN * ((T + 273) ** 4 - (p.room + 273) ** 4);   // W
export const canT = (p, min) => { let T = p.start; const n = Math.max(1, Math.round(min * 6)), dt = min * 60 / n; for (let i = 0; i < n; i++) T -= (glow(p, T) + STILL_AIR * CAN * (T - p.room)) / STORE * dt; return T; };
export const canAt = t => play(t, 8, 2);
const skin = e => { const m = (a, b) => Math.round(a + (b - a) * e / 95); return `rgb(${m(214, 46)},${m(222, 52)},${m(234, 64)})`; };
export const cans = twoPanels('cans', {
  chips: p => [[`${fmt(canT(p, 20), 1)} °C after 20 minutes`, `${fmt(canT(p, 20), 1)} °C at 20 min`, C2], [`Gives out ${p.emit}% as much as a perfect emitter`, `Emits ${p.emit}%`, C3], [`Room ${p.room} °C`, `Room ${p.room} °C`, C1]],
  a(g, p, t) {
    const min = (t === 0 ? 1 : canAt(t).q) * 20, ref = { ...p, emit: p.emit >= 50 ? 5 : 95 }, one = (x, q, name, c) => {
      const T = canT(q, min), n = Math.round(1 + q.emit / 16), dark = q.emit > 45; rect(g, x - 44, 112, 88, 122, skin(q.emit), 6); g.strokeStyle = '#8a9bb8'; g.lineWidth = 2; g.strokeRect(x - 44, 112, 88, 122); rect(g, x - 44, 106, 88, 12, dark ? '#59657a' : '#eef2f8', 5); if (!dark) rect(g, x - 32, 124, 9, 98, '#ffffff', 4);
      thermo(g, x, 108, 60, T, 0, 100); say(g, `${fmt(T, 1)} °C`, x + 16, 62, c, 'left', 16, '900'); say(g, dark ? 'infrared' : 'little', x, 160, dark ? '#ffffff' : tone('#33445e', '#1c2838'), 'center', 12.5, '800'); say(g, dark ? `${fmt(glow(q, T))} W` : 'infrared', x, 178, dark ? '#ffffff' : tone('#33445e', '#1c2838'), 'center', 12.5, '800');
      for (let i = 0; i < n; i++) for (const s of [-1, 1]) { const y = 124 + 100 * (i + 0.5) / n, u = (t * 0.8 + i * 0.31) % 1, x1 = x + s * 48; path(g, Array.from({ length: 13 }, (_, k) => [x1 + s * k * 2.2, y + 3 * Math.sin(k * 1.1 - u * 6.28)]), `rgba(224,96,60,${(0.35 + 0.65 * q.emit / 95).toFixed(2)})`, 2.5); }
      say(g, name, x, 254, INK, 'center', 13, '850');
    };
    one(114, p, p.emit > 70 ? 'dull black' : p.emit < 25 ? 'shiny metal' : 'in between', HOT); one(326, ref, ref.emit > 50 ? 'to compare: dull black' : 'to compare: shiny', BLUE);
    say(g, `after ${fmt(min, 0)} min`, 18, 24, INK, 'left', 15, '900'); say(g, '300 g of hot water in each', 220, 280, SOFT, 'center', 12.5, '750');
  },
  b(g, p, t) {
    const min = (t === 0 ? 1 : canAt(t).q) * 20, ref = { ...p, emit: p.emit >= 50 ? 5 : 95 }, [X, Y] = axes(g, [56, 40, 360, 206], [0, 5, 10, 15, 20], [0, 20, 40, 60, 80, 100], 'time (minutes)', 'temperature of the water (°C)');
    line(g, X(0), Y(p.room), X(20), Y(p.room), TEAL, 1.5, [4, 5]); say(g, 'the room', 408, Y(p.room) + (p.room > 15 ? 13 : -11), TEAL, 'right', 12.5, '850'); curve(g, m => canT(ref, m), X, Y, 0, 20, '#7f9bea', 3, [7, 6]); curve(g, m => canT(p, m), X, Y, 0, Math.max(0.01, min), RED, 4); dot(g, X(min), Y(canT(p, min)), RED);
    say(g, `dashed: the ${ref.emit > 50 ? 'dull black' : 'shiny'} can`, 408, canT(p, 14) < 58 ? 58 : p.room > 25 ? Y(14) : Y(48), SOFT, 'right', 12.5, '750');
  },
  msg: () => 'A dull black surface gives out infrared well, and takes it in well. A shiny one does both badly, so its water stays hot longer.'
});

// ---------- X12: the Earth's energy balance ----------
const SUNLIGHT = 340;   // W for each square metre, averaged over the whole globe, day and night
export const balance = p => { const inn = SUNLIGHT * p.sun / 100, away = inn * p.reflect / 100, kept = inn - away, e = p.trap / 100, up = kept / (1 - e / 2); return { inn, away, kept, up, back: e / 2 * up, pass: (1 - e) * up, T: Math.pow(up / SIG, 0.25) - 273 }; };
export const settleAt = t => play(t, 4, 4);
export const groundT = (p, t) => { const e = balance(p).T, s = settleAt(t); return t === 0 ? e : e + (balance({ sun: 100, reflect: 30, trap: 78 }).T - e) * Math.exp(-4.2 * s.q) * (s.q < 1 ? 1 : 0); };
export const greenhouse = twoPanels('greenhouse', {
  chips: p => { const b = balance(p); return [[`Ground ${fmt(b.T, 1)} °C on average`, `Ground ${fmt(b.T, 1)} °C`, C2], [`${fmt(b.kept, 0)} W/m² in, ${fmt(b.kept, 0)} W/m² out`, `${fmt(b.kept, 0)} in = ${fmt(b.kept, 0)} out`, C4], [`Air absorbs ${p.trap}% of the infrared`, `Absorbs ${p.trap}%`, C3]]; },
  a(g, p, t) {
    const b = balance(p), W = v => 2 + 22 * v / 400, flow = (x, y1, y2, v, c) => { if (v < 1) return; const w = W(v), d = y2 > y1 ? 1 : -1, tip = 8 + w * 0.5; g.globalAlpha = 0.85; line(g, x, y1, x, y2 - d * tip, c, w); g.globalAlpha = 1; shape2(g, [[x - w * 0.5 - 6, y2 - d * tip], [x + w * 0.5 + 6, y2 - d * tip], [x, y2]], c); const n = 3; for (let i = 0; i < n; i++) { const u = (t * 0.5 + i / n) % 1; circ(g, x, y1 + (y2 - d * tip - y1) * u, Math.min(3.2, w / 3 + 1), tone('rgba(255,255,255,0.85)', 'rgba(255,255,255,0.75)')); } }, SUN = '#f0b429', IR = '#d9552f';
    rect(g, 0, 0, 440, 96, '#e3e9f8'); rect(g, 0, 96, 440, 44, p.trap ? `rgba(150,170,215,${(0.12 + 0.5 * p.trap / 100).toFixed(2)})` : '#eef3fc'); rect(g, 0, 140, 440, 118, '#eaf4fd'); rect(g, 0, 258, 440, 38, '#a9c79a');
    flow(58, 14, 256, b.inn, SUN); flow(112, 256, 14, b.away, SUN); flow(262, 256, 142, b.up, IR); flow(244, 94, 14, b.pass, IR); flow(288, 94, 14, b.back, IR); flow(388, 142, 256, b.back, IR);
    const num = (s, x, y, c = INK, a = 'left') => say(g, s, x, y, c, a, 13, '850');
    num(fmt(b.inn, 0), 76, 74, '#8a6410'); num(`${fmt(b.away, 0)} reflected`, 128, 74, '#8a6410'); num(fmt(b.up, 0), 238, 200, '#a93a1c', 'right'); if (b.back >= 1) { num(fmt(b.back, 0), 368, 192, '#a93a1c', 'right'); num('sent back', 368, 210, '#a93a1c', 'right'); }
    num(`${fmt(b.kept, 0)} to space`, 310, 52, '#a93a1c'); say(g, 'the air', 430, 118, SOFT, 'right', 12.5, '800'); say(g, `ground ${fmt(groundT(p, t), 1)} °C`, 18, 278, tone('#1f3a22', '#eaf5e4'), 'left', 16, '900'); say(g, 'W per square metre', 434, 16, SOFT, 'right', 12, '750');
  },
  b(g, p, t) {
    const f = x => balance({ ...p, trap: x }).T, now = { sun: 100, reflect: 30 }, [X, Y] = axes(g, [56, 40, 360, 206], [0, 20, 40, 60, 80, 100], [-75, -50, -25, 0, 25, 50, 75], 'infrared absorbed by the air (%)', 'average temperature at the ground (°C)'), same = p.sun === 100 && p.reflect === 30;
    if (!same) { curve(g, x => balance({ ...now, trap: x }).T, X, Y, 0, 100, '#9fb0c8', 2, [5, 5]); say(g, 'dashed: today’s sunlight and clouds', 66, Y(66), SOFT, 'left', 12.5, '750'); }
    curve(g, f, X, Y, 0, 100, BLUE, 4); circ(g, X(78), Y(balance({ ...now, trap: 78 }).T), 5, '#ffffff', TEAL); say(g, 'today, about 15 °C', X(78), !same && f(78) > 17 ? Y(-13) : Y(15) - 21, TEAL, 'center', 12.5, '850'); say(g, `no greenhouse gases: ${fmt(f(0), 0)} °C`, X(0) + 10, f(0) < -36 ? Y(f(0)) - 42 : Y(-62), SOFT, 'left', 12.5, '750');
    dot(g, X(p.trap), Y(groundT(p, t)), ORANGE);
  },
  msg: () => 'The ground warms until the Earth gives out as much energy as it takes in. Gases that absorb infrared send some of it back.'
});
