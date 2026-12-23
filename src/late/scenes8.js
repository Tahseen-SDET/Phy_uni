// The momentum animations (Phase 7, X5 and X6): a net that stops a ball, two trolleys that collide, and a skater who
// throws a ball. Two panels each, like the others; the numbers agree with src/app/engine/predict.js.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';
import { BLUE, ORANGE, TEAL, PURPLE, GROUND, C1, C2, C3, C4, C5, say, key, ball, person } from './kit.js';

// ---------- X5: a net stops a ball ----------
// The net pushes with a steady force for the stopping time, so the ball slows evenly. One second on the screen is 60 ms.
const SLOW = 60, FLY = 1.2, NET = 190, PXM = 60;   // ms per second, seconds before the net, the net's place, pixels per metre
export const netForce = p => p.mass * p.speed / (p.time / 1000);
export const netAt = (p, t) => {   // k: how much of the stop is over (0–1); v: the speed now; x: metres past the net
  const stop = p.time / SLOW, T = FLY + stop + 1.7, u = t % T, k = Math.max(0, Math.min(1, (u - FLY) / stop)), s = k * p.time / 1000;
  return { k, v: p.speed * (1 - k), x: u < FLY ? -p.speed * (FLY - u) * SLOW / 1000 : p.speed * s * (1 - k / 2), run: Math.floor(t / T), touching: k > 0 && k < 1 };
};
export const impulse = twoPanels('impulse', {
  chips: p => [[`Momentum at first ${fmt(p.mass * p.speed)} kg m/s`, `${fmt(p.mass * p.speed)} kg m/s`, C1], [`Stops in ${p.time} ms`, `${p.time} ms`, C5], [`Force ${fmt(netForce(p))} N`, `${fmt(netForce(p))} N`, C2]],
  a(g, p, t) {
    const s = netAt(p, t || (FLY + p.time / SLOW * 0.5)), r = 8 + 18 * p.mass, x = NET - r + s.x * PXM, y = 150, tip = Math.max(NET, x + r);
    line(g, 12, 236, 428, 236, GROUND, 4); line(g, NET, 66, NET, 236, '#8a6b4a', 5);
    for (let i = 0; i <= 8; i++) {   // the net bulges to where the ball has pushed it
      const yy = 70 + i * 20, q = Math.max(0, 1 - Math.abs(yy - y) / 84), xx = NET + (tip - NET) * q;
      if (i) { const py = yy - 20, pq = Math.max(0, 1 - Math.abs(py - y) / 84); line(g, NET + (tip - NET) * pq, py, xx, yy, '#6f86a8', 3); }
      line(g, xx, yy, xx + 14, yy, '#a9bbd3', 2); if (i) line(g, NET + (tip - NET) * Math.max(0, 1 - Math.abs(yy - 20 - y) / 84) + 14, yy - 20, xx + 14, yy, '#a9bbd3', 2);
    }
    ball(g, x, y, r);
    if (s.v > 0.2) arrow(g, x, y - r - 14, x + 12 + s.v * 2.2, y - r - 14, TEAL, 4);
    if (s.touching) arrow(g, x - r, y, x - r - Math.max(16, 1300 / p.time), y, ORANGE, 5);
    key(g, [[`velocity ${s.v.toFixed(1)} m/s`, TEAL], [`push of the net ${s.touching ? fmt(netForce(p)) + ' N' : '0 N'}`, ORANGE]], 20, 20);
    say(g, `It stops in ${p.time} ms, over ${fmt(p.speed * p.time / 20)} cm.`, 20, 264, '#263c5f', 'left', 13);
  },
  b(g, p, t) {
    const M = p.mass * p.speed, F = netForce(p), ys = ticks(M / 0.01), top = ys[ys.length - 1], s = netAt(p, t || (FLY + p.time / SLOW * 0.5));
    const [X, Y] = axes(g, [56, 40, 360, 206], [0, 50, 100, 150, 200], ys, 'time (ms)', 'force (N)');
    curve(g, d => M / (d / 1000), X, Y, Math.max(1, M / top * 1000), 200, '#b9a48c', 2, [5, 5]);
    rect(g, X(0), Y(F), X(p.time) - X(0), Y(0) - Y(F), '#ffe9da'); rect(g, X(0), Y(F), (X(p.time) - X(0)) * s.k, Y(0) - Y(F), '#f3b48f');
    path(g, [[X(0), Y(0)], [X(0), Y(F)], [X(p.time), Y(F)], [X(p.time), Y(0)]], ORANGE, 3);
    const far = p.time >= 140;
    say(g, `${fmt(F)} N`, far ? X(p.time) - 4 : X(p.time) + 8, Math.max(Y(F) - 11, 78), '#b5562a', far ? 'right' : 'left', 13.5, '900');
    say(g, `area = impulse = ${fmt(M)} N s`, 416, 56, '#263c5f', 'right', 13); say(g, 'the same for every stopping time', 416, 74, '#657d9c', 'right', 12, '750');
  },
  msg: () => 'The change in momentum is the same every time. Take longer over it, and the force is smaller.'
});

// ---------- momentum bars for a collision or a recoil ----------
// groups: [[title, [[name, value, colour]…]]…], drawn on one scale, to the right of zero for one way and to the left for the other.
function ledger(g, groups, unit) {
  const max = Math.max(1e-9, ...groups.flatMap(([, rows]) => rows.map(r => Math.abs(r[1])))), Z = 256, W = 98; let y = 26;
  for (const [title, rows] of groups) {
    say(g, title, 14, y, '#263c5f', 'left', 13, '850'); y += 24; line(g, Z, y - 12, Z, y + 24 * rows.length - 12, GROUND, 2);
    for (const [name, v, c] of rows) {
      const w = Math.abs(v) / max * W, s = fmt(Math.abs(v) < 1e-9 ? 0 : v);
      say(g, name, 14, y, '#263c5f', 'left', 12.5, '750'); if (w > 0.5) rect(g, v > 0 ? Z : Z - w, y - 7, w, 14, c, 3);
      say(g, s, v < -1e-9 ? Z - w - 7 : Z + w + 7, y, '#263c5f', v < -1e-9 ? 'right' : 'left', 12.5, '850'); y += 24;
    }
    y += 14;
  }
  say(g, unit, 428, 26, '#657d9c', 'right', 12, '750');
  return y;
}

// ---------- X6: two trolleys collide ----------
// bounce: 0% they stick together; 100% they part as fast as they met, and no kinetic energy is lost.
export const crash = p => {
  const M = p.m1 + p.m2, meet = p.u1 > p.u2, e = p.bounce / 100, total = p.m1 * p.u1 + p.m2 * p.u2, d = p.u1 - p.u2;
  const v1 = meet ? (total - p.m2 * e * d) / M : p.u1, v2 = meet ? (total + p.m1 * e * d) / M : p.u2;
  const ke = (a, b) => (p.m1 * a * a + p.m2 * b * b) / 2, before = ke(p.u1, p.u2), after = ke(v1, v2);
  return { meet, total, v1, v2, before, after, lost: before > 1e-12 ? 100 * (1 - after / before) : 0 };
};
const HIT = 1.6, ROLL = 2.4;
export const crashAt = (p, t) => { const u = t % (HIT + ROLL); return { after: u >= HIT, s: u - HIT, run: Math.floor(t / (HIT + ROLL)) }; };
export const collide = twoPanels('collide', {
  chips: p => { const c = crash(p); return [[`${p.m1} kg at ${fmt(p.u1)} m/s`, `${p.m1} kg, ${fmt(p.u1)} m/s`, C1], [`${p.m2} kg at ${fmt(p.u2)} m/s`, `${p.m2} kg, ${fmt(p.u2)} m/s`, C2], [`Total momentum ${fmt(c.total)} kg m/s`, `Total ${fmt(c.total)} kg m/s`, C3], [!c.meet ? 'They never meet' : p.bounce ? `Bounce ${p.bounce}%` : 'They stick together', !c.meet ? 'Never meet' : p.bounce ? `Bounce ${p.bounce}%` : 'Stick', C4]]; },
  a(g, p, t) {
    const c = crash(p), q = crashAt(p, t || 0.8), S = 40, y = 206, w1 = 38 + 14 * p.m1, w2 = 38 + 14 * p.m2, a = q.after, gap = c.meet ? 0 : 70;
    const x1 = 216 - gap / 2 + S * q.s * (a ? c.v1 : p.u1), x2 = 216 + gap / 2 + S * q.s * (a ? c.v2 : p.u2), v1 = a ? c.v1 : p.u1, v2 = a ? c.v2 : p.u2;
    line(g, 12, y + 10, 428, y + 10, GROUND, 4);
    const cart = (x, w, m, c1, v) => {
      if (x > 440 || x + w < 0) return;   // it has rolled out of the picture
      rect(g, x, y - 38, w, 32, c1, 6); circ(g, x + 11, y + 1, 7, '#2b496c'); circ(g, x + w - 11, y + 1, 7, '#2b496c');
      if (x + w / 2 > 24 && x + w / 2 < 416) text(g, `${m} kg`, x + w / 2, y - 22, 12.5, '#ffffff', '850', 'center');
      if (Math.abs(v) > 0.04) arrow(g, x + w / 2, y - 56, x + w / 2 + Math.sign(v) * (12 + 14 * Math.abs(v)), y - 56, c1, 4);
    };
    cart(x1 - w1, w1, p.m1, BLUE, v1); cart(x2, w2, p.m2, '#c2612a', v2);
    if (a && c.meet && q.s < 0.22) for (let i = 0; i < 5; i++) { const r = (i - 2) * 0.5; line(g, 216 + 12 * Math.sin(r), y - 48 - 6 * Math.cos(r), 216 + 26 * Math.sin(r), y - 50 - 20 * Math.cos(r), '#e0a33a', 3); }
    key(g, [[`trolley 1: ${fmt(v1)} m/s`, BLUE], [`trolley 2: ${fmt(v2)} m/s`, '#c2612a']], 20, 20);
    say(g, !c.meet ? 'no collision' : a ? 'after' : 'before', 428, 20, '#657d9c', 'right', 13); say(g, 'to the right is positive', 20, 264, '#657d9c', 'left', 12.5, '750');
  },
  b(g, p) {
    const c = crash(p), rows = (a, b) => [['trolley 1', p.m1 * a, BLUE], ['trolley 2', p.m2 * b, '#c2612a'], ['total', p.m1 * a + p.m2 * b, PURPLE]];
    ledger(g, [['Before', rows(p.u1, p.u2)], ['After', rows(c.v1, c.v2)]], 'momentum (kg m/s)');
    // Kinetic energy is for later (C9), so a lesson that hides the bounce slider hides these lines too.
    if (window.PU && PU.simShows && !PU.simShows('collide', 'bounce')) { say(g, `${p.m1} × ${fmt(p.u1)} + ${p.m2} × ${p.u2 < 0 ? `(${fmt(p.u2)})` : fmt(p.u2)} = ${fmt(c.total)} kg m/s`, 14, 252, '#263c5f', 'left', 13); return; }
    say(g, `Kinetic energy: ${fmt(c.before)} J before, ${fmt(c.after)} J after`, 14, 250, '#263c5f', 'left', 12.5, '750');
    say(g, c.lost > 0.05 ? `${fmt(c.lost)}% has gone to heat and sound` : 'None has gone to heat and sound', 14, 272, '#657d9c', 'left', 12.5, '750');
  },
  msg: p => crash(p).meet ? 'The two pushes are equal and opposite, so what one trolley loses the other gains. The total momentum never changes.' : ['Trolley 2 moves away at least as fast as trolley 1 comes, so they never meet and nothing changes.', true]
});

// ---------- X6: a skater throws a ball ----------
export const kickback = p => p.ball * p.speed / p.skater;
const HOLD = 1.2, GO = 2.6;
export const throwAt = t => { const u = t % (HOLD + GO); return { s: Math.max(0, u - HOLD), thrown: u >= HOLD, run: Math.floor(t / (HOLD + GO)) }; };
export const recoil = twoPanels('recoil', {
  chips: p => [[`Ball ${p.ball} kg at ${p.speed} m/s`, `${p.ball} kg, ${p.speed} m/s`, C2], [`Skater ${p.skater} kg`, `${p.skater} kg`, C1], [`Recoil ${fmt(kickback(p))} m/s`, `Recoil ${fmt(kickback(p))} m/s`, C4]],
  a(g, p, t) {
    const V = kickback(p), q = throwAt(t || 1.9), S = 30, y = 226, x = 210 - S * V * q.s, k = 1.1 + (p.skater - 30) / 125, r = 7 + 0.9 * p.ball, hx = 210 + 14 * k, bx = hx + r + S * p.speed * q.s, by = y - 6 - 40 * k;
    line(g, 12, y + 10, 428, y + 10, GROUND, 4); line(g, 210, y + 4, 210, y + 16, '#c0455a', 2);
    rect(g, x - 30, y - 8, 60, 6, '#8a6b4a', 3); circ(g, x - 20, y + 3, 6, '#2b496c'); circ(g, x + 20, y + 3, 6, '#2b496c'); person(g, x, y - 8, k);
    ball(g, bx, by, r);
    if (q.thrown) { arrow(g, bx + r, by, bx + r + 10 + 7 * p.speed, by, ORANGE, 4); arrow(g, x - 16, y - 8 - 58 * k, x - 16 - Math.min(100, Math.max(12, 46 * V)), y - 8 - 58 * k, BLUE, 4); }
    key(g, [[`ball ${q.thrown ? p.speed : 0} m/s to the right`, ORANGE], [`skater ${q.thrown ? fmt(V) : 0} m/s to the left`, BLUE]], 20, 20);
    say(g, q.thrown ? 'after' : 'before', 428, 20, '#657d9c', 'right', 13); say(g, 'The red mark is where they started.', 20, 266, '#657d9c', 'left', 12.5, '750');
  },
  b(g, p) {
    const M = p.ball * p.speed;
    const y = ledger(g, [['Before the throw', [['total', 0, PURPLE]]], ['After the throw', [['ball', M, ORANGE], ['skater', -M, BLUE], ['total', 0, PURPLE]]]], 'momentum (kg m/s)');
    say(g, `${p.skater} kg × ${fmt(kickback(p))} m/s = ${p.ball} kg × ${p.speed} m/s`, 14, Math.min(262, y + 14), '#263c5f', 'left', 13);
  },
  msg: () => 'At rest the total momentum is zero, and it stays zero. The two momentums are equal and opposite, so the heavier one moves more slowly.'
});
