// The electricity and magnetism animations (Phase 7, X19 to X22): charging by rubbing, electric field lines, a circuit
// builder, a wire's resistance, an electromagnet, and magnets with their field lines. The physics is in phys7.js.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';
import { BLUE, ORANGE, TEAL, GROUND, SLATE, RED, PURPLE, C1, C2, C3, C4, C5, say, dot, shape2, tone } from './kit.js';
import { play } from './scenes9.js';
import { rubbed, electrons, midField, partI, kitOf, METALS, wireR, clips, neutralAt } from '../app/engine/phys7.js';

const INK = '#263c5f', SOFT = '#657d9c', RUST = '#b5562a', WIRE = '#4d7194', PLUS = '#c0455a', MINUS = '#3f6deb';
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const sign = (g, x, y, s, r = 7) => { circ(g, x, y, r, s > 0 ? PLUS : MINUS); line(g, x - r * 0.5, y, x + r * 0.5, y, '#ffffff', 2); if (s > 0) line(g, x, y - r * 0.5, x, y + r * 0.5, '#ffffff', 2); };
// A line of words at the foot of a panel, on its own ground, so that field lines don't run through it.
const note = (g, s) => { rect(g, 70, 270, 300, 24, tone('#fbfdff', '#101c33'), 8); say(g, s, 220, 283, INK, 'center', 13, '850'); };
const signed = v => `${v > 0.005 ? '+' : ''}${fmt(v)}`;

// ---------- X19: rubbing ----------
export const rubAt = (p, t) => play(t, 1.2 + p.rubs * 0.35, 3);
export const rubbing = twoPanels('rubbing', {
  chips: p => [[`Rod ${signed(rubbed(p))} nC`, `Rod ${signed(rubbed(p))} nC`, C1], [`Cloth ${signed(-rubbed(p))} nC`, `Cloth ${signed(-rubbed(p))} nC`, C2], ['Together 0 nC', 'Together 0', C4]],
  a(g, p, t) {
    const s = rubAt(p, t), now = { ...p, rubs: p.rubs * s.q }, moved = Math.round(Math.abs(rubbed(now)) / 4), busy = t > 0 && s.q < 1, sx = busy ? 34 * Math.sin(t * 9) : 0, toRod = p.plastic === 1;
    say(g, toRod ? 'polythene rod' : 'glass rod', 16, 24, INK, 'left', 14, '850'); say(g, toRod ? 'woollen cloth' : 'silk cloth', 16, 150, INK, 'left', 14, '850');
    rect(g, 16, 44, 408, 44, toRod ? tone('#dfe8f5', '#31415c') : tone('#e6f5f7', '#2a4a55'), 18); shape2(g, [[60 + sx, 168], [92 + sx, 160], [356 + sx, 164], [382 + sx, 174], [370 + sx, 240], [340 + sx, 248], [84 + sx, 244], [58 + sx, 232]], toRod ? tone('#f3d9bd', '#5b4334') : tone('#eadcf6', '#46385e'));
    // twelve + and twelve − on each; electrons cross over, the + never move
    const spots = Array.from({ length: 12 }, (_, i) => i);
    for (const i of spots) { sign(g, 40 + i * 32, 58, 1); sign(g, 92 + sx + (i % 6) * 46, 182 + Math.floor(i / 6) * 34, 1); }
    const rod = 12 + (toRod ? moved : -moved), cloth = 12 - (toRod ? moved : -moved);
    for (let i = 0; i < rod; i++) sign(g, i < 12 ? 40 + i * 32 : 56 + (i - 12) * 32, i < 12 ? 76 : 98, -1, 6); for (let i = 0; i < cloth; i++) sign(g, i < 12 ? 114 + sx + (i % 6) * 46 : 100 + sx + (i - 12) * 27, i < 12 ? 186 + Math.floor(i / 6) * 34 : 254, -1, 6);
    if (busy) for (let i = 0; i < 3; i++) { const u = (t * 1.6 + i / 3) % 1, y = toRod ? 160 - 62 * u : 98 + 62 * u; sign(g, 150 + i * 70, y, -1, 6); }
    say(g, 'Only electrons (−) move.', 424, 24, RUST, 'right', 13, '850'); say(g, toRod ? 'wool → rod' : 'rod → silk', 424, 132, MINUS, 'right', 13.5, '900'); say(g, `${fmt(electrons(p) * 1000)} thousand million electrons moved`, 424, 280, SOFT, 'right', 12.5, '750');
  },
  b(g, p, t) {
    const q = rubbed({ ...p, rubs: p.rubs * rubAt(p, t).q }), X = v => 236 + v * 3.9, rows = [['rod', q], ['cloth', -q], ['both together', 0]];
    say(g, 'Charge (nC)', 18, 24, INK, 'left', 14.5, '900'); for (const v of [-40, -20, 0, 20, 40]) { line(g, X(v), 44, X(v), 238, v ? '#dce8f8' : '#8a9bb8', v ? 1 : 2.5); say(g, signed(v).replace('+0', '0'), X(v), 252, SOFT, 'center', 12, '750'); }
    rows.forEach(([n, v], i) => { const y = 62 + i * 60; say(g, n, 18, y - 6, INK, 'left', 13, '850'); rect(g, Math.min(X(0), X(v)), y + 4, Math.max(Math.abs(X(v) - X(0)), 3), 24, i === 2 ? TEAL : v > 0 ? PLUS : MINUS, 4); say(g, `${signed(v)} nC`, v >= 0 ? X(v) + 8 : X(v) - 8, y + 16, INK, v >= 0 ? (v > 24 ? 'left' : 'left') : 'right', 13.5, '900'); });
    say(g, 'What one gains, the other loses.', 220, 280, SOFT, 'center', 13, '800');
  },
  msg: () => 'Rubbing makes no charge. It moves electrons from one thing to the other.'
});

// ---------- field lines, for charges and for magnets' poles ----------
const fieldAt = (S, x, y) => { let a = 0, b = 0; for (const s of S) { const dx = x - s.x, dy = y - s.y, r2 = dx * dx + dy * dy + 1e-6, k = s.q / (r2 * Math.sqrt(r2)); a += k * dx; b += k * dy; } return [a, b]; };
// Follows the field from a starting point until it meets a pole, leaves the panel or runs out of steps.
function follow(S, x, y, dir, box, step = 3) {
  const pts = [[x, y]], u = (X, Y) => { const [a, b] = fieldAt(S, X, Y), m = Math.hypot(a, b) || 1; return [dir * a / m, dir * b / m]; };
  for (let i = 0; i < 420; i++) { const [a, b] = u(x, y), [c, d] = u(x + a * step / 2, y + b * step / 2); x += c * step; y += d * step; pts.push([x, y]); if (x < box[0] || y < box[1] || x > box[2] || y > box[3]) break; if (S.some(s => s.q * dir < 0 && Math.hypot(x - s.x, y - s.y) < s.r)) break; }
  return pts;
}
const drawn = new Map();
function linesOf(key, S, per, box, extra) {
  if (drawn.has(key)) return drawn.get(key);
  const out = [], total = k => S.filter(s => s.q * k > 0).reduce((a, s) => a + Math.abs(s.q), 0), from = total(1) >= total(-1) ? 1 : -1;
  for (const s of S) if (s.q * from > 0) { const n = Math.round(Math.abs(s.q) * per), a0 = s.a0 ?? Math.PI / n; for (let i = 0; i < n; i++) { const a = a0 + i * 2 * Math.PI / n; const L = follow(S, s.x + s.r * Math.cos(a), s.y + s.r * Math.sin(a), from, box); out.push(from > 0 ? L : L.reverse()); } }
  // Lines that arrive from far away, so that both kinds of pole look alike: only those that come in from outside the panel.
  for (const s of S) if (s.q * from < 0) { const n = Math.round(Math.abs(s.q) * per); for (let i = 0; i < n; i++) { const a = Math.PI - (s.a0 ?? Math.PI / n) + i * 2 * Math.PI / n, L = follow(S, s.x + s.r * Math.cos(a), s.y + s.r * Math.sin(a), -from, box), [x, y] = L[L.length - 1]; if (x < box[0] || y < box[1] || x > box[2] || y > box[3]) out.push(from > 0 ? L.reverse() : L); } }
  if (extra) out.push(...extra(S, box)); if (drawn.size > 40) drawn.clear(); drawn.set(key, out); return out;
}
// Lines with an arrowhead about half-way along the part that can be seen.
const drawLines = (g, L, c, w = 1.8, len = 110) => L.forEach(pts => { path(g, pts, c, w); const i = Math.min(Math.floor(pts.length * 0.5), Math.floor(len / 3)); if (pts.length < 12) return; const [x1, y1] = pts[i], [x2, y2] = pts[i + 1], a = Math.atan2(y2 - y1, x2 - x1); shape2(g, [[x2 + 7 * Math.cos(a), y2 + 7 * Math.sin(a)], [x2 + 6 * Math.cos(a + 2.4), y2 + 6 * Math.sin(a + 2.4)], [x2 + 6 * Math.cos(a - 2.4), y2 + 6 * Math.sin(a - 2.4)]], c); });

export const chargesOf = p => { const d = p.gap * 11; return [{ x: 220 - d / 2, y: 144, q: p.q1, r: 13, a0: Math.PI / Math.max(1, Math.abs(p.q1) * 5) }, { x: 220 + d / 2, y: 144, q: p.q2, r: 13 }].filter(s => s.q); };
export const efield = twoPanels('efield', {
  chips: p => [[`Left ${signed(p.q1)} nC`, `${signed(p.q1)} nC`, C2], [`Right ${signed(p.q2)} nC`, `${signed(p.q2)} nC`, C1], [`Half-way ${fmt(Math.abs(midField(p)))} kN/C`, `${fmt(Math.abs(midField(p)))} kN/C`, C4]],
  a(g, p, t) {
    if (p.plates) {
      const E = p.q1 - p.q2, d = p.gap * 11, x0 = 220 - d / 2, x1 = 220 + d / 2, n = Math.min(9, Math.abs(E) + 2); for (const [x, q] of [[x0, p.q1], [x1, p.q2]]) { rect(g, x - 5, 40, 10, 208, q > 0 ? PLUS : q < 0 ? MINUS : '#9aa7b8', 3); if (q) for (let i = 0; i < 6; i++) sign(g, x + (x === x0 ? -16 : 16), 60 + i * 34, q, 7); }
      if (E) for (let i = 0; i < n; i++) { const y = 56 + i * 176 / (n - 1); E > 0 ? arrow(g, x0 + 9, y, x1 - 9, y, TEAL, 2.2) : arrow(g, x1 - 9, y, x0 + 9, y, TEAL, 2.2); }
      if (E) { const u = (t * 0.22) % 1, x = E > 0 ? x0 + 14 + (d - 28) * u * u : x1 - 14 - (d - 28) * u * u; sign(g, x, 144 + 88 / (n - 1), 1, 8); }
      say(g, E ? 'between two plates: straight, evenly spaced lines' : 'equal plates: no field between them', 220, 276, INK, 'center', 13, '850'); return;
    }
    const S = chargesOf(p); if (!S.length) { say(g, 'No charges, no field', 220, 144, SOFT, 'center', 16, '850'); return; }
    drawLines(g, linesOf(`e${p.q1},${p.q2},${p.gap}`, S, 5, [-120, -160, 560, 450]), TEAL);
    { const L = linesOf(`e${p.q1},${p.q2},${p.gap}`, S, 5, [-120, -160, 560, 450]), pts = L[Math.min(1, L.length - 1)].filter(([x, y]) => x > 0 && y > 0 && x < 440 && y < 296), [x, y] = pts[Math.min(pts.length - 1, Math.floor(((t * 0.22) % 1) * pts.length))]; sign(g, x, y, 1, 7); }
    S.forEach(s => { circ(g, s.x, s.y, 9 + 2.4 * Math.abs(s.q), s.q > 0 ? PLUS : MINUS, '#ffffff'); say(g, s.q > 0 ? '+' : '−', s.x, s.y + 1, '#ffffff', 'center', 20, '900'); });
    note(g, 'arrows: the push on a small + charge');
  },
  b(g, p) {
    const d = p.gap, f = x => p.plates ? midField(p) : 9 * (p.q1 / Math.max(0.0001, (x / 100) ** 2) - p.q2 / Math.max(0.0001, ((d - x) / 100) ** 2)) / 1000, lo = d * 0.12, hi = d * 0.88, N = 60, v = Array.from({ length: N + 1 }, (_, i) => f(lo + (hi - lo) * i / N)), top = ticks(Math.max(10, ...v.map(Math.abs)), 2)[2], [X, Y] = axes(g, [62, 44, 354, 196], [0, d / 4, d / 2, 3 * d / 4, d].map(k => Number(k.toFixed(2))), [-top, -top / 2, 0, top / 2, top], 'distance from the left one (cm)', 'field to the right (kN/C)');
    path(g, v.map((y, i) => [X(lo + (hi - lo) * i / N), Y(y)]), BLUE, 4); dot(g, X(d / 2), Y(midField(p)), ORANGE); const y = Y(midField(p)); say(g, `half-way: ${fmt(midField(p))}`, X(d / 2), y < 90 ? y + 22 : y - 18, RUST, 'center', 13.5, '900');
  },
  msg: p => p.plates ? 'Between two charged plates the field is the same everywhere.' : 'Field lines leave + and end on −. Where they crowd, the push is stronger.'
});

// ---------- X20 and X21: the circuit builder ----------
const PART = ['', '10 Ω resistor', 'filament lamp', 'diode'];
export const partName = p => PART[p.part];
const zig = (g, x, y, w = 66, c = '#1f3b5c') => { const z = [[x - w / 2, y]]; for (let i = 0; i < 6; i++) z.push([x - w / 2 + 6 + i * (w - 12) / 5, y + (i % 2 ? 9 : -9)]); z.push([x + w / 2, y]); path(g, z, c, 3.2); };
function drawPart(g, part, x, y, I) {
  const K = '#1f3b5c'; line(g, x - 40, y, x + 40, y, '#ffffff', 8);
  if (part === 1) { line(g, x - 40, y, x - 33, y, WIRE, 4); line(g, x + 33, y, x + 40, y, WIRE, 4); zig(g, x, y); }
  else if (part === 2) { const glow = clamp(Math.abs(I) / 0.6); line(g, x - 40, y, x + 40, y, WIRE, 4); if (glow > 0.05) circ(g, x, y, 17 + 13 * glow, `rgba(255,214,77,${(0.45 * glow).toFixed(2)})`); circ(g, x, y, 17, glow > 0.05 ? '#fff3b1' : '#ffffff', K); line(g, x - 12, y - 12, x + 12, y + 12, K, 3); line(g, x + 12, y - 12, x - 12, y + 12, K, 3); }
  else { line(g, x - 40, y, x + 40, y, WIRE, 4); shape2(g, [[x - 13, y - 14], [x - 13, y + 14], [x + 11, y]], I > 0 ? '#ffd9c2' : '#ffffff', K, 3); line(g, x + 11, y - 14, x + 11, y + 14, K, 4); }
}
export const kit = twoPanels('kit', {
  chips: p => { const k = kitOf(p); return [[`Ammeter ${fmt(k.meter)} A`, `A: ${fmt(k.meter)} A`, C1], [`Voltmeter ${fmt(k.each)} V`, `V: ${fmt(k.each)} V`, C5], [`Each part ${fmt(k.power)} W`, `${fmt(k.power)} W each`, C2]]; },
  a(g, p, t) {
    const k = kitOf(p), K = '#1f3b5c', L = (a, b, c, d) => line(g, a, b, c, d, WIRE, 4.5), x0 = 52, x1 = 396, top = 100, low = 236, par = p.second === 2, ser = p.second === 1, y2 = 166;
    L(x0, top, x1, top); L(x1, top, x1, low); L(x1, low, x0, low); L(x0, low, x0, top); if (par) { L(130, top, 130, y2); L(130, y2, 318, y2); L(318, y2, 318, top); circ(g, 130, top, 5, WIRE); circ(g, 318, top, 5, WIRE); }
    // the battery, in the bottom wire: + on the right (left when turned round), so current goes round
    const n = Math.abs(p.cells), w = 24, bx = 224 - (n - 1) * w / 2; if (n) { line(g, bx - 12, low, bx + (n - 1) * w + 12, low, '#ffffff', 9); for (let i = 0; i < n; i++) { const x = bx + i * w, f = p.cells > 0 ? 1 : -1; line(g, x - 5 * f, low - 19, x - 5 * f, low + 19, K, 3); line(g, x + 5 * f, low - 10, x + 5 * f, low + 10, K, 7); if (i < n - 1) L(x + 5, low, x + w - 5, low); } L(bx - 14, low, bx - 5, low); L(bx + (n - 1) * w + 5, low, bx + (n - 1) * w + 14, low); say(g, '+', p.cells > 0 ? bx - 18 : bx + (n - 1) * w + 18, low - 16, RED, 'center', 16, '900'); } else say(g, 'no cells: only wire', 224, low + 20, SOFT, 'center', 12.5, '800');
    say(g, n ? `${n} × 1.5 V = ${fmt(Math.abs(k.V))} V${p.cells < 0 ? ', turned round' : ''}` : '', 224, low + 38, INK, 'center', 13.5, '850');
    // the charge going round: the same everywhere in one loop, shared where the wire splits
    const run = (pts, I, m) => { if (Math.abs(I) < 0.002) return; let len = 0; const seg = pts.slice(1).map((q, i) => { const l = Math.hypot(q[0] - pts[i][0], q[1] - pts[i][1]); len += l; return l; }); for (let i = 0; i < m; i++) { let s = (((i / m + t * 0.3 * I * 340 / len) % 1) + 1) % 1 * len, j = 0; while (j < seg.length - 1 && s > seg[j]) s -= seg[j++]; const f = s / seg[j]; circ(g, pts[j][0] + (pts[j + 1][0] - pts[j][0]) * f, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * f, 4, '#14aaa5'); } };
    if (par) { run([[318, top], [x1, top], [x1, low], [x0, low], [x0, top], [130, top]], k.main, 18); run([[130, top], [318, top]], k.I, 5); run([[130, top], [130, y2], [318, y2], [318, top]], k.I, 8); } else run([[x0, top], [x1, top], [x1, low], [x0, low], [x0, top]], k.main, 24);
    const xa = ser ? 176 : 224; drawPart(g, p.part, xa, top, k.I); if (ser) drawPart(g, p.part, 290, top, k.I); if (par) drawPart(g, p.part, 224, y2, k.I);
    // voltmeter across the first part
    const vy = 40; line(g, xa - 44, top, xa - 44, vy, WIRE, 2.5); line(g, xa + 44, top, xa + 44, vy, WIRE, 2.5); line(g, xa - 44, vy, xa + 44, vy, WIRE, 2.5); circ(g, xa, vy, 17, '#ffffff', K); say(g, 'V', xa, vy + 1, K, 'center', 15, '900'); say(g, `${fmt(k.each)} V`, xa + 52, vy, INK, 'left', 14.5, '900');
    const [mx, my] = p.meter === 1 ? [x0, 168] : p.meter === 2 ? [x1, 168] : par ? [288, y2] : [342, top]; circ(g, mx, my, 17, '#ffffff', K); say(g, 'A', mx, my + 1, K, 'center', 15, '900'); say(g, `${fmt(k.meter)} A`, p.meter === 1 ? mx + 24 : p.meter === 2 ? mx - 24 : mx, p.meter < 3 ? my : my + 29, INK, p.meter === 1 ? 'left' : p.meter === 2 ? 'right' : 'center', 14.5, '900');
    say(g, PART[p.part] + (ser ? ' × 2, in series' : par ? ' × 2, in parallel' : ''), par ? 224 : xa + (ser ? 57 : 0), par ? y2 + 32 : top + 34, INK, 'center', 13, '850');
  },
  b(g, p) {
    const k = kitOf(p), [X, Y] = axes(g, [50, 40, 366, 206], [-9, -6, -3, 0, 3, 6, 9], [-1, -0.5, 0, 0.5, 1], 'voltage across one part (V)', 'current through it (A)'), cs = ['', BLUE, ORANGE, PURPLE]; line(g, X(0), 40, X(0), 246, '#8a9bb8', 2);
    for (const q of [1, 2, 3].filter(q => q !== p.part)) curve(g, v => partI(q, v), X, Y, -9, 9, '#c5d2ee', 2.5); curve(g, v => partI(p.part, v), X, Y, -9, 9, cs[p.part], 4);
    [['resistor', -5.2, -0.72, 1], ['lamp', -8.6, -0.46, 2], ['diode', -8.6, 0.12, 3]].forEach(([n, x, y, q]) => say(g, n, X(x), Y(y), q === p.part ? cs[q] : SOFT, 'left', 13, q === p.part ? '900' : '750'));
    path(g, [[X(k.each), Y(0)], [X(k.each), Y(k.I)], [X(0), Y(k.I)]], '#b9a48c', 2, [4, 5]); dot(g, X(k.each), Y(k.I), RED); say(g, k.I && k.each ? `R = V ÷ I = ${fmt(k.each / k.I)} Ω` : 'no current', 60, 58, RUST, 'left', 14, '900');
  },
  msg: p => p.second === 2 ? 'Two paths: each part gets the full voltage, and the battery gives twice the current.' : p.second === 1 ? 'One path: the voltage is shared, so each part gets less current than one alone.' : 'The current is the same all the way round one loop. A lamp does not use it up.'
});

// ---------- X21: the resistance of a wire ----------
export const metalName = p => METALS[p.metal - 1][0];
export const wire = twoPanels('wire', {
  chips: p => { const R = wireR(p); return [[`Resistance ${fmt(R)} Ω`, `R = ${fmt(R)} Ω`, C2], [`${p.length} m of ${metalName(p)}`, `${p.length} m ${metalName(p)}`, C5], [`Diameter ${fmt(p.dia)} mm`, `${fmt(p.dia)} mm thick`, C1]]; },
  a(g, p, t) {
    const R = wireR(p), len = 90 + p.length * 130, x0 = 24, y = 120, h = 10 + p.dia * 46, c = ['#d98b4a', '#b9b3a4', '#9aa7b8'][p.metal - 1], n = Math.round(len * h / 260);
    say(g, `inside the wire: ${metalName(p)}`, 16, 24, INK, 'left', 14, '850'); rect(g, x0, y - h / 2, len, h, c, 4); g.save(); g.beginPath(); g.rect(x0, y - h / 2, len, h); g.clip();
    for (let x = x0 + 9; x < x0 + len; x += 19) for (let k = -2; k <= 2; k++) { const yy = y + k * 15; if (Math.abs(yy - y) < h / 2 + 3) circ(g, x + (k % 2 ? 9 : 0), yy + Math.sin(t * 7 + x + k), 4.4, 'rgba(255,255,255,0.65)'); }
    const v = 30 * clamp(1 / (0.4 + R / 25), 0.2, 2.2); for (let i = 0; i < n; i++) circ(g, x0 + ((i * 47.3 + t * v) % len), y - h / 2 + 4 + (i * 29.7) % Math.max(1, h - 8), 2.6, '#1f56c9'); g.restore();
    circ(g, 390, 58, 8 + p.dia * 32, c, '#ffffff'); say(g, 'cut across', 344, 40, SOFT, 'right', 12, '750'); say(g, `${fmt(p.length)} m`, x0 + len / 2, y + 52, INK, 'center', 14, '900'); line(g, x0, y + 38, x0 + len, y + 38, INK, 2); line(g, x0, y + 33, x0, y + 43, INK, 2); line(g, x0 + len, y + 33, x0 + len, y + 43, INK, 2);
    const V = 3, I = Math.min(V / R, 99); for (const [x, s, val] of [[90, 'V', '3.0 V'], [236, 'A', `${fmt(I)} A`]]) { circ(g, x, 236, 20, '#ffffff', '#1f3b5c'); say(g, s, x, 237, '#1f3b5c', 'center', 16, '900'); say(g, val, x + 28, 237, INK, 'left', 15, '900'); } say(g, `R = V ÷ I = ${fmt(R)} Ω`, 220, 278, RUST, 'center', 14.5, '900');
  },
  b(g, p) {
    const f = d => wireR({ ...p, dia: d }), top = ticks(Math.max(f(0.3), wireR(p) * 1.1)), [X, Y] = axes(g, [58, 40, 358, 206], [0, 0.2, 0.4, 0.6, 0.8, 1], top, 'diameter of the wire (mm)', 'resistance (Ω)'), a = Math.max(0.15, Math.sqrt(f(1) / top[4]));
    curve(g, f, X, Y, a, 1, BLUE, 4); path(g, [[X(p.dia), Y(0)], [X(p.dia), Y(f(p.dia))], [X(0), Y(f(p.dia))]], '#b9a48c', 2, [4, 5]); dot(g, X(p.dia), Y(f(p.dia)), ORANGE); say(g, `${fmt(f(p.dia))} Ω`, clamp(X(p.dia) + 12, 60, 340), Y(f(p.dia)) - 14, RUST, 'left', 14, '900');
    say(g, 'twice as thick: a quarter', 412, 60, INK, 'right', 13, '850'); say(g, 'twice as long: double', 412, 80, INK, 'right', 13, '850');
  },
  msg: () => 'A thicker wire has more room for electrons to pass. A longer one puts more atoms in their way.'
});

// ---------- X22: an electromagnet ----------
const CORE = ['', 'air', 'soft iron', 'steel'];
export const coreName = p => CORE[p.core];
export const electro = twoPanels('electro', {
  chips: p => [[`${clips(p)} paper clips`, `${clips(p)} clips`, C4], [`${p.turns} turns, ${fmt(p.current)} A`, `${p.turns} turns, ${fmt(p.current)} A`, C1], [`Core: ${CORE[p.core]}`, CORE[p.core], C5]],
  a(g, p, t) {
    const n = clips(p), on = p.turns && p.current, m = Math.max(0, Math.round(p.turns / 14)), x0 = 120, x1 = 320, y = 78, c = ['', tone('#eef3fb', '#26364f'), '#8d9bb0', '#6b7f9b'][p.core];
    rect(g, x0 - 26, y - 16, x1 - x0 + 52, 32, c, 4); if (p.core === 1) { g.strokeStyle = '#b9c6da'; g.setLineDash([5, 5]); g.lineWidth = 1.5; g.strokeRect(x0 - 26, y - 16, x1 - x0 + 52, 32); g.setLineDash([]); }
    for (let i = 0; i < m; i++) { const x = x0 + 4 + i * (x1 - x0 - 8) / Math.max(1, m - 1 || 1); g.strokeStyle = '#c9773a'; g.lineWidth = 4.5; g.beginPath(); g.ellipse(x, y, 5, 25, 0, -1.7, 1.7); g.stroke(); if (on) { const u = ((t * 0.5 * p.current + i * 0.1) % 1 + 1) % 1, a = -1.7 + 3.4 * u; circ(g, x + 5 * Math.cos(a), y + 25 * Math.sin(a), 3, '#14aaa5'); } }
    path(g, [[x0 + 2, y + 26], [x0 + 2, 128], [60, 128], [60, 240], [84, 240]], '#c9773a', 3); path(g, [[x1 - 2, y + 26], [x1 - 2, 128], [150, 128], [150, 240], [124, 240]], '#c9773a', 3); const f = p.current < 0 ? -1 : 1; line(g, 98, 224, 98, 256, INK, f > 0 ? 3 : 7); line(g, 110, 224, 110, 256, INK, f > 0 ? 7 : 3); say(g, on ? `${fmt(Math.abs(p.current))} A` : 'switched off', 104, 274, INK, 'center', 13, '850');
    const pole = on || p.core === 3; if (pole) { const N = p.current >= 0; say(g, N ? 'N' : 'S', x1 + 36, y - 30, N ? RED : BLUE, 'center', 20, '900'); say(g, N ? 'S' : 'N', x0 - 36, y - 30, N ? BLUE : RED, 'center', 20, '900'); }
    // clips hang in chains from the right-hand pole; the rest lie on the bench
    const total = 30, chain = 4, clip = (x, yy, a) => { g.save(); g.translate(x, yy); g.rotate(a); g.strokeStyle = SLATE; g.lineWidth = 2; g.beginPath(); g.roundRect ? g.roundRect(-4, -9, 8, 18, 4) : g.rect(-4, -9, 8, 18); g.stroke(); g.beginPath(); g.moveTo(0, -5); g.lineTo(0, 6); g.stroke(); g.restore(); };
    for (let i = 0; i < Math.min(n, total); i++) clip(x1 - 4 + (i % 8) * 11 - 34 + 14, y + 27 + Math.floor(i / 8) * 17, 0.06 * Math.sin(t * 2 + i)); line(g, 190, 262, 430, 262, GROUND, 4); for (let i = Math.min(n, total); i < total; i++) clip(200 + (i % 15) * 15, 252 - Math.floor(i / 15) * 9, 1.4 + (i % 3) * 0.2);
    say(g, on ? '' : p.core === 3 ? 'steel stays magnetised' : 'no current: every clip has dropped', 300, 212, RUST, 'center', 13, '850');
  },
  b(g, p) {
    const N = Math.max(p.turns, 1), f = (core, I) => core === 1 ? N * Math.abs(I) / 400 : core === 2 ? N * Math.abs(I) * 0.05 : Math.max(4, N * Math.abs(I) * 0.035), top = ticks(Math.max(6, f(2, 3))), [X, Y] = axes(g, [50, 40, 366, 206], [-3, -2, -1, 0, 1, 2, 3], top, 'current (A), minus: the other way round', 'paper clips lifted'); line(g, X(0), 40, X(0), 246, '#8a9bb8', 1.5);
    for (const q of [1, 2, 3]) path(g, Array.from({ length: 61 }, (_, i) => { const I = -3 + i / 10; return [X(I), Y(f(q, I))]; }), q === p.core ? BLUE : '#c5d2ee', q === p.core ? 4 : 2.5); dot(g, X(p.current), Y(clips(p)), ORANGE);
    say(g, 'soft iron', X(0) + 6, 58, p.core === 2 ? BLUE : SOFT, 'left', 13, '850'); say(g, 'steel', X(0) + 6, Y(4) - 12, p.core === 3 ? BLUE : SOFT, 'left', 13, '850'); say(g, 'air', X(1.6), Y(0) - 11, p.core === 1 ? BLUE : SOFT, 'left', 13, '850');
  },
  msg: p => p.core === 3 ? 'Steel is a permanent magnet once it has been magnetised, so some clips stay on.' : 'Either end lifts the clips, whichever way the current goes: it makes the opposite pole in each clip.'
});

// ---------- X22: magnets and their field lines ----------
const SETUP = ['', 'one bar magnet', 'N facing S', 'N facing N', 'a magnet in the Earth’s field'];
export const setupName = p => SETUP[p.setup];
const polesOf = p => { const d = p.gap * 9, L = 86; if (p.setup === 1) return { S: [{ x: 160, y: 144, q: -p.strength, r: 9 }, { x: 280, y: 144, q: p.strength, r: 9, a0: 0.26 }], bars: [[160, 280, -1]] }; const s = p.setup === 2 ? 1 : -1; return { S: [{ x: 220 - d / 2 - L, y: 144, q: -p.strength, r: 9 }, { x: 220 - d / 2, y: 144, q: p.strength, r: 9, a0: 0.2 }, { x: 220 + d / 2, y: 144, q: -s * p.strength, r: 9 }, { x: 220 + d / 2 + L, y: 144, q: s * p.strength, r: 9, a0: 0.3 }], bars: [[220 - d / 2 - L, 220 - d / 2, -1], [220 + d / 2, 220 + d / 2 + L, s > 0 ? -1 : 1]] }; };
const bar = (g, x0, x1, y, left) => { const m = (x0 + x1) / 2; rect(g, x0 - 10, y - 15, m - x0 + 10, 30, left < 0 ? BLUE : RED, 3); rect(g, m, y - 15, x1 - m + 10, 30, left < 0 ? RED : BLUE, 3); say(g, left < 0 ? 'S' : 'N', x0 + 6, y + 1, '#ffffff', 'center', 16, '900'); say(g, left < 0 ? 'N' : 'S', x1 - 6, y + 1, '#ffffff', 'center', 16, '900'); };
const compass = (g, x, y, a, r = 12) => { circ(g, x, y, r, '#ffffff', INK); shape2(g, [[x + (r - 3) * Math.cos(a), y + (r - 3) * Math.sin(a)], [x + 3.4 * Math.cos(a + 1.57), y + 3.4 * Math.sin(a + 1.57)], [x + 3.4 * Math.cos(a - 1.57), y + 3.4 * Math.sin(a - 1.57)]], RED); shape2(g, [[x - (r - 3) * Math.cos(a), y - (r - 3) * Math.sin(a)], [x + 3.4 * Math.cos(a + 1.57), y + 3.4 * Math.sin(a + 1.57)], [x + 3.4 * Math.cos(a - 1.57), y + 3.4 * Math.sin(a - 1.57)]], '#8a9bb8'); };
const compassAt = (p, t) => { const q = t * 0.35 - 1.2, R = p.setup === 1 ? [116, 78] : [96, 96]; return { x: 220 + R[0] * Math.cos(q), y: 144 + R[1] * Math.sin(q) }; };
export const compassNow = (p, t) => { if (p.setup === 4) return null; const { x, y } = compassAt(p, t); return 1e4 * Math.hypot(...fieldAt(polesOf(p).S, x, y)); };
export const bfield = twoPanels('bfield', {
  chips: p => p.setup === 4 ? [['Magnet’s N pole points north', 'N pole north', C1], [`Neutral points ${fmt(neutralAt(p))} cm away`, `${fmt(neutralAt(p))} cm away`, C4]] : [[SETUP[p.setup][0].toUpperCase() + SETUP[p.setup].slice(1), SETUP[p.setup], C1], [p.setup === 1 ? 'Lines run from N to S outside' : p.setup === 2 ? 'They attract' : 'They repel', p.setup === 1 ? 'N to S outside' : p.setup === 2 ? 'Attract' : 'Repel', C4]],
  a(g, p, t) {
    if (p.setup === 4) {
      // a short magnet, N pole up the page (north), in the Earth's steady field; 7 px to a centimetre
      const k = 7, r = neutralAt(p) * k, cx = 220, cy = 146, M = 0.4 * p.strength * 1e-7, B = (X, Y) => { const x = (X - cx) / k / 100, y = (cy - Y) / k / 100, R = Math.hypot(x, y) + 1e-6, a = 3 * M * y / R ** 5; return [a * x, a * y - M / R ** 3 + 3.6e-5]; };
      const key = `earth${p.strength}`; if (!drawn.has(key)) { const L = [], go = (x, y, dir) => { const pts = [[x, y]]; for (let i = 0; i < 260; i++) { const [a, b] = B(x, y), m = Math.hypot(a, b) || 1; x += dir * 3 * a / m; y -= dir * 3 * b / m; pts.push([x, y]); if (x < -20 || x > 460 || y < -20 || y > 310 || (Math.abs(x - cx) < 10 && Math.abs(y - cy) < 26)) break; } return dir > 0 ? pts : pts.reverse(); }; for (let x = 14; x < 440; x += 34) L.push(go(x, 305, 1)); for (const a of [0.35, 0.7, 1.05, 1.35]) for (const s of [1, -1]) L.push(go(cx + s * 11 * Math.sin(a) * 1.4, cy - 27, 1)); drawn.set(key, L); }
      drawLines(g, drawn.get(key), TEAL, 1.6, 150); rect(g, cx - 8, cy - 25, 16, 25, RED, 2); rect(g, cx - 8, cy, 16, 25, BLUE, 2); say(g, 'N', cx, cy - 13, '#ffffff', 'center', 13, '900'); say(g, 'S', cx, cy + 13, '#ffffff', 'center', 13, '900');
      for (const s of [1, -1]) { const x = cx + s * r; line(g, x - 7, cy - 7, x + 7, cy + 7, ORANGE, 4); line(g, x - 7, cy + 7, x + 7, cy - 7, ORANGE, 4); } note(g, '× neutral points: the two fields cancel'); arrow(g, 24, 86, 24, 30, INK, 3); say(g, 'north', 34, 36, INK, 'left', 13, '850'); return;
    }
    const { S, bars } = polesOf(p); drawLines(g, linesOf(`b${p.setup},${p.gap},${p.strength}`, S, (8 + 4 * p.strength) / p.strength, [-160, -200, 600, 490]), TEAL); bars.forEach(([a, b, l]) => bar(g, a, b, 144, l));
    // a compass carried round the magnet
    const { x, y } = compassAt(p, t), [a, b] = fieldAt(S, x, y); compass(g, x, y, Math.atan2(b, a), 15); note(g, 'the compass points along the line it is on');
  },
  b(g, p) {
    if (p.setup < 4) { const { S, bars } = polesOf(p); say(g, 'Small compasses all round', 18, 22, INK, 'left', 14, '900'); for (let y = 48; y < 270; y += 40) for (let x = 26; x < 430; x += 43) { if (bars.some(([a, b]) => x > a - 26 && x < b + 26 && Math.abs(y - 144) < 30)) continue; const [a, b] = fieldAt(S, x, y); compass(g, x, y, Math.atan2(b, a), 13); } bars.forEach(([a, b, l]) => bar(g, a, b, 144, l)); return; }
    const f = r => 0.4 * p.strength * 1e-7 / (r / 100) ** 3 * 1e6, [X, Y] = axes(g, [56, 40, 360, 206], [0, 5, 10, 15, 20, 25], [0, 50, 100, 150, 200], 'distance east or west of the magnet (cm)', 'strength of the field (μT)'), a = Math.cbrt(0.4 * p.strength * 1e-7 / 200e-6) * 100, r = neutralAt(p);
    curve(g, f, X, Y, a, 25, BLUE, 4); line(g, X(0), Y(36), X(25), Y(36), RED, 3); say(g, 'the Earth, 36 μT the other way', 412, Y(36) - 13, RED, 'right', 13, '850'); say(g, 'the magnet', X(a) + 14, 60, BLUE, 'left', 13, '850'); dot(g, X(r), Y(36), ORANGE); say(g, `equal at ${fmt(r)} cm`, X(r) + 12, Y(36) - 36, RUST, 'left', 13.5, '900');
  },
  msg: p => p.setup === 4 ? 'At a neutral point the two fields are equal and opposite, so a compass there points anywhere.' : 'Field lines never cross. They crowd together at the poles, where the field is strongest.'
});
