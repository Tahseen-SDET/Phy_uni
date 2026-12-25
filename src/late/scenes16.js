// Chemistry, batch 1 (C2, C5, C12): crystals from a solution beside its solubility graph, the gold foil, and building a
// formula from ions. The numbers are those of src/app/engine/chem.js.
import { twoPanels, fmt } from './frame.js';
import { say, thermo, shape2, tone, C1, C2, C3, C4, BLUE, ORANGE, TEAL, RED, SLATE, GROUND } from './kit.js';
import { play } from './scenes9.js';
import { SALTS, saltOf, canHold, dissolved, crystals as left, NEAR, turned, beyond, cameBack, ionsOf, charge, fewest, formulaOf, compound, isBuilt } from '../app/engine/chem.js';
import { formulaText } from '../app/engine/equation.js';

const frac = v => v - Math.floor(v), rnd = (i, k) => frac(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453);
const thin = n => String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, ' ');   // 997 900

// ---------- C2: a salt in 100 g of water ----------
export const grownAt = t => play(t, 6, 4);
const TINT = ['#d9ebfb', '#8fc3f2', '#d9ebfb', '#d9ebfb'], BODY = [['#ffffff', '#8297ba'], ['#2f7fe0', '#174a90'], ['#ffffff', '#8297ba'], ['#ffffff', '#8297ba']];
// One crystal, r from its centre to its end: long prisms of potassium nitrate, slanted blocks of copper sulfate, cubes of the rest.
function crystal(g, kind, x, y, r, a) {
  const [f, s] = BODY[kind], w = r > 8 ? 1.8 : 1, c = Math.cos(a), n = Math.sin(a), put = pts => pts.map(([u, v]) => [x + r * (u * c - v * n), y + r * (u * n + v * c)]);
  const out = kind === 0 ? [[-1, 0], [-0.74, -0.3], [0.74, -0.3], [1, 0], [0.74, 0.3], [-0.74, 0.3]] : kind === 1 ? [[-0.9, 0.5], [-0.45, -0.6], [0.95, -0.5], [0.5, 0.6]] : [[-0.72, -0.72], [0.72, -0.72], [0.72, 0.72], [-0.72, 0.72]];
  shape2(g, put(out), f, s, w);
  if (r > 8) { const L = kind === 0 ? [[-0.74, 0], [0.74, 0]] : kind === 1 ? [[-0.2, -0.05], [0.72, 0.05]] : [[-0.36, -0.36], [0.36, -0.36]], [p, q] = put(L); line(g, p[0], p[1], q[0], q[1], s, 1); }
}
export const crystals = twoPanels('crystals', {
  chips: p => [[`${fmt(p.mass)} g of ${saltOf(p).name} in 100 g of water`, `${fmt(p.mass)} g in 100 g`, C1], [`Water at ${fmt(p.temp)} °C`, `${fmt(p.temp)} °C`, C2], [`Crystals ${fmt(left(p))} g`, `${fmt(left(p))} g left over`, C4]],
  a(g, p, t) {
    const k = Math.round(p.salt), m = left(p), { q } = grownAt(t), x0 = 92, x1 = 282, y1 = 262, top = 86;
    say(g, m > 0.05 ? 'SATURATED' : 'ALL OF IT DISSOLVES', 187, 24, m > 0.05 ? '#b5562a' : '#0b6b52', 'center', 16, '900');
    say(g, m > 0.05 ? 'the water can hold no more' : `${fmt(canHold(p) - p.mass)} g more would dissolve`, 187, 46, muted, 'center', 12.5, '750');
    thermo(g, 40, 236, 150, p.temp, 0, 100); say(g, `${fmt(p.temp)} °C`, 40, 270, ink, 'center', 14, '850');
    g.globalAlpha = 0.45 + 0.5 * Math.min(1, dissolved(p) / 90); rect(g, x0, top, x1 - x0, y1 - top, TINT[k]); g.globalAlpha = 1;
    if (m > 0.05) {
      if (p.slow) {   // a few large ones: n of them share the mass, so each is as long as the cube root of its share
        const n = Math.min(6, Math.max(1, Math.ceil(m / 24))), r = (n > 3 ? 8.2 : 11) * Math.cbrt(m / n * Math.max(q, 0.02));
        for (let i = 0; i < n; i++) { const row = i < 4 ? 0 : 1, inRow = row ? n - 4 : Math.min(4, n), j = row ? i - 4 : i; crystal(g, k, x0 + (x1 - x0) * (j + 0.5 + (row ? 0.12 : 0)) / inRow, y1 - 4 - r * (k === 0 ? 0.34 : 0.72) - row * r * (k === 0 ? 0.75 : 1.5), r, k > 1 ? (rnd(i, 3) - 0.5) * 0.3 * (row ? 1 : 0) : (rnd(i, 3) - 0.5) * 0.24); }
      } else {        // cooled fast: a crystal of every gram, all of them tiny
        const n = Math.max(3, Math.round(m)), per = 21;
        for (let i = 0; i < n; i++) { const come = i / n, u = Math.max(0, Math.min(1, (q - come * 0.8) / 0.2)); if (!u) continue; const y = y1 - 5 - Math.floor(i / per) * 7; crystal(g, k, x0 + 7 + (i * 8 % per) * 8.8 + rnd(i, 1) * 3, top + 14 + (y - top - 14) * u * u, 4.6, rnd(i, 2) * 3); }
      }
    }
    line(g, x0, top - 22, x0, y1, '#5d7699', 4); line(g, x1, top - 22, x1, y1, '#5d7699', 4); line(g, x0 - 2, y1, x1 + 2, y1, '#5d7699', 5); line(g, x0, top, x1, top, '#7db3e6', 2);
    say(g, m <= 0.05 ? 'nothing at the bottom' : p.slow ? 'cooled slowly: few, large' : 'cooled fast: many, tiny', 187, 283, ink, 'center', 12.5, '750');
    // where the grams are
    const H = 1.06, bx = 312, by = 262, d = dissolved(p) * H, c = m * H;
    rect(g, bx, by - d, 26, d, BLUE, c ? 0 : 4); if (c > 0.5) rect(g, bx, by - d - c, 26, c, ORANGE, 4);
    say(g, 'dissolved', bx + 34, by - Math.max(16, d / 2) - 8, ink, 'left', 12.5, '750'); say(g, `${fmt(dissolved(p))} g`, bx + 34, by - Math.max(16, d / 2) + 9, BLUE, 'left', 15, '900');
    if (m > 0.05) { const yy = Math.min(by - d - c / 2, by - Math.max(16, d / 2) - 46); say(g, 'crystals', bx + 34, yy - 8, ink, 'left', 12.5, '750'); say(g, `${fmt(m)} g`, bx + 34, yy + 9, '#b5562a', 'left', 15, '900'); }
  },
  b(g, p) {
    const x0 = 54, x1 = 346, y0 = 248, y1 = 34, X = T => x0 + (x1 - x0) * (T - 10) / 70, Y = s => y0 - (y0 - y1) * s / 180, k = Math.round(p.salt);
    for (let s = 0; s <= 180; s += 20) { line(g, x0, Y(s), x1, Y(s), '#dfe8f5', 1); if (s % 40 === 0) say(g, String(s), x0 - 8, Y(s), muted, 'right', 12, '700'); }
    for (let T = 10; T <= 80; T += 10) { line(g, X(T), y0, X(T), y1, '#dfe8f5', 1); say(g, String(T), X(T), y0 + 14, muted, 'center', 12, '700'); }
    line(g, x0, y0, x1, y0, SLATE, 2); line(g, x0, y0, x0, y1, SLATE, 2);
    say(g, 'temperature (°C)', x1, y0 + 34, ink, 'right', 12.5, '750'); say(g, 'dissolves in 100 g of water (g)', x0 - 40, 16, ink, 'left', 12.5, '750');
    const curve = (i, c, w) => path(g, Array.from({ length: 36 }, (_, j) => { const T = 10 + 2 * j; return [X(T), Y(SALTS[i].curve(T))]; }), c, w);
    SALTS.forEach((s, i) => { if (i !== k) curve(i, '#b7c4d9', 2); }); curve(k, TEAL, 4);
    // each curve's name stands at its end
    [[['potassium', 'nitrate'], 42], [['copper', 'sulfate'], 141], [['potassium', 'chloride'], 172], [['common salt'], 205]].forEach(([w, y], i) => w.forEach((s, j) => say(g, s, x1 + 12, y + 14 * j, i === k ? '#0a6466' : '#6d7f9b', 'left', 12.5, i === k ? '900' : '700')));
    const x = X(p.temp), S = canHold(p), m = left(p), on = p.temp < 46;
    line(g, x, y0, x, Y(dissolved(p)), BLUE, 5);
    if (m > 0.05) { line(g, x, Y(S), x, Y(p.mass), ORANGE, 5); if (m > 24) { const w = `${fmt(m)} g of crystals`, yy = Y((S + p.mass) / 2), wide = w.length * 6.9; rect(g, on ? x + 8 : x - 8 - wide, yy - 9, wide, 18, '#ffffffe6', 4); say(g, w, x + (on ? 10 : -10), yy, '#b5562a', on ? 'left' : 'right', 13, '850'); } }
    circ(g, x, Y(p.mass), 7, '#ffffff', m > 0.05 ? ORANGE : BLUE); circ(g, x, Y(p.mass), 3.5, m > 0.05 ? ORANGE : BLUE);
    { const w = `${fmt(p.mass)} g added`, wide = w.length * 6.9; rect(g, on ? x + 11 : x - 11 - wide, Y(p.mass) - 20, wide, 17, '#ffffffe6', 4); say(g, w, x + (on ? 13 : -13), Y(p.mass) - 11, ink, on ? 'left' : 'right', 12.5, '800'); }
  },
  msg: p => left(p) > 0.05 ? `Water at ${fmt(p.temp)} °C holds ${fmt(canHold(p))} g. The other ${fmt(left(p))} g can’t stay dissolved.` : `The dot is below the curve: water at ${fmt(p.temp)} °C can hold ${fmt(canHold(p))} g.`
});

// ---------- C5: alpha particles and a gold atom ----------
const K = 0.88, CX = 262, CY = 172;   // pixels to a femtometre, and the nucleus
const kept = {};
// The way of an alpha particle that sets out b fm off centre, in steps of time: [[x, y, time]…], worked out from the push k ÷ r².
function flight(b, nucleus) {
  const key = `${b}|${nucleus ? 1 : 0}`; if (kept[key]) return kept[key];
  const k = nucleus ? NEAR / 2 : 0, pts = []; let x = -1500, y = b, vx = Math.sqrt(1 - 2 * k / 1500), vy = 0, time = 0;
  for (let i = 0; i < 6000; i++) {
    const r = Math.hypot(x, y) || 1e-6, h = Math.min(12, Math.max(0.12, r * 0.02)), pull = (u, w) => { const q = Math.hypot(u, w) || 1e-6; return [k * u / q ** 3, k * w / q ** 3]; };
    const [ax, ay] = pull(x, y), mx = x + vx * h / 2, my = y + vy * h / 2, wx = vx + ax * h / 2, wy = vy + ay * h / 2, [bx, by] = pull(mx, my);
    x += wx * h; y += wy * h; vx += bx * h; vy += by * h; time += h;
    if (Math.abs(x) < 330 && Math.abs(y) < 260) pts.push([x, y, time, Math.atan2(vy, vx) * 180 / Math.PI]); else if (pts.length) break;
  }
  return kept[key] = pts;
}
export const flownAt = (p, t) => {
  const w = flight(p.miss, p.nucleus), s = play(t, 3.6, 1.4), T0 = w[0][2], T1 = w[w.length - 1][2], T = T0 + (T1 - T0) * s.q, i = Math.max(0, w.findIndex(q => q[2] >= T));
  return { at: w[i], i, run: s.run, w };
};
const inside = (g, f) => { g.save(); g.beginPath(); g.rect(4, 32, 432, 236); g.clip(); f(); g.restore(); };
export const foil = twoPanels('foil', {
  chips: p => [[p.nucleus ? 'Rutherford: a tiny nucleus' : 'Thomson: spread-out charge', p.nucleus ? 'A nucleus' : 'Spread out', C1], [`Flies ${fmt(p.miss)} fm off centre`, `${fmt(p.miss)} fm off`, C2], [`Turned by ${fmt(turned(p))}°`, `Turned ${fmt(turned(p))}°`, C4]],
  a(g, p, t) {
    const to = ([x, y]) => [CX + K * x, CY - K * y], f = flownAt(p, t);
    say(g, p.nucleus ? 'THE MIDDLE OF RUTHERFORD’S ATOM' : 'THE MIDDLE OF THOMSON’S ATOM', 220, 16, ink, 'center', 14, '900');
    inside(g, () => {
      rect(g, 4, 32, 432, 236, p.nucleus ? '#f4f8ff' : '#fdeee4');
      if (!p.nucleus) for (let i = 0; i < 40; i++) { const x = 92 + (i % 8) * 46 + rnd(i, 5) * 18, y = 48 + Math.floor(i / 8) * 46 + rnd(i, 6) * 18; if (x < 320 || y < 226) say(g, '+', x, y, '#eab391', 'center', 15, '800'); }
      for (const b of [130, 100, 70, 45, 25, 10, -20, -40, -65, -95]) if (Math.abs(b - p.miss) > 6) path(g, flight(b, p.nucleus).filter((_, i, a) => i % 6 === 0 || i === a.length - 1).map(to), '#c3cfe2', 1.6);
      path(g, f.w.filter((_, i, a) => i % 3 === 0 || i === a.length - 1).map(to), ORANGE, 3);
      if (p.nucleus) { circ(g, CX, CY, 13, '#f7c86a55'); circ(g, CX, CY, 6.5, '#d99a1c', '#8a5c00'); }
      const [x, y] = to(f.at); circ(g, x, y, 6.5, '#c0455a', '#7f2233'); 
    });
    // how far off centre
    const yb = CY - K * p.miss; if (p.miss >= 15) { line(g, 16, CY, 16, yb, SLATE, 2); line(g, 11, yb, 21, yb, SLATE, 2); say(g, `${fmt(p.miss)} fm`, 26, (CY + yb) / 2, ink, 'left', 12.5, '850'); }
    line(g, 11, CY, CX - 12, CY, '#9fb0ca', 1.4, [5, 5]);
    if (p.nucleus) say(g, 'nucleus', CX, CY + 24, '#7a5200', 'center', 12.5, '800');
    line(g, 330, 252, 330 + 100 * K, 252, SLATE, 2.5); say(g, '100 fm', 330 + 50 * K, 241, ink, 'center', 12.5, '750');
    say(g, 'The whole atom is nearly 600 times as wide as this picture.', 220, 283, ink, 'center', 12.5, '750');
  },
  b(g, p, t) {
    const x0 = 132, y0 = 160, R = 104;
    say(g, 'A SCREEN ALL ROUND THE FOIL', 14, 16, ink, 'left', 14, '900');
    circ(g, x0, y0, R + 9, '#dfe9d9'); circ(g, x0, y0, R, tone('#33456a', '#0c1730')); rect(g, x0 - R - 16, y0 - 7, 30, 14, '#ffffffd9');
    // the beam, the foil, and a flash wherever an alpha particle hits the screen
    rect(g, x0 - R - 14, y0 - 11, 20, 22, SLATE, 4); line(g, x0 - R + 6, y0, x0, y0, '#ffb58a', 3);
    line(g, x0, y0 - 22, x0, y0 + 22, tone('#ffd45c', '#ffd45c'), 1.5 + p.thick * 2);
    const some = p.nucleus ? 26 : 30, spots = [];
    for (let i = 0; i < some; i++) spots.push([(rnd(i, 8) - 0.5) * (p.nucleus ? 14 : 3), 1]);
    if (p.nucleus) { for (let i = 0; i < 9; i++) spots.push([(i % 2 ? 1 : -1) * (12 + 66 * rnd(i, 9) ** 1.6), 2]); spots.push([148, 3], [-118, 3]); }
    spots.forEach(([a, kind], i) => { const on = frac(t * (0.9 + 0.5 * rnd(i, 4)) + rnd(i, 2)), r = a * Math.PI / 180, x = x0 + (R - 5) * Math.cos(r), y = y0 - (R - 5) * Math.sin(r); g.globalAlpha = t ? 0.25 + 0.75 * (1 - on) : 0.9; circ(g, x, y, kind === 3 ? 4.5 : 3.2, tone(kind === 3 ? '#ff9d7a' : '#b9ff9e', kind === 3 ? '#ff9d7a' : '#b9ff9e')); g.globalAlpha = 1; });
    say(g, 'foil', x0, y0 + 36, tone('#ffe59a', '#ffe59a'), 'center', 12.5, '800'); say(g, 'alpha source', 14, 283, ink, 'left', 12.5, '750'); line(g, 26, 270, x0 - R - 6, y0 + 16, GROUND, 1.5);
    // the count
    const X = 264, a = beyond(p, 10), c = cameBack(p), rows = [['nearly straight on', 'turned by less than 10°', 1e6 - a, '#2c7a34'], ['turned aside', 'by 10° to 90°', a - c, '#8a6400'], ['turned back', 'by more than 90°', c, '#b23a2a']];
    say(g, 'Of a million,', X, 50, muted, 'left', 13, '800');
    rows.forEach(([w, s, n, col], i) => { const y = 80 + i * 66; say(g, n >= 1000 ? thin(Math.round(n / 100) * 100) : thin(n), X, y, col, 'left', 21, '900'); say(g, w, X, y + 20, ink, 'left', 13, '800'); say(g, s, X, y + 36, muted, 'left', 12.5, '700'); });
    say(g, `Gold foil ${fmt(p.thick)} µm thick`, X, 283, ink, 'left', 12.5, '750');
  },
  msg: p => !p.nucleus ? 'Charge spread through the whole atom pushes far too weakly to turn an alpha particle.' : turned(p) > 90 ? 'So close to the nucleus the push is huge: the alpha particle comes back.' : turned(p) > 25 ? 'A near miss: the nucleus pushes it well off its course.' : 'It passes too far from the nucleus to be turned much. Most of them do.'
});

// ---------- C12: ions into a formula ----------
const ion = i => formulaText(`${i.sym}^${i.q > 1 ? i.q : ''}${i.plus ? '+' : '-'}`);
const signed = i => i.q > 1 ? `${i.q}${i.plus ? '+' : '−'}` : i.plus ? '+' : '−';
const total = n => n > 0 ? `+${n}` : n < 0 ? `−${-n}` : '0';
export const formula = twoPanels('formula', {
  chips: p => { const [a, b] = ionsOf(p), q = charge(p); return [[`${p.nplus} × ${ion({ ...a, plus: true })}`, `${p.nplus} × ${ion({ ...a, plus: true })}`, C2], [`${p.nminus} × ${ion(b)}`, `${p.nminus} × ${ion(b)}`, C1], [`Total charge ${total(q)}`, `Total ${total(q)}`, q ? '#ffe9ec' : C4]]; },
  a(g, p) {
    const [a, b] = ionsOf(p), u = 33, x0 = 22, Y = [66, 148], q = charge(p), H = 62;
    say(g, 'Each block is one ion. Its length is its charge.', x0, 24, ink, 'left', 13, '800');
    [[a, p.nplus, '#ffd9c2', '#c9682f', true], [b, p.nminus, '#cfe0ff', '#3f6deb', false]].forEach(([i, n, f, s, plus], r) => {
      say(g, `${plus ? 'positive' : 'negative'}: ${n} × ${i.q} = ${n * i.q}`, x0, Y[r] - 10, s === '#c9682f' ? '#a84f1c' : '#2f55c4', 'left', 12.5, '800');
      for (let j = 0; j < n; j++) {
        const x = x0 + j * i.q * u, w = i.q * u; rect(g, x + 1.5, Y[r], w - 3, H, f, 7); g.strokeStyle = s; g.lineWidth = 2; g.strokeRect(x + 2.5, Y[r] + 1, w - 5, H - 2);
        say(g, formulaText(i.sym), x + w / 2, Y[r] + 20, ink, 'center', i.q === 1 ? (i.sym.length > 2 ? 12 : 13.5) : 17, '900');
        for (let c = 0; c < i.q; c++) say(g, plus ? '+' : '−', x + (c + 0.5) * u, Y[r] + 45, s, 'center', 19, '900');
      }
    });
    const lp = p.nplus * a.q, lm = p.nminus * b.q, far = Math.max(lp, lm), near = Math.min(lp, lm), ex = x0 + far * u, short = lp < lm ? 0 : 1;
    if (q) { const x = x0 + near * u; g.setLineDash([6, 5]); g.strokeStyle = RED; g.lineWidth = 2; g.strokeRect(x + 3, Y[short] + 2, (far - near) * u - 6, H - 4); g.setLineDash([]); if ((far - near) * u > 40) say(g, `${far - near} short`, (x + ex) / 2, Y[short] + H / 2, '#b23a4c', 'center', 12.5, '850'); }
    for (const y of Y) line(g, ex, y - 3, ex, y + H + 3, q ? '#c7d2e4' : '#0b7d5f', 2, [4, 4]);
    const good = isBuilt(p);
    say(g, q ? `Total charge ${total(q)}: not a compound yet` : good ? 'Total charge 0: the charges cancel' : 'Total charge 0, but fewer ions would do', x0, 242, q ? '#b23a4c' : good ? '#0b6b52' : '#8a6400', 'left', 15, '900');
    say(g, q ? (q > 0 ? `Add ${b.name} ions, or take ${a.name} ions away.` : `Add ${a.name} ions, or take ${b.name} ions away.`) : good ? 'Both rows are the same length.' : `The simplest ratio is ${fewest(p).join(' to ')}.`, x0, 266, ink, 'left', 13, '750');
  },
  b(g, p) {
    const [a, b] = ionsOf(p), good = isBuilt(p), q = charge(p), [m, n] = fewest(p), xa = 128, xb = 312, y = 68, y2 = 150;
    const piece = (i, x, col) => { const s = formulaText(i.sym); say(g, s, x, y, ink, 'center', 30, '900'); say(g, signed(i), x + 8 + s.length * 9.5, y - 15, col, 'left', 19, '900'); };
    say(g, good ? 'The quick way gives the same: cross the charges over' : 'The formula', 220, 22, ink, 'center', 14, '850');
    piece({ ...a, plus: true }, xa, '#c9682f'); piece(b, xb, '#3f6deb');
    rect(g, 74, 204, 292, 60, good ? '#e0faf2' : q ? '#eef3fb' : '#fff4d6', 12);
    if (!good) {   // the formula stays hidden until the learner's rows match
      say(g, a.name, xa, y + 32, muted, 'center', 13, '750'); say(g, b.name, xb, y + 32, muted, 'center', 13, '750');
      say(g, q ? '?' : formulaText((p.nplus > 1 && !a.alone ? `(${a.sym})` : a.sym) + (p.nplus > 1 ? p.nplus : '') + (p.nminus > 1 && !b.alone ? `(${b.sym})` : b.sym) + (p.nminus > 1 ? p.nminus : '')), 220, 235, q ? '#8a9bb8' : '#8a6400', 'center', 32, '900');
      say(g, q ? 'Make the two rows the same length first.' : 'The charges cancel, but these are not', 220, q ? 160 : 150, ink, 'center', 13.5, '800'); if (!q) say(g, 'the smallest numbers of ions.', 220, 170, ink, 'center', 13.5, '800');
      return;
    }
    path(g, [[xa + 34, y + 12], [xb - 34, y2 - 12]], '#d9773b', 2.5); path(g, [[xb - 34, y + 12], [xa + 34, y2 - 12]], '#3f6deb', 2.5);
    say(g, formulaText(a.sym), xa - 6, y2, ink, 'center', 24, '900'); say(g, String(b.q), xa + 22 + (a.sym.length > 2 ? 10 : 0), y2 + 8, '#3f6deb', 'center', 19, '900');
    say(g, formulaText(b.sym), xb - 6, y2, ink, 'center', 24, '900'); say(g, String(a.q), xb + 22 + (b.sym.length > 2 ? 10 : 0), y2 + 8, '#c9682f', 'center', 19, '900');
    const cut = b.q !== m, ones = m === 1 || n === 1;
    say(g, cut ? `${b.q} and ${a.q} have a common factor: ${m} and ${n}.` + (ones ? ' A 1 is not written.' : '') : ones ? 'A 1 is not written.' : 'Nothing to simplify.', 220, 187, muted, 'center', 12.5, '750');
    say(g, formulaText(formulaOf(p)), 220, 235, '#0b6b52', 'center', 34, '900');
    say(g, compound(p), 220, 281, ink, 'center', 14.5, '850');
  },
  msg: p => { const [a, b] = ionsOf(p), q = charge(p); if (a.sym === 'NH4' && (b.sym === 'O' || b.sym === 'OH')) return 'A formula for practice only: these ions change into ammonia and water when they meet.'; return q ? 'A compound has no charge of its own: change the numbers of ions until the total is zero.' : isBuilt(p) ? (!b.alone && fewest(p)[1] > 1) || (!a.alone && fewest(p)[0] > 1) ? 'The bracket keeps the atoms of an ion together: the number outside counts the whole ion.' : 'The formula gives the smallest numbers of ions whose charges cancel.' : 'A formula gives the simplest ratio, so divide both numbers by their common factor.'; }
});
