// The fluids animations (Phase 7, X2 to X4): a gauge that sinks into a tank, a hydraulic press, a mercury barometer carried
// up a mountain, and a block lowered into water on a balance. Two panels each; the numbers agree with src/app/engine/predict.js.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';
import { BLUE, ORANGE, TEAL, GROUND, SLATE, RED, G, C1, C2, C3, C4, C5, say, dot, shape2, person } from './kit.js';

// 40 000 rather than 40000.
const big = v => fmt(v).replace(/^\d{5,}/, d => d.replace(/\B(?=(\d{3})+$)/g, ' '));
const clamp = v => Math.max(0, Math.min(1, v));
// Each one moves for `go` seconds, then rests for `hold`, and starts again. At time 0 it shows the end, where the idea is.
export const play = (t, go, hold) => { const u = t % (go + hold); return { q: t ? clamp(u / go) : 1, run: Math.floor(t / (go + hold)) }; };
const waves = (g, x0, x1, y, t, c = '#52b2ec') => path(g, Array.from({ length: 31 }, (_, i) => { const x = x0 + (x1 - x0) * i / 30; return [x, y + 1.6 * Math.sin(x / 13 + t * 2)]; }), c, 3);

// ---------- X2: pressure grows with depth ----------
export const liquidP = p => p.liquid * G * p.depth / 1000;   // kPa, from the liquid alone
export const sinkAt = t => play(t, 2.8, 3.2);
export const pressure = twoPanels('pressure', {
  chips: p => [[`Depth ${fmt(p.depth)} m`, `${fmt(p.depth)} m deep`, C1], [`Liquid ${p.liquid} kg/m³`, `${p.liquid} kg/m³`, C5], [`Pressure ${fmt(liquidP(p))} kPa`, `${fmt(liquidP(p))} kPa`, C2]],
  a(g, p, t) {
    const top = 56, M = 18, base = 288, cx = 196, half = 34 + 22 * p.width, d = p.depth * sinkAt(t).q, y = top + d * M, P = liquidP({ ...p, depth: d }), k = (p.liquid - 700) / 600;
    rect(g, cx - half - 7, top - 18, 2 * half + 14, base - top + 25, '#cfdbe8', 6); rect(g, cx - half, top - 18, 2 * half, base - top + 18, '#ffffff'); rect(g, cx - half, top, 2 * half, base - top, k < 0.34 ? '#f6ecc9' : '#bbe0f6');
    if (k > 0.6) rect(g, cx - half, top, 2 * half, base - top, 'rgba(47,120,200,0.16)');
    waves(g, cx - half, cx + half, top, t);
    line(g, cx, 14, cx, y - 9, SLATE, 2);
    const r = 11, len = 7 + 30 * P / 127.4;
    if (P > 0.4) for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4 + Math.PI / 8, c = Math.cos(a), s = Math.sin(a); arrow(g, cx + c * (r + 3 + len), y + s * (r + 3 + len), cx + c * (r + 2), y + s * (r + 2), ORANGE, 3); }
    circ(g, cx, y, r, '#fff', '#263c5f'); circ(g, cx, y, 3, '#263c5f');
    line(g, 396, top, 396, top + 10 * M, GROUND, 2); for (let i = 0; i <= 10; i += 2) { line(g, 390, top + i * M, 396, top + i * M, GROUND, 2); say(g, i ? `${i} m` : '0', 402, top + i * M, '#657d9c', 'left', 12, '750'); }
    line(g, 382, y, 396, y, ORANGE, 4);
    say(g, `${fmt(P)} kPa`, 18, 26, '#b5562a', 'left', 17, '900'); say(g, `tank ${p.width} m wide`, 376, 26, '#657d9c', 'right', 12.5, '750');
  },
  b(g, p, t) {
    const [X, Y] = axes(g, [56, 40, 360, 206], [0, 2, 4, 6, 8, 10], [0, 20, 40, 60, 80, 100, 120, 140], 'depth (m)', 'pressure from the liquid (kPa)'), d = p.depth * sinkAt(t).q;
    if (p.liquid !== 1000) curve(g, x => 9.8 * x, X, Y, 0, 10, '#9fb0c8', 2, [5, 5]);
    curve(g, x => p.liquid * G * x / 1000, X, Y, 0, 10, BLUE, 4); dot(g, X(d), Y(liquidP({ ...p, depth: d })), ORANGE);
    say(g, `${fmt(p.liquid * G / 1000)} kPa more for each metre`, 68, 60, '#263c5f', 'left', 13); if (p.liquid !== 1000) say(g, 'dashed: fresh water', 68, 78, '#657d9c', 'left', 12, '750');
    say(g, 'The air above adds about 100 kPa.', 412, 232, '#657d9c', 'right', 12, '750');
  },
  msg: () => 'Twice the depth, twice the pressure from the liquid, whatever the width of the tank. It pushes from every side.'
});

// ---------- X2: a hydraulic press ----------
const STROKE = 20;   // cm that the small piston is pushed down
export const lifted = p => p.push * p.large / p.small;
export const pumpAt = t => play(t, 2.4, 1.8);
export const press = twoPanels('press', {
  chips: p => [[`Push ${p.push} N on ${p.small} cm²`, `${p.push} N on ${p.small} cm²`, C2], [`Pressure ${fmt(p.push / p.small)} N/cm²`, `${fmt(p.push / p.small)} N/cm²`, C1], [`Lifts ${big(lifted(p))} N`, `Lifts ${big(lifted(p))} N`, C4]],
  a(g, p, t) {
    const q = pumpAt(t).q, w1 = 10 * Math.sqrt(p.small), w2 = 9 * Math.sqrt(p.large), x1 = 62, x2 = 304, base = 268, px = 3.2, y1 = 128 + STROKE * px * q, up = STROKE * p.small / p.large, y2 = 176 - up * px * q, L = '#a9d6f2';
    rect(g, x1 - w1 / 2 - 6, 104, w1 + 12, base - 98, '#8a9bb8', 4); rect(g, x2 - w2 / 2 - 6, 118, w2 + 12, base - 112, '#8a9bb8', 4); rect(g, x1 - w1 / 2 - 6, 226, x2 - x1 + w1 / 2 + w2 / 2 + 12, base - 220, '#8a9bb8', 4);
    rect(g, x1 - w1 / 2, 100, w1, base - 100, '#ffffff'); rect(g, x2 - w2 / 2, 114, w2, base - 114, '#ffffff');
    rect(g, x1 - w1 / 2, y1, w1, base - y1, L); rect(g, x2 - w2 / 2, y2, w2, base - y2, L); rect(g, x1 - w1 / 2, 232, x2 - x1 + w1 / 2 + w2 / 2, base - 232, L);
    rect(g, x1 - w1 / 2, y1 - 9, w1, 9, SLATE); line(g, x1, y1 - 9, x1, y1 - 40, SLATE, 5); rect(g, x2 - w2 / 2, y2 - 11, w2, 11, SLATE);
    arrow(g, x1, y1 - 88, x1, y1 - 44, ORANGE, 5); const bw = Math.min(w2, 96); rect(g, x2 - bw / 2, y2 - 65, bw, 52, '#efaa7e', 6); say(g, 'load', x2, y2 - 39, '#7a4423', 'center', 14);
    say(g, `${p.push} N`, x1, y1 - 101, '#b5562a', 'center', 14.5, '900'); say(g, `holds up ${big(lifted(p))} N`, x2, 24, TEAL, 'center', 15.5, '900'); say(g, `and rises ${fmt(up)} cm`, x2, 45, '#657d9c', 'center', 12.5, '750');
    for (const [x, y] of [[x1, 212], [x2 - w2 / 4, 212], [x2 + w2 / 4, 212]]) arrow(g, x, x === x1 ? 196 : 222, x, x === x1 ? 216 : 202, BLUE, 3);
    const sx = x1 + w1 / 2 + 16; if (q > 0.2) { line(g, sx - 5, 128, sx + 5, 128, '#657d9c', 2); line(g, sx, 128, sx, y1, '#657d9c', 2); line(g, sx - 5, y1, sx + 5, y1, '#657d9c', 2); } say(g, `down ${STROKE} cm`, sx + 10, 160, '#657d9c', 'left', 12.5, '750'); say(g, 'the same pressure everywhere in the liquid', 12, 284, '#34598e', 'left', 12.5, '750');
  },
  b(g, p) {
    const P = p.push / p.small, ys = ticks(P * 400), [X, Y] = axes(g, [66, 40, 350, 206], [0, 100, 200, 300, 400], ys, 'area of the large piston (cm²)', 'force on the load (N)');
    curve(g, x => P * x, X, Y, 0, 400, BLUE, 4); path(g, [[X(p.large), Y(0)], [X(p.large), Y(lifted(p))], [X(0), Y(lifted(p))]], '#b9a48c', 2, [5, 5]); dot(g, X(p.large), Y(lifted(p)), ORANGE);
    say(g, `${fmt(P)} N/cm² × ${p.large} cm² = ${big(lifted(p))} N`, 76, 58, '#263c5f', 'left', 13.5, '850'); say(g, `${fmt(p.large / p.small)} times the push`, 76, 77, '#657d9c', 'left', 12.5, '750');
  },
  msg: () => 'The liquid passes the same pressure on to both pistons, so the larger one gets a larger force. It also moves less.'
});

// ---------- X3: a barometer on a mountain ----------
export const airAt = (sea, km) => sea * Math.pow(1 - 0.0225577 * km, 5.25588);   // hPa: the standard atmosphere
export const column = hPa => hPa / 13.328;   // cm of mercury: p = hρg with 13 600 kg/m³
export const climbAt = t => play(t, 3.4, 3);
export const barometer = twoPanels('barometer', {
  chips: p => { const P = airAt(p.sea, p.height); return [[`Height ${fmt(p.height)} km`, `${fmt(p.height)} km up`, C1], [`Air pressure ${P.toFixed(0)} hPa`, `${P.toFixed(0)} hPa`, C2], [`Mercury column ${column(P).toFixed(1)} cm`, `${column(P).toFixed(1)} cm`, C3]]; },
  a(g, p, t) {
    const h = p.height * climbAt(t).q, P = airAt(p.sea, h), c = column(P), S = 2.1, y0 = 250, w = 5 + 0.9 * p.tube, x = 112, top = y0 - 96 * S, yc = y0 - c * S, HG = '#9aa6b8';
    rect(g, 40, y0 - 8, 144, 38, '#cfdbe8', 6); rect(g, 46, y0 - 8, 132, 32, '#ffffff'); rect(g, 46, y0, 132, 24, HG);
    rect(g, x - w / 2 - 4, top - 4, w + 8, y0 + 14 - top, '#c5d3e4', 5); rect(g, x - w / 2, top, w, y0 + 10 - top, '#ffffff', 3); rect(g, x - w / 2, yc, w, y0 + 12 - yc, HG);
    for (const xx of [58, 76, 150, 168]) arrow(g, xx, y0 - 8 - 8 - 42 * P / 1040, xx, y0 - 4, ORANGE, 3);
    line(g, 26, y0, 26, y0 - 90 * S, GROUND, 2); for (let i = 0; i <= 80; i += 20) { line(g, 26, y0 - i * S, 33, y0 - i * S, GROUND, 2); say(g, String(i), 22, y0 - i * S, '#657d9c', 'right', 11.5, '750'); }
    say(g, 'cm', 22, y0 - 91 * S, '#657d9c', 'right', 11.5, '750'); line(g, 34, yc, x - w / 2 - 5, yc, '#c0455a', 1.5);
    say(g, 'empty', x + w / 2 + 10, Math.min(top + 12, yc - 14), '#657d9c', 'left', 12, '750'); say(g, `${c.toFixed(1)} cm`, x + w / 2 + 10, yc + (c < 38 ? -14 : 14), '#263c5f', 'left', 15.5, '900');
    say(g, 'air presses here', 40, 286, '#b5562a', 'left', 12.5, '800');
    const X = 344, Y = km => y0 - 20 * km; shape2(g, [[238, y0], [286, y0 - 88], [306, y0 - 80], [X, Y(9)], [378, y0 - 104], [396, y0 - 92], [434, y0]], '#dbe4ef', GROUND); shape2(g, [[X, Y(9)], [X - 17, Y(7)], [X - 5, Y(7.4)], [X + 5, Y(6.8)], [X + 15, Y(7)]], '#ffffff', GROUND, 1.5);
    person(g, h < 4.2 ? 238 + h / 4.4 * 48 : 306 + (h - 4) / 5 * 38, Y(h) + 2, 0.36, '#d9773b');
    say(g, h < 0.05 ? 'at sea level' : `${fmt(Number(h.toFixed(1)))} km up`, 336, 24, '#263c5f', 'center', 15, '900'); say(g, 'sea level', 336, 270, '#657d9c', 'center', 12.5, '750');
  },
  b(g, p, t) {
    const [X, Y] = axes(g, [60, 40, 356, 206], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [0, 200, 400, 600, 800, 1000, 1200], 'height above sea level (km)', 'air pressure (hPa)'), h = p.height * climbAt(t).q;
    curve(g, x => airAt(p.sea, x), X, Y, 0, 9, BLUE, 4); path(g, [[X(0), Y(p.sea / 2)], [X(5.48), Y(p.sea / 2)], [X(5.48), Y(0)]], '#b9a48c', 2, [5, 5]);
    say(g, 'half at about 5.5 km', X(5.48) + 6, Y(p.sea / 2) - 14, '#657d9c', 'left', 12, '750'); dot(g, X(h), Y(airAt(p.sea, h)), ORANGE);
    const far = h > 5; say(g, `${airAt(p.sea, h).toFixed(0)} hPa`, X(h) + (far ? -4 : 12), Y(airAt(p.sea, h)) + (far ? 20 : -14), '#b5562a', far ? 'right' : 'left', 14, '900');
  },
  msg: p => p.height ? 'Higher up there is less air above to press down on the mercury, so the column is shorter.' : 'The air presses on the mercury in the dish and holds the column up. The weather moves it by a centimetre or two.'
});

// ---------- X4: a block lowered into water on a balance ----------
// The block is 10 cm tall with a base of 50 cm²: 500 cm³. If it is less dense than the liquid it stops where it floats.
export const dipped = p => {
  const W = 4.9 * p.rho, floatAt = p.rho < p.fluid ? 10 * p.rho / p.fluid : Infinity, s = Math.min(10, p.depth, floatAt), U = 0.49 * p.fluid * s;
  return { W, U, s, floats: p.depth >= floatAt, floatAt, bottom: Math.min(p.depth, floatAt), read: Math.max(0, W - U) < 1e-9 ? 0 : W - U };
};
export const lowerAt = t => play(t, 3, 3);
export const dip = twoPanels('dip', {
  chips: p => { const d = dipped(p); return [[`Weight ${fmt(d.W)} N`, `Weight ${fmt(d.W)} N`, C2], [`Upthrust ${fmt(d.U)} N`, `Upthrust ${fmt(d.U)} N`, C4], [`Balance reads ${fmt(d.read)} N`, `Reads ${fmt(d.read)} N`, C1]]; },
  a(g, p, t) {
    const d = dipped({ ...p, depth: p.depth * lowerAt(t).q }), S = 6, top = 158, x = 128, bw = 56, yb = top + d.bottom * S, y = yb - 10 * S;
    rect(g, 44, top - 22, 172, 152, '#cfdbe8', 6); rect(g, 51, top - 22, 158, 145, '#ffffff'); rect(g, 51, top, 158, 123, '#bbe0f6'); rect(g, 206, top - 2, 40, 7, '#cfdbe8', 3);
    rect(g, x - bw / 2, y, bw, 10 * S, p.rho > 5 ? '#9aa9bd' : p.rho > 1.4 ? '#c3cbd8' : '#efaa7e', 4); if (d.s > 0) rect(g, x - bw / 2, top, bw, yb - top - Math.max(0, d.bottom - 10) * S, 'rgba(82,150,220,0.28)');
    if (d.bottom > 10) rect(g, x - bw / 2, y, bw, 10 * S, 'rgba(82,150,220,0.28)', 4); waves(g, 51, 209, top, t);
    rect(g, x - 15, 14, 30, 56, '#ffffff', 5); g.strokeStyle = SLATE; g.lineWidth = 2; g.strokeRect(x - 15, 14, 30, 56); for (let i = 0; i < 6; i++) line(g, x - 10, 22 + i * 8, x - 2, 22 + i * 8, GROUND, 1.5);
    line(g, x - 11, 22 + 40 * d.read / 40, x + 11, 22 + 40 * d.read / 40, RED, 3); path(g, d.floats ? [[x, 70], [x + 7, (70 + y) / 2], [x, y]] : [[x, 70], [x, y]], SLATE, 2);
    say(g, `reads ${fmt(d.read)} N`, x + 26, 34, '#263c5f', 'left', 16, '900'); say(g, 'the balance', x + 26, 54, '#657d9c', 'left', 12, '750');
    const cy = y + 30; arrow(g, x - 12, cy, x - 12, Math.min(276, cy + 6 + 1.5 * d.W), '#c2410c', 4); if (d.U > 0.2) arrow(g, x + 12, cy, x + 12, cy - 8 - 5 * d.U, TEAL, 4);
    const V = 50 * d.s, bx = 262, h = 92 * V / 500; rect(g, bx, 176, 88, 105, '#cfdbe8', 5); rect(g, bx + 5, 176, 78, 100, '#ffffff'); if (h > 0) rect(g, bx + 5, 276 - h, 78, h, '#bbe0f6'); if (d.s > 0 && lowerAt(t).q < 1) line(g, 250, top + 6, 268, 276 - h, '#7fc2ee', 3);
    say(g, 'water pushed aside', 262, 122, '#263c5f', 'left', 13); say(g, `${fmt(V)} cm³ weighs ${fmt(d.U)} N`, 262, 141, TEAL, 'left', 14, '900'); say(g, d.floats ? 'floating' : d.s >= 10 ? 'all of it under' : d.s > 0 ? 'part of it under' : 'in the air', 18, 122, '#657d9c', 'left', 12.5, '750');
  },
  b(g, p, t) {
    const q = lowerAt(t).q, now = dipped({ ...p, depth: p.depth * q }), W = 4.9 * p.rho, ys = ticks(Math.max(W, 4.9 * p.fluid) * 1.04), [X, Y] = axes(g, [56, 40, 360, 206], [0, 5, 10, 15, 20], ys, "depth of the block's bottom (cm)", 'force (N)'), end = Math.min(20, now.floatAt);
    line(g, X(0), Y(W), X(20), Y(W), '#c2410c', 2); const f = (k, a, b) => curve(g, x => dipped({ ...p, depth: x })[k], X, Y, a, b, k === 'read' ? BLUE : TEAL, 4);
    f('read', 0, 20); f('U', 0, 20); if (end < 20) line(g, X(end), Y(0), X(end), Y(W), '#b9a48c', 2, [5, 5]);
    dot(g, X(p.depth * q), Y(now.read), BLUE); dot(g, X(p.depth * q), Y(now.U), TEAL);
    const mid = 14.6, r = dipped({ ...p, depth: mid }), near = Math.abs(Y(r.read) - Y(r.U)) < 34, tight = Y(r.read) - Y(W) < 26 && !near;
    say(g, 'weight', X(20) - 2, Y(W) < 60 ? Y(W) + 13 : Y(W) - 10, '#c2410c', 'right', 12.5, '850'); say(g, r.floats ? 'balance: 0' : 'balance', X(mid), Y(r.read) + (tight || (near && r.read < r.U) ? 14 : -11), BLUE, 'left', 12.5, '850'); say(g, 'upthrust', X(mid), Y(r.U) + (near && r.read >= r.U ? 14 : r.floats ? 15 : -11), TEAL, 'left', 12.5, '850');
  },
  msg: p => { const d = dipped(p); return d.floats ? 'It floats where the water it pushes aside weighs as much as the block, and the balance reads zero.' : d.s >= 10 ? 'Once the block is all under, going deeper changes nothing: it pushes the same water aside.' : 'The upthrust equals the weight of the water pushed aside. The balance reads weight minus upthrust.'; }
});
