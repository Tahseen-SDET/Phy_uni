// The energy and wave animations (Phase 7, X13 to X16): a lamp's energy traced back to the fuel, a day on a country's grid,
// waves on two springs, and the electromagnetic spectrum. Two panels each; the physics is in src/app/engine/phys7.js.
import { twoPanels, axes, ticks, fmt } from './frame.js';
import { BLUE, ORANGE, TEAL, GROUND, SLATE, RED, PURPLE, C1, C2, C3, C4, C5, say, dot, shape2, tone } from './kit.js';
import { play } from './scenes9.js';
import { chain, gridDay, REGIONS, regionOf, waveOf, lightTime } from '../app/engine/phys7.js';

const INK = '#263c5f', SOFT = '#657d9c', RUST = '#b5562a', SUN = '#e0a42e', WASTE = '#d98b72';
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));

// ---------- X13: where the fuel's energy goes ----------
export const sankey = twoPanels('sankey', {
  chips: p => { const c = chain(p); return [[`Fuel ${fmt(c.fuel)} J`, `Fuel ${fmt(c.fuel)} J`, C5], [`Light ${p.light} J`, `Light ${p.light} J`, C4], [`Efficiency ${fmt(c.all)}% in all`, `${fmt(c.all)}% in all`, C1]]; },
  a(g, p, t) {
    const c = chain(p), H = 128, k = H / c.fuel, top = 44, xs = [24, 112, 206, 300], w = [c.fuel, c.electric, c.home, c.light].map(v => v * k), names = ['station', 'lines', 'lamp'];
    // each stage: what goes on stays at the top, what is lost turns down
    const cols = [SUN, '#6c83eb', '#6c83eb', '#f2c230'];
    rect(g, xs[0] - 8, top, xs[1] - xs[0] + 8, w[0], cols[0]);
    c.lost.forEach((lost, i) => {
      const x = xs[i + 1], h = Math.max(lost * k, 1.5), y = top + w[i + 1], end = 214, wide = clamp(h, 3, 62);
      shape2(g, [[x, y], [x + 18, y], [x + 18, end], [x + 18 + 9, end], [x + 18 - wide / 2, end + 15], [x + 18 - wide - 9, end], [x + 18 - wide, end], [x + 18 - wide, y + h], [x, y + h]], WASTE);
      rect(g, x, top, i < 2 ? xs[i + 2] - x : 76, Math.max(w[i + 1], 2), cols[i + 1]);
      line(g, x, top - 8, x, y + h + 4, '#ffffff', 2); say(g, names[i], x + 2, 24, INK, 'left', 13, '850');
      say(g, `${fmt(lost)} J`, x + 18 - wide / 2, end + 28, RUST, 'center', 13, '850');
    });
    shape2(g, [[376, top - 6 + w[3] / 2 - Math.max(w[3], 2) / 2], [394, top + w[3] / 2], [376, top + 6 + w[3] / 2 + Math.max(w[3], 2) / 2]], '#f2c230');
    say(g, `${p.light} J`, 398, top - 6 + w[3] / 2, INK, 'left', 14, '900'); say(g, 'light', 398, top + 12 + w[3] / 2, SOFT, 'left', 12, '800');
    say(g, 'fuel', 18, 24, INK, 'left', 13, '850'); say(g, `${fmt(c.fuel)} J`, 22, top + 18, tone('#5a3d05', '#ffe9b0'), 'left', 14, '900'); say(g, 'wasted, as thermal energy spread into the surroundings', 232, 266, SOFT, 'center', 12.5, '750');
    for (let i = 0; i < 9; i++) { const u = (t * 0.22 + i / 9) % 1, x = 18 + u * 360, s = x < xs[1] ? w[0] : x < xs[2] ? w[1] : x < xs[3] ? w[2] : w[3]; circ(g, x, top + s / 2, Math.min(3.4, s / 2 + 0.5), '#ffffff'); }
  },
  b(g, p) {
    const rows = [['filament lamp, 5%', 5, '#b9a48c'], ['your lamp, ' + p.lamp + '%', p.lamp, ORANGE], ['LED lamp, 40%', 40, TEAL]].map(([n, l, c]) => [n, chain({ ...p, lamp: l }).fuel, c]), max = ticks(rows[0][1], 4)[4];
    say(g, `Fuel needed for the same ${p.light} J of light`, 18, 26, INK, 'left', 14.5, '900');
    rows.forEach(([n, v, c], i) => { const y = 66 + i * 62; say(g, n, 18, y - 10, INK, 'left', 13); rect(g, 18, y, 320, 22, '#e6edf8', 6); rect(g, 18, y, Math.max(5, 320 * v / max), 22, c, 6); say(g, `${fmt(v)} J`, 346, y + 12, INK, 'left', 14, '900'); });
    say(g, `${p.plant}% × 92% × ${p.lamp}% = ${fmt(chain(p).all)}% in all`, 18, 262, SOFT, 'left', 13, '800');
  },
  msg: () => 'No energy disappears. What is not useful spreads out and warms the surroundings.'
});

// ---------- X14: a day on the grid ----------
export const hourAt = t => { const s = play(t, 12, 3); return { h: t ? 24 * s.q : 20, run: s.run }; };
export const gridNow = (p, h) => gridDay(p).rows[Math.min(95, Math.max(0, Math.floor(h * 4)))];
export const grid = twoPanels('grid', {
  chips: p => { const d = gridDay(p); return [[`${fmt(d.share, 0)}% of the day without fuel`, `${fmt(d.share, 0)}% without fuel`, C4], [`Fuel at 8 pm ${fmt(d.evening)} GW`, `8 pm: ${fmt(d.evening)} GW fuel`, C2], [`Not used ${fmt(d.spare, 0)} GWh`, `Spare ${fmt(d.spare, 0)} GWh`, C5]]; },
  a(g, p, t) {
    const { h } = hourAt(t), r = gridNow(p, h), night = h < 6 || h > 18, a = Math.PI * (h - 6) / 12, sx = 196 - 168 * Math.cos(a), sy = 118 - 84 * Math.sin(a);
    rect(g, 0, 0, 440, 196, night ? tone('#cfd8ea', '#0c1526') : tone('#dff0ff', '#1c3556')); if (!night) circ(g, sx, sy, 17, '#ffd34d', '#e0a42e'); else circ(g, 60, 40, 11, tone('#f7f2d8', '#dfe6f5'), '#aab6cc');
    rect(g, 0, 176, 440, 120, tone('#dcead2', '#1d3326'));
    // solar panels, a wind turbine, a store of water on a hill, and a power station
    for (let i = 0; i < Math.round(p.solar / 10); i++) { const x = 16 + i * 25; shape2(g, [[x, 196], [x + 16, 196], [x + 22, 180], [x + 6, 180]], '#3b5bb5', '#dfe8ff', 1); }
    line(g, 150, 190, 150, 116, '#8fa2bd', 5); for (let i = 0; i < 3; i++) { const q = t * p.wind * 0.35 + i * 2.094; line(g, 150, 116, 150 + 32 * Math.cos(q), 116 + 32 * Math.sin(q), '#ffffff', 5); line(g, 150, 116, 150 + 32 * Math.cos(q), 116 + 32 * Math.sin(q), '#7d90ad', 1.5); } circ(g, 150, 116, 4, SLATE);
    shape2(g, [[186, 190], [214, 116], [286, 116], [312, 190]], tone('#b7cda5', '#2f4a35')); if (p.store) { const lev = r.level / p.store; rect(g, 220, 122, 60, 26, tone('#e9f1f8', '#20344d'), 3); rect(g, 220, 122 + 26 * (1 - lev), 60, 26 * lev, '#52a9e0', 3); } say(g, p.store ? `${fmt(r.level, 0)} GWh stored` : 'no storage', 250, 164, INK, 'center', 12.5, '850');
    rect(g, 336, 140, 74, 50, '#9aa7b8', 3); shape2(g, [[350, 140], [356, 84], [374, 84], [380, 140]], '#c3ccd8'); if (r.fuel > 0.05) for (let i = 0; i < 3; i++) { const u = (t * 0.5 + i / 3) % 1; circ(g, 365 + 26 * u, 78 - 44 * u, 6 + 11 * u, `rgba(130,140,155,${(0.55 * (1 - u) * clamp(r.fuel / 5, 0.3, 1)).toFixed(2)})`); }
    say(g, `${String(Math.floor(h) % 24).padStart(2, '0')}:00`, 424, 22, INK, 'right', 17, '900');
    const cells = [['sun', r.sun, SUN], ['wind', r.wind, '#7d90ad'], ['store', r.from, '#3d97d3'], ['fuel', r.fuel, '#7b5a4b']], w = 74;
    cells.forEach(([n, v, c], i) => { const x = 14 + i * w; circ(g, x + 7, 218, 6, c); say(g, n, x + 17, 218, INK, 'left', 12.5, '800'); say(g, `${fmt(v, 1)} GW`, x, 240, INK, 'left', 14, '900'); });
    say(g, 'needed', 426, 218, SOFT, 'right', 12.5, '800'); say(g, `${fmt(r.need, 1)} GW`, 426, 240, INK, 'right', 15, '900');
    say(g, r.into > 0.05 ? 'more than is needed: the rest is stored' : r.spare > 0.05 ? 'more than is needed, and nowhere to put it' : r.fuel > 0.05 ? 'not enough: fuel is burned to fill the gap' : 'sun, wind and the store are enough', 220, 272, r.fuel > 0.05 ? RUST : TEAL, 'center', 13, '850');
  },
  b(g, p, t) {
    const d = gridDay(p), top = Math.max(18, Math.ceil((p.solar + p.wind) / 6) * 6), [X, Y] = axes(g, [46, 40, 372, 200], [0, 4, 8, 12, 16, 20, 24], ticks(Math.min(top, 48)), 'hour of the day', 'power (GW)'), { h } = hourAt(t);
    const band = (lo, hi, c) => shape2(g, [...d.rows.map(r => [X(r.h), Y(lo(r))]), ...d.rows.slice().reverse().map(r => [X(r.h), Y(hi(r))])], c);
    const cut = (r, v) => Math.min(v, r.need);
    band(() => 0, r => cut(r, r.wind), '#a9b8cc'); band(r => cut(r, r.wind), r => cut(r, r.wind + r.sun), '#f6cf62'); band(r => cut(r, r.wind + r.sun), r => cut(r, r.wind + r.sun + r.from), '#7cc0ea'); band(r => cut(r, r.wind + r.sun + r.from), r => r.need, '#a58476');
    if (d.spare + p.store > 0) path(g, d.rows.filter(r => r.sun + r.wind > r.need).map(r => [X(r.h), Y(r.sun + r.wind)]), SUN, 2.5, [5, 4]);
    path(g, d.rows.map(r => [X(r.h), Y(r.need)]), INK, 3); line(g, X(h), Y(0), X(h), 40, ORANGE, 2);
    [['wind', '#a9b8cc'], ['sun', '#f6cf62'], ['store', '#7cc0ea'], ['fuel', '#a58476']].forEach(([n, c], i) => { rect(g, 180 + i * 60, 10, 12, 12, c, 3); say(g, n, 196 + i * 60, 17, INK, 'left', 12, '800'); });
  },
  msg: () => 'Sun and wind come when they like. Storage moves energy from noon to the evening.'
});

// ---------- X15: waves on springs ----------
export const lambda = p => p.speed / p.freq;   // m
export const slinky = twoPanels('slinky', {
  chips: p => [[`Wavelength ${fmt(lambda(p))} m`, `λ = ${fmt(lambda(p))} m`, C2], [`Frequency ${fmt(p.freq)} Hz`, `f = ${fmt(p.freq)} Hz`, C1], [`Speed ${fmt(p.speed)} m/s`, `v = ${fmt(p.speed)} m/s`, C4]],
  a(g, p, t) {
    const L = lambda(p), X = x => 22 + x * 66, w = 2 * Math.PI * p.freq * t * 0.25, n = 72, ph = x => 2 * Math.PI * x / L - w, A = 4 + p.amp * 3, D = Math.min(L * 0.13, 0.05 + p.amp * 0.016), mk = 27;
    say(g, 'transverse: each coil moves across', 16, 20, INK, 'left', 13.5, '850'); say(g, 'longitudinal: each coil moves along', 16, 164, INK, 'left', 13.5, '850');
    line(g, X(0), 88, X(6), 88, '#c8d4e6', 1.5);
    for (let i = 0; i <= n; i++) { const x = i * 6 / n, y = 88 - A * Math.sin(ph(x)), on = i === mk; g.lineWidth = on ? 4 : 2; g.strokeStyle = on ? RED : SLATE; g.beginPath(); g.ellipse(X(x), y, 3.2, 10, 0.2, 0, 7); g.stroke(); }
    for (let i = 0; i <= n; i++) { const x = i * 6 / n, s = D * Math.sin(ph(x)), on = i === mk; g.lineWidth = on ? 4 : 2; g.strokeStyle = on ? RED : SLATE; g.beginPath(); g.ellipse(X(x + s), 212, 3.2, 21, 0.1, 0, 7); g.stroke(); }
    const xm = X(mk * 6 / n); arrow(g, xm + 16, 88, xm + 16, 88 - 30, RED, 2.5); arrow(g, xm + 16, 88, xm + 16, 88 + 30, RED, 2.5); arrow(g, xm, 246, xm - 26, 246, RED, 2.5); arrow(g, xm, 246, xm + 26, 246, RED, 2.5);
    // compressions: where the coils bunch up
    for (let k = -1; k < 14; k++) { const x = (k + 0.5) * L + w * L / (2 * Math.PI) % L; if (x > 0.2 && x < 5.8 && L > 0.6) say(g, 'C', X(x), 180, TEAL, 'center', 13, '900'); }
    arrow(g, 330, 276, 420, 276, BLUE, 3); say(g, 'the wave and its energy go this way', 320, 276, BLUE, 'right', 12.5, '850'); 
  },
  b(g, p, t) {
    const L = lambda(p), w = 2 * Math.PI * p.freq * t * 0.25, [X, Y] = axes(g, [50, 44, 366, 196], [0, 1, 2, 3, 4, 5, 6], [-10, -5, 0, 5, 10], 'distance along the spring (m)', 'displacement (cm)');
    path(g, Array.from({ length: 241 }, (_, i) => [X(i / 40), Y(p.amp * Math.sin(2 * Math.PI * i / 40 / L - w))]), BLUE, 3.5);
    let c = L * (0.25 + (w / (2 * Math.PI)) % 1); while (c - L > 0.05) c -= L; const y = Y(p.amp) - 11;
    if (c + L <= 6) { line(g, X(c), y, X(c + L), y, ORANGE, 3); for (const x of [c, c + L]) line(g, X(x), y - 5, X(x), y + 5, ORANGE, 3); if (L > 0.9) say(g, `λ = ${fmt(L)} m`, clamp(X(c + L / 2), 92, 370), y - 13, RUST, 'center', 13.5, '900'); }
    say(g, `v = f × λ:  ${fmt(p.speed)} = ${fmt(p.freq)} × ${fmt(L)}`, 416, 20, INK, 'right', 13.5, '900');
  },
  msg: () => 'The spring sets the speed. More waves each second have to be shorter.'
});

// ---------- X16: the electromagnetic spectrum ----------
const size = m => m >= 1000 ? `${fmt(m / 1000)} km` : m >= 1 ? `${fmt(m)} m` : m >= 0.01 ? `${fmt(m * 100)} cm` : m >= 1e-3 ? `${fmt(m * 1000)} mm` : m >= 1e-6 ? `${fmt(m * 1e6)} μm` : m >= 1e-9 ? `${fmt(m * 1e9)} nm` : `${fmt(m * 1e12)} pm`;
const LIKE = [[1000, 'a town'], [100, 'a sports ground'], [10, 'a house'], [1, 'a person'], [0.1, 'a hand'], [0.01, 'a fingernail'], [1e-3, 'a grain of sand'], [1e-4, 'a hair’s width'], [1e-5, 'a cell'], [1e-6, 'a germ'], [3e-7, 'a small germ'], [1e-8, 'a virus'], [1e-9, 'a few atoms'], [1e-10, 'an atom'], [0, 'less than an atom']];
export const sizeLike = m => LIKE.find(([k]) => m >= k)[1];
const HUE = ['#8a5a44', '#c2703a', '#c0455a', '#3f9f5a', '#7a5fc0', '#3f6deb', '#263c5f'];
export const waveSize = p => size(waveOf(p));
export const spectrum = twoPanels('spectrum', {
  chips: p => [[REGIONS[regionOf(p.lf)].name, REGIONS[regionOf(p.lf)].name, C1], [`Wavelength ${size(waveOf(p))}`, size(waveOf(p)), C2], [`Time to reach us ${fmt(lightTime(p))} s`, `${fmt(lightTime(p))} s to reach us`, C4]],
  a(g, p, t) {
    const i = regionOf(p.lf), c = HUE[i], s = play(t, 5, 2), n = 1.6 + (p.lf - 5) * 1.7, x0 = 74, x1 = 366, to = x0 + (x1 - x0) * s.q;
    rect(g, 0, 0, 440, 150, tone('#e9edf6', '#0b1424')); circ(g, 34, 74, 30, '#ffd34d', '#e0a42e'); circ(g, 402, 74, 17, '#5fa8e0', '#3d7a52'); say(g, 'Sun', 34, 118, INK, 'center', 13, '850'); say(g, 'Earth', 402, 104, INK, 'center', 13, '850');
    path(g, Array.from({ length: 281 }, (_, k) => { const x = x0 + (to - x0) * k / 280; return [x, 74 - 20 * Math.sin((to - x) / (x1 - x0) * n * 2 * Math.PI)]; }), c, 3); if (s.q < 0.99) circ(g, to, 74, 6, c, '#ffffff');
    say(g, `${fmt(p.dist)} million km of empty space`, 220, 24, SOFT, 'center', 13, '800'); say(g, `after ${fmt(lightTime(p) * s.q, 0)} s`, 220, 128, INK, 'center', 15, '900');
    say(g, REGIONS[i].name, 18, 176, c, 'left', 20, '900'); say(g, `wavelength about ${size(waveOf(p))}, like ${sizeLike(waveOf(p))}`, 18, 200, INK, 'left', 13.5, '800');
    say(g, 'used for', 18, 226, TEAL, 'left', 12.5, '850'); REGIONS[i].use.forEach((u, k) => say(g, u, 92, 226 + 18 * k, INK, 'left', 13, '750')); say(g, 'harm', 18, 270, RUST, 'left', 12.5, '850'); say(g, REGIONS[i].harm, 92, 270, INK, 'left', 13, '750');
  },
  b(g, p) {
    const y0 = 44, h = 212, Y = lf => y0 + h * (1 - (lf - 5) / 15); let from = 5; say(g, 'frequency (Hz)', 18, 24, INK, 'left', 13, '850'); say(g, 'wavelength', 422, 24, INK, 'right', 13, '850');
    REGIONS.forEach((r, i) => { const to = Math.min(20, r.to), a = Y(to), b = Y(from); if (i === 3) { const G = g.createLinearGradient(0, b, 0, a); ['#d63a2f', '#f2c230', '#3f9f5a', '#3f6deb', '#7a3fb0'].forEach((k, j) => G.addColorStop(j / 4, k)); g.fillStyle = G; g.fillRect(96, a - 2, 92, b - a + 4); } else rect(g, 96, a, 92, b - a - 1, HUE[i]);
      const yy = (a + b) / 2 + [0, 0, 7, 3, -5, 0, 0][i]; say(g, r.name, 198, yy, i === regionOf(p.lf) ? HUE[i] : INK, 'left', 13, i === regionOf(p.lf) ? '900' : '750'); from = to; });
    for (const lf of [6, 9, 12, 15, 18]) { line(g, 88, Y(lf), 96, Y(lf), GROUND, 2); say(g, `10${{ 6: '⁶', 9: '⁹', 12: '¹²', 15: '¹⁵', 18: '¹⁸' }[lf]}`, 82, Y(lf), SOFT, 'right', 13, '800'); say(g, size(3e8 / 10 ** lf), 422, Y(lf), SOFT, 'right', 12.5, '750'); }
    shape2(g, [[96, Y(p.lf)], [84, Y(p.lf) - 8], [84, Y(p.lf) + 8]], ORANGE); line(g, 96, Y(p.lf), 188, Y(p.lf), '#ffffff', 3); line(g, 96, Y(p.lf), 188, Y(p.lf), ORANGE, 1.5);
    say(g, 'In empty space all of them travel at 300 000 km/s.', 220, 280, INK, 'center', 13, '850');
  },
  msg: () => 'One family of waves with one speed in space. Only the frequency and the wavelength differ.'
});
