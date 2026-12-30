// Chemistry, batch 6 (X1, X5, X6, X7, X10, X11, X12, X14): a gas that spreads, water in crystals, soap in hard water, a
// waterworks, giant structures, metals in water and acid, hydrogen from coke and steam, and the gas laws. The numbers are
// those of src/app/engine/chem6.js.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';
import { say, C1, C2, C3, C4, BLUE, ORANGE, TEAL, SLATE, PURPLE } from './kit.js';
import { SPREADERS, spreaderOf, howFar, spreadCm, flies, hydrateOf, driven, waterG, leftG, waterOf, TREATS, hardness, wasted, foam, STAGES, solidsAt, smellAt, germsAt, freeChlorine, isSafe, solidOf, holds, FIZZ, LIQUIDS, fizzer, fizzRate, tooWild, gasMl, WASHES, hydrogenT, co2T, mixOfGas, kelvinOf, gasCm3 } from '../app/engine/chem6.js';
import { play } from './scenes9.js';
import { sub } from '../app/engine/lewis.js';

const GREEN = '#0b6b52', RUST = '#b23a4c', GLASS = '#5d7699', frac = v => v - Math.floor(v), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), cap1 = s => s[0].toUpperCase() + s.slice(1);
const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900');
const rnd = (i, k) => frac(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453), bounce = v => { const u = frac(v); return u < 0.5 ? 2 * u : 2 - 2 * u; };
const mix = (a, b, k) => '#' + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - k) + parseInt(b.slice(i, i + 2), 16) * k).toString(16).padStart(2, '0')).join('');
const tip = (g, x, y, dx, dy, c) => { const L = Math.hypot(dx, dy) || 1, u = dx / L, v = dy / L; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 11 * u - 6 * v, y - 11 * v + 6 * u); g.lineTo(x - 11 * u + 6 * v, y - 11 * v - 6 * u); g.closePath(); g.fillStyle = c; g.fill(); };
const go = (g, x, y, a, b, c, w = 3) => { line(g, x, y, a - (a - x) * 0.06, b - (b - y) * 0.06, c, w); tip(g, a, b, a - x, b - y, c); };
const flame = (g, x, y, h, t) => { const w = h * 0.3, lick = (k, c) => { const H = h * k * (1 + 0.05 * Math.sin(t * 9 + x + k * 3)), W = w * k, d = 2 * Math.sin(t * 6 + x); g.beginPath(); g.moveTo(x + d, y - H); g.bezierCurveTo(x + W * 0.4, y - H * 0.7, x + W * 1.25, y - H * 0.45, x + W * 0.95, y - H * 0.2); g.quadraticCurveTo(x + W * 0.7, y, x, y); g.quadraticCurveTo(x - W * 0.7, y, x - W * 0.95, y - H * 0.2); g.bezierCurveTo(x - W * 1.25, y - H * 0.45, x - W * 0.3, y - H * 0.6, x + d, y - H); g.closePath(); g.fillStyle = c; g.fill(); }; lick(1, '#ef8a2c'); lick(0.68, '#ffbf4d'); lick(0.36, '#ffeeb5'); };
const mins = v => `${fmt(v)} ${v === 1 ? 'minute' : 'minutes'}`;

// ---------- X1: a gas spreads ----------
const JAR = 60;   // cm
export const spread = twoPanels('spread', {
  chips: p => { const s = spreaderOf(p); return [[`${cap1(s.name)}, relative mass ${s.m}`, `${sub(s.f)}, ${s.m}`, C1], [`${mins(p.time)} at ${fmt(p.temp)} °C`, `${fmt(p.time)} min, ${fmt(p.temp)} °C`, C3], [`Has spread ${fmt(spreadCm(p), 1)} cm`, `${fmt(spreadCm(p), 1)} cm`, C4]]; },
  a(g, p, t) {
    head(g, 'A JAR FULL OF STILL AIR'); const s = spreaderOf(p), far = spreadCm(p), Y = v => 272 - 226 * v / JAR, x0 = 64, x1 = 204;
    rect(g, x0, 46, x1 - x0, 228, '#f3f8ff', 6); path(g, [[x0, 40], [x0, 274], [x1, 274], [x1, 40]], GLASS, 4);
    for (const v of [0, 20, 40, 60]) { line(g, x0 - 8, Y(v), x0, Y(v), GLASS, 2); say(g, `${v}`, x0 - 12, Y(v), muted, 'right', 12, '800'); } say(g, 'cm', x0 - 12, 34, muted, 'right', 12, '800');
    for (let i = 0; i < 60; i++) circ(g, x0 + 8 + (x1 - x0 - 16) * bounce(rnd(i, 1) + t * 0.05 * (0.5 + rnd(i, 4))), 52 + 214 * bounce(rnd(i, 2) + t * 0.04 * (0.5 + rnd(i, 5))), 3, '#c9d8ec');
    for (let i = 0; i < 54; i++) { const u = (i + 0.5) / 54, z = Math.sqrt(2) * erfinv(u), h = Math.min(JAR - 1.5, z * far + 1), x = x0 + 9 + (x1 - x0 - 18) * bounce(rnd(i, 7) + t * 0.09 * (0.4 + rnd(i, 8))); circ(g, x, Math.min(268, Y(h) + 3 * Math.sin(t * 2 + i)), 5, s.c, '#ffffff'); }
    if (far > 0.5 && far < JAR) { line(g, x0, Y(far), x1 + 14, Y(far), ORANGE, 2.5); say(g, `${fmt(far, 1)} cm`, x1 + 20, Y(far), '#b8501f', 'left', 16, '900'); }
    const yy = far > 0.5 && Y(far) < 150 ? 190 : 60; say(g, far > 0.5 ? 'Two in three particles' : 'All the gas lies', 226, yy, ink, 'left', 13, '800'); say(g, far > 0.5 ? 'are below the line.' : 'at the bottom.', 226, yy + 18, ink, 'left', 13, '800'); say(g, `They fly at ${fmt(flies(p), 0)} m/s,`, 226, yy + 46, muted, 'left', 13, '800'); say(g, 'but bump into the air', 226, yy + 64, muted, 'left', 13, '800'); say(g, 'at every step.', 226, yy + 82, muted, 'left', 13, '800');
  },
  b(g, p) {
    head(g, 'HOW FAR IT HAS COME'); const s0 = spreaderOf(p), ys = ticks(howFar(SPREADERS[0], p.temp, 30)), [X, Y] = axes(g, [58, 58, 296, 188], [0, 5, 10, 15, 20, 25, 30], ys, 'time (min)', 'distance (cm)');
    for (const s of SPREADERS) { const on = s === s0; curve(g, m => howFar(s, p.temp, m), X, Y, 0, 30, on ? s.c : '#b9c6da', on ? 4.5 : 2); const y = Y(howFar(s, p.temp, 30)); say(g, sub(s.f), 362, y + (s.m === 17 ? -3 : s.m === 44 ? 3 : 0), on ? ink : muted, 'left', 14, on ? '900' : '750'); }
    circ(g, X(p.time), Y(spreadCm(p)), 7, '#fff'); circ(g, X(p.time), Y(spreadCm(p)), 5, ORANGE);
  },
  msg: () => 'Light particles are faster, so a light gas spreads faster. For twice the distance it needs four times as long.'
});
// The inverse of the error function (Winitzki), good to a few parts in a thousand: it places the particles as diffusion does.
function erfinv(x) { const a = 0.147, l = Math.log(1 - x * x), b = 2 / (Math.PI * a) + l / 2; return Math.sqrt(Math.sqrt(b * b - l / a) - b); }

// ---------- X5: water in crystals ----------
const withWater = h => `${sub(h.f)}·${h.n}H₂O`;
export const hydrate = twoPanels('hydrate', {
  chips: p => { const h = hydrateOf(p), k = driven(p); return [[`${fmt(p.mass)} g of ${h.name}`, `${fmt(p.mass)} g, ${withWater(h)}`, C1], [`Heated for ${mins(p.time)}`, `${fmt(p.time)} min`, C2], [`${fmt(leftG(p), 2)} g left${k === 1 ? ', and it stays so' : ''}`, `${fmt(leftG(p), 2)} g left`, C4]]; },
  a(g, p, t) {
    const h = hydrateOf(p), k = driven(p), c = mix(h.from, h.to, k), x = 130; head(g, 'IN THE DISH');
    line(g, 66, 206, 194, 206, SLATE, 4); line(g, 78, 206, 60, 280, SLATE, 4); line(g, 182, 206, 200, 280, SLATE, 4); line(g, 40, 282, 220, 282, SLATE, 3); if (p.time > 0) { flame(g, x, 280, 56, t); } else { rect(g, x - 9, 254, 18, 26, '#a9b8cc', 3); }
    const n = Math.round(10 + 3 * p.mass); for (let i = 0; i < n; i++) { const r = 9 * (1 - 0.35 * k), xx = x - 52 + 104 * rnd(i, 1), yy = 192 - rnd(i, 2) * Math.min(48, 12 + 4 * p.mass) * (1 - Math.abs(xx - x) / 80); path(g, [[xx, yy - r], [xx + r * 0.8, yy], [xx, yy + r], [xx - r * 0.8, yy], [xx, yy - r]], '#7d8ea8', 1); g.fillStyle = c; g.fill(); }
    path(g, [[62, 168], [78, 202], [182, 202], [198, 168]], '#7d8ea8', 5);
    if (k > 0 && k < 1) for (let i = 0; i < 7; i++) { const u = frac(t * 0.35 + i / 7), xx = x - 36 + 12 * i + 6 * Math.sin(t * 2 + i); g.globalAlpha = 0.75 * (1 - u); circ(g, xx, 146 - 92 * u, 6 + 5 * u, '#cfe0f1', '#9fb6d3'); g.globalAlpha = 1; }
    say(g, k > 0 && k < 1 ? 'steam: water leaves' : k ? 'no more steam' : 'cold', x, 40, k > 0 && k < 1 ? '#1f5fa8' : muted, 'center', 13, '850');
    say(g, h.look[0], 236, 60, ink, 'left', 14, '900'); say(g, withWater(h), 236, 80, muted, 'left', 14, '800'); go(g, 252, 96, 252, 122, SLATE); say(g, h.look[1], 236, 138, ink, 'left', 14, '900'); say(g, h.n === 2 ? 'CaSO₄·½H₂O' : sub(h.f), 236, 158, muted, 'left', 14, '800'); say(g, h.after, 236, 178, muted, 'left', 12.5, '800');
    say(g, `${fmt(leftG(p), 2)} g left`, 236, 222, GREEN, 'left', 17, '900'); say(g, `${fmt(waterG(p), 2)} g of water gone`, 236, 246, '#1f5fa8', 'left', 13.5, '900');
  },
  b(g, p) {
    const h = hydrateOf(p); head(g, 'THE MASS WHILE YOU HEAT'); const f = m => leftG({ ...p, time: m }), end = f(10), [X, Y] = axes(g, [58, 58, 356, 188], [0, 2, 4, 6, 8, 10], [0, 2, 4, 6, 8, 10], 'time (min)', 'mass (g)');
    curve(g, f, X, Y, 0, 10, '#b9c6da', 3); curve(g, f, X, Y, 0, p.time, BLUE, 5); line(g, X(0), Y(p.mass), X(10), Y(p.mass), '#c9a98c', 1.5); circ(g, X(p.time), Y(leftG(p)), 7, '#fff'); circ(g, X(p.time), Y(leftG(p)), 5, ORANGE);
    const ye = Math.min(Y(end) + 18, 234); say(g, `${fmt(end, 2)} g stay`, X(10) - 4, ye, GREEN, 'right', 14, '900'); say(g, `water: ${fmt(100 * h.water, 0)}% of the crystals`, X(10) - 4, Y(p.mass) - 14 < 66 ? Y(p.mass) + 16 : Y(p.mass) - 14, '#1f5fa8', 'right', 13.5, '900');
  },
  msg: p => driven(p) === 1 ? 'The mass doesn’t fall any more: all of this water has gone. Drops of water would bring the colour back.' : 'Heat drives the water out of the crystals, always the same part of their mass.'
});

// ---------- X6: soap in hard water ----------
export const soap = twoPanels('soap', {
  chips: p => [[`${cap1(waterOf(p).name)}, ${TREATS[Math.round(p.treat)]}`, waterOf(p).name, C1], [`Hardness ${fmt(hardness(p))} mg/L`, `${fmt(hardness(p))} mg/L`, C3], [`${fmt(p.drops)} drops: ${fmt(foam(p), 1)} cm of foam`, `${fmt(foam(p), 1)} cm foam`, C4]],
  a(g, p, t) {
    head(g, 'SHAKE WELL'); const F = foam(p), w = wasted(p), scum = Math.min(p.drops, w), x0 = 78, x1 = 178, top = 164, u = frac(t * 0.7);
    rect(g, x0 + 2, top, x1 - x0 - 4, 108, scum > 0.5 ? '#dfe8ef' : '#e3f1fc', 4); const fh = F * 14; if (fh > 0) { rect(g, x0 + 2, top - fh, x1 - x0 - 4, fh, '#f4faff', 2); for (let i = 0; i < Math.round(F * 9); i++) circ(g, x0 + 9 + rnd(i, 1) * (x1 - x0 - 18), top - 4 - rnd(i, 2) * Math.max(0, fh - 8), 4 + 3 * rnd(i, 3), '#ffffff', '#a9c3e4'); }
    for (let i = 0; i < Math.round(scum * 3); i++) { const xx = x0 + 10 + rnd(i, 4) * (x1 - x0 - 20), yy = top + 5 + rnd(i, 5) * 26 + 2 * Math.sin(t + i); rect(g, xx - 5, yy - 2, 10, 5, '#aeb4ad', 2); }
    path(g, [[x0, 40], [x0, 270], [x0 + 6, 276], [x1 - 6, 276], [x1, 270], [x1, 40]], GLASS, 4);
    if (p.drops > 0) { rect(g, 122, 24, 12, 22, '#f2b9a0', 4); circ(g, 128, 54 + 34 * u, 4, '#d9a441'); }
    if (F > 0) { line(g, x1 + 10, top - fh, x1 + 10, top, ORANGE, 2.5); line(g, x1 + 5, top - fh, x1 + 15, top - fh, ORANGE, 2.5); line(g, x1 + 5, top, x1 + 15, top, ORANGE, 2.5); }
    say(g, F > 0 ? `${fmt(F, 1)} cm of foam` : p.drops > 0 ? 'no foam yet' : 'no soap yet', x1 + 22, top - Math.max(12, fh / 2), F > 0 ? '#b8501f' : muted, 'left', 16, '900');
    say(g, scum > 0.5 ? 'grey flakes of scum' : 'the water is clear', x1 + 22, top + 30, scum > 0.5 ? '#5e655c' : muted, 'left', 13.5, '850'); say(g, w >= 1 ? `The first ${fmt(w)} drops` : 'Every drop of soap', x1 + 22, top + 62, ink, 'left', 13, '800'); say(g, w >= 1 ? 'only make scum.' : 'can make foam.', x1 + 22, top + 80, ink, 'left', 13, '800');
  },
  b(g, p) {
    head(g, 'FOAM AGAINST SOAP'); const H = hardness(p), f = d => foam({ ...p, drops: d }), [X, Y] = axes(g, [50, 56, 370, 120], [0, 5, 10, 15, 20, 25, 30], [0, 2, 4, 6, 8], 'drops of soap', 'foam (cm)');
    curve(g, d => foam({ ...p, treat: 3, drops: d }), X, Y, 0, 30, '#b9c6da', 2, [5, 5]); path(g, [[X(0), Y(0)], [X(wasted(p)), Y(0)], [X(Math.min(30, wasted(p) + 16)), Y(f(Math.min(30, wasted(p) + 16)))], [X(30), Y(f(30))]], TEAL, 4.5); circ(g, X(p.drops), Y(foam(p)), 7, '#fff'); circ(g, X(p.drops), Y(foam(p)), 5, ORANGE);
    const n = Math.round(H / 20), used = Math.min(n, Math.round(p.drops)); say(g, n ? 'Calcium and magnesium ions left:' : 'No calcium, no magnesium ions', 20, 226, ink, 'left', 13, '850'); if (n) say(g, `${n - used} of ${n}`, 420, 226, RUST, 'right', 14, '900');
    for (let i = 0; i < n; i++) { const x = 28 + (i % 20) * 20.4, y = 252; circ(g, x, y, 8.5, i < used ? '#d3d8d0' : '#f0a07a', '#ffffff'); if (i < used) { line(g, x - 4, y - 4, x + 4, y + 4, '#7b8278', 2); line(g, x - 4, y + 4, x + 4, y - 4, '#7b8278', 2); } }
    if (n) say(g, 'one drop of soap catches one of them', 20, 280, muted, 'left', 12.5, '800');
  },
  msg: p => hardness(p) > 30 ? 'Calcium and magnesium catch the soap first and make scum. Only then does it foam.' : 'Soft water: there is nothing in it that could catch the soap.'
});

// ---------- X7: a waterworks ----------
const big0 = n => n >= 1000 ? fmt(Math.round(n / 100) * 100).replace(/(\d)(\d{3})$/, '$1,$2') : fmt(n, n < 10 && n > 0 ? 1 : 0);
export const works = twoPanels('works', {
  chips: p => [[cap1(STAGES[Math.round(p.stage)].name), STAGES[Math.round(p.stage)].name, C1], [`${fmt(solidsAt(p))} mg of dirt in a litre`, `${fmt(solidsAt(p))} mg/L`, C3], [germsAt(p) ? `${big0(germsAt(p))} germs in 100 mL` : 'No germs in 100 mL', germsAt(p) ? `${big0(germsAt(p))} germs` : 'no germs', germsAt(p) ? C2 : C4]],
  a(g, p, t) {
    head(g, 'THROUGH THE WATERWORKS'); const k = Math.round(p.stage), names = [['river'], ['alum,', 'settling'], ['sand'], ['carbon'], ['chlorine']], S = i => solidsAt({ ...p, stage: i }), tint = i => mix('#d8ecfb', '#a5824f', clamp(Math.sqrt(S(i) / 500)));
    for (let i = 0; i < 5; i++) {
      const x = 14 + i * 84, on = i <= k; g.globalAlpha = on ? 1 : 0.35; rect(g, x, 58, 72, 76, tint(i), 6);
      if (i === 1) { rect(g, x, 118, 72, 16, '#8a6a3c', 6); for (let j = 0; j < 6; j++) circ(g, x + 9 + j * 11, 72 + 44 * frac(t * 0.15 + rnd(j, 3)), 4.5, '#b79a68'); }
      if (i === 2) { rect(g, x, 92, 72, 26, '#e2c98f', 2); for (let j = 0; j < 26; j++) circ(g, x + 5 + 62 * rnd(j, 1), 95 + 20 * rnd(j, 2), 1.6, '#b08d4a'); rect(g, x, 116, 72, 18, '#b9b2a4', 6); }
      if (i === 3) { rect(g, x, 90, 72, 34, '#3a3f4a', 3); for (let j = 0; j < 16; j++) circ(g, x + 6 + 60 * rnd(j, 4), 94 + 26 * rnd(j, 5), 2.4, '#6a7180'); }
      if (i === 4) for (let j = 0; j < Math.round(p.dose * 4); j++) circ(g, x + 8 + 56 * bounce(rnd(j, 6) + t * 0.05), 66 + 60 * bounce(rnd(j, 7) + t * 0.04), 4.5, '#8fcf5a', '#ffffff');
      g.strokeStyle = i === k ? ORANGE : GLASS; g.lineWidth = i === k ? 4 : 2; g.strokeRect(x, 58, 72, 76); names[i].forEach((s, j) => say(g, s, x + 36, 148 + 15 * j, i === k ? ink : muted, 'center', 12.5, i === k ? '900' : '750')); g.globalAlpha = 1;
      if (i < 4) tip(g, x + 83, 96, 1, 0, SLATE);
    }
    const x = 70; rect(g, x - 34, 194, 68, 80, tint(k), 5); path(g, [[x - 38, 186], [x - 34, 276], [x + 34, 276], [x + 38, 186]], GLASS, 4); const n = Math.round(clamp(S(k) / 8, 0, 34)); for (let i = 0; i < n; i++) circ(g, x - 28 + 56 * rnd(i, 1), 200 + 70 * bounce(rnd(i, 2) + t * 0.02), 2.2, '#6d5330');
    say(g, 'a glass of it', x + 52, 200, muted, 'left', 13, '800'); say(g, k === 0 ? 'brown and smelly' : k === 1 ? 'nearly clear, but full of germs' : k === 2 ? 'clear, but it still smells' : k === 3 ? 'clear and fresh, but not safe' : isSafe(p) ? 'clear, and safe to drink' : germsAt(p) ? 'too little chlorine: still germs' : 'no germs, but nothing guards it', x + 52, 224, ink, 'left', 14.5, '900'); say(g, isSafe(p) ? 'and a little chlorine guards it in the pipes' : k === 4 && p.mud > 300 ? 'The dirt has used some of the chlorine.' : '', x + 52, 248, muted, 'left', 12.5, '800');
  },
  b(g, p) {
    head(g, 'WHAT IS LEFT IN IT'); const G = germsAt(p), rows = [['dirt', `${fmt(solidsAt(p))} mg/L`, solidsAt(p) / 500, '#a5824f', 'less than 5', solidsAt(p) < 5], ['smell and taste', `${fmt(smellAt(p), 0)}%`, smellAt(p) / 100, PURPLE, 'little', smellAt(p) < 20], ['germs in 100 mL', big0(G), G ? (Math.log10(G) + 0.3) / 5 : 0, RUST, 'none', G === 0], ['chlorine left', `${fmt(freeChlorine(p), 2)} mg/L`, freeChlorine(p) / 3, '#6ba83a', 'at least 0.2', freeChlorine(p) >= 0.2]];
    rows.forEach(([n, v, f, c, goal, ok], i) => { const y = 50 + i * 60; say(g, n, 20, y, ink, 'left', 14, '900'); say(g, v, 300, y, ink, 'right', 14, '900'); rect(g, 20, y + 13, 280, 15, '#e6edf8', 5); if (f > 0) rect(g, 20, y + 13, Math.max(4, 280 * clamp(f)), 15, c, 5); circ(g, 326, y + 12, 10, ok ? '#cdeedd' : '#f6d3d3', ok ? GREEN : RUST); say(g, ok ? '✓' : '×', 326, y + 12, ok ? GREEN : RUST, 'center', 13, '900'); say(g, goal, 344, y + 12, muted, 'left', 12.5, '800'); });
    say(g, isSafe(p) ? 'Fit to drink' : 'Not fit to drink yet', 220, 284, isSafe(p) ? GREEN : RUST, 'center', 15, '900');
  },
  msg: p => ['The river brings mud, smells and germs.', 'Alum makes the fine mud clump together, and it sinks.', 'The sand holds back what hasn’t sunk, and most of the germs.', 'Carbon holds the substances that smell and taste.', 'Chlorine kills the germs, and a little of it must be left over.'][Math.round(p.stage)]
});

// ---------- X10: giant structures ----------
// Atoms in space, [x, y, z, kind], and the bonds between them, for each solid. One bond of diamond is √3/4 of the cube.
const NET = (() => {
  const near = (A, d, ok = () => true) => { const B = []; for (let i = 0; i < A.length; i++) for (let j = i + 1; j < A.length; j++) if (ok(A[i], A[j]) && Math.hypot(A[i][0] - A[j][0], A[i][1] - A[j][1], A[i][2] - A[j][2]) < d) B.push([i, j]); return B; };
  const dia = s => { const A = []; for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) for (let k = 0; k < 2; k++) for (const [a, b, c] of [[0, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5], [0.25, 0.25, 0.25], [0.75, 0.75, 0.25], [0.75, 0.25, 0.75], [0.25, 0.75, 0.75]]) { const q = [i + a - 0.875, j + b - 0.875, k + c - 0.875]; if (Math.hypot(...q) < 0.98) A.push([...q.map(v => v * s), 0]); } return A; };
  const D = dia(104), DB = near(D, 104 * 0.45), used = A => B => A.map((_, i) => B.some(b => b.includes(i)));
  const S = dia(108), SB = near(S, 108 * 0.45), O = SB.map(([i, j]) => [...[0, 1, 2].map(k => (S[i][k] + S[j][k]) / 2), 1]), SI = [...S, ...O], SIB = SB.flatMap(([i, j], n) => [[i, S.length + n], [S.length + n, j]]);
  const G = []; for (const [n, y] of [[0, -74], [1, 0], [2, 74]]) for (let i = -4; i <= 4; i++) for (let j = -4; j <= 4; j++) for (const q of [0, 1]) { const a = 36, x = a * Math.sqrt(3) * (i + j / 2) + (n % 2 ? a * Math.sqrt(3) / 2 : 0), z = a * (1.5 * j + q) + (n % 2 ? a / 2 : 0) - a / 2; if (Math.hypot(x, z) < 104) G.push([x, y, z, 2 + n]); }
  const GB = near(G, 39, (a, b) => a[1] === b[1]);
  const I = [], IB = []; for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) for (let k = -1; k <= 1; k++) { const s = (i + j + k) % 2 ? 1 : -1, c = [i * 66, j * 62, k * 66]; IB.push([I.length, I.length + 1]); I.push([c[0] - 13 * s, c[1] - 10, c[2] - 8, 5], [c[0] + 13 * s, c[1] + 10, c[2] + 8, 5]); }
  const clean = (A, B) => { const keep = used(A)(B), at = []; let n = 0; keep.forEach((k, i) => { at[i] = k ? n++ : -1; }); return [A.filter((_, i) => keep[i]), B.map(b => b.map(i => at[i]))]; };
  return [clean(D, DB), clean(G, GB), clean(SI, SIB), [I, IB]];
})();
const ATOM = ['#4a5a75', '#d1495b', '#4a5a75', '#6a7d9c', '#4a5a75', '#7a4fa8'];
export const giants = twoPanels('giants', {
  chips: p => { const s = solidOf(p); return [[`${cap1(s.name)}: ${s.what}`, s.name, C1], [`At ${fmt(p.temp)} °C, without air`, `${fmt(p.temp)} °C`, C2], [holds(p) ? 'It holds' : `It ${s.end}`, holds(p) ? 'holds' : s.end, holds(p) ? C4 : C2]]; },
  a(g, p, t) {
    const s = solidOf(p), k = Math.round(p.solid), [A, B] = NET[k], ok = holds(p), th = (p.turn + 6 * t) * Math.PI / 180, ph = 0.32, cx = 220, cy = 158, shake = 5 * Math.sqrt(p.temp / 4000); head(g, 'INSIDE THE SOLID');
    const P = A.map(([x, y, z, c], n) => {
      const i = k === 3 ? Math.floor(n / 2) : n;
      const f = ok ? 0 : 0.35 + 0.65 * Math.min(1, (p.temp - s.apart) / 600), jx = shake * Math.sin(t * 7 + i * 2.1) + f * 40 * Math.sin(i * 5.3 + t * (0.4 + rnd(i, 1))), jy = shake * Math.cos(t * 6 + i * 1.7) + f * 24 * Math.cos(i * 3.1 + t * (0.4 + rnd(i, 2))), X = x + jx, Z = z + shake * Math.sin(t * 5 + i), a = X * Math.cos(th) + Z * Math.sin(th), b = -X * Math.sin(th) + Z * Math.cos(th), yy = y + jy;
      return [cx + a * 1.12, cy - (yy * Math.cos(ph) - b * Math.sin(ph)) * 1.12, b * Math.cos(ph) + yy * Math.sin(ph), c];
    });
    const parts = [...P.map((q, i) => ({ z: q[2], i })), ...B.map(b => ({ z: (P[b[0]][2] + P[b[1]][2]) / 2 - 2, b }))].sort((a, b) => a.z - b.z);
    for (const q of parts) { const deep = clamp((q.z + 130) / 260); g.globalAlpha = 0.45 + 0.55 * deep; if (q.b) { const [a, b] = q.b.map(i => P[i]); if (ok || k === 3 || Math.hypot(a[0] - b[0], a[1] - b[1]) < 44) line(g, a[0], a[1], b[0], b[1], '#8fa0ba', 2 + 2 * deep); } else { const r = [9, 6.5, 8, 8, 8, 11][P[q.i][3]] * (0.8 + 0.35 * deep); circ(g, P[q.i][0], P[q.i][1], r, ATOM[P[q.i][3]], '#ffffff'); } } g.globalAlpha = 1;
    say(g, k === 2 ? 'dark: silicon   red: oxygen' : k === 3 ? 'pairs of iodine atoms' : 'every ball: a carbon atom', 420, 18, muted, 'right', 12.5, '800'); say(g, ok ? 'balls and sticks: the atoms and their bonds' : k === 3 ? 'liquid: the pairs move past each other' : 'too hot: the atoms leave their places', 220, 286, ok ? muted : RUST, 'center', 12.5, '850');
  },
  b(g, p) {
    const s = solidOf(p); head(g, 'WHAT FOLLOWS FROM IT'); const W = 250, x0 = 20;
    say(g, `Strong bonds of each ${p.solid > 1.5 && p.solid < 2.5 ? 'silicon atom' : 'atom'}: ${s.bonds}`, x0, 50, ink, 'left', 14.5, '900'); circ(g, 330, 50, 9, '#4a5a75'); for (let i = 0; i < s.bonds; i++) { const a = -Math.PI / 2 + i * 2 * Math.PI / s.bonds; line(g, 330 + 9 * Math.cos(a), 50 + 9 * Math.sin(a), 330 + 22 * Math.cos(a), 50 + 22 * Math.sin(a), '#4a5a75', 4); }
    const bar = (y, name, v, max, shown, c) => { say(g, name, x0, y, ink, 'left', 14, '900'); rect(g, x0, y + 13, W, 16, '#e6edf8', 5); rect(g, x0, y + 13, Math.max(5, W * v / max), 16, c, 5); say(g, shown, x0 + W + 12, y + 21, ink, 'left', 14, '900'); };
    bar(98, `It ${s.end} at`, s.apart, 4000, `${fmt(s.apart)} °C`, ORANGE); const xt = x0 + W * p.temp / 4000; line(g, xt, 106, xt, 133, RUST, 3); say(g, 'now', clamp(xt, 34, 256), 143, RUST, 'center', 12.5, '900');
    bar(170, 'Hardness, 1 to 10', s.hard, 10, s.soft || fmt(s.hard), BLUE);
    say(g, 'Carries an electric current:', x0, 232, ink, 'left', 14, '900'); say(g, s.lamp ? 'yes' : 'no', 252, 232, s.lamp ? GREEN : RUST, 'left', 15, '900'); circ(g, 330, 232, 15, s.lamp ? '#ffe07a' : '#e6ebf3', SLATE); if (s.lamp) for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; line(g, 330 + 19 * Math.cos(a), 232 + 19 * Math.sin(a), 330 + 26 * Math.cos(a), 232 + 26 * Math.sin(a), '#e0a52a', 3); }
    say(g, ['No layer can slide: it is hard.', 'The layers slide: it writes and greases.', 'Built like diamond, so nearly as hard.', 'Only the weak forces between pairs break.'][Math.round(p.solid)], 220, 280, muted, 'center', 13, '850');
  },
  msg: p => p.solid < 2.5 ? 'To melt it, millions of strong bonds must break. That is why it stands so much heat.' : 'The bonds inside a pair stay whole. Between the pairs there is little to hold them.'
});

// ---------- X11: metals in water and acid ----------
const SHINE = { K: '#c3c9d6', Na: '#cfd5df', Ca: '#d6d4cc', Mg: '#cdd6e2', Al: '#d9dee6', Zn: '#a9b7c9', Fe: '#8b95a5', Cu: '#c9743c' };
const word = r => r === null ? 'never!' : r >= 3 ? 'very fast' : r >= 1 ? 'fast' : r >= 0.1 ? 'steady' : r > 0 ? 'hardly' : 'nothing';
export const fizz = twoPanels('fizz', {
  chips: p => { const m = fizzer(p); return [[`${cap1(m[1])} in ${LIQUIDS[Math.round(p.liquid)]}`, `${m[0]}, ${LIQUIDS[Math.round(p.liquid)]}`, C1], [`After ${mins(p.time)}`, `${fmt(p.time)} min`, C3], [tooWild(p) ? 'It would explode' : `${fmt(gasMl(p), 0)} mL of hydrogen`, tooWild(p) ? 'explodes' : `${fmt(gasMl(p), 0)} mL`, tooWild(p) ? C2 : C4]]; },
  a(g, p, t) {
    const m = fizzer(p), r = fizzRate(p), k = Math.round(p.liquid), bad = tooWild(p), V = gasMl(p), left = 1 - V / 100; head(g, k === 1 ? 'STEAM OVER HOT METAL' : `IN ${LIQUIDS[k].toUpperCase()}`);
    if (bad) { rect(g, 30, 60, 380, 180, '#fdeeee', 12); say(g, 'Nobody may try this.', 220, 104, RUST, 'center', 21, '900'); say(g, `${cap1(m[1])} and ${LIQUIDS[k]}:`, 220, 142, ink, 'center', 15, '850'); say(g, 'so much hydrogen and heat at once', 220, 166, ink, 'center', 15, '850'); say(g, 'that it explodes.', 220, 190, ink, 'center', 15, '850'); return; }
    if (k === 1) {
      rect(g, 40, 118, 210, 44, '#f3f7fd', 8); g.strokeStyle = GLASS; g.lineWidth = 3; g.strokeRect(40, 118, 210, 44); rect(g, 46, 124, 36, 32, '#dfe9f6', 6); say(g, 'wet wool', 64, 104, muted, 'center', 12.5, '800'); for (let i = 0; i < 4; i++) { const u = frac(t * 0.5 + i / 4); g.globalAlpha = 1 - u; circ(g, 86 + 70 * u, 140 + 6 * Math.sin(t * 3 + i), 5, '#cfe0f1', '#9fb6d3'); g.globalAlpha = 1; }
      rect(g, 160, 134, 60, 20, mix(mix(SHINE[m[0]], '#e2643a', 0.35), '#ffffff', r ? 0.75 * (1 - left) : 0), 4); say(g, m[0], 190, 144, ink, 'center', 13, '900'); flame(g, 64, 206, 34, t); flame(g, 190, 212, 42, t); say(g, 'hot', 190, 230, muted, 'center', 12.5, '800');
    } else {
      rect(g, 62, 126, 156, 146, k ? '#f3f6e6' : '#dff0fc', 6); path(g, [[58, 84], [62, 276], [218, 276], [222, 84]], GLASS, 4); const floats = ['K', 'Na', 'Ca', 'Mg'].includes(m[0]) && r > 0.1, xx = 140 + (r > 5 ? 46 * Math.sin(t * 2.3) : 0), yy = floats ? 128 : 256, s = 20 * Math.max(0.35, Math.sqrt(left)); rect(g, xx - s, yy - s * 0.6, 2 * s, 1.2 * s, SHINE[m[0]], m[0] === 'K' || m[0] === 'Na' ? s * 0.6 : 3); if (m[0] === 'K' && left > 0.02 || m[0] === 'K' && p.time === 0) flame(g, xx, yy - 12, 30, t); say(g, m[1], 140, 62, ink, 'center', 14.5, '900'); go(g, 140, 71, 140, 82, '#9aabc4', 2);
      const n = r > 0 ? Math.round(clamp(4 + 26 * Math.sqrt(r * (0.15 + 0.85 * left) / 8), 2, 30)) : 0; for (let i = 0; i < n; i++) { const u = frac(t * (0.45 + 0.2 * rnd(i, 1)) + rnd(i, 2)), y0 = floats ? 160 : 246; circ(g, xx - 30 + 60 * rnd(i, 3), y0 - (y0 - 124) * u, 3 + 1.5 * rnd(i, 4), '#ffffff', '#8fb4dc'); }
    }
    rect(g, 268, 196, 150, 34, '#ffffff', 4); rect(g, 268, 196, 130 * V / 100, 34, '#dcebfb', 4); g.strokeStyle = GLASS; g.lineWidth = 3; g.strokeRect(268, 196, 150, 34); rect(g, 268 + 130 * V / 100, 194, 9, 38, SLATE, 2); for (const v of [0, 50, 100]) say(g, String(v), 268 + 1.3 * v + 4, 244, muted, 'center', 12, '800'); say(g, 'gas syringe, mL', 340, 264, muted, 'center', 12.5, '800'); say(g, `${fmt(V, 0)} mL`, 340, 100, GREEN, 'center', 22, '900'); say(g, 'of hydrogen', 340, 124, muted, 'center', 13, '800'); say(g, word(r), 340, 160, r ? ink : muted, 'center', 15, '900');
  },
  b(g, p) {
    head(g, 'WHICH METAL REACTS WITH WHAT?'); const n0 = Math.round(p.metal), k0 = Math.round(p.liquid), CX = [190, 280, 376]; LIQUIDS.forEach((s, i) => say(g, s, CX[i], 42, i === k0 ? ink : muted, 'center', 13, i === k0 ? '900' : '800'));
    FIZZ.forEach((m, i) => { const y = 56 + i * 26 + (i > 6 ? 18 : 0), on = i === n0; if (on) rect(g, 12, y, 416, 24, '#e4edff', 6); say(g, m[1], 22, y + 12, ink, 'left', 13.5, on ? '900' : '750'); m[2].forEach((r, j) => { const w = word(r), c = r === null ? RUST : r >= 1 ? '#0b7d5a' : r >= 0.1 ? '#4d7a2a' : muted; if (on && j === k0) { rect(g, CX[j] - 42, y + 1, 84, 22, '#ffe2cc', 6); } say(g, w, CX[j], y + 12, on && j === k0 ? ink : c, 'center', 12.5, r ? '850' : '700'); }); });
    line(g, 14, 247, 426, 247, ORANGE, 2); say(g, 'Metals above the line push hydrogen out.', 220, 288, '#b8501f', 'center', 12.5, '850');
  },
  msg: p => tooWild(p) ? 'The most reactive metals are kept under oil, away from water and acid.' : fizzRate(p) ? `Metal and ${LIQUIDS[Math.round(p.liquid)]} give hydrogen. The higher the metal stands, the faster.` : p.metal > 6.5 ? 'Copper stands below hydrogen. It can’t push it out, not even of an acid.' : 'Cold water is too weak an opponent to get anything from this metal.'
});

// ---------- X12: hydrogen from coke and steam ----------
const GAS = { H2: '#9db2d6', CO: '#4a5a75', CO2: '#b5562a', H2O: '#52a7e6' };
const blob = (g, k, x, y) => { if (k === 'H2') { circ(g, x - 3.5, y, 4.5, '#b7c8e6', '#ffffff'); circ(g, x + 3.5, y, 4.5, '#b7c8e6', '#ffffff'); } else if (k === 'CO') { circ(g, x - 4.5, y, 6, '#4a5a75', '#ffffff'); circ(g, x + 5, y, 6, '#d1495b', '#ffffff'); } else if (k === 'CO2') { circ(g, x - 9, y, 5.5, '#d1495b', '#ffffff'); circ(g, x + 9, y, 5.5, '#d1495b', '#ffffff'); circ(g, x, y, 6, '#4a5a75', '#ffffff'); } else { circ(g, x, y - 2, 6, '#d1495b', '#ffffff'); circ(g, x - 6, y + 4, 4, '#b7c8e6', '#ffffff'); circ(g, x + 6, y + 4, 4, '#b7c8e6', '#ffffff'); } };
export const bosch = twoPanels('bosch', {
  chips: p => [[`${fmt(p.coke)} t of carbon with steam`, `${fmt(p.coke)} t carbon`, C1], [`${fmt(p.shift)}% of the CO reacts again`, `${fmt(p.shift)}% shifted`, C3], [`${fmt(hydrogenT(p), 2)} t of hydrogen, ${fmt(mixOfGas(p)[0], 0)}% pure`, `${fmt(hydrogenT(p), 2)} t H₂`, C4]],
  a(g, p, t) {
    head(g, 'THE WAY OF THE GAS'); const w = Math.round(p.wash), M = mixOfGas({ ...p, wash: 0 }), W = mixOfGas(p), run = (x0, x1, y, list, v, seed) => { for (let i = 0; i < list.length; i++) { const u = frac(t * v + (i + seed) / list.length); blob(g, list[i], x0 + (x1 - x0) * u, y + 7 * Math.sin(i * 2.4)); } }, share = (m, n) => { const out = []; ['H2', 'CO', 'CO2'].forEach((k, i) => { for (let j = 0; j < Math.round(m[i] / 100 * n); j++) out.push(k); }); return out.sort((a, b) => rnd(a.length * 7 + out.length, 1) - 0.5); };
    rect(g, 78, 52, 84, 92, '#8a4a35', 8); for (let i = 0; i < 26; i++) circ(g, 86 + 68 * rnd(i, 1), 62 + 74 * rnd(i, 2), 7, i % 3 ? '#e2643a' : '#f08a4a'); say(g, 'hot coke, 1000 °C', 120, 40, ink, 'center', 12.5, '850');
    rect(g, 262, 52, 84, 92, '#8a5a3c', 8); for (let i = 0; i < 40; i++) circ(g, 268 + 72 * rnd(i, 3), 58 + 80 * rnd(i, 4), 4, '#b5764a'); say(g, 'iron oxide, 450 °C', 304, 40, ink, 'center', 12.5, '850');
    run(4, 78, 98, ['H2O', 'H2O', 'H2O'], 0.25, 0); run(164, 262, 98, ['H2', 'CO', 'H2', 'CO'], 0.22, 0); say(g, 'steam', 36, 126, '#1f5fa8', 'center', 12.5, '850'); say(g, 'water gas', 212, 126, ink, 'center', 12.5, '850'); say(g, 'more steam', 304, 169, '#1f5fa8', 'center', 12.5, '850'); tip(g, 304, 147, 0, -1, '#52a7e6');
    const pipe = [[346, 98], [418, 98], [418, 226], [340, 226]]; path(g, pipe, '#c9d5e8', 20); const list = share(M, 6); list.forEach((k, i) => { const u = frac(t * 0.16 + i / list.length) * 278, x = u < 72 ? 346 + u : u < 200 ? 418 : 418 - (u - 200), y = u < 72 ? 98 : u < 200 ? 98 + (u - 72) : 226; blob(g, k, x, y); });
    [[258, 'water', w > 0, '#bfe0f7'], [148, 'copper', w > 1, '#cfe3c8']].forEach(([x, s, on, c]) => { g.globalAlpha = on ? 1 : 0.35; rect(g, x, 184, 78, 84, c, 8); g.strokeStyle = GLASS; g.lineWidth = 2.5; g.strokeRect(x, 184, 78, 84); say(g, s, x + 39, 200, ink, 'center', 13, '900'); say(g, x > 200 ? 'takes CO₂' : 'takes CO', x + 39, 252, muted, 'center', 12.5, '850'); g.globalAlpha = 1; });
    const out = share(W, 5); out.forEach((k, i) => { const u = frac(t * 0.2 + i / out.length); blob(g, k, 140 - 118 * u, 226 + 6 * Math.sin(i * 2)); }); tip(g, 12, 226, -1, 0, SLATE); say(g, 'to the works', 76, 196, muted, 'center', 12.5, '850'); say(g, `${fmt(W[0], 0)}% hydrogen`, 74, 258, GREEN, 'center', 14, '900');
  },
  b(g, p) {
    head(g, 'WHAT COMES OUT'); const M = mixOfGas(p); [['hydrogen, H₂', M[0], '#7f9bd0'], ['carbon monoxide, CO', M[1], '#4a5a75'], ['carbon dioxide, CO₂', M[2], '#b5562a']].forEach(([n, v, c], i) => { const y = 46 + i * 46; say(g, n, 20, y, ink, 'left', 13.5, '900'); rect(g, 20, y + 12, 310, 16, '#e6edf8', 5); if (v > 0.2) rect(g, 20, y + 12, Math.max(4, 3.1 * v), 16, c, 5); say(g, `${fmt(v, 0)}%`, 342, y + 20, ink, 'left', 14.5, '900'); });
    say(g, 'C + H₂O → CO + H₂', 20, 196, ink, 'left', 15, '900'); say(g, `${fmt(p.coke / 6, 2)} t of H₂`, 420, 196, GREEN, 'right', 14, '900'); say(g, 'CO + H₂O → CO₂ + H₂', 20, 222, ink, 'left', 15, '900'); say(g, `${fmt(p.coke / 6 * p.shift / 100, 2)} t of H₂`, 420, 222, GREEN, 'right', 14, '900'); line(g, 20, 238, 420, 238, '#c9d5e8', 2);
    say(g, `Together ${fmt(hydrogenT(p), 2)} t of hydrogen`, 20, 256, GREEN, 'left', 15, '900'); say(g, `and ${fmt(co2T(p), 1)} t of carbon dioxide, a greenhouse gas`, 20, 280, '#8f3f1c', 'left', 13, '850');
  },
  msg: p => p.shift < 100 ? 'Carbon monoxide can take the oxygen from more steam, and so it makes hydrogen a second time.' : 'Twice the hydrogen of the first step alone. But all the carbon ends as carbon dioxide.'
});

// ---------- X14: the gas laws ----------
export const gaslaw = twoPanels('gaslaw', {
  chips: p => [[`Pressure ${fmt(p.press)} kPa`, `${fmt(p.press)} kPa`, C2], [`${fmt(p.temp)} °C = ${fmt(kelvinOf(p), 0)} K`, `${fmt(kelvinOf(p), 0)} K`, C3], [`Volume ${fmt(gasCm3(p), 0)} cm³`, `${fmt(gasCm3(p), 0)} cm³`, C4]],
  a(g, p, t) {
    head(g, 'A FIXED AMOUNT OF GAS'); const K = kelvinOf(p), V = gasCm3(p), x0 = 70, x1 = 190, y1 = 274, h = V * 0.17, y = y1 - h, hot = clamp((K - 100) / 500), s = Math.sqrt(K / 300);
    rect(g, x0, 40, x1 - x0, y1 - 40, '#ffffff', 2); rect(g, x0, y, x1 - x0, h, mix('#dcebfd', '#fbdcc6', hot), 2); for (let i = 0; i < 22; i++) circ(g, x0 + 7 + (x1 - x0 - 14) * bounce(rnd(i, 1) + t * s * (0.18 + 0.12 * rnd(i, 3))), y + 6 + Math.max(2, h - 12) * bounce(rnd(i, 2) + t * s * (0.15 + 0.1 * rnd(i, 4)) * Math.min(3, 51 / Math.max(h, 10))), 4.5, mix('#3f6deb', '#d9472f', hot), '#ffffff');
    path(g, [[x0 - 3, 34], [x0 - 3, y1 + 3], [x1 + 3, y1 + 3], [x1 + 3, 34]], GLASS, 5); rect(g, x0, y - 12, x1 - x0, 12, SLATE, 2); const n = Math.round((p.press - 50) / 25); for (let i = 0; i < n; i++) rect(g, 92 + (i % 2 ? 40 : 0), y - 22 - 11 * Math.floor(i / 2), 36, 9, '#7b8aa3', 2);
    say(g, `${fmt(V, 0)} cm³`, 214, Math.min(252, Math.max(72, y1 - h / 2)), GREEN, 'left', 22, '900'); say(g, 'volume', 214, Math.min(272, Math.max(92, y1 - h / 2 + 20)), muted, 'left', 13, '800');
    const yy = h > 110 ? 218 : 60; say(g, `${fmt(p.press)} kPa`, 324, yy, '#b8501f', 'left', 16, '900'); say(g, 'on the piston', 324, yy + 20, muted, 'left', 12.5, '800'); say(g, `${fmt(K, 0)} K`, 324, yy + 44, hot > 0.4 ? RUST : '#234fb4', 'left', 16, '900');
  },
  b(g, p) {
    const V = gasCm3(p), K = kelvinOf(p), vt = Math.round(p.show) === 0; head(g, vt ? 'VOLUME AND TEMPERATURE' : 'VOLUME AND PRESSURE');
    if (vt) {
      const ys = ticks(100 * 600 / p.press), [X, Y] = axes(g, [58, 58, 356, 178], [-273, -173, -73, 27, 127, 227, 327], ys, 'temperature (°C)', 'volume (cm³)'), f = c => 100 * (c + 273) / p.press; line(g, X(-273), Y(0), X(-173), Y(f(-173)), BLUE, 3); g.save(); path(g, [[X(-173), Y(f(-173))], [X(327), Y(f(327))]], BLUE, 4.5); g.restore();
      circ(g, X(-273), Y(0), 6, '#ffffff', RUST); say(g, '0 K: no colder', 140, 216, RUST, 'left', 13, '900'); go(g, 134, 219, X(-273) + 9, Y(0) - 2, RUST, 2); path(g, [[X(p.temp), Y(0)], [X(p.temp), Y(V)], [X(-273), Y(V)]], '#b9a48c', 2, [5, 5]); circ(g, X(p.temp), Y(V), 7, '#fff'); circ(g, X(p.temp), Y(V), 5, ORANGE); say(g, `V ÷ T = ${fmt(V / K, 2)} at every point`, 76, 72, ink, 'left', 13.5, '850');
    } else {
      const f = q => 100 * K / q, [X, Y] = axes(g, [58, 58, 356, 178], [0, 50, 100, 150, 200, 250, 300], ticks(f(50)), 'pressure (kPa)', 'volume (cm³)'); curve(g, f, X, Y, 50, 300, BLUE, 4.5); path(g, [[X(p.press), Y(0)], [X(p.press), Y(V)], [X(0), Y(V)]], '#b9a48c', 2, [5, 5]); circ(g, X(p.press), Y(V), 7, '#fff'); circ(g, X(p.press), Y(V), 5, ORANGE); say(g, `P × V = ${fmt(p.press * V, 0)} at every point`, 408, 72, ink, 'right', 13.5, '850');
    }
  },
  msg: p => Math.round(p.show) === 0 ? 'In kelvin: twice the temperature, twice the volume. The line starts at −273 °C.' : 'Twice the pressure, half the volume: the product of the two stays the same.'
});
