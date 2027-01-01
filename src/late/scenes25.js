// Biology, the unit on tissues, bones and muscles: where a root grows (C5), a stem with its two streams (C6), three kinds of muscle
// (C7), and an arm with its pair of muscles (C8). The numbers are those of src/app/engine/bio3.js.
import { twoPanels, axes, curve, fmt } from './frame.js';
import { say, tone, shape2, C1, C2, C3, C4, C5, BLUE, ORANGE, PURPLE, TEAL } from './kit.js';
import { MARKS, marksAt, gaps, grown, widest, widestAt, tipSpeed, CUTS, sunOf, sapUp, sugarMade, sugarDown, fate, muscleOf, strength, beat, wave, pullAt, leftOver, rad, bicepsLength, musclePull, working, resting, timesLoad, isPush, shorter } from '../app/engine/bio3.js';
import { blob, oval, NUC, NUCE } from './bio.js';

const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900'), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), frac = v => v - Math.floor(v);
const GREEN = '#0b6b52', RUST = '#b23a4c', FLESH = '#f3c9a5', FLESHE = '#a8693f', MUSC = '#d8675f', MUSCE = '#8f2f2b', WOOD = '#d9b98a', BARK = '#8a5a34', SUGAR = '#d98a1f', WATER = '#2f78c8';
const BONE = () => tone('#f4ecd2', '#d9cfae'), BONEE = () => tone('#9a8a5c', '#6e6340');
const pick = p => Math.round(p.cut);

// ---------- C5: where a root grows ----------
const TOP = 54;
function root(g, x, marks, len, cut, K) {                 // hangs from y = TOP; `len` mm long, K px for a millimetre
  const top = TOP, end = top + len * K, Y = s => end - s * K, w = 13, tip = cut ? top + (len - 1.5) * K : end;
  const side = k => [[x + k * w, top], [x + k * w, tip - 26], [x + k * w * 0.92, tip - 12], [x + k * w * (cut ? 0.9 : 0.55), tip - (cut ? 0 : 3)]];
  blob(g, [...side(-1), ...(cut ? [] : [[x, tip + 2]]), ...side(1).reverse()], '#f4e6c6', '#a58a4f', 2);
  for (let s = 7; s < len - 1; s += 1.1) for (const k of [-1, 1]) { const y = Y(s), l = Math.min(15, (s - 6) * 5); line(g, x + k * w, y, x + k * (w + l), y + 3, '#c9b27c', 1.3); }   // root hairs, only on the old part
  if (!cut) { g.globalAlpha = 0.9; blob(g, oval(x, Y(0.95), 7.5, 5.5), '#d9487d', '#a02555', 1.5); g.globalAlpha = 1; }
  marks.forEach((s, i) => { if (!(cut && i === 0)) line(g, x - w, Y(s), x + w, Y(s), '#1b2440', 2.6); }); return Y;
}
export const roottip = twoPanels('roottip', {
  chips: p => [[`After ${fmt(p.hours)} hours at ${fmt(p.temp)} °C`, `${fmt(p.hours)} h, ${fmt(p.temp)} °C`, C1], [`The root has grown ${fmt(grown(p), 1)} mm`, `+${fmt(grown(p), 1)} mm`, C4], [pick(p) ? 'Its tip has been cut off' : tipSpeed(p) ? 'Its tip is whole' : 'Too cold or too hot to grow', pick(p) ? 'tip cut off' : tipSpeed(p) ? 'whole tip' : 'no growth', pick(p) || !tipSpeed(p) ? C2 : C3]],
  a(g, p) {
    head(g, 'A ROOT WITH INK MARKS'); const K = 6.5, L = 13, m = marksAt(p), cut = pick(p) === 1;
    for (let i = 0; i <= 35; i++) { const y = TOP + i * K; line(g, 40, y, 40 + (i % 5 ? 6 : 12), y, '#8a9bb8', 1.4); if (i % 10 === 0) say(g, `${i}`, 34, y + 1, muted, 'right', 11.5, '800'); } line(g, 40, TOP, 40, TOP + 35 * K, '#8a9bb8', 2); say(g, 'mm', 40, 42, muted, 'center', 11, '800');
    root(g, 112, MARKS, L, cut, K); const Y = root(g, 232, m, L + grown(p), cut, K); say(g, 'at the start', 112, 42, muted, 'center', 12, '800'); say(g, `after ${fmt(p.hours)} h`, 232, 42, ink, 'center', 12.5, '900');
    const tag = (s, y, yy, c) => { line(g, 249, y, 292, yy, c, 1.5); say(g, s, 297, yy + 1, c, 'left', 12.5, '900'); };
    if (!cut) { const e = Y(0); tag('cells divide', Y(1), Math.min(276, e + 2), RUST); tag('cells stretch', Y(3), Math.min(254, e - 24), ORANGE); tag('full-grown cells', Y(7.5), Math.min(222, e - 58), GREEN); } else { tag('no new cells', Y(1.5), Y(1.5) + 6, RUST); tag('full-grown cells', Y(7), Y(7) - 4, GREEN); }
  },
  b(g, p) {
    head(g, 'HOW FAR APART ARE THE MARKS?'); const gp = gaps(p).slice(1), top = Math.max(4, Math.ceil(widest(p) / 2) * 2), B = [56, 46, 358, 168], [X, Y] = axes(g, B, [], top > 8 ? [0, 4, 8, 12].filter(v => v <= top) : [0, 2, 4, 6, 8].filter(v => v <= top), 'gap, counted from the tip', 'mm'), w = 358 / 9, wide2 = widestAt(p);
    gp.forEach((v, i) => { const h = 168 * v / top, x = 56 + i * w + 5; rect(g, x, 214 - h, w - 10, h, v > 1.05 ? (i + 1 === wide2 ? RUST : ORANGE) : tone('#9fb0c8', '#5d7194'), 4); say(g, String(i + 1), x + (w - 10) / 2, 226, muted, 'center', 11.5, '800'); });
    line(g, 56, 214 - 168 / top, 414, 214 - 168 / top, INDIGO, 1.8, [5, 4]); say(g, 'all were 1 mm', 412, 214 - 168 / top - 9, INDIGO, 'right', 12, '850');
    say(g, wide2 ? `The widest gap has become ${fmt(widest(p), 1)} mm.` : 'No gap has changed.', 220, 264, ink, 'center', 13.5, '900'); say(g, wide2 ? 'Far from the tip nothing has moved apart.' : pick(p) ? 'Without its tip the root has stopped.' : 'Nothing has grown yet.', 220, 284, muted, 'center', 12.5, '800');
  },
  msg: p => pick(p) ? 'The cells that divide sat in the tip. Without them the root gets no longer.' : 'New cells are made at the tip. Just behind it they stretch, and push the tip on. The older part stays as it is.'
});
const INDIGO = '#2b5fc0';

// ---------- C6: water up, food down ----------
const puff = (g, x, y, r, c, e) => blob(g, oval(x, y, r, r * 0.8, 0, 9, 0.09, Math.round(x)), c, e, 2);
export const stem = twoPanels('stem', {
  chips: p => [[`Water up: ${fmt(sapUp(p), 0)} mL an hour`, `water ${fmt(sapUp(p), 0)} mL/h`, C1], [`Sugar down: ${fmt(sugarDown(p), 1)} g an hour`, `sugar ${fmt(sugarDown(p), 1)} g/h`, C5], [pick(p) ? `Cut away: ${CUTS[pick(p)]}` : 'The stem is whole', pick(p) ? ['', 'bark cut', 'wood cut'][pick(p)] : 'whole', pick(p) ? C2 : C4]],
  a(g, p, t) {
    head(g, 'A YOUNG TREE'); const c = pick(p), s = sunOf(p), dry = c === 2, X = 190; rect(g, 30, 226, 380, 44, tone('#e6d3b3', '#4a3c2a'), 8); line(g, 30, 226, 410, 226, '#8a6a3c', 2.5);
    g.globalAlpha = 0.25 + 0.75 * s; circ(g, 378, 54, 19, '#ffd84d', '#d9a514'); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; line(g, 378 + 25 * Math.cos(a), 54 + 25 * Math.sin(a), 378 + 33 * Math.cos(a), 54 + 33 * Math.sin(a), '#d9a514', 2.5); } g.globalAlpha = 1;
    for (const [a, b] of [[-56, 250], [-22, 262], [26, 263], [60, 249]]) blob(g, [[X + Math.sign(a) * 8, 222], [X + a * 0.5, (226 + b) / 2 + 2], [X + a, b]], null, BARK, 7, true);
    const n = Math.max(3, Math.round(p.leaves / 200 * 15)), leafC = dry ? '#c2a75a' : '#86c26a', leafE = dry ? '#8a7434' : '#3f7f32', spots = [[0, 72], [-46, 92], [46, 90], [-24, 56], [26, 55], [-70, 74], [70, 72], [0, 40], [-50, 50], [50, 48], [-88, 96], [88, 94], [0, 104], [-30, 108], [32, 108]];
    for (const [a, b] of spots.slice(0, n)) line(g, X, 128, X + a, b + (dry ? 12 : 0), BARK, 3.5); for (const [a, b] of spots.slice(0, n)) puff(g, X + a, b + (dry ? 12 : 0), 20, leafC, leafE);
    rect(g, X - 17, 116, 34, 114, BARK, 4); rect(g, X - 12, 116, 24, 114, '#e7a84d'); rect(g, X - 8, 116, 16, 114, WOOD);                 // bark, its inner side, wood
    if (c === 1) { for (const k of [-1, 1]) rect(g, X + (k < 0 ? -19 : 8), 168, 11, 18, tone('#fbfdff', '#14233f')); } if (c === 2) rect(g, X - 8, 168, 16, 18, tone('#fbfdff', '#14233f'), 2);
    const up = sapUp(p), dn = sugarDown(p); if (up > 0) for (let i = 0; i < 8; i++) { const u = frac(i / 8 + t * (0.05 + 0.25 * up / 400)); circ(g, X + (i % 2 ? 3.5 : -3.5), 250 - u * 138, 3.6, WATER); }
    if (dn > 0) for (let i = 0; i < 8; i++) { const u = frac(i / 8 + t * (0.04 + 0.12 * dn / 4)); circ(g, X + (i % 2 ? 10.3 : -10.3), 118 + u * 130, 3, SUGAR, null); } else if (c === 1 && sugarMade(p) > 0) for (let i = 0; i < 7; i++) circ(g, X + (i % 2 ? 11 : -11), 164 - i * 5, 3, SUGAR);
    const tag = (str, y, x1, yy, col) => { line(g, X + x1, y, 262, yy, col, 1.5); say(g, str, 267, yy + 1, col, 'left', 12.5, '900'); }; tag('water, in the wood', 196, 5, 182, WATER); tag('sugar, in the bark', 212, 12, 206, SUGAR);
    say(g, fate(p), 220, 284, ink, 'center', 13, '900');
  },
  b(g, p) {
    head(g, 'A SLICE THROUGH THE STEM'); const c = pick(p), x = 112, y = 122, bg = tone('#fbfdff', '#14233f');
    circ(g, x, y, 78, c === 1 ? bg : BARK); circ(g, x, y, 68, c === 1 ? bg : '#e7a84d'); circ(g, x, y, 55, '#7bb35a'); circ(g, x, y, 51, c === 2 ? bg : WOOD); if (c !== 2) for (const r of [12, 25, 38]) { g.beginPath(); g.arc(x, y, r, 0, 7); g.strokeStyle = '#b58f58'; g.lineWidth = 1.6; g.stroke(); }
    if (c === 1) { g.beginPath(); g.setLineDash([5, 5]); g.arc(x, y, 78, 0, 7); g.strokeStyle = BARK; g.lineWidth = 1.8; g.stroke(); g.setLineDash([]); }
    const tag = (str, a, r, yy, col) => { line(g, x + r * Math.cos(a), y + r * Math.sin(a), 212, yy, col, 1.5); say(g, str, 217, yy + 1, col, 'left', 12.5, '900'); }; tag('bark: protects', -0.75, 73, 58, BARK_T()); tag('its inner side: food down', -0.38, 61, 86, SUGAR); tag('thin ring: makes new cells', 0, 53, 114, GREEN); tag('wood: water up, and strength', 0.42, 32, 142, WATER);
    const row = (str, v, max, unit, yy, col) => { say(g, str, 40, yy, ink, 'left', 13, '900'); rect(g, 40, yy + 11, 300, 14, tone('#e3e9f3', '#2a3b5c'), 7); rect(g, 40, yy + 11, Math.max(v > 0 ? 5 : 0, 300 * v / max), 14, col, 7); say(g, `${fmt(v, unit === 'mL/h' ? 0 : 1)} ${unit}`, 350, yy + 19, col, 'left', 13, '900'); }; row('water that climbs', sapUp(p), 400, 'mL/h', 222, WATER); row('sugar that reaches the roots', sugarDown(p), 4, 'g/h', 260, SUGAR);
  },
  msg: p => ['The sun pulls: water leaves the leaves, and more comes up through the wood. Sugar goes down in the inner bark.', 'Sugar piles up above the ring. The roots get none, and in the end the whole tree dies.', 'No water reaches the leaves. They shut their pores, wilt and make no more sugar.'][pick(p)]
});
const BARK_T = () => tone('#8a5a34', '#d9a878');

// ---------- C7: three kinds of muscle ----------
function fibre(g, x, y, l, h, pull, t) {                    // one stripy fibre with nuclei at its edge, shorter while it pulls
  const L = l * (1 - 0.28 * pull), H = h * (1 + 0.3 * pull); rect(g, x - L / 2, y - H / 2, L, H, MUSC, 7); const n = 26; for (let i = 1; i < n; i++) line(g, x - L / 2 + i * L / n, y - H / 2 + 2, x - L / 2 + i * L / n, y + H / 2 - 2, i % 2 ? '#a83f3a' : '#f0a39b', 2.2);
  for (let i = 0; i < 5; i++) blob(g, oval(x - L / 2 + (i + 0.5) * L / 5, y + (i % 2 ? 1 : -1) * (H / 2 - 4), 8, 3.4), NUC, NUCE, 1.4); g.strokeStyle = MUSCE; g.lineWidth = 2; g.beginPath(); if (g.roundRect) g.roundRect(x - L / 2, y - H / 2, L, H, 7); else g.rect(x - L / 2, y - H / 2, L, H); g.stroke();
}
export const muscles = twoPanels('muscles', {
  chips: p => [[`${muscleOf(p).name[0].toUpperCase() + muscleOf(p).name.slice(1)}`, muscleOf(p).short, C2], [Math.round(p.kind) === 0 ? 'You decide when it pulls' : 'It works by itself', Math.round(p.kind) === 0 ? 'at will' : 'by itself', C1], [`After ${fmt(p.t)} s: ${fmt(leftOver(p), 0)}% of its strength`, `${fmt(p.t)} s: ${fmt(leftOver(p), 0)}%`, C4]],
  a(g, p, t) {
    const k = Math.round(p.kind); head(g, 'UNDER THE MICROSCOPE');
    if (k === 0) { const u = 0.5 - 0.5 * Math.cos(t * 1.6), f = u * strength(p) / 100; for (let i = 0; i < 4; i++) fibre(g, 220, 76 + i * 46, 330, 30, f, t); }
    if (k === 1) { const f = beat(t), S = 1 - 0.1 * f, P = (a, b) => [220 + (a - 220) * S, 146 + (b - 146) * (1 + 0.06 * f)]; for (let r = 0; r < 3; r++) for (let i = 0; i < 3; i++) { const x = 92 + i * 128 + (r % 2 ? 30 : 0), y = 74 + r * 66, pts = [[x - 62, y - 10], [x - 20, y - 15], [x + 28, y - 13], [x + 66, y - 24], [x + 68, y - 4], [x + 34, y + 4], [x + 64, y + 30], [x + 48, y + 38], [x + 8, y + 15], [x - 62, y + 12]].filter(q => q[0] > 20 && q[0] < 424).map(q => P(...q)); blob(g, pts, MUSC, MUSCE, 2); for (let q = -4; q <= 4; q++) line(g, ...P(x + q * 11, y - 10), ...P(x + q * 11, y + 9), '#eda098', 1.6); blob(g, oval(...P(x - 6, y), 10, 6.5), NUC, NUCE, 1.6); line(g, ...P(x - 62, y - 10), ...P(x - 62, y + 12), '#5f1f1c', 4); } }
    if (k === 2) { const f = wave(t); for (let r = 0; r < 6; r++) for (let i = 0; i < 3; i++) { const x = 90 + i * 128 + (r % 2 ? 62 : 0) - (r % 2 && i === 2 ? 0 : 0), y = 58 + r * 37, l = 64 * (1 - 0.22 * f), h = 13 * (1 + 0.3 * f); if (x > 380) continue; blob(g, [[x - l, y], [x - l * 0.5, y - h * 0.75], [x, y - h], [x + l * 0.5, y - h * 0.75], [x + l, y], [x + l * 0.5, y + h * 0.75], [x, y + h], [x - l * 0.5, y + h * 0.75]], '#e6938c', MUSCE, 2); blob(g, oval(x, y, 13, 5), NUC, NUCE, 1.6); } }
    say(g, ['long fibres, striped, many nuclei', 'branched cells, striped, one nucleus each', 'pointed cells, no stripes, one nucleus each'][k], 220, 276, ink, 'center', 13.5, '900');
  },
  b(g, p, t) {
    const k = Math.round(p.kind), span = [120, 5, 60][k]; head(g, ['IT PULLS, AND TIRES', 'IT BEATS, AND NEVER TIRES', 'SLOW WAVES, FOR HOURS'][k]); const [X, Y] = axes(g, [56, 50, 358, 176], k === 0 ? [0, 30, 60, 90, 120] : k === 1 ? [0, 1, 2, 3, 4, 5] : [0, 15, 30, 45, 60], [0, 25, 50, 75, 100], k === 1 ? 'seconds: a short piece of its work' : 'time (s)', 'pull (% of the strongest)');
    if (k === 0) { curve(g, v => pullAt(p, v), X, Y, 0, span, MUSC, 3.5); const v = strength(p); line(g, X(p.t), Y(0), X(p.t), Y(v), RUST, 1.6, [4, 4]); circ(g, X(p.t), Y(v), 8, '#fff'); circ(g, X(p.t), Y(v), 5.5, RUST); }
    else { g.beginPath(); for (let i = 0; i <= 260; i++) { const v = span * i / 260; i ? g.lineTo(X(v), Y(pullAt(p, v))) : g.moveTo(X(v), Y(pullAt(p, v))); } g.strokeStyle = MUSC; g.lineWidth = 3.5; g.stroke(); const now = t % span; circ(g, X(now), Y(pullAt(p, now)), 8, '#fff'); circ(g, X(now), Y(pullAt(p, now)), 5.5, RUST); }
    say(g, k === 0 ? `${fmt(strength(p), 0)}% is left of ${fmt(p.effort)}%` : k === 1 ? '72 beats a minute: a third pull, two thirds rest' : 'three waves a minute push the food on', 220, 284, ink, 'center', 13, '900');
  },
  msg: p => ['It pulls hard and fast when you want it to. A full pull tires it within a minute, a gentle one hardly at all.', 'Between two beats it rests for half a second. It has very many mitochondria and much blood, so it goes on for a lifetime.', 'It is weak and slow, but it can hold for hours. You can neither start nor stop it.'][Math.round(p.kind)]
});

// ---------- C8: an arm and its pair of muscles ----------
export const arm = twoPanels('arm', {
  chips: p => [[isPush(p) ? 'The hand pushes down' : 'The hand holds a weight', isPush(p) ? 'pushing down' : 'holding', C1], [`The ${working(p)} pulls with ${fmt(musclePull(p), 0)} N`, `${working(p)}: ${fmt(musclePull(p), 0)} N`, C2], [`The ${resting(p)} rests`, `${resting(p)} rests`, C4]],
  a(g, p, t) {
    head(g, isPush(p) ? 'STRAIGHTENING THE ARM' : 'BENDING THE ARM'); const sh = [150, 52], el = [150, 190], a = rad(p.bend), K = 460, dir = [Math.sin(a), -Math.cos(a)], P = (u, v) => [el[0] + dir[0] * u - dir[1] * v, el[1] + dir[1] * u + dir[0] * v], hand = P(146, 0), push = isPush(p), bi = push ? 0.15 : 1, tri = push ? 1 : 0.15;
    const S = 0.76, T = q => [150 + (q[0] - 150) * S, 48 + (q[1] - 52) * S]; g.save(); g.translate(...T([0, 0])); g.scale(S, S);   // small enough for a hand that hangs down with its load
    shape2(g, [[128, 44], [172, 44], [176, 120], [172, 196], [128, 200], [124, 120]], FLESH, FLESHE, 2); { const q = [P(-18, -15), P(60, -18), P(130, -11), P(130, 11), P(60, 16), P(-18, 15)]; shape2(g, q, FLESH, FLESHE, 2); circ(g, ...el, 23, FLESH); }
    const bone = (x1, y1, x2, y2, w) => { line(g, x1, y1, x2, y2, BONEE(), w + 3); line(g, x1, y1, x2, y2, BONE(), w); }; bone(...sh, el[0], el[1] - 6, 11); bone(...P(8, -4), ...P(128, -3), 7); bone(...P(-14, 6), ...P(128, 5), 7); circ(g, ...el, 11, BONE(), BONEE()); circ(g, ...sh, 14, BONE(), BONEE());
    const at = P(30, -9), at2 = P(-16, 5), belly = (A, B, off, on, c) => { const mx = (A[0] + B[0]) / 2, my = (A[1] + B[1]) / 2, dx = B[0] - A[0], dy = B[1] - A[1], L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L, w = 1500 / L * (0.75 + 0.45 * on), Q = (u, v) => [A[0] + dx * u + nx * v + nx * off * 4 * u * (1 - u), A[1] + dy * u + ny * v + ny * off * 4 * u * (1 - u)]; line(g, ...A, ...Q(0.24, 0), '#f3ead8', 5); line(g, ...Q(0.76, 0), ...B, '#f3ead8', 5); blob(g, [Q(0.16, 0), Q(0.32, w * 0.8), Q(0.5, w), Q(0.68, w * 0.8), Q(0.84, 0), Q(0.68, -w * 0.8), Q(0.5, -w), Q(0.32, -w * 0.8)], c, MUSCE, 2); return Q(0.5, 0); };
    const b1 = belly([sh[0] + 12, sh[1] - 4], at, -16, bi, push ? '#e9aaa4' : MUSC), b2 = belly([sh[0] - 14, sh[1] + 6], at2, 15, tri, push ? MUSC : '#e9aaa4');
    if (push) { line(g, hand[0] - 34, hand[1] + 13, hand[0] + 58, hand[1] + 13, '#8a5a34', 7); arrow(g, hand[0] + 46, hand[1] - 34, hand[0] + 46, hand[1] + 4, RUST, 4); } else if (p.load > 0) { const r = 9 + p.load; line(g, ...hand, hand[0], hand[1] + 12, '#33415c', 3); circ(g, hand[0], hand[1] + 12 + r, r, '#5d6b85', '#33415c'); }
    circ(g, ...hand, 13, FLESH, FLESHE); g.restore(); const c1 = T(b1), c2 = T(b2), e = T(el), h = T(hand), lx = Math.max(c1[0] + 30, 202);
    say(g, 'biceps', lx, 46, push ? muted : RUST, 'left', 13, '900'); line(g, lx - 3, 48, c1[0] + 5, c1[1] - 12, push ? muted : RUST, 1.5); say(g, 'triceps', 86, 74, push ? RUST : muted, 'right', 13, '900'); line(g, 89, 74, c2[0] - 5, c2[1] - 4, push ? RUST : muted, 1.5); say(g, 'hinge', 86, 190, GREEN, 'right', 12.5, '900'); line(g, 89, 188, e[0] - 7, e[1] + 5, GREEN, 1.5);
    if (!push && p.load > 0) say(g, `${fmt(p.load)} kg`, h[0] + (9 + p.load) * S + 7, h[1] + (21 + p.load) * S + 1, ink, 'left', 13, '900');
    (push ? ['The triceps is shorter', 'and pulls at the', 'elbow’s end'] : [`The biceps is ${fmt(shorter(p), 1)} cm`, 'shorter than in', 'a straight arm']).forEach((w, i) => say(g, w, 356, 60 + i * 19, ink, 'center', 13, '900'));
  },
  b(g, p) {
    head(g, 'HOW HARD DOES IT PULL?'); const top = isPush(p) ? 1500 : 1200, [X, Y] = axes(g, [62, 50, 346, 166], [0, 2, 4, 6, 8, 10], isPush(p) ? [0, 500, 1000, 1500] : [0, 300, 600, 900, 1200], isPush(p) ? 'push, as the weight of … kg' : 'load in the hand (kg)', 'force (N)');
    curve(g, v => Math.min(top, musclePull({ ...p, load: v })), X, Y, 0, 10, MUSC, 3.5); curve(g, v => v * 9.8, X, Y, 0, 10, INDIGO, 3); const v = musclePull(p); line(g, X(p.load), Y(p.load * 9.8), X(p.load), Y(v), muted, 1.5, [4, 4]); circ(g, X(p.load), Y(v), 8, '#fff'); circ(g, X(p.load), Y(v), 5.5, RUST);
    say(g, `the ${working(p)}`, X(5.2), Y(musclePull({ ...p, load: 5.2 })) - 20, RUST, 'right', 13, '900'); say(g, isPush(p) ? 'the push of the hand' : 'the weight of the load', 404, Y(98) - 12, INDIGO, 'right', 12.5, '900');
    say(g, p.load ? `${fmt(timesLoad(p), 1)} times the ${isPush(p) ? 'push of the hand' : 'weight of the load'}` : isPush(p) ? 'No push: the triceps rests too' : 'Even the empty forearm has to be held', 220, 284, ink, 'center', 13.5, '900');
  },
  msg: p => isPush(p) ? 'A muscle can only pull. To straighten the arm, the other partner has to pull on the other side of the hinge.' : 'The biceps is fixed close to the hinge, and the load hangs far from it. So it has to pull about ten times as hard.'
});
