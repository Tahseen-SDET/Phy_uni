// Chemistry, batch 5 (X2, X3, X4, X8, X9, X13): balancing an equation, four kinds of reaction, heat in a cup, the first
// twenty elements in their table, families of elements, and metals that change places. The numbers are those of
// src/app/engine/chem5.js.
import { twoPanels, axes, fmt } from './frame.js';
import { say, thermo, C1, C2, C3, C4, C5, BLUE, ORANGE, TEAL, SLATE, PURPLE } from './kit.js';
import { eqOf, terms, countUp, wrong, smallest, kindOf, reacted, pieces, cupOf, START_T, heatOut, rise, endT, TABLE, elOf, period, columnOf, groupOf, SHOWS, shown, familyOf, memberOf, stateOf, RANK, stripOf, saltOf, swaps, gone, lostMg, newMg, swapped } from '../app/engine/chem5.js';
import { play } from './scenes9.js';
import { sub } from '../app/engine/lewis.js';
import { superscript } from '../app/engine/shells.js';

const GREEN = '#0b6b52', RUST = '#b23a4c', GLASS = '#5d7699', frac = v => v - Math.floor(v), cap1 = s => s[0].toUpperCase() + s.slice(1), plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900');
const rnd = (i, k) => frac(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453);
const wash = (g, a, f) => { g.globalAlpha = a; f(); g.globalAlpha = 1; };
const TINT = { H: '#7487a8', C: '#4a5a75', N: '#3f6deb', O: '#d1495b', Mg: '#2f8f5b', Fe: '#c0692f' };

// ---------- X2: balance it ----------
// Where the atoms of each molecule sit, in units of 8.
const SHAPE = {
  H2: [['H', -0.7, 0], ['H', 0.7, 0]], O2: [['O', -0.9, 0], ['O', 0.9, 0]], N2: [['N', -0.9, 0], ['N', 0.9, 0]], H2O: [['O', 0, -0.3], ['H', -1, 0.7], ['H', 1, 0.7]], NH3: [['N', 0, -0.2], ['H', -1.2, 0.6], ['H', 0, 1.2], ['H', 1.2, 0.6]],
  CH4: [['C', 0, 0], ['H', -1.1, -0.8], ['H', 1.1, -0.8], ['H', -1.1, 0.8], ['H', 1.1, 0.8]], CO2: [['O', -1.7, 0], ['C', 0, 0], ['O', 1.7, 0]], Mg: [['Mg', 0, 0]], MgO: [['Mg', -0.9, 0], ['O', 0.9, 0]], Fe: [['Fe', 0, 0]], CO: [['C', -0.9, 0], ['O', 0.9, 0]],
  Fe2O3: [['O', -2.2, 0.4], ['Fe', -1.1, -0.4], ['O', 0, 0.5], ['Fe', 1.1, -0.4], ['O', 2.2, 0.4]],
  C3H8: [['C', -1.6, 0], ['C', 0, 0], ['C', 1.6, 0], ['H', -1.6, -1.2], ['H', 0, -1.2], ['H', 1.6, -1.2], ['H', -1.6, 1.2], ['H', 0, 1.2], ['H', 1.6, 1.2], ['H', -2.8, 0], ['H', 2.8, 0]]
};
const molecule = (g, f, x, y) => SHAPE[f].forEach(([s, a, b]) => circ(g, x + a * 8, y + b * 8, s === 'H' ? 5 : 7.5, TINT[s], '#ffffff'));
const writeEq = p => { const w = side => terms(p).filter(t => t[2] === side).map(([f, n]) => (n > 1 ? n + ' ' : '') + sub(f)).join(' + '); return `${w('l')} → ${w('r')}`; };
export const balancer = twoPanels('balancer', {
  chips: p => { const w = wrong(p); return [[cap1(eqOf(p).name), eqOf(p).name, C1], [writeEq(p), writeEq(p), C3], [w ? `${plural(w, 'atom')} too many or too few` : 'Every atom fits', w ? `${w} wrong` : 'fits', w ? C2 : C4]]; },
  a(g, p) {
    head(g, 'THE MOLECULES'); const T = terms(p);
    for (const [side, x0] of [['l', 14], ['r', 236]]) {
      const list = T.filter(t => t[2] === side); rect(g, x0, 36, 190, 250, side === 'l' ? '#eef4ff' : '#eefaf4', 10); say(g, side === 'l' ? 'before' : 'after', x0 + 95, 50, muted, 'center', 13, '850');
      list.forEach(([f, n], i) => { const y = 78 + i * 112; say(g, `${n > 1 ? n + ' ' : ''}${sub(f)}`, x0 + 95, y, ink, 'center', 18, '900'); for (let k = 0; k < n; k++) molecule(g, f, x0 + 37 + (k % 3) * 58 + (n < 3 ? (3 - n) * 29 : 0), y + 28 + Math.floor(k / 3) * 32); });
    }
    say(g, '→', 220, 160, ink, 'center', 22, '900');
  },
  b(g, p) {
    head(g, 'COUNT THE ATOMS'); const C = countUp(p), els = Object.keys(C), top = Math.max(8, ...els.flatMap(e => [C[e].l, C[e].r])), w = wrong(p);
    els.forEach((e, i) => {
      const y = 42 + i * 66, { l, r } = C[e], ok = l === r; circ(g, 34, y + 22, 15, TINT[e], '#ffffff'); say(g, e, 34, y + 22, '#ffffff', 'center', 13, '900');
      [[l, 'before', '#8fb0f0'], [r, 'after', '#8fd0b0']].forEach(([n, t, c], k) => { const yy = y + 4 + k * 22; say(g, t, 60, yy + 9, muted, 'left', 12.5, '800'); rect(g, 104, yy, 190, 17, '#edf1f8', 4); rect(g, 104, yy, 190 * n / top, 17, c, 4); say(g, String(n), 304, yy + 9, ink, 'left', 14, '900'); });
      say(g, ok ? 'equal' : l > r ? `${l - r} missing after` : `${r - l} missing before`, 334, y + 23, ok ? GREEN : RUST, 'left', 13, '900');
    });
    say(g, writeEq(p), 220, 252, ink, 'center', 19, '900');
    say(g, w ? 'Not balanced yet' : smallest(p) ? 'Balanced, with the smallest numbers' : 'Balanced, but smaller numbers do it too', 220, 278, w ? RUST : GREEN, 'center', 14, '900');
  },
  msg: p => wrong(p) ? 'Change only the numbers in front. The formulae themselves stay as they are.' : 'As many atoms of every kind after as before: nothing is lost and nothing is made.'
});

// ---------- X3: four kinds of reaction ----------
const PART = { A: BLUE, B: ORANGE, C: TEAL, D: PURPLE }, bead = (g, k, x, y, r = 14) => { circ(g, x, y, r, PART[k], '#ffffff'); say(g, k, x, y, '#ffffff', 'center', r * 0.95, '900'); };
const LOOK = [[['A', 'B'], ['AB']], [['AB'], ['A', 'B']], [['A', 'BC'], ['AC', 'B']], [['AB', 'CD'], ['AD', 'CB']]];
const group = (g, s, x, y, r) => { const w = (s.length - 1) * r * 1.7; [...s].forEach((k, i) => bead(g, k, x - w / 2 + i * r * 1.7, y, r)); };
export const partners = twoPanels('partners', {
  chips: p => { const k = kindOf(p); return [[`${cap1(k.name)}: ${k.say}`, k.name, C1], [`${reacted(p)} of ${Math.round(p.n)} have reacted`, `${reacted(p)} of ${Math.round(p.n)}`, C3], [`${pieces(p)} separate pieces`, `${pieces(p)} pieces`, C4]]; },
  a(g, p, t) {
    head(g, 'IN THE FLASK'); const i0 = Math.round(p.kind), n = Math.round(p.n), r = reacted(p); rect(g, 14, 36, 412, 250, '#f2f7ff', 12);
    for (let i = 0; i < n; i++) {
      const cx = 14 + 412 * (i % 2 + 0.5) / 2, cy = 78 + 82 * Math.floor(i / 2), list = LOOK[i0][i < r ? 1 : 0];
      if (i < r) rect(g, cx - 92, cy - 32, 184, 64, '#e2f6ea', 10);
      list.forEach((s, k) => group(g, s, cx + (list.length > 1 ? (k ? 44 : -44) : 0), cy, 15));
    }
    say(g, r ? 'green: has reacted' : 'nothing has reacted yet', 420, 18, r ? GREEN : muted, 'right', 12.5, '800');
  },
  b(g, p) {
    const k = kindOf(p), L = LOOK[Math.round(p.kind)], n = Math.round(p.n); head(g, 'WHO CHANGES PARTNERS?');
    const side = (list, x) => list.forEach((s, i) => { group(g, s, x + (list.length > 1 ? (i ? 48 : -48) : 0), 74, 17); if (i) say(g, '+', x, 74, ink, 'center', 20, '900'); });
    side(L[0], 100); say(g, '→', 220, 74, ink, 'center', 24, '900'); side(L[1], 340);
    say(g, cap1(k.name), 20, 126, ink, 'left', 17, '900'); say(g, k.say, 420, 126, TEAL, 'right', 15, '900');
    say(g, 'For example:', 20, 156, muted, 'left', 13, '800'); const [a, b] = k.like.split(' → '); say(g, a, 20, 177, ink, 'left', 14, '850'); say(g, '→ ' + b, 20, 198, ink, 'left', 14, '850');
    const max = 12; [['pieces at the start', k.before * n, '#8fb0f0'], ['pieces now', pieces(p), '#8fd0b0']].forEach(([s, v, c], i) => { const y = 222 + i * 32; say(g, s, 20, y + 11, ink, 'left', 13, '800'); rect(g, 160, y, 230, 22, '#edf1f8', 5); rect(g, 160, y, 230 * v / max, 22, c, 5); say(g, String(v), 400, y + 11, ink, 'left', 16, '900'); });
  },
  msg: p => ['Two substances become one: that is combination.', 'One substance becomes two: that is decomposition.', 'A single element takes the place of another in its compound.', 'Two compounds exchange their partners.'][Math.round(p.kind)]
});

// ---------- X4: heat in a cup ----------
// The heat in the cup: five seconds from the first stir to the end, then a pause.
export const cupAt = t => play(t || 0.001, 5, 5);
export const cupheat = twoPanels('cupheat', {
  chips: p => { const d = rise(p); return [[cap1(cupOf(p).name), cupOf(p).short, C1], [`${fmt(p.mass)} g in ${fmt(p.water)} g of water`, `${fmt(p.mass)} g, ${fmt(p.water)} g`, C3], [`From ${START_T} °C to ${fmt(endT(p), 1)} °C`, `${fmt(endT(p), 1)} °C`, d > 0 ? C2 : C1]]; },
  a(g, p, t) {
    head(g, 'THE CUP'); const d = rise(p), { q } = cupAt(t), T = START_T + d * q, out = d > 0, lvl = 250 - 130 * p.water / 300, warm = q * Math.min(1, Math.abs(d) / 40), x0 = 60, x1 = 236;
    rect(g, x0 + 3, lvl, x1 - x0 - 6, 254 - lvl, out ? `rgb(${Math.round(207 + 40 * warm)},${Math.round(226 - 40 * warm)},${Math.round(245 - 90 * warm)})` : '#bfe0f7', 6);
    path(g, [[x0 - 6, 86], [x0 + 4, 256], [x1 - 4, 256], [x1 + 6, 86]], GLASS, 5); say(g, 'foam cup', 148, 276, muted, 'center', 13, '800');
    for (let i = 0; i < Math.round(p.mass * 6); i++) circ(g, x0 + 14 + rnd(i, 2) * (x1 - x0 - 28), 250 - rnd(i, 5) * Math.min(40, 6 + p.mass * 5), 2.6, Math.round(p.cup) === 0 ? '#b8603a' : '#ffffff', '#8b98ad');
    thermo(g, 200, 226, 170, T, 0, 80); say(g, `${fmt(T, 1)} °C`, 200, 44, ink, 'center', 17, '900');
    const u = q < 1 ? frac(t * 0.5) : 0.5;
    for (let i = 0; i < 3; i++) { const y = 130 + i * 44, a = out ? 250 + u * 24 : 296 - u * 24, b = a + (out ? 40 : -40); line(g, a, y, b, y, out ? '#d9572f' : '#2f7fd0', 4); shape(g, b, y, out ? 1 : -1, out ? '#d9572f' : '#2f7fd0'); }
    say(g, out ? 'heat goes out' : 'heat comes in', 340, 96, out ? '#b8431f' : '#1f5fa8', 'center', 14, '900'); say(g, q < 1 ? (out ? 'the cup gets hot' : 'the cup gets cold') : 'the reaction is over', 360, 262, muted, 'center', 13, '800');
  },
  b(g, p, t) {
    const c = cupOf(p), Q = heatOut(p), out = Q > 0, y1 = out ? 118 : 196, dy = 24 + 70 * Math.sqrt(Math.min(1, Math.abs(Q) / 16.5)), y2 = out ? y1 + dy : y1 - dy, top = Math.min(y1, y2) - 100 * c.hump - 14; head(g, 'THE ENERGY OF THE SUBSTANCES');
    line(g, 34, 266, 34, 40, SLATE, 2.5); shapeUp(g, 34, 40); say(g, 'energy', 42, 44, ink, 'left', 13, '850'); line(g, 34, 266, 424, 266, SLATE, 2.5); say(g, 'the reaction goes on →', 420, 282, muted, 'right', 12.5, '800');
    const pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40, s = u * u * (3 - 2 * u), h = Math.sin(Math.PI * u); pts.push([150 + 130 * u, y1 + (y2 - y1) * s - (Math.min(y1, y2) - top) * h * h]); }
    line(g, 50, y1, 150, y1, BLUE, 4); path(g, pts, SLATE, 3); line(g, 280, y2, 416, y2, out ? ORANGE : PURPLE, 4);
    const { q } = cupAt(t), at = [[110, y1], ...pts, [296, y2]], [bx, by] = at[Math.round(q * (at.length - 1))]; circ(g, bx, by - 8, 7, '#f2b33d', SLATE);
    say(g, c.from, 50, y1 + 18, ink, 'left', 12.5, '850'); say(g, c.to, 418, y2 + (out ? 18 : -14), ink, 'right', 12.5, '850');
    line(g, 300, y1, 400, y1, '#9aabc4', 1.5); line(g, 316, y1, 316, y2, out ? '#d9572f' : '#2f7fd0', 4); tip(g, 316, y2, out ? 1 : -1, out ? '#d9572f' : '#2f7fd0');
    say(g, `${fmt(Math.abs(Q), 3 - Math.max(1, String(Math.floor(Math.abs(Q))).length))} kJ ${out ? 'given out' : 'taken in'}`, 328, (y1 + y2) / 2 - (out ? 0 : 2), out ? '#b8431f' : '#1f5fa8', 'left', 13.5, '900');
    say(g, out ? 'exothermic' : 'endothermic', 420, 44, out ? '#b8431f' : '#1f5fa8', 'right', 16, '900');
  },
  msg: p => rise(p) > 0 ? 'The products have less energy than the start. The rest has gone into the water.' : 'The products have more energy than the start. It was taken from the water.'
});
function shape(g, x, y, s, c) { g.beginPath(); g.moveTo(x + 11 * s, y); g.lineTo(x - 2 * s, y - 8); g.lineTo(x - 2 * s, y + 8); g.closePath(); g.fillStyle = c; g.fill(); }
function tip(g, x, y, s, c) { g.beginPath(); g.moveTo(x, y); g.lineTo(x - 7, y - 11 * s); g.lineTo(x + 7, y - 11 * s); g.closePath(); g.fillStyle = c; g.fill(); }
function shapeUp(g, x, y) { tip(g, x, y - 4, -1, SLATE); }

// ---------- X8: the first twenty elements ----------
export const ptable = twoPanels('ptable', {
  chips: p => { const z = Math.round(p.z), e = elOf(p); return [[`${cap1(e[1])}, number ${z}`, `${e[0]}, ${z}`, C1], [`Period ${period(z)}, group ${groupOf(z)}`, `P ${period(z)}, G ${groupOf(z)}`, C3], [`${cap1(SHOWS[Math.round(p.show)])}: ${shown(p, z)}${Math.round(p.show) ? '' : ' pm'}`, `${shown(p, z)}${Math.round(p.show) ? '' : ' pm'}`, C4]]; },
  a(g, p) {
    const z0 = Math.round(p.z), W = 50, H = 50, x0 = 32, y0 = 58; head(g, 'THE TABLE, FIRST TWENTY');
    rect(g, x0 + (columnOf(z0) - 1) * W, y0 - 22, W, 4 * H + 24, '#e3edff', 6); rect(g, x0 - 20, y0 + (period(z0) - 1) * H, 8 * W + 22, H, '#fff0dc', 6);
    [1, 2, 13, 14, 15, 16, 17, 18].forEach((n, i) => say(g, String(n), x0 + (i + 0.5) * W, y0 - 11, columnOf(z0) === i + 1 ? '#234fb4' : muted, 'center', 13, '900')); for (let r = 1; r < 5; r++) say(g, String(r), x0 - 11, y0 + (r - 0.5) * H, period(z0) === r ? '#a8501c' : muted, 'center', 13, '900');
    TABLE.forEach(([s], i) => { const z = i + 1, x = x0 + (columnOf(z) - 1) * W + 3, y = y0 + (period(z) - 1) * H + 3, on = z === z0, metal = [3, 4, 11, 12, 13, 19, 20].includes(z); rect(g, x, y, W - 6, H - 6, on ? '#2f63d8' : metal ? '#d7e2f5' : '#dff3e8', 7); say(g, String(z), x + 5, y + 10, on ? '#dfe9ff' : muted, 'left', 12, '800'); say(g, s, x + (W - 6) / 2 + 3, y + 29, on ? '#ffffff' : ink, 'center', 18, '900'); });
    say(g, 'blue: metals   green: non-metals', 20, 276, muted, 'left', 12.5, '800'); say(g, 'groups 3–12: later', 424, 276, muted, 'right', 12.5, '800');
  },
  b(g, p) {
    const k = Math.round(p.show), z0 = Math.round(p.z), ys = [[0, 50, 100, 150, 200, 250], [0, 2, 4, 6, 8], [0, 1, 2, 3, 4]][k]; head(g, `${SHOWS[k].toUpperCase()}${k ? '' : ', IN PICOMETRES'}`);
    const [X, Y] = axes(g, [46, 46, 376, 196], [0, 5, 10, 15, 20], ys, 'number of protons', '');
    const runs = [[1, 2], [3, 4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17, 18], [19, 20]]; runs.forEach(r => path(g, r.map(z => [X(z), Y(shown(p, z))]), '#9db3d8', 2.5));
    TABLE.forEach((e, i) => { const z = i + 1, same = columnOf(z) === columnOf(z0); circ(g, X(z), Y(shown(p, z)), z === z0 ? 9 : same ? 7 : 4.5, z === z0 ? '#2f63d8' : same ? '#e58a3c' : '#9db3d8', '#ffffff'); if (z === z0 || same) say(g, e[0], X(z), Y(shown(p, z)) - 17, z === z0 ? '#234fb4' : '#a8501c', 'center', 14, '900'); });
    say(g, 'orange: the same group', 60, 281, '#a8501c', 'left', 12.5, '850');
  },
  msg: p => ['Along a period the atoms shrink. With each new shell they jump up again.', 'The outer electrons repeat: that is why the elements stand in columns.', 'Every new period begins a new shell.'][Math.round(p.show)]
});

// ---------- X9: families ----------
const PAINT = { Li: '#b9c3d1', Na: '#c5cbd6', K: '#b4bdcb', Rb: '#c0c4cf', Cs: '#d8c48a', F: '#eef0b4', Cl: '#cfe48a', Br: '#a8452e', I: '#5b4a78', He: '#e6edf7', Ne: '#ffd7c9', Ar: '#e3dcfa', Kr: '#eaf1f7', Xe: '#dcebfb' };
const SPAN = [[0, 200, 400, 600, 800, 1000, 1200, 1400], [-250, -200, -150, -100, -50, 0, 50, 100, 150, 200], [-280, -240, -200, -160, -120, -80]];
export const family = twoPanels('family', {
  chips: p => { const m = memberOf(p), f = familyOf(p); return [[`Group ${f.group}, the ${f.name}`, `Group ${f.group}`, C1], [`${cap1(m[1])} melts at ${fmt(m[2])} °C`, `${m[0]}: ${fmt(m[2])} °C`, C3], [`At ${fmt(p.temp)} °C it is a ${stateOf(m, p.temp)}`, stateOf(m, p.temp), C4]]; },
  a(g, p, t) {
    const f = familyOf(p), n0 = Math.min(f.list.length, Math.round(p.member)) - 1, W = 82; head(g, `GROUP ${f.group} AT ${fmt(p.temp)} °C`);
    f.list.forEach((m, i) => {
      const x = 16 + i * W, y = 44, s = stateOf(m, p.temp), on = i === n0; rect(g, x, y, W - 8, 128, on ? '#dbe7ff' : '#f0f4fa', 9); if (on) { g.strokeStyle = '#2f63d8'; g.lineWidth = 2.5; g.strokeRect(x, y, W - 8, 128); }
      say(g, m[0], x + (W - 8) / 2, y + 18, ink, 'center', 20, '900'); rect(g, x + 10, y + 36, W - 28, 60, '#ffffff', 6);
      if (s === 'solid') rect(g, x + 20, y + 62, W - 48, 32, PAINT[m[0]], 4); else if (s === 'liquid') rect(g, x + 12, y + 68, W - 32, 26, PAINT[m[0]], 5);
      else for (let k = 0; k < 9; k++) { const a = frac(rnd(k, i) + t * 0.05 * (1 + k % 3)), b = frac(rnd(k, i + 9) + t * 0.07 * (1 + k % 2)); circ(g, x + 15 + a * (W - 38), y + 41 + b * 50, 3.4, PAINT[m[0]], '#8b98ad'); }
      g.strokeStyle = GLASS; g.lineWidth = 2; g.strokeRect(x + 10, y + 36, W - 28, 60); say(g, s, x + (W - 8) / 2, y + 113, s === 'gas' ? TEAL : s === 'liquid' ? BLUE : '#7a5a3a', 'center', 13, '900');
    });
    const m = f.list[n0]; say(g, cap1(m[1]), 20, 200, ink, 'left', 18, '900'); say(g, f.does[n0], 20, 226, ink, 'left', 14.5, '800');
    say(g, ['More shells further down: the outer electron is easier to lose.', 'Further down it is harder to take one more electron.', 'A full outer shell: they react with hardly anything.'][Math.round(p.family)], 20, 262, muted, 'left', 13, '800');
  },
  b(g, p) {
    const f = familyOf(p), ys = SPAN[Math.round(p.family)], n0 = Math.min(f.list.length, Math.round(p.member)) - 1, x0 = 58, w = 366, y = v => 256 - (v - ys[0]) / (ys[ys.length - 1] - ys[0]) * 200; head(g, 'MELTING AND BOILING, IN °C');
    for (const v of ys) { line(g, x0, y(v), x0 + w, y(v), '#dce8f8', 1); say(g, fmt(v), x0 - 8, y(v), muted, 'right', 12, '750'); }
    const W = w / f.list.length; f.list.forEach((m, i) => { const x = x0 + (i + 0.5) * W, on = i === n0; rect(g, x - 16, y(m[3]), 32, Math.max(4, y(m[2]) - y(m[3])), on ? '#5d86e8' : '#b9cbee', 4); const tall = y(m[2]) - y(m[3]) > 34; if (tall || on) { say(g, fmt(m[3]), x, y(m[3]) - 9, on ? ink : muted, 'center', 12.5, '850'); say(g, fmt(m[2]), x, y(m[2]) + (tall ? -10 : 11), tall && on ? '#ffffff' : ink, 'center', 12.5, '850'); } say(g, m[0], x, 284, on ? '#234fb4' : ink, 'center', 15, '900'); });
    const T = p.temp; if (T >= ys[0] && T <= ys[ys.length - 1]) { line(g, x0, y(T), x0 + w, y(T), '#d9572f', 2.5); say(g, `red: ${fmt(T)} °C`, 424, 18, '#b8431f', 'right', 13, '900'); } else say(g, `${fmt(T)} °C: off the chart`, 424, 18, '#b8431f', 'right', 13, '900');
  },
  msg: p => ['Down the group the metals melt more easily.', 'Down the group: gas, gas, liquid, solid.', 'All gases, and each a little easier to turn into a liquid than the one above it.'][Math.round(p.family)]
});

// ---------- X13: metals that change places ----------
const METAL = { Mg: '#cdd6e2', Zn: '#a9b7c9', Fe: '#8b95a5', Cu: '#c9743c', Ag: '#dfe5ee' }, WATER = { Zn: '#e3eef9', Fe: '#cfe9cf', Cu: '#8fc7f0', Ag: '#eaf1f8' }, ionOf = m => m[0] + superscript(m[2]);
export const redox = twoPanels('redox', {
  chips: p => { const a = stripOf(p), b = saltOf(p); return [[`${cap1(a[1])} in a solution of ${b[1]} ions`, `${a[0]} in ${ionOf(b)}`, C1], [`After ${fmt(p.time)} minutes`, `${fmt(p.time)} min`, C3], [swaps(p) ? `${fmt(newMg(p), 1)} mg of new ${b[1]}` : 'Nothing happens', swaps(p) ? `${fmt(newMg(p), 1)} mg` : 'nothing', C4]]; },
  a(g, p, t) {
    const a = stripOf(p), b = saltOf(p), on = swaps(p), k = gone(p), x = 150; head(g, 'THE STRIP IN THE SOLUTION');
    rect(g, 44, 96, 214, 176, WATER[b[0]], 8); if (on && b[0] === 'Cu') wash(g, 0.75 * k, () => rect(g, 44, 96, 214, 176, '#eef4fa', 8)); path(g, [[42, 66], [42, 274], [260, 274], [260, 66]], GLASS, 4);
    rect(g, x - 17, 48, 34, 190, METAL[a[0]], 3); say(g, a[0], x, 62, a[0] === 'Cu' ? '#ffffff' : ink, 'center', 15, '900');
    if (on) { const n = Math.round(46 * k); for (let i = 0; i < n; i++) circ(g, x + (i % 2 ? 1 : -1) * (17 + 5 * rnd(i, 3)), 102 + rnd(i, 7) * 134, 4.5, METAL[b[0]], b[0] === 'Ag' ? '#8b98ad' : '#8a4a20'); }
    const left = on ? Math.max(1, Math.round(6 * (1 - k))) : 6, fresh = on ? Math.round(6 * k) : 0, ion = (i, m, c) => { const s = i % 2 ? 1 : -1, xx = x + s * (52 + 34 * rnd(i, 11)) + 3 * Math.sin(t + i), yy = 116 + 26 * i + 3 * Math.cos(t * 1.2 + i); circ(g, xx, yy, 13, c, '#ffffff'); say(g, ionOf(m), xx, yy, ink, 'center', 11.5, '900'); };
    for (let i = 0; i < 6; i++) if (i < left) ion(i, b, '#ffe2cc'); else if (i >= 6 - fresh) ion(i, a, '#dfe8f6');
    if (on && k < 0.97) for (let i = 0; i < 4; i++) { const u = frac(t * 0.45 + i / 4), s = i % 2 ? 1 : -1; circ(g, x + s * (17 + u * 30), 124 + i * 28, 3.8, '#2f63d8', '#ffffff'); }
    say(g, on ? 'blue dots: electrons' : 'no electron moves', 276, 84, on ? '#234fb4' : muted, 'left', 13, '850'); say(g, on ? 'They go from the' : 'The strip stays', 276, 112, ink, 'left', 13, '800'); say(g, on ? `${a[1]} to the` : 'as it was.', 276, 130, ink, 'left', 13, '800'); if (on) say(g, `${b[1]} ions.`, 276, 148, ink, 'left', 13, '800');
    say(g, `${fmt(lostMg(p), 1)} mg of`, 276, 190, RUST, 'left', 14, '900'); say(g, `${a[1]} gone`, 276, 208, RUST, 'left', 14, '900'); say(g, `${fmt(newMg(p), 1)} mg of`, 276, 236, GREEN, 'left', 14, '900'); say(g, `${b[1]} on it`, 276, 254, GREEN, 'left', 14, '900');
  },
  b(g, p) {
    const a = stripOf(p), b = saltOf(p), on = swaps(p); head(g, 'WHO GIVES, AND WHO TAKES?');
    if (on) {
      rect(g, 14, 36, 260, 72, '#fdeeee', 9); say(g, `${cap1(a[1])} loses electrons:`, 26, 54, RUST, 'left', 13.5, '900'); say(g, `${a[0]} → ${ionOf(a)} + ${a[2]} e⁻`, 26, 76, ink, 'left', 17, '900'); say(g, 'it is oxidised', 26, 97, RUST, 'left', 13, '850');
      rect(g, 14, 118, 260, 72, '#e9f7f0', 9); say(g, `${cap1(b[1])} ions gain electrons:`, 26, 136, GREEN, 'left', 13.5, '900'); say(g, `${ionOf(b)} + ${b[2] > 1 ? b[2] + ' ' : ''}e⁻ → ${b[0]}`, 26, 158, ink, 'left', 17, '900'); say(g, 'they are reduced', 26, 179, GREEN, 'left', 13, '850');
      say(g, `${fmt(swapped(p), 2)} millimoles of electrons`, 26, 212, ink, 'left', 13, '850'); say(g, 'have changed hands', 26, 230, ink, 'left', 13, '850');
    } else { rect(g, 14, 36, 260, 154, '#f0f3f8', 9); say(g, 'No reaction', 26, 62, ink, 'left', 18, '900'); say(g, `${cap1(b[1])} gives its electrons`, 26, 96, ink, 'left', 13.5, '850'); say(g, a[0] === b[0] ? 'as readily as the strip:' : `more readily than ${a[1]}.`, 26, 116, ink, 'left', 13.5, '850'); say(g, a[0] === b[0] ? 'it is the same metal.' : 'So its ions keep their charge.', 26, 136, ink, 'left', 13.5, '850'); }
    say(g, 'gives electrons', 358, 40, muted, 'center', 12.5, '800'); say(g, 'most readily', 358, 56, muted, 'center', 12.5, '800');
    RANK.forEach((m, i) => { const y = 70 + i * 40, isA = m === a, isB = m === b; rect(g, 306, y, 104, 32, isA && isB ? '#e6e0f7' : isA ? '#f7c9c9' : isB ? '#bfe6d2' : '#edf1f8', 7); say(g, m[1], 358, y + 16, ink, 'center', 14, isA || isB ? '900' : '750'); });
    say(g, 'least readily', 358, 282, muted, 'center', 12.5, '800'); say(g, 'red: the strip   green: the ions', 14, 270, muted, 'left', 12.5, '800');
  },
  msg: p => swaps(p) ? 'The metal that stands higher gives its electrons to the ions of the lower one.' : 'A metal can only push out one that stands below it.'
});
