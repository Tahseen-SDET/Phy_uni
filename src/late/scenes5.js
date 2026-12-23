// Phase 5's animations. Each is two panels, 440 × 296 units: the scene, and a graph or bars that explain it. They sit
// side by side on a wide screen and stack on a phone (frame.js). The numbers agree with src/app/engine/predict.js.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';

const G = 9.8, RAD = Math.PI / 180;
const BLUE = '#3f6deb', ORANGE = '#d9773b', TEAL = '#0b7d7f', PURPLE = '#7a5fc0', GROUND = '#8a9bb8';
const C1 = '#e7f0ff', C2 = '#fff0e6', C3 = '#f1ecfb', C4 = '#e0faf2';
// Turn the drawing by an angle about a point, for a block on a slope or an arrow label.
const at = (g, x, y, angle, f) => { g.save(); g.translate(x, y); g.rotate(angle); f(); g.restore(); };
const dot = (g, x, y, c) => { circ(g, x, y, 7, '#fff'); circ(g, x, y, 5, c); };

// ---------- a block on a slope, with friction (plan A3) ----------
// The same grip (coefficient of friction) is used at rest and sliding.
export const slopeOf = p => {
  const W = p.mass * G, along = W * Math.sin(p.angle * RAD), press = W * Math.cos(p.angle * RAD), limit = p.grip * press;
  const slips = along > limit + 1e-9;
  return { W, along, press, limit, slips, friction: slips ? limit : along, acc: slips ? (along - limit) / p.mass : 0, slipAt: Math.atan(p.grip) / RAD };
};
// How long the block takes to slide down the part of the slope that is drawn (55 pixels stand for a metre).
export const slideTime = a => Math.sqrt(2 * 125 / (55 * a));
export const slope = twoPanels('slope', {
  chips: p => { const s = slopeOf(p); return [[`Slope ${p.angle}°`, `Slope ${p.angle}°`, C1], [`Mass ${p.mass} kg`, `${p.mass} kg`, C3], [`Grip ${p.grip.toFixed(2)}`, `Grip ${p.grip.toFixed(2)}`, '#fff4d6'],
    [s.slips ? `Slipping: a = ${s.acc.toFixed(2)} m/s²` : 'Holding still: a = 0', s.slips ? `a = ${s.acc.toFixed(2)} m/s²` : 'Holding still', s.slips ? C2 : C4]]; },
  a(g, p, t) {
    const s = slopeOf(p), th = p.angle * RAD, fx = 40, fy = 232, L = 260;
    const X = d => fx + d * Math.cos(th), Y = d => fy - d * Math.sin(th);
    g.beginPath(); g.moveTo(fx, fy); g.lineTo(X(L), Y(L)); g.lineTo(X(L), fy); g.closePath(); g.fillStyle = '#e3e9f4'; g.fill();
    line(g, 12, fy, 428, fy, GROUND, 4); line(g, fx, fy, X(L), Y(L), GROUND, 5);
    if (p.angle > 4) { g.beginPath(); g.arc(fx, fy, 54, -th, 0); g.strokeStyle = GROUND; g.lineWidth = 2; g.stroke(); text(g, p.angle + '°', fx + 62 * Math.cos(th / 2) + 4, fy - 62 * Math.sin(th / 2), 13, ink, '850', 'left'); }
    let d = 190;
    if (s.slips) { const T = slideTime(s.acc), u = Math.min(T, t % (T + 1.4)); d = 190 - 55 * s.acc * u * u / 2; }
    const bx = X(d) - 21 * Math.sin(th), by = Y(d) - 21 * Math.cos(th), k = 80 / s.W, ux = Math.cos(th), uy = Math.sin(th);
    at(g, bx, by, -th, () => { rect(g, -30, -20, 60, 40, '#a9b8f4', 7); circ(g, 0, 0, 3, ink); });
    const go = (x0, y0, dx, dy, F, c) => { if (F * k > 4) arrow(g, x0, y0, x0 + dx * F * k, y0 + dy * F * k, c, 5); };
    go(bx, by, 0, 1, s.W, '#536b88'); go(bx, by, -uy, -ux, s.press, PURPLE);
    // friction starts at the block's upper edge and the pull at its lower edge, so both can be seen
    go(bx + 30 * ux, by - 30 * uy, ux, -uy, s.friction, ORANGE); go(bx - 30 * ux, by + 30 * uy, -ux, uy, s.along, BLUE);
    // a key at the top right, which the slope and its arrows never reach at any angle
    [['weight', s.W, '#536b88'], ['push from the slope', s.press, PURPLE], ['friction', s.friction, ORANGE], ['pull down the slope', s.along, BLUE]].forEach(([n, v, c], i) => { circ(g, 267, 20 + i * 19, 5, c); text(g, `${n} ${v.toFixed(1)} N`, 277, 20 + i * 19, 12.5, ink, '750', 'left'); });
  },
  b(g, p) {
    const s = slopeOf(p), ys = ticks(s.W * Math.sin(45 * RAD)), top = ys[ys.length - 1];
    const [X, Y] = axes(g, [46, 40, 370, 210], [0, 15, 30, 45], ys, 'angle of the slope (°)', 'force (N)');
    const pull = a => s.W * Math.sin(a * RAD), lim = a => p.grip * s.W * Math.cos(a * RAD), fr = a => Math.min(pull(a), lim(a));
    if (s.slipAt < 45) { line(g, X(s.slipAt), Y(0), X(s.slipAt), Y(top), '#c0455a', 2, [4, 5]); text(g, `slips past ${s.slipAt.toFixed(0)}°`, X(s.slipAt) + (s.slipAt > 30 ? -6 : 6), Y(top) + 10, 12, '#a93246', '850', s.slipAt > 30 ? 'right' : 'left'); }
    curve(g, pull, X, Y, 0, 45, BLUE, 3, [7, 5]); curve(g, fr, X, Y, 0, 45, ORANGE, 4);
    dot(g, X(p.angle), Y(pull(p.angle)), BLUE); dot(g, X(p.angle), Y(s.friction), ORANGE);
    // the key sits beside the axis title, off the graph, because the lines can cross any part of it
    [['pull down the slope', BLUE, '#2f55c4', 50], ['friction', ORANGE, '#b5562a', 190]].forEach(([n, c, ink2, x]) => { circ(g, x, Y(0) + 40, 4.5, c); text(g, n, x + 9, Y(0) + 40, 12, ink2, '850', 'left'); });
  },
  msg: p => slopeOf(p).slips ? 'The pull down the slope is bigger than the most friction can give, so the block slides and speeds up.' : 'Friction grows to match the pull down the slope, so the block stays still.'
});

// ---------- a ball on a string (plan A3) ----------
const pullOf = p => p.mass * p.speed * p.speed / p.radius;
export const string = twoPanels('string', {
  chips: p => [[`Speed ${p.speed} m/s`, `${p.speed} m/s`, C1], [`Radius ${p.radius.toFixed(1)} m`, `r = ${p.radius.toFixed(1)} m`, C3], [`Ball ${p.mass.toFixed(1)} kg`, `${p.mass.toFixed(1)} kg`, '#fff4d6'], [`One turn takes ${(2 * Math.PI * p.radius / p.speed).toFixed(2)} s`, `Turn ${(2 * Math.PI * p.radius / p.speed).toFixed(2)} s`, C4]],
  a(g, p, t) {
    const cx = 215, cy = 152, r = 28 + 46 * p.radius, w = p.speed / p.radius, whole = p.string !== 0;
    const T = 2 * Math.PI / w, cut = Math.max(1, Math.round(1.6 / T)) * T + 0.6 * T / 2, loop = cut + 2.2;   // cut part-way round, after about 1.6 s
    const u = whole ? t : t % loop, free = !whole && u > cut, a = w * (free ? cut : u);
    g.beginPath(); g.arc(cx, cy, r, 0, 2 * Math.PI); g.strokeStyle = '#b7c9e2'; g.lineWidth = 2; g.setLineDash([6, 6]); g.stroke(); g.setLineDash([]);
    let x = cx + r * Math.cos(a), y = cy - r * Math.sin(a); const tx = -Math.sin(a), ty = -Math.cos(a), x0 = x, y0 = y;
    if (free) { const d = (u - cut) * p.speed * 46; x += tx * d; y += ty * d; path(g, [[x0, y0], [x0 + tx * 420, y0 + ty * 420]], '#9adfd9', 2, [6, 6]); circ(g, x0, y0, 5, '#fff', '#c0455a'); }
    else line(g, cx, cy, x, y, '#6b5a3a', 3);
    circ(g, cx, cy, 6, ink); circ(g, x, y, 10 + 6 * p.mass, '#ffb66b', '#cb7d4a');
    arrow(g, x, y, x + tx * (20 + 9 * p.speed), y + ty * (20 + 9 * p.speed), '#0da4a6', 4);
    if (!free) { const q = Math.min(r - 14, 14 + 3 * pullOf(p)); arrow(g, x, y, x - Math.cos(a) * q, y + Math.sin(a) * q, orange, 5); }
    circ(g, 18, 18, 5, '#0da4a6'); text(g, 'velocity, along the tangent', 29, 18, 12.5, ink, '750', 'left');
    circ(g, 18, 37, 5, orange); text(g, free ? 'no pull now: the string is cut' : 'pull of the string, to the centre', 29, 37, 12.5, ink, '750', 'left');
    text(g, 'seen from above', 428, 280, 12, muted, '750', 'right');
  },
  b(g, p) {
    const f = v => p.mass * v * v / p.radius, ys = ticks(f(6));
    const [X, Y] = axes(g, [46, 40, 370, 210], [0, 1, 2, 3, 4, 5, 6], ys, 'speed (m/s)', 'pull of the string (N)');
    curve(g, f, X, Y, 0, 6, orange, 4);
    if (p.speed <= 3) { const v2 = p.speed * 2; path(g, [[X(v2), Y(0)], [X(v2), Y(f(v2))]], '#c9b9a8', 2, [4, 5]); circ(g, X(v2), Y(f(v2)), 5, '#fff', orange); text(g, 'twice the speed:', X(v2) - 16, Y(f(v2)) - 2, 12, muted, '800', 'right'); text(g, 'four times the pull', X(v2) - 22, Y(f(v2)) + 14, 12, muted, '800', 'right'); }
    path(g, [[X(p.speed), Y(0)], [X(p.speed), Y(f(p.speed))], [X(0), Y(f(p.speed))]], '#f2b58a', 2, [4, 5]); dot(g, X(p.speed), Y(f(p.speed)), ORANGE);
    text(g, `${fmt(f(p.speed))} N`, Math.min(X(p.speed) + 12, 380), Math.max(56, Y(f(p.speed)) + 16), 14, '#b5562a', '900', 'left');
  },
  msg: p => p.string === 0 ? ['With the string cut, nothing pulls the ball inwards, so it moves off in a straight line along the tangent.', true] : 'The string pulls the ball towards the centre; that pull turns its velocity round without changing its speed.'
});

// ---------- a lift with a passenger on scales (week 6's suggestion) ----------
// A trip: 2.5 s speeding up at a, 2.5 s steady, 2.5 s slowing down, then stopped. Up is positive.
const LIFT = [2.5, 5, 7.5, 9];
export const liftAcc = (p, u) => u < LIFT[0] ? p.a : u < LIFT[1] ? 0 : u < LIFT[2] ? -p.a : 0;
const liftRise = (p, u) => { const v = p.a * 2.5; return u < 2.5 ? p.a * u * u / 2 : u < 5 ? p.a * 3.125 + v * (u - 2.5) : u < 7.5 ? p.a * 3.125 + v * 2.5 + v * (u - 5) - p.a * (u - 5) ** 2 / 2 : p.a * 12.5; };
export const liftTime = t => t === 0 ? 1.2 : t % LIFT[3];
export const lift = twoPanels('lift', {
  chips: (p, t) => { const u = liftTime(t), stage = !p.a ? 'Not moving' : u < 2.5 ? 'Speeding up' : u < 5 ? 'Steady speed' : u < 7.5 ? 'Slowing down' : 'Stopped'; return [[`Starts at ${fmt(p.a)} m/s²`, `a = ${fmt(p.a)} m/s²`, C1], [`Passenger ${p.mass} kg`, `${p.mass} kg`, C3], [`Now: ${stage.toLowerCase()}`, stage, '#fff4d6']]; },
  a(g, p, t) {
    const u = liftTime(t), acc = liftAcc(p, u), W = p.mass * G, R = p.mass * (G + acc), y0 = p.a >= 0 ? 196 : 20, y = y0 - liftRise(p, u) * (176 / 37.5), k = 78 / W;
    rect(g, 26, 10, 118, 276, '#e3e9f4', 6); for (let i = 0; i < 6; i++) line(g, 26, 36 + i * 46, 34, 36 + i * 46, GROUND, 2);
    line(g, 85, 10, 85, y, '#6b7a94', 3); rect(g, 40, y, 90, 82, '#ffffff', 5); g.strokeStyle = '#7d8fae'; g.lineWidth = 3; g.strokeRect(40, y, 90, 82);
    circ(g, 85, y + 18, 9, '#ffd9b8', '#c47a45'); line(g, 85, y + 27, 85, y + 50, '#6c83eb', 9); line(g, 85, y + 50, 79, y + 68, '#2b496c', 5); line(g, 85, y + 50, 91, y + 68, '#2b496c', 5); rect(g, 66, y + 69, 38, 8, ORANGE, 3);
    if (u < 7.5 && p.a) arrow(g, 160, 150 + Math.sign(p.a) * 26, 160, 150 - Math.sign(p.a) * 26, TEAL, 4);
    if (p.a) text(g, u < 7.5 ? (p.a > 0 ? 'going up' : 'going down') : 'stopped', 152, 198, 12, '#0b7d7f', '850', 'left');
    const cx = 268; circ(g, cx, 146, 15, '#ffd9b8', '#c47a45'); text(g, 'passenger', cx, 288, 12, muted, '750', 'center');
    arrow(g, cx, 163, cx, 163 + W * k, '#536b88', 6); arrow(g, cx, 129, cx, 129 - R * k, ORANGE, 6);
    text(g, 'push of the scales', cx + 14, 92, 13, '#b5562a', '850', 'left'); text(g, `${R.toFixed(0)} N`, cx + 14, 110, 16, '#b5562a', '900', 'left');
    text(g, 'weight', cx + 14, 206, 13, '#536b88', '850', 'left'); text(g, `${W.toFixed(0)} N`, cx + 14, 224, 16, '#536b88', '900', 'left');
  },
  b(g, p, t) {
    const u = liftTime(t), W = p.mass * G, ys = ticks(p.mass * (G + 3)), f = v => p.mass * (G + liftAcc(p, v));
    const [X, Y] = axes(g, [52, 40, 364, 210], [0, 2.5, 5, 7.5, 9], ys, 'time (s)', 'reading on the scales (N)');
    line(g, X(0), Y(W), X(9), Y(W), '#536b88', 2, [5, 5]); text(g, `weight ${W.toFixed(0)} N`, X(9) - 4, Y(W) + 14, 12, '#536b88', '850', 'right');
    const pts = [[X(0), Y(f(0))]]; for (const b of [2.5, 5, 7.5]) if (u >= b) pts.push([X(b), Y(f(b - 0.01))], [X(b), Y(f(b + 0.01))]);
    pts.push([X(u), Y(f(u))]); path(g, pts, ORANGE, 4); dot(g, X(u), Y(f(u)), ORANGE);
    ['speeds up', 'steady', 'slows', ''].forEach((n, i) => n && text(g, n, X([1.25, 3.75, 6.25][i]), Y(0) - 10, 12, muted, '750', 'center'));
  },
  msg: p => !p.a ? 'With no acceleration, the scales push up with exactly the passenger’s weight.' : 'The scales read more than the weight when the acceleration points up, and less when it points down.'
});

// ---------- pushing a box across the floor: work and kinetic energy (week 9's suggestion) ----------
export const BOX_KG = 20;
export const boxOf = p => { const net = p.push - p.friction, moves = net > 0; return { moves, net: moves ? net : 0, work: moves ? p.push * p.distance : 0, heat: moves ? p.friction * p.distance : 0, ke: moves ? net * p.distance : 0, acc: moves ? net / BOX_KG : 0 }; };
export const pushbox = twoPanels('pushbox', {
  chips: p => { const b = boxOf(p); return [[`Push ${p.push} N`, `Push ${p.push} N`, C1], [`Friction ${Math.min(p.push, p.friction)} N`, `Friction ${Math.min(p.push, p.friction)} N`, C2], [`Distance ${p.distance} m`, `${p.distance} m`, C3], [`Speed at the end ${Math.sqrt(2 * b.ke / BOX_KG).toFixed(1)} m/s`, `${Math.sqrt(2 * b.ke / BOX_KG).toFixed(1)} m/s at the end`, C4]]; },
  a(g, p, t) {
    const b = boxOf(p), s = b.moves ? boxAt(p, t) * p.distance : 0, X = m => 62 + m * 33, fy = 214, x = X(s);
    line(g, 12, fy, 428, fy, GROUND, 5); for (let m = 0; m <= 10; m++) { line(g, X(m), fy, X(m), fy + (m % 5 ? 6 : 10), GROUND, 2); if (m % 5 === 0) text(g, m + ' m', X(m), fy + 22, 12, muted, '750', 'center'); }
    if (b.moves) { line(g, X(p.distance), fy - 70, X(p.distance), fy, '#c0455a', 2, [5, 5]); text(g, 'end of the push', X(p.distance), fy - 80, 12, '#a93246', '800', p.distance > 7 ? 'right' : 'center'); }
    rect(g, x - 26, fy - 48, 52, 45, '#c89d6a', 5); line(g, x - 26, fy - 26, x + 26, fy - 26, '#a97e4a', 2); text(g, BOX_KG + ' kg', x, fy - 36, 12, '#4d3512', '850', 'center');
    if (p.push) { const q = 16 + p.push * 0.55; arrow(g, x + 26, fy - 26, x + 26 + q, fy - 26, BLUE, 6); text(g, `push ${p.push} N`, Math.min(x + 28, 340), fy - 96 + 38, 13, '#2f55c4', '850', 'left'); }
    const fr = Math.min(p.push, p.friction); if (fr) { const q = 10 + fr * 0.5; arrow(g, x - 26, fy - 8, Math.max(8, x - 26 - q), fy - 8, ORANGE, 5); }
    text(g, b.moves ? `moved ${s.toFixed(1)} m` : 'It doesn’t move, so the push does no work', 20, 24, 15, ink, '850', 'left');
    if (fr) text(g, `friction ${fr} N, backwards`, 20, 46, 13, '#b5562a', '800', 'left');
  },
  b(g, p, t) {
    const b = boxOf(p), q = b.moves ? boxAt(p, t) : 0, max = Math.max(b.work, 1), w = v => 380 * v / max;
    const bar = (y, label, val, colour, from = 0) => { rect(g, 30, y, 380, 30, '#e6edf7', 6); if (val > 0) rect(g, 30 + w(from), y, Math.max(2, w(val)), 30, colour, 6); text(g, label, 30, y - 12, 13, ink, '850', 'left'); text(g, `${val.toFixed(0)} J`, 410, y - 12, 14, ink, '900', 'right'); };
    bar(48, 'Work done by the push = force × distance', b.work * q, BLUE);
    bar(126, 'Taken by friction, warming the floor', b.heat * q, '#9aa7b8');
    bar(204, 'Kinetic energy of the box', b.ke * q, '#0da4a6', b.heat * q);
    text(g, !b.moves ? `${p.push} N × 0 m = 0 J` : `${p.push} N × ${p.distance} m = ${fmt(b.work)} J, and ${fmt(b.work)} − ${fmt(b.heat)} = ${fmt(b.ke)} J`, 220, 266, 13, '#34598e', '850', 'center');
  },
  msg: p => boxOf(p).moves ? 'The work done by the push is shared: friction takes some, and the rest becomes kinetic energy.' : ['Friction matches the push, so the box stays still: no distance, so no work is done.', true]
});
// How far through the push the box is, 0 to 1, in a loop that never lasts longer than about 5 s.
export function boxAt(p, t) { const T = Math.sqrt(2 * p.distance / boxOf(p).acc), show = Math.min(4.5, Math.max(1.4, T)), u = t === 0 ? show : t % (show + 1.3); return Math.min(1, (u / show) ** 2); }

// ---------- a motor lifting a load: power and efficiency (week 12's suggestion) ----------
export const motorOf = p => { const useful = p.mass * G * p.height, out = p.power * p.eff / 100, T = useful / out; return { useful, out, T, supplied: p.power * T }; };
export const motorAt = (p, t) => { const show = Math.min(6, Math.max(1.5, motorOf(p).T)), u = t === 0 ? show * 0.6 : t % (show + 1.4); return Math.min(1, u / show); };
export const motor = twoPanels('motor', {
  chips: p => { const m = motorOf(p), fast = m.T / Math.min(6, Math.max(1.5, m.T)); return [[`Motor ${p.power} W`, `${p.power} W`, C1], [`${p.eff}% efficient`, `${p.eff}% efficient`, C3], [`Time to lift it ${fmt(m.T)} s`, `Lift takes ${fmt(m.T)} s`, C4], ...(fast > 1.05 ? [[`Shown ${fmt(Number(fast.toPrecision(2)))}× faster`, `Shown ${fmt(Number(fast.toPrecision(2)))}× faster`, '#fff4d6']] : [])]; },
  a(g, p, t) {
    const m = motorOf(p), q = motorAt(p, t), base = 262, H = 15 * p.height, z = 26 + p.mass * 0.5, y = base - q * H;
    line(g, 12, base, 428, base, GROUND, 5); rect(g, 60, 34, 14, 228, '#a6bbd2', 3); rect(g, 60, 28, 214, 12, '#a6bbd2', 3);
    circ(g, 250, 48, 14, '#eef3fb', GROUND); line(g, 250, 48, 250 + 11 * Math.cos(-t * 4 * (q < 1)), 48 + 11 * Math.sin(-t * 4 * (q < 1)), GROUND, 3);
    line(g, 264, 48, 264, y - z, '#6b5a3a', 3); line(g, 240, 58, 118, 236, '#6b5a3a', 3);
    rect(g, 88, 222, 62, 40, '#3f6deb', 7); circ(g, 118, 242, 12, '#dfe8ff', '#27449c'); text(g, 'motor', 119, 278, 12, muted, '800', 'center');
    rect(g, 264 - z / 2, y - z, z, z, '#c89d6a', 4); text(g, p.mass + ' kg', 264, y - z / 2, 12, '#3d2a0e', '900', 'center');
    line(g, 330, base, 330, base - H, '#c0455a', 2); line(g, 322, base - H, 338, base - H, '#c0455a', 2); line(g, 322, base, 338, base, '#c0455a', 2); text(g, p.height + ' m', 344, base - H / 2, 14, '#a93246', '850', 'left');
    text(g, `${(q * m.T).toFixed(1)} s`, 428, 24, 20, ink, '900', 'right'); text(g, 'time so far', 428, 44, 12, muted, '750', 'right');
  },
  b(g, p, t) {
    const m = motorOf(p), q = motorAt(p, t), xs = ticks(m.T), ys = ticks(m.supplied);
    const [X, Y] = axes(g, [58, 40, 358, 210], xs, ys, 'time (s)', 'energy (J)'), T = q * m.T;
    path(g, [[X(0), Y(0)], [X(T), Y(p.power * T)]], '#9aa7b8', 4); path(g, [[X(0), Y(0)], [X(T), Y(m.out * T)]], '#0da4a6', 5);
    dot(g, X(T), Y(p.power * T), '#7b8aa0'); dot(g, X(T), Y(m.out * T), '#0da4a6');
    text(g, `supplied: gradient ${p.power} W`, X(0) + 10, Y(ys[4]) + 12, 12.5, '#5d6c85', '850', 'left'); text(g, `useful: gradient ${fmt(m.out)} W`, X(0) + 10, Y(ys[4]) + 30, 12.5, '#0b7d7f', '850', 'left');
    if (q >= 1) text(g, `useful ${fmt(m.useful)} J`, X(xs[4]) - 4, Y(0) - 12, 13, '#0b7d7f', '900', 'right');
  },
  msg: () => 'Power is the gradient of the energy graph: a more powerful motor gives the same energy in less time.'
});

// ---------- gravity between a planet and a satellite (week 13's suggestion) ----------
const gravOf = p => p.mass * G * p.planet / (p.r * p.r);
export const gravity = twoPanels('gravity', {
  chips: p => [[`Planet ${fmt(p.planet)} × Earth’s mass`, `Planet ${fmt(p.planet)} × Earth`, C1], [`Satellite ${p.mass} kg`, `${p.mass} kg`, C3], [`Distance ${fmt(p.r)} Earth ${p.r === 1 ? 'radius' : 'radii'}`, `r = ${fmt(p.r)} ${p.r === 1 ? 'radius' : 'radii'}`, '#fff4d6']],
  a(g, p) {
    const F = gravOf(p), k = 52, x0 = 68, y0 = 120, x1 = x0 + k * p.r, L = Math.min(150, Math.max(12, 100 * p.planet / (p.r * p.r) * Math.sqrt(p.mass / 1000)));
    circ(g, x0, y0, k, '#8db4ea', '#4d79b8'); g.save(); g.beginPath(); g.arc(x0, y0, k, 0, 2 * Math.PI); g.clip(); g.fillStyle = '#9fd3a5'; for (const [a, b, r] of [[-24, -18, 20], [18, 12, 24], [-14, 34, 13]]) { g.beginPath(); g.ellipse(x0 + a, y0 + b, r, r * 0.65, 0.4, 0, 2 * Math.PI); g.fill(); } g.restore();
    line(g, x0, y0, x1, y0, '#9aa8bd', 2, [5, 5]); circ(g, x0, y0, 4, ink);
    rect(g, x1 - 8, y0 - 8, 16, 16, '#6c83eb', 3); rect(g, x1 - 26, y0 - 4, 15, 8, '#f0b45a', 2); rect(g, x1 + 11, y0 - 4, 15, 8, '#f0b45a', 2);
    line(g, x0, 28, x1, 28, '#c0455a', 2); line(g, x0, 21, x0, 35, '#c0455a', 2); line(g, x1, 21, x1, 35, '#c0455a', 2); text(g, `${fmt(p.r)} Earth ${p.r === 1 ? 'radius' : 'radii'}, centre to centre`, Math.max(116, (x0 + x1) / 2), 13, 12.5, '#a93246', '850', 'center');
    path(g, [[x0, y0], [x0, 262]], '#cfd9e8', 1.5, [3, 5]); path(g, [[x1, y0], [x1, 216]], '#cfd9e8', 1.5, [3, 5]);
    arrow(g, x1, 210, x1 - L, 210, ORANGE, 6); text(g, `planet pulls satellite: ${fmt(F)} N`, Math.min(424, Math.max(232, x1 + 8)), 194, 12.5, '#b5562a', '850', 'right');
    arrow(g, x0, 256, x0 + L, 256, BLUE, 6); text(g, `satellite pulls planet: ${fmt(F)} N`, 14, 280, 12.5, '#2f55c4', '850', 'left');
  },
  b(g, p) {
    const f = r => p.mass * G * p.planet / (r * r), ys = ticks(f(1));
    const [X, Y] = axes(g, [62, 40, 354, 210], [1, 2, 3, 4, 5, 6], ys, 'distance from the centre (Earth radii)', 'pull (N)');
    curve(g, f, X, Y, 1, 6, ORANGE, 4);
    if (p.r <= 2) { const b = 2 * p.r; circ(g, X(b), Y(f(b)), 5, '#fff', ORANGE); text(g, 'twice as far: a quarter of the pull', b <= 3 ? X(b) + 14 : 412, Y(f(b)) - 18, 12, muted, '800', b <= 3 ? 'left' : 'right'); }
    dot(g, X(p.r), Y(f(p.r)), ORANGE); text(g, `${fmt(f(p.r))} N`, Math.min(X(p.r) + 10, 366), Y(f(p.r)) - (p.r > 1 ? 15 : 4), 14, '#b5562a', '900', 'left');
  },
  msg: () => 'Each pulls the other equally hard. The pull falls with the square of the distance.'
});

// ---------- Newton's cannon (weeks 15 and 16's suggestion) ----------
// Fired sideways from 200 km up, above the air. GM and R are Earth's, in km and s. Paths are computed step by step.
const GM = 398600, RE = 6371, R0 = RE + 200, V_CIRC = Math.sqrt(GM / R0), V_ESC = Math.sqrt(2 * GM / R0), V_ORBIT = Math.sqrt(2 * GM * RE / (R0 * (R0 + RE)));
let shot = null;
export function flight(v) {
  if (shot && shot.v === v) return shot;
  let x = 0, y = R0, vx = v, vy = 0, T = 0, turn = 0, last = Math.PI / 2; const pts = [[x, y, 0]], acc = (a, b) => { const r = Math.hypot(a, b), k = -GM / (r * r * r); return [k * a, k * b]; };
  let end = v >= V_ESC ? 'escapes' : 'orbits';
  for (let i = 0; i < 9000; i++) {
    const r = Math.hypot(x, y), dt = 4 * (r / R0) ** 1.5; let [ax, ay] = acc(x, y);
    vx += ax * dt / 2; vy += ay * dt / 2; x += vx * dt; y += vy * dt; [ax, ay] = acc(x, y); vx += ax * dt / 2; vy += ay * dt / 2; T += dt;
    const a = Math.atan2(y, x); let d = last - a; if (d < -Math.PI) d += 2 * Math.PI; turn += d; last = a; if (i % 4 === 0) pts.push([x, y, T]);
    if (Math.hypot(x, y) <= RE) { end = 'lands'; pts.push([x, y, T]); break; }
    if (turn >= 2 * Math.PI) { pts.push([0, R0, T]); break; }
    if (end === 'escapes' && Math.hypot(x, y) > 9 * RE) break;
  }
  const far = pts.reduce((m, q) => Math.max(m, Math.hypot(q[0], q[1])), 0);
  return shot = { v, pts, T, end, far, land: end === 'lands' ? turn * RE : 0 };
}
export const cannon = twoPanels('cannon', {
  chips: p => { const f = flight(p.speed); return [[`Fired at ${fmt(p.speed)} km/s`, `${fmt(p.speed)} km/s`, C1], [f.end === 'lands' ? `Lands ${Number(f.land.toPrecision(2)).toLocaleString('en')} km away` : f.end === 'orbits' ? `One orbit: ${f.T < 7200 ? Math.round(f.T / 60) + ' minutes' : (f.T / 3600).toFixed(1) + ' hours'}` : `Still doing ${Math.sqrt(p.speed ** 2 - V_ESC ** 2).toFixed(1)} km/s far away`, f.end === 'lands' ? 'Lands' : f.end === 'orbits' ? `Orbit ${f.T < 7200 ? Math.round(f.T / 60) + ' min' : (f.T / 3600).toFixed(1) + ' h'}` : 'Escapes', f.end === 'escapes' ? C2 : C4]]; },
  a(g, p, t) {
    const f = flight(p.speed), S = Math.min(78 / RE, 132 / (f.end === 'escapes' ? 7 * RE : f.far)), cx = 220, cy = f.end === 'escapes' ? 128 : 150, X = a => cx + a * S, Y = b => cy - b * S, R = RE * S;
    circ(g, cx, cy, R, '#8db4ea', '#4d79b8'); if (R > 20) { g.save(); g.beginPath(); g.arc(cx, cy, R, 0, 2 * Math.PI); g.clip(); g.fillStyle = '#9fd3a5'; for (const [a, b, r] of [[-0.4, -0.35, 0.36], [0.35, 0.25, 0.42], [-0.25, 0.6, 0.24]]) { g.beginPath(); g.ellipse(cx + a * R, cy + b * R, r * R, r * R * 0.65, 0.4, 0, 2 * Math.PI); g.fill(); } g.restore(); }
    g.beginPath(); g.moveTo(cx - 7, cy - R + 2); g.lineTo(cx, Y(R0)); g.lineTo(cx + 7, cy - R + 2); g.closePath(); g.fillStyle = '#7d8a6a'; g.fill();
    path(g, f.pts.map(q => [X(q[0]), Y(q[1])]), '#c9b8f0', 2, [6, 6]);
    const show = 6, u = t === 0 ? 0.7 : Math.min(1, (t % (show + 1)) / show), now = u * f.T, n = Math.max(1, f.pts.findIndex(q => q[2] >= now)), q = f.pts[n < 1 ? f.pts.length - 1 : n];
    path(g, f.pts.slice(0, n + 1).map(b => [X(b[0]), Y(b[1])]), PURPLE, 4); circ(g, X(q[0]), Y(q[1]), 7, '#ffb66b', '#cb7d4a');
    text(g, { lands: 'It falls back to the ground', orbits: 'It keeps falling, but misses the ground: an orbit', escapes: 'It never comes back: it has escaped' }[f.end], 14, 18, 14, ink, '850', 'left');
  },
  b(g, p) {
    const X = v => 24 + v / 14 * 392, y = 118, h = 40, zone = (a, b, c, n1, n2) => { rect(g, X(a), y, X(b) - X(a), h, c); text(g, n1, (X(a) + X(b)) / 2, y + 14, 12.5, ink, '850', 'center'); text(g, n2, (X(a) + X(b)) / 2, y + 29, 12.5, ink, '850', 'center'); };
    text(g, 'How fast is fast enough?', 24, 26, 15, ink, '900', 'left');
    zone(0, V_ORBIT, '#fbe3cf', 'falls back', 'to the ground'); zone(V_ORBIT, V_ESC, '#d3f1e4', 'goes into', 'orbit'); zone(V_ESC, 14, '#e4dbfa', 'escapes', 'for good');
    for (let v = 0; v <= 14; v += 2) { line(g, X(v), y + h, X(v), y + h + 7, GROUND, 2); text(g, v, X(v), y + h + 19, 12, muted, '750', 'center'); } text(g, 'launch speed (km/s)', 416, y + h + 40, 12, ink, '800', 'right');
    const m = X(p.speed); g.beginPath(); g.moveTo(m, y - 4); g.lineTo(m - 9, y - 20); g.lineTo(m + 9, y - 20); g.closePath(); g.fillStyle = PURPLE; g.fill(); text(g, `${fmt(p.speed)} km/s`, Math.max(46, Math.min(392, m)), y - 32, 15, '#5b3fa8', '900', 'center');
    const f = flight(p.speed); text(g, f.end === 'escapes' ? 'greatest height: no limit' : `greatest height above the ground: ${Number((f.far - RE).toPrecision(3)).toLocaleString('en')} km`, 24, 238, 13.5, ink, '850', 'left');
    text(g, `orbit from ${V_ORBIT.toFixed(1)} km/s · escape from ${V_ESC.toFixed(1)} km/s`, 24, 262, 13, muted, '800', 'left');
  },
  msg: p => ({ lands: 'Fired faster, it lands farther away, as the ground curves away beneath it.', orbits: 'It falls all the time, but the ground curves away just as fast, so it goes round.', escapes: 'Gravity slows it down for ever, but never enough to bring it back.' })[flight(p.speed).end]
});

// ---------- a sign hung from two cables: a triangle of forces (week 33's suggestion) ----------
export const signOf = p => { const s = Math.sin((p.left + p.right) * RAD); return { t1: p.weight * Math.cos(p.right * RAD) / s, t2: p.weight * Math.cos(p.left * RAD) / s }; };
export const sign = twoPanels('sign', {
  chips: p => { const s = signOf(p); return [[`Sign ${p.weight} N`, `Sign ${p.weight} N`, C3], [`Left cable ${fmt(s.t1)} N`, `Left ${fmt(s.t1)} N`, C1], [`Right cable ${fmt(s.t2)} N`, `Right ${fmt(s.t2)} N`, C2]]; },
  a(g, p) {
    const s = signOf(p), kx = 220, ky = 156, k = 96 / Math.max(s.t1, s.t2, p.weight), end = (dir, a) => { const c = Math.cos(a * RAD), q = Math.sin(a * RAD), L = Math.min(204 / c, 138 / q); return [kx + dir * L * c, ky - L * q]; };
    const [ax, ay] = end(-1, p.left), [bx, by] = end(1, p.right); line(g, 6, 12, 434, 12, GROUND, 8); line(g, 10, 12, 10, 200, GROUND, 8); line(g, 430, 12, 430, 200, GROUND, 8);
    line(g, kx, ky, ax, ay, '#6b5a3a', 3); line(g, kx, ky, bx, by, '#6b5a3a', 3); line(g, kx, ky, kx, 196, '#6b5a3a', 3); rect(g, kx - 62, 196, 124, 46, '#0da4a6', 8); rect(g, kx - 56, 202, 112, 34, '#d6f3f1', 5);
    path(g, [[kx - 190, ky], [kx + 190, ky]], '#c3cddd', 1.5, [4, 6]); text(g, p.left + '°', kx - 84, ky + 14, 13, ink, '850', 'center'); text(g, p.right + '°', kx + 84, ky + 14, 13, ink, '850', 'center');
    const go = (dx, dy, F, c) => arrow(g, kx, ky, kx + dx * F * k, ky + dy * F * k, c, 6);
    go(-Math.cos(p.left * RAD), -Math.sin(p.left * RAD), s.t1, BLUE); go(Math.cos(p.right * RAD), -Math.sin(p.right * RAD), s.t2, ORANGE); go(0, 1, p.weight, '#536b88'); circ(g, kx, ky, 5, ink);
    text(g, `left ${fmt(s.t1)} N`, 26, 268, 13.5, '#2f55c4', '900', 'left'); text(g, `weight ${p.weight} N`, 220, 268, 13.5, '#536b88', '900', 'center'); text(g, `right ${fmt(s.t2)} N`, 414, 268, 13.5, '#b5562a', '900', 'right');
  },
  b(g, p) {
    const s = signOf(p), c = Math.cos(p.right * RAD) * s.t2, k = Math.min(210 / p.weight, 300 / Math.max(c, 1)), x = 220 - c * k / 2, y = 150 - p.weight * k / 2;
    // weight down, then the right cable's pull, then the left cable's pull back to the start
    const A = [x, y], B = [x, y + p.weight * k], D = [x + c * k, B[1] - Math.sin(p.right * RAD) * s.t2 * k], lab = (P, Q, t2, col, dx, al) => text(g, t2, (P[0] + Q[0]) / 2 + dx, (P[1] + Q[1]) / 2, 13, col, '900', al);
    g.beginPath(); g.moveTo(...A); g.lineTo(...B); g.lineTo(...D); g.closePath(); g.fillStyle = 'rgba(122,95,192,.10)'; g.fill();
    arrow(g, ...A, ...B, '#536b88', 5); arrow(g, ...B, ...D, ORANGE, 5); arrow(g, ...D, ...A, BLUE, 5); circ(g, ...A, 5, ink);
    lab(A, B, `${p.weight} N`, '#536b88', -10, 'right'); text(g, `${fmt(s.t2)} N`, (B[0] + D[0]) / 2 + 8, (B[1] + D[1]) / 2 + 16, 13, '#b5562a', '900', 'left'); text(g, `${fmt(s.t1)} N`, (A[0] + D[0]) / 2 + 8, (A[1] + D[1]) / 2 - 14, 13, '#2f55c4', '900', 'left');
    text(g, 'The three forces, tip to tail', 14, 20, 14, ink, '900', 'left'); text(g, 'back to the start: resultant zero', 426, 280, 12.5, muted, '800', 'right');
  },
  msg: () => 'The flatter the cables, the harder they must pull to hold up the same weight.'
});

// ---------- a ripple tank (the Toolkit simulator) ----------
// Seen from above, 40 cm × 26 cm, slowed down 4 times. Set-ups: 1 open water, 2 a gap, 3 a wall at 45°, 4 shallow water.
// Beyond a gap the ripples are the sum of wavelets from points across it (Huygens).
const NX = 110, NY = 72, CM = 40 / NX, SHALLOW = 0.6, SETUPS = ['Open water', 'Gap in a barrier', 'Wall at an angle', 'Shallow water'];
let field = null, ripplePix = null;
function rippleField(p) {
  const key = [p.freq, p.speed, p.setup, p.setup === 2 ? p.gap : 0].join(); if (field && field.key === key) return field;
  const lam = p.speed / p.freq, k = 2 * Math.PI / lam, re = new Float32Array(NX * NY), im = new Float32Array(NX * NY), add = (i, A, ph) => { re[i] += A * Math.cos(ph); im[i] += A * Math.sin(ph); };
  const cy = 13, n = Math.max(3, Math.ceil(p.gap / (lam / 6))), k2 = k / SHALLOW, tn = [0.894, 0.447], tt = [-0.447, 0.894], ktan = k * tt[0], kn = Math.sqrt(k2 * k2 - ktan * ktan);
  for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) {
    const x = (i + 0.5) * CM, y = (j + 0.5) * CM, q = j * NX + i;
    if (p.setup === 2) {
      if (x < 11.8) add(q, 1, k * x);
      else if (x > 12.2) for (let m = 0; m < n; m++) { const yy = cy - p.gap / 2 + (m + 0.5) * p.gap / n, d = Math.hypot(x - 12, y - yy); add(q, p.gap / n / Math.sqrt(lam * Math.max(d, 0.6)) * (1 + (x - 12) / d) / 2, k * (12 + d) - Math.PI / 4); }
    } else if (p.setup === 3) {
      if (x + y < 42) { if (y > 11 && y < 21) add(q, 1, k * x); const wy = 42 - x; if (wy > 11 && wy < 21 && y < wy) add(q, 1, k * (42 - y)); }
    } else if (p.setup === 4) { const d = (x - 18) * tn[0] + (y - cy) * tn[1]; if (d < 0) add(q, 1, k * x); else { const s = (x - 18) * tt[0] + (y - cy) * tt[1]; add(q, 1, k * 18 + ktan * s + kn * d); } }
    else add(q, 1, k * x);
  }
  return field = { key, lam, re, im };
}
export const ripple = twoPanels('ripple', {
  chips: p => { const lam = p.speed / p.freq; return [[SETUPS[p.setup - 1], SETUPS[p.setup - 1], '#fff4d6'], [`Frequency ${fmt(p.freq)} Hz`, `${fmt(p.freq)} Hz`, C1], [`Speed ${p.speed} cm/s`, `${p.speed} cm/s`, C3], [`Wavelength ${lam.toFixed(1)} cm`, `λ = ${lam.toFixed(1)} cm`, C4]]; },
  a(g, p, t) {
    const f = rippleField(p), w = 2 * Math.PI * p.freq * t / 4, c = Math.cos(w), s = Math.sin(w);
    if (!ripplePix) { ripplePix = document.createElement('canvas'); ripplePix.width = NX; ripplePix.height = NY; }
    const px = ripplePix.getContext('2d'), im = px.createImageData(NX, NY);
    for (let i = 0; i < NX * NY; i++) { const v = Math.max(-1.3, Math.min(1.3, f.re[i] * c + f.im[i] * s)) / 1.3, u = (v + 1) / 2, k = i * 4; im.data[k] = 40 + 190 * u; im.data[k + 1] = 104 + 142 * u; im.data[k + 2] = 176 + 78 * u; im.data[k + 3] = 255; }
    px.putImageData(im, 0, 0); g.imageSmoothingEnabled = true; const X = x => 10 + x * 10.5, Y = y => 14 + y * 10.3; g.drawImage(ripplePix, X(0), Y(0), 420, 268);
    rect(g, X(0) - 1, Y(0), 8, 268, '#5b3fa8', 3);
    if (p.setup === 2) { const a = 13 - p.gap / 2, b = 13 + p.gap / 2; rect(g, X(12) - 4, Y(0), 8, Y(a) - Y(0), '#2b3f5c', 2); rect(g, X(12) - 4, Y(b), 8, Y(26) - Y(b), '#2b3f5c', 2); text(g, `gap ${fmt(p.gap)} cm`, X(12) + 10, Y(25), 13, '#12263f', '900', 'left'); }
    if (p.setup === 3) { line(g, X(16), Y(26), X(40), Y(2), '#2b3f5c', 8); arrow(g, X(3), Y(16), X(12), Y(16), '#fff', 4); arrow(g, X(26), Y(12), X(26), Y(3), '#fff', 4); }
    if (p.setup === 4) { line(g, X(18 + 6.5), Y(0), X(18 - 6.5), Y(26), '#2b3f5c', 3, [8, 6]); text(g, 'deep', X(5), Y(24.4), 14, '#12263f', '900', 'center'); text(g, 'shallow: slower', X(31), Y(24.4), 14, '#12263f', '900', 'center'); }
  },
  b(g, p, t) {
    const lam = p.speed / p.freq, w = 2 * Math.PI * p.freq * t / 4, sh = p.setup === 4, edge = sh ? 20 : 40, X = x => 20 + x * 10, y0 = 128, A = 34, ph = x => x < edge ? 2 * Math.PI * x / lam : 2 * Math.PI * (edge / lam + (x - edge) / (lam * SHALLOW));
    text(g, 'The same ripples from the side', 14, 22, 14, ink, '900', 'left'); const pts = []; for (let x = 0; x <= 40; x += 0.25) pts.push([X(x), y0 - A * Math.cos(ph(x) - w)]);
    g.beginPath(); g.moveTo(X(0), 196); pts.forEach(q => g.lineTo(...q)); g.lineTo(X(40), 196); g.closePath(); g.fillStyle = '#cfe8fb'; g.fill(); path(g, pts, '#2f7fc4', 4); if (sh) { rect(g, X(20), 176, 200, 20, '#d9c8a4', 0); }
    // one wavelength, crest to crest, riding along with the ripples
    const mark = (from, l, label, room) => { const k = 2 * Math.PI / l, base = from === 0 ? 0 : ph(from), first = from + ((((w - base) % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI)) / k; if (first + l > from + room) return; line(g, X(first), 74, X(first + l), 74, '#c0455a', 3); line(g, X(first), 67, X(first), 81, '#c0455a', 3); line(g, X(first + l), 67, X(first + l), 81, '#c0455a', 3); text(g, label, Math.max(60, Math.min(380, X(first + l / 2))), 56, 13, '#a93246', '900', 'center'); };
    mark(0, lam, `λ = ${lam.toFixed(1)} cm`, edge); if (sh) mark(20, lam * SHALLOW, `λ = ${(lam * SHALLOW).toFixed(1)} cm`, 20);
    text(g, 'speed = frequency × wavelength', 220, 226, 14, muted, '850', 'center'); text(g, `${p.speed} cm/s = ${fmt(p.freq)} Hz × ${fmt(lam)} cm`, 220, 250, 16, ink, '900', 'center');
    text(g, sh ? `in shallow water: ${fmt(p.speed * SHALLOW)} cm/s = ${fmt(p.freq)} Hz × ${fmt(lam * SHALLOW)} cm` : 'shown 4 times slower than real ripples', 220, 274, 12.5, muted, '800', 'center');
  },
  msg: p => ['A higher frequency makes shorter waves; the water sets their speed.', 'Ripples spread out after a gap: widely when it is about one wavelength wide or less.', 'Ripples reflect off a wall at the same angle as they hit it.', 'In shallow water ripples slow down and bunch up, so they change direction. Their frequency stays the same.'][p.setup - 1]
});
