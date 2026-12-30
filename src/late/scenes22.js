// Chemistry, batch 7 (X15, X16, X17): from the chimney to the rain, the ozone layer, a gas nobody knows, and colours in the
// flame. The numbers are those of src/app/engine/chem7.js.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';
import { say, tone, person, shape2, C1, C2, C3, C4, C5, BLUE, ORANGE, SLATE, PURPLE } from './kit.js';
import { so2Made, so2Held, so2Out, gypsumT, rainPh, uvAt, uvIndex, uvBand, UV_BANDS, HOLE, layerMm, GAS_TESTS, GASES, gasIn, alike, stillFit, fitCount, metalOf, isSodium, ownLight, sodiumLight, yellowShare } from '../app/engine/chem7.js';
import { isDark } from './dark.js';
import { sub } from '../app/engine/lewis.js';
import { rgbOf } from './scenes18.js';

const hue = (light, dark) => isDark() ? dark : light;   // for a gradient, which dark mode leaves alone
const GREEN = '#0b6b52', RUST = '#b23a4c', GLASS = '#5d7699', frac = v => v - Math.floor(v), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), cap1 = s => s[0].toUpperCase() + s.slice(1);
const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900'), rnd = (i, k) => frac(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453);
const tip = (g, x, y, dx, dy, c, s = 10) => { const L = Math.hypot(dx, dy) || 1, u = dx / L, v = dy / L; g.beginPath(); g.moveTo(x, y); g.lineTo(x - s * u - s * 0.55 * v, y - s * v + s * 0.55 * u); g.lineTo(x - s * u + s * 0.55 * v, y - s * v - s * 0.55 * u); g.closePath(); g.fillStyle = c; g.fill(); };
const big = v => fmt(Math.round(v)).replace(/^(\d)(\d{3})$/, '$1,$2').replace(/^(\d{2})(\d{3})$/, '$1,$2');
const flame = (g, x, y, h, t, cs) => { const w = h * 0.3, lick = (k, c) => { const H = h * k * (1 + 0.05 * Math.sin(t * 9 + x + k * 3)), W = w * k, d = 2 * Math.sin(t * 6 + x); g.beginPath(); g.moveTo(x + d, y - H); g.bezierCurveTo(x + W * 0.4, y - H * 0.7, x + W * 1.25, y - H * 0.45, x + W * 0.95, y - H * 0.2); g.quadraticCurveTo(x + W * 0.7, y, x, y); g.quadraticCurveTo(x - W * 0.7, y, x - W * 0.95, y - H * 0.2); g.bezierCurveTo(x - W * 1.25, y - H * 0.45, x - W * 0.3, y - H * 0.6, x + d, y - H); g.closePath(); g.fillStyle = c; g.fill(); }; lick(1, cs[0]); lick(0.66, cs[1]); lick(0.34, cs[2]); };
const FIRE = ['#ef8a2c', '#ffbf4d', '#ffeeb5'];

// ---------- X15: from the chimney to the rain ----------
const fish = (g, x, y, c) => { shape2(g, [[x - 9, y], [x - 17, y - 5], [x - 17, y + 5]], c); g.beginPath(); g.ellipse(x, y, 11, 5.5, 0, 0, 2 * Math.PI); g.fillStyle = c; g.fill(); circ(g, x + 6, y - 1, 1.4, '#ffffff'); };
const so2 = (g, x, y) => { circ(g, x - 6, y + 2, 4.5, '#d1495b', '#ffffff'); circ(g, x + 6, y + 2, 4.5, '#d1495b', '#ffffff'); circ(g, x, y - 1, 5.5, '#e2b72e', '#ffffff'); };
const PH = [[2, '#c0394a'], [3, '#dd5a3a'], [4, '#eb8a3c'], [5, '#efbb4a'], [6, '#b9cf5e'], [7, '#69b36a'], [8, '#69b36a']];
export const acidrain = twoPanels('acidrain', {
  chips: p => [[`${fmt(p.coal)},000 t of coal a day, ${fmt(p.sulfur)}% sulfur`, `coal: ${fmt(p.sulfur)}% sulfur`, C1], [p.scrub ? `Lime holds back ${fmt(p.scrub)}%` : 'Nothing is held back', p.scrub ? `${fmt(p.scrub)}% held` : 'no lime', C3], [`${big(so2Out(p))} t of SO₂, rain of pH ${fmt(rainPh(p), 1)}`, `pH ${fmt(rainPh(p), 1)}`, rainPh(p) < 5 ? C2 : C4]],
  a(g, p, t) {
    head(g, 'WHERE THE SULFUR GOES'); const out = so2Out(p), ph = rainPh(p), n = out > 0 ? Math.round(clamp(2 + out / 55, 2, 20)) : 0, wet = ph > 5.4 ? '#7db6ea' : ph > 4.5 ? '#a9b86a' : '#d08a4e';
    rect(g, 0, 262, 440, 34, '#cfe0c4'); rect(g, 14, 200, 84, 62, '#8fa0ba', 3); for (let i = 0; i < 3; i++) rect(g, 24 + i * 24, 214, 14, 14, '#ffe07a', 2); say(g, 'power station', 56, 278, ink, 'center', 12.5, '850');
    shape2(g, [[106, 262], [112, 96], [136, 96], [142, 262]], '#b5674a', '#8a4a35', 2); rect(g, 111, 106, 26, 8, '#ffffff');
    if (p.scrub) { rect(g, 98, 158, 52, 46, '#eef3fb', 6); g.strokeStyle = GLASS; g.lineWidth = 3; g.strokeRect(98, 158, 52, 46); say(g, 'lime', 124, 181, ink, 'center', 13, '900'); const h = clamp(gypsumT(p) / 2000, 0.06, 1) * 34; shape2(g, [[150, 262], [168, 262 - h], [186, 262]], '#e9e2d2', '#b9ae97', 2); say(g, 'gypsum', 176, 278, muted, 'center', 12.5, '850'); }
    for (let i = 0; i < 6; i++) { const u = frac(t * 0.1 + i / 6); g.globalAlpha = 0.5 * (1 - u); circ(g, 124 + 120 * u, 88 - 26 * u - 4 * Math.sin(i), 11 + 16 * u, '#b7bfcb'); g.globalAlpha = 1; }
    for (let i = 0; i < n; i++) { const u = frac(t * 0.1 + i / n); so2(g, 124 + 176 * u + 5 * Math.sin(i * 2.1), 90 - 26 * Math.sin(u * 2.6) + 12 * (rnd(i, 1) - 0.5)); }
    for (const [x, y, r] of [[286, 94, 24], [318, 82, 30], [352, 90, 26], [382, 100, 18], [318, 102, 24], [348, 106, 20]]) circ(g, x, y, r, ph > 5.4 ? '#c3d3e8' : '#a8b0bf');
    for (let i = 0; i < 26; i++) { const x = 272 + 128 * rnd(i, 2), u = frac(t * 0.8 + rnd(i, 3)), y = 126 + 92 * u; line(g, x, y, x - 3, y + 11, wet, 2.5); }
    say(g, `rain, pH ${fmt(ph, 1)}`, 336, 34, ph > 5.4 ? GREEN : RUST, 'center', 15, '900');
    rect(g, 216, 232, 206, 42, ph > 5 ? '#8fc4ee' : ph > 4.5 ? '#a9cfe6' : '#cfe6f2', 8); for (let i = 0; i < (ph > 5 ? 4 : ph > 4.5 ? 1 : 0); i++) fish(g, 240 + 160 * frac(rnd(i, 6) + t * 0.03), 244 + 20 * rnd(i, 7), ['#e07b2a', '#5d7699'][i % 2]); say(g, ph > 5 ? 'lake: fish and snails live' : ph > 4.5 ? 'lake: no young fish any more' : 'lake: clear, but nearly dead', 319, 285, ink, 'center', 12.5, '900');
  },
  b(g, p) {
    head(g, 'SULFUR DIOXIDE IN A DAY'); const top = 1600, rows = [['made by burning', so2Made(p), '#8a9bb8'], ['held back by the lime', so2Held(p), '#4a9a6b'], ['out of the chimney', so2Out(p), ORANGE]];
    rows.forEach(([n, v, c], i) => { const y = 40 + i * 38; say(g, n, 20, y, ink, 'left', 13.5, '850'); say(g, `${big(v)} t`, 420, y, ink, 'right', 14, '900'); rect(g, 20, y + 10, 400, 13, '#e6edf8', 5); if (v > 0) rect(g, 20, y + 10, Math.max(4, 400 * clamp(v / top)), 13, c, 5); });
    const X = v => 36 + 380 * (v - 2) / 6, y = 206, ph = rainPh(p); say(g, 'HOW ACID IS THE RAIN?', 20, 164, ink, 'left', 14, '900');
    for (let i = 0; i < 6; i++) rect(g, X(PH[i][0]), y, 380 / 6 + 0.5, 20, PH[i][1]); for (let v = 2; v <= 8; v++) say(g, String(v), X(v), y + 33, muted, 'center', 12.5, '850'); say(g, 'pH', 10, y + 10, muted, 'left', 12, '850');
    const xm = X(ph); shape2(g, [[xm - 9, y - 15], [xm + 9, y - 15], [xm, y - 1]], ink); say(g, fmt(ph, 1), xm, y - 25, ink, 'center', 15, '900');
    line(g, X(5.6), y, X(5.6), y + 48, GREEN, 2); say(g, 'clean rain: 5.6', X(5.6) + 5, y + 56, GREEN, 'left', 12.5, '850'); say(g, 'lemon', X(2.3), y + 56, muted, 'center', 12.5, '800');
    const k = Math.pow(10, 5.6 - ph); say(g, k < 1.05 ? 'As acid as clean rain.' : `${k < 10 ? fmt(k, 1) : fmt(Math.round(k))} times as acid as clean rain`, 220, 284, k < 1.05 ? GREEN : RUST, 'center', 14, '900');
  },
  msg: p => p.sulfur === 0 ? 'No sulfur in the fuel, no sulfur dioxide. Rain is still slightly acid, from carbon dioxide.' : 'Sulfur burns to sulfur dioxide. With water and oxygen it becomes sulfuric acid, and comes down with the rain.'
});

// ---------- X16: the ozone layer ----------
const o3 = (g, x, y, k = 1) => { circ(g, x - 7 * k, y + 3 * k, 5 * k, '#d1495b', '#ffffff'); circ(g, x + 7 * k, y + 3 * k, 5 * k, '#d1495b', '#ffffff'); circ(g, x, y - 2 * k, 5 * k, '#e4707f', '#ffffff'); }, o2 = (g, x, y) => { circ(g, x - 4.5, y, 5, '#d1495b', '#ffffff'); circ(g, x + 4.5, y, 5, '#d1495b', '#ffffff'); };
export const ozone = twoPanels('ozone', {
  chips: p => { const v = uvIndex(p), b = uvBand(v); return [[`Ozone: ${fmt(p.ozone)} units, ${fmt(layerMm(p), 1)} mm`, `${fmt(p.ozone)} units`, C1], [`The Sun ${fmt(p.sun)}° high`, `Sun ${fmt(p.sun)}°`, C5], [`UV index ${fmt(v, 0)}: ${b[1]}`, `UV ${fmt(v, 0)}, ${b[1]}`, v < 6 ? C4 : C2]]; },
  a(g, p, t) {
    const v = uvIndex(p), S = p.sun * Math.PI / 180, thin = p.ozone < HOLE, h = 16 + 62 * (p.ozone - 100) / 350, y0 = 92, y1 = y0 + h; const sky = g.createLinearGradient(0, 28, 0, 262); sky.addColorStop(0, hue('#33508a', '#0c1733')); sky.addColorStop(0.5, hue('#9cc4f0', '#1d3763')); sky.addColorStop(1, hue('#dbecfd', '#2a4a7a')); g.fillStyle = sky; g.fillRect(0, 30, 440, 236);
    head(g, 'UV ON ITS WAY DOWN'); rect(g, 0, 262, 440, 34, '#cfe0c4');
    g.globalAlpha = 0.25 + 0.5 * (p.ozone - 100) / 350; rect(g, 0, y0, 440, h, '#b7a2ee'); g.globalAlpha = 1; line(g, 0, y0, 440, y0, '#e9e2ff', 1.5); line(g, 0, y1, 440, y1, '#e9e2ff', 1.5);
    const dx = Math.cos(S) / Math.max(Math.sin(S), 0.35), N = 14, through = Math.min(N, Math.round(v)), pass = i => Math.floor((i + 1) * through / N) > Math.floor(i * through / N);
    for (let i = 0; i < N; i++) { const xb = 14 + i * 31, ok = pass(i), xT = xb - 60 * Math.min(dx, 1.5) + 0; const at = y => xT + (y - 34) * Math.min(dx, 1.5) * 0.35, end = ok ? 256 : y0 + h * (0.25 + 0.6 * rnd(i, 1)); line(g, at(34), 34, at(end), end, ok ? '#a15bff' : '#c9b2ff', ok ? 3 : 2, ok ? [] : [6, 5]); if (ok) tip(g, at(end), end, at(end) - at(end - 10), 10, '#a15bff', 11); const u = frac(t * 0.6 + rnd(i, 2)), yy = 34 + (end - 34) * u; circ(g, at(yy), yy, 3.5, tone('#ffffff', '#f3ecff')); }
    for (let i = 0; i < Math.round(p.ozone / 42); i++) { const x = frac((i + 0.5 + 0.35 * (rnd(i, 3) - 0.5)) / Math.round(p.ozone / 42) + t * 0.012) * 440, y = y0 + 9 + (h - 18) * rnd(i, 4), hit = frac(t * 0.25 + rnd(i, 5)); if (hit < 0.24 && h > 30) { o2(g, x - 8, y); circ(g, x + 9 + 26 * hit, y - 6, 5, '#e4707f', '#ffffff'); } else o3(g, x, y, 0.85); }
    if (thin) for (let i = 0; i < 4; i++) { const x = 60 + 105 * i + 16 * Math.sin(t * 1.4 + i), y = y0 + h / 2 + 4 * Math.cos(t * 2 + i); circ(g, x, y, 8, '#6cbf3f', '#ffffff'); say(g, 'Cl', x, y + 0.5, '#ffffff', 'center', 9.5, '900'); }
    person(g, 214, 270, 0.72, '#6c83eb'); if (v >= 7.5) { line(g, 214, 212, 214, 252, SLATE, 2.5); g.beginPath(); g.arc(214, 212, 34, Math.PI, 2 * Math.PI); g.closePath(); g.fillStyle = '#e0679a'; g.fill(); }
    rect(g, 8, y1 + 6, 190, 20, tone('#ffffffd0', '#0f1b33d0'), 6); say(g, thin ? 'ozone hole: chlorine is at work' : 'ozone layer, 15 to 35 km up', 14, y1 + 16, ink, 'left', 12.5, '850');
    say(g, through ? `${through === N ? 'all of the' : through} drawn rays reach the ground` : 'hardly any ray reaches the ground', 430, 281, tone('#5a2ea8', '#d9c8ff'), 'right', 12.5, '900');
  },
  b(g, p) {
    head(g, 'THE THINNER THE LAYER, THE STRONGER THE UV'); const f = o => uvAt(o, p.sun), ys = ticks(Math.max(f(100), 4)), top = ys[ys.length - 1], B = [54, 58, 366, 150]; let lo = 0; const Yb = v => B[1] + B[3] - v / top * B[3], XH = B[0] + (HOLE - 100) / 350 * B[2];
    for (const [hi, , c] of UV_BANDS) { const a = Math.max(0, lo === 0 ? 0 : lo - 0.5), b = Math.min(top, hi - 0.5); if (a < top) { g.globalAlpha = 0.16; rect(g, B[0], Yb(b), B[2], Yb(a) - Yb(b), c); g.globalAlpha = 1; } lo = hi; }
    const [X, Y] = axes(g, B, [100, 150, 200, 250, 300, 350, 400, 450], ys, 'ozone (Dobson units)', 'UV index'); line(g, XH, B[1], XH, B[1] + B[3], RUST, 2, [6, 5]); say(g, 'hole', XH - 6, B[1] + 10, RUST, 'right', 12.5, '900');
    curve(g, f, X, Y, 100, 450, PURPLE, 4.5); circ(g, X(p.ozone), Y(f(p.ozone)), 8, '#fff'); circ(g, X(p.ozone), Y(f(p.ozone)), 5.5, ORANGE);
    const v = uvIndex(p), b = uvBand(v); rect(g, 20, 256, 400, 30, b[2], 8); say(g, `UV index ${fmt(v, 0)}, ${b[1]}: ${v < 2.5 ? 'you can stay outside' : v < 7.5 ? 'hat, shirt and shade at noon' : 'keep out of the noon Sun'}`, 220, 271, '#ffffff', 'center', 14, '900');
  },
  msg: p => p.ozone < HOLE ? 'Chlorine from old fridges and sprays has made a hole. Each chlorine atom breaks thousands of ozone molecules.' : 'Ozone takes in ultraviolet and breaks. Its pieces find each other again and make new ozone.'
});

// ---------- X17: which gas is it? ----------
const TINT = { Cl2: '#cfe07a', NO2: '#b5652e' }, SAYS = {
  'none': 'no colour', 'yellow-green': 'yellow-green', 'brown': 'brown', 'red': 'blue paper turns red', 'blue': 'red paper turns blue', 'no change': 'both papers stay as they are',
  'goes out': 'the splint goes out', 'flares up': 'the splint burns brighter', 'pops': 'a squeaky pop', 'burns blue': 'the gas burns with a blue flame', 'milky': 'the limewater turns milky', 'clear': 'the limewater stays clear', 'stays purple': 'it stays purple', 'loses its colour': 'it loses its colour'
};
const jar = (g, x, y, w, h, c) => { rect(g, x + 2, y + 2, w - 4, h - 4, c || tone('#f3f8ff', '#1c2b47'), 8); path(g, [[x, y - 6], [x, y + h], [x + w, y + h], [x + w, y - 6]], GLASS, 4); };
export const gastest = twoPanels('gastest', {
  chips: p => { const k = Math.round(p.tests), n = fitCount(p); return [[`Bottle ${p.bottle + 1}`, `Bottle ${p.bottle + 1}`, C1], [k ? `${k} ${k === 1 ? 'test' : 'tests'} done` : 'Not tested yet', `${k} ${k === 1 ? 'test' : 'tests'}`, C3], [n === 1 ? `It is ${stillFit(p)[0][1]}` : `${n} gases still fit`, n === 1 ? stillFit(p)[0][1] : `${n} still fit`, n === 1 ? C4 : C5]]; },
  a(g, p, t) {
    const k = Math.round(p.tests), q = gasIn(p), r = k ? q[2][k - 1] : '', done = k && !r, c = k ? TINT[q[0]] : null; head(g, k ? `TEST ${k}: ${GAS_TESTS[k - 1].toUpperCase()}` : 'A BOTTLE WITHOUT A LABEL');
    if (k <= 1) { jar(g, 150, 60, 120, 140, c); rect(g, 142, 44, 136, 12, SLATE, 4); for (let i = 0; i < 14; i++) circ(g, 162 + 96 * rnd(i, 1), 76 + 108 * (0.05 + 0.9 * rnd(i, 2)) + 5 * Math.sin(t * 2 + i), 4, c ? tone('#ffffff90', '#ffffff50') : '#c9d8ec'); if (!k) say(g, '?', 210, 134, muted, 'center', 54, '900'); }
    else if (done) { jar(g, 150, 60, 120, 140, c); say(g, 'not needed', 210, 118, muted, 'center', 15, '900'); say(g, 'any more', 210, 138, muted, 'center', 15, '900'); }
    else if (k === 2) { for (const [x, was, now, label] of [[110, '#4f79d6', r === 'red' ? '#e0525f' : '#4f79d6', 'blue litmus'], [246, '#e0525f', r === 'blue' ? '#4f79d6' : '#e0525f', 'red litmus']]) { jar(g, x, 70, 84, 130, c); rect(g, x + 30, 40, 24, 62, was, 3); rect(g, x + 30, 102, 24, 62, now, 3); say(g, label, x + 42, 218, ink, 'center', 13, '850'); } }
    else if (k === 3) { jar(g, 150, 84, 120, 116); line(g, 214, 12 + 28, 232, 84, '#b98a55', 6); const x = 236, y = 104; if (r === 'goes out') { circ(g, x, y - 6, 5, '#4a4f5c'); for (let i = 0; i < 4; i++) { const u = frac(t * 0.4 + i / 4); g.globalAlpha = 0.6 * (1 - u); circ(g, x + 6 * Math.sin(t * 2 + i), y - 14 - 44 * u, 5 + 5 * u, '#a7b0c0'); g.globalAlpha = 1; } } else if (r === 'pops') { const u = frac(t * 0.7); g.globalAlpha = 1 - u; for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5; line(g, x + 14 * Math.cos(a), y - 10 + 14 * Math.sin(a), x + (20 + 34 * u) * Math.cos(a), y - 10 + (20 + 34 * u) * Math.sin(a), ORANGE, 3.5); } g.globalAlpha = 1; say(g, 'pop!', 330, 90, ORANGE, 'center', 22, '900'); } else if (r === 'burns blue') flame(g, x, y + 22, 74, t, ['#4f79d6', '#8fb2f2', tone('#dbe8ff', '#dbe8ff')]); else flame(g, x, y + 24, 86, t, FIRE); }
    else { const col = k === 4 ? (r === 'milky' ? tone('#f4f5f2', '#c3c8cf') : tone('#e4f2fd', '#223a5c')) : r === 'stays purple' ? '#8a3fa8' : tone('#eef4fb', '#22365a'); rect(g, 160, 104, 100, 96, col, 8); path(g, [[158, 50], [158, 192], [168, 202], [252, 202], [262, 192], [262, 50]], GLASS, 4); path(g, [[210, 34], [210, 172]], '#ffffff', 9); path(g, [[210, 34], [210, 172]], GLASS, 4); if (r === 'milky') for (let i = 0; i < 40; i++) circ(g, 166 + 88 * rnd(i, 1), 112 + 82 * rnd(i, 2), 2.4, tone('#b9bcb4', '#8d949e')); for (let i = 0; i < 6; i++) { const u = frac(t * 0.7 + i / 6); circ(g, 214 + 18 * Math.sin(i * 2.2) * (0.3 + u), 176 - 68 * u, 4 + 2 * u, '#ffffff', '#8fb4dc'); } say(g, k === 4 ? 'limewater' : 'permanganate', 210, 220, ink, 'center', 13, '850'); }
    const line1 = !k ? 'Never sniff at it. Test it.' : done ? 'The tests before have settled it.' : cap1(SAYS[r]); say(g, line1, 210, 246, k && !done ? '#b8501f' : ink, 'center', 17, '900');
    for (let i = 0; i < 5; i++) { circ(g, 162 + i * 24, 276, 8, i < k ? BLUE : '#e0e7f2'); say(g, String(i + 1), 162 + i * 24, 276.5, i < k ? '#ffffff' : muted, 'center', 11, '900'); } 
  },
  b(g, p) {
    head(g, 'WHICH OF THE TEN FIT?'); const k = Math.round(p.tests), n = fitCount(p);
    GASES.map((q, i) => [q, i]).sort((a, b) => a[0][1].localeCompare(b[0][1])).forEach(([q], i) => { const x = 16 + 208 * Math.floor(i / 5), y = 36 + (i % 5) * 38, ok = alike(q, p); rect(g, x, y, 200, 32, ok ? (n === 1 ? '#cdeedd' : '#e4edff') : '#f1f3f7', 8); say(g, q[1], x + 12, y + 16.5, ok ? ink : '#9aa6b8', 'left', 13, ok ? '900' : '700'); say(g, sub(q[0]), x + 190, y + 16.5, ok ? SLATE : '#9aa6b8', 'right', 13, '850'); if (!ok) line(g, x + 8, y + 16, x + 146, y + 16, '#c3cbd8', 2); });
    say(g, n === 1 ? `Only one is left: ${stillFit(p)[0][1]}` : `${n} of 10 still fit`, 220, 244, n === 1 ? GREEN : ink, 'center', 17, '900'); say(g, n === 1 ? 'No further test is needed.' : k === 5 ? '' : `Next test: ${GAS_TESTS[k]}`, 220, 272, muted, 'center', 13.5, '850');
  },
  msg: p => fitCount(p) === 1 ? 'One gas is left. A test tells you something only if the gases that still fit would behave differently.' : 'Each result rules out all the gases that would have behaved in another way.'
});

// ---------- X17: colours in the flame ----------
const LOOK = p => { const y = sodiumLight(p), o = ownLight(p), m = metalOf(p); return y + o < 2 ? ['nothing', '#5b6472'] : isSodium(p) || y > 1.2 * o ? ['yellow', '#f7b51e'] : y > 0.35 * o ? [`${m[4]}, with yellow in it`, m[5]] : [m[4], m[5]]; };
export const flames = twoPanels('flames', {
  chips: p => { const m = metalOf(p); return [[`A ${m[1]} salt`, m[1], C1], [`${fmt(p.salt)}% of common salt in it`, `${fmt(p.salt)}% NaCl`, C3], [`${fmt(yellowShare(p), 0)}% of the light is yellow`, `${fmt(yellowShare(p), 0)}% yellow`, yellowShare(p) > 50 && !isSodium(p) ? C2 : C4]]; },
  a(g, p, t) {
    const m = metalOf(p), glass = Math.round(p.glass), [name, c] = LOOK(p), raw = LOOK({ ...p, glass: 0 })[1]; head(g, 'A LITTLE SALT IN THE FLAME');
    rect(g, 92, 188, 20, 78, '#8a97ab', 3); rect(g, 60, 262, 84, 12, '#6d7a90', 4); rect(g, 88, 214, 28, 10, '#6d7a90', 3); flame(g, 102, 190, 128, t, [raw, raw, tone('#eef6ff', '#eef6ff')]); g.globalAlpha = 0.55; flame(g, 102, 190, 44, t, [tone('#6fa8f5', '#5c96e6'), tone('#bcd8ff', '#9cc3ff'), tone('#ffffff', '#e6f1ff')]); g.globalAlpha = 1;
    line(g, 8, 120, 96, 120, '#7d8798', 3); circ(g, 100, 120, 6, tone('#f7fbff', '#22365a'), '#7d8798'); say(g, 'wire', 24, 106, ink, 'left', 13, '850'); say(g, 'gas burner, blue flame', 102, 286, muted, 'center', 12.5, '850');
    const E = 330, y = 120; line(g, 150, y, glass ? 212 : 292, y, raw, 5, [10, 7]); if (glass) { rect(g, 214, 70, 14, 100, '#2f4fc0', 3); say(g, 'blue glass', 221, 186, ink, 'center', 13, '850'); if (name !== 'nothing') line(g, 232, y, 292, y, c, 4, [10, 7]); }
    g.beginPath(); g.moveTo(E - 34, y); g.quadraticCurveTo(E, y - 32, E + 34, y); g.quadraticCurveTo(E, y + 32, E - 34, y); g.closePath(); g.fillStyle = '#ffffff'; g.fill(); g.strokeStyle = SLATE; g.lineWidth = 3; g.stroke(); circ(g, E - 6, y, 13, name === 'nothing' ? '#5b6472' : c, SLATE); circ(g, E - 6, y, 5, '#1b2436');
    say(g, 'You see', E, 206, muted, 'center', 13.5, '850'); say(g, name === 'nothing' ? 'hardly anything' : name, E, 230, ink, 'center', name.length > 16 ? 15 : 19, '900');
  },
  b(g, p) {
    const m = metalOf(p), V = v => 24 + 392 * (v - 380) / 400, base = 208, H = b => 138 * Math.sqrt(clamp(b / 100)); head(g, 'THE LIGHT, SORTED BY WAVELENGTH'); rect(g, 20, 38, 400, 172, tone('#10182a', '#080d18'), 6);
    for (let v = 382; v < 778; v += 4) { g.globalAlpha = 0.55; rect(g, V(v), 212, 4.2, 9, v > 750 ? '#6b1420' : rgbOf(v)); g.globalAlpha = 1; } for (let v = 400; v <= 700; v += 100) say(g, String(v), V(v), 233, muted, 'center', 12.5, '800'); say(g, 'nm', 418, 233, muted, 'right', 12.5, '800');
    const bar = (nm, b, label, c) => { if (b < 0.05) return; const h = Math.max(3, H(b)), x = V(nm); rect(g, x - 5, base - h, 10, h, c, 2); say(g, label, clamp(x, 58, 378), base - h - 11, '#ffffff', 'center', 13, '900'); };
    const y = sodiumLight(p), o = ownLight(p); if (!isSodium(p)) bar(m[2], o, m[1], nmTint(m[2])); bar(589, y, 'sodium', rgbOf(589));
    if (y + o < 0.5) say(g, 'the glass has swallowed it', 220, 120, '#cfd9ea', 'center', 14, '850');
    say(g, isSodium(p) ? 'Sodium: one strong line at 589 nm' : `${cap1(m[1])}: its strongest line is at ${m[2]} nm`, 220, 260, ink, 'center', 14, '900'); say(g, Math.round(p.glass) ? 'The glass lets blue and deep red through.' : isSodium(p) ? 'Its light is brighter than all the others.' : p.salt ? 'A trace of sodium outshines it.' : 'No sodium: the colour is pure.', 220, 282, muted, 'center', 13, '850');
  },
  msg: p => isSodium(p) ? 'Sodium burns bright yellow. Blue glass takes this yellow away.' : yellowShare(p) > 50 ? 'The yellow of a trace of sodium hides the colour. Look through blue glass, or clean the wire.' : 'Heat lifts the electrons of the metal. As they fall back, they give out light of its own colour.'
});
function nmTint(nm) { return nm > 750 ? '#c04a5c' : rgbOf(nm); }
