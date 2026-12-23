// The older animations that Grade 9 uses, redrawn (review of 23 December 2026) as two panels of 440 × 296 units, so they
// can be read on a phone: the scene, and a graph or bars that explain it. The sliders, the models (predict.js) and the
// numbers are the ones they have always had.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';
import { G, RAD, PI, BLUE, ORANGE, TEAL, PURPLE, GROUND, SLATE, RED, C1, C2, C3, C4, C5, at, dot, shape2, say, key, span, bars, person, ball, tone } from './kit.js';

const INK2 = '#b5562a';

// ---------- light and shadows ----------
export const SCREEN = 67.5;   // cm from the lamp to the screen
export const shadowOf = p => p.height * SCREEN / p.distance;
// The lamp, the object and its shadow on the screen, seen from the side. Used here and in "Plotting readings" (scenes7).
export function shadowScene(g, d, h, s = 4.6) {
  const lx = 36, cy = 136, ox = lx + d * s, sx = lx + SCREEN * s, a = h * s / 2, A = h * SCREEN / d * s / 2, H = h * SCREEN / d;
  shape2(g, [[lx, cy], [sx, 10], [sx, 262]], tone('#fff3c9', '#5c5029')); shape2(g, [[ox, cy - a], [sx, cy - A], [sx, cy + A], [ox, cy + a]], tone('#d3dbec', '#10172a'));
  for (const k of [-1, 1]) line(g, lx, cy, sx, cy + k * A, '#e0a13c', 2);
  rect(g, sx, 8, 9, 256, tone('#aabdd5', '#d9c987'), 3); rect(g, sx, cy - A, 9, 2 * A, tone('#354b78', '#05070f'), 2); rect(g, ox - 6, cy - a, 12, 2 * a, '#677dd9', 4);
  circ(g, lx, cy, 14, '#ffca62', '#f1a342'); for (let k = 0; k < 8; k++) line(g, lx + 18 * Math.cos(k * PI / 4), cy + 18 * Math.sin(k * PI / 4), lx + 24 * Math.cos(k * PI / 4), cy + 24 * Math.sin(k * PI / 4), '#f3b34c', 2.5);
  say(g, 'lamp', lx, cy + 38, ink, 'center'); say(g, 'object', ox, cy + a + 15, '#4257b8', 'center'); say(g, 'screen', sx + 5, 278, ink, 'center');
  span(g, sx + 20, cy - A, sx + 20, cy + A, 'shadow', '#354b78', 9, 'left'); say(g, `${H.toFixed(1)} cm`, sx + 29, cy + 17, '#354b78', 'left', 14, '900');
  span(g, lx, 280, ox, 280, `${d} cm`, ink, -11);
}
export const shadow = twoPanels('shadow', {
  chips: p => [[`Shadow ${shadowOf(p).toFixed(1)} cm tall`, `Shadow ${shadowOf(p).toFixed(1)} cm`, C1], [`Object ${p.height} cm tall`, `Object ${p.height} cm`, C3], [`${p.distance} cm from the lamp`, `${p.distance} cm away`, C5]],
  a: (g, p) => shadowScene(g, p.distance, p.height),
  b(g, p) {
    const f = d => p.height * SCREEN / d, ys = ticks(f(15)), [X, Y] = axes(g, [46, 40, 370, 210], [15, 20, 25, 30, 35, 40], ys, 'distance from the lamp (cm)', 'height of the shadow (cm)');
    curve(g, f, X, Y, 15, 40, '#4257b8', 4);
    const d2 = p.distance <= 20 ? p.distance * 2 : p.distance / 2;
    if (d2 >= 15) { circ(g, X(d2), Y(f(d2)), 5, '#fff', '#4257b8'); d2 > p.distance ? say(g, 'twice as far: half the shadow', 412, Y(f(d2)) + 22, muted, 'right', 12.5) : say(g, 'half as far: twice the shadow', X(d2) + 12, Y(f(d2)) - 8, muted, 'left', 12.5); }
    path(g, [[X(p.distance), Y(0)], [X(p.distance), Y(f(p.distance))], [X(15), Y(f(p.distance))]], '#9db0dc', 2, [4, 5]); dot(g, X(p.distance), Y(f(p.distance)), '#4257b8');
  },
  msg: () => 'The object blocks part of a widening cone of rays. Further from the lamp it blocks less of it, so its shadow is smaller.'
});

// ---------- a pendulum ----------
const period = p => 2 * PI * Math.sqrt(p.length / p.gravity);
export const pendulum = twoPanels('pendulum', {
  chips: p => [[`Period T = ${period(p).toFixed(2)} s`, `T = ${period(p).toFixed(2)} s`, C4], [`Length ${p.length.toFixed(2)} m`, `${p.length.toFixed(2)} m`, C1], [`Gravity ${p.gravity.toFixed(1)} m/s²`, `g = ${p.gravity.toFixed(1)}`, C5]],
  a(g, p, t) {
    const T = period(p), th = 0.56 * Math.cos(2 * PI * t / T), w = -0.56 * 2 * PI / T * Math.sin(2 * PI * t / T), L = p.length * 142, px = 146, py = 24, x = px + L * Math.sin(th), y = py + L * Math.cos(th);
    line(g, 90, 14, 202, 14, GROUND, 7); g.beginPath(); g.arc(px, py, L, PI / 2 - 0.56, PI / 2 + 0.56); g.strokeStyle = '#a8b9d8'; g.lineWidth = 2; g.setLineDash([6, 5]); g.stroke(); g.setLineDash([]);
    line(g, px, py, px, py + L, '#c6d2e6', 1.5, [3, 5]); line(g, px, py, x, y, '#405a87', 3); circ(g, px, py, 5, ink); ball(g, x, y, 13);
    // The pull of the string is toward the pivot; the weight's part along the path always points back to the middle.
    const W = Math.min(46, (L - 8) / 1.32), pull = W * (Math.cos(th) + w * w * p.length / p.gravity), back = -Math.sin(th) * W * 1.5;
    arrow(g, x, y, x, y + W, SLATE, 4); arrow(g, x, y, x - pull * Math.sin(th), y - pull * Math.cos(th), PURPLE, 4);
    if (Math.abs(back) > 9) arrow(g, x, y, x + back * Math.cos(th), y - back * Math.sin(th), orange, 5);
    key(g, [['weight', SLATE], ['pull of the string', PURPLE], ['pull back to the middle', orange]], 272, 26, 21);
    say(g, `L = ${p.length.toFixed(2)} m`, (px + x) / 2 + (th < 0 ? 12 : -12), (py + y) / 2 - 6, ink, th < 0 ? 'left' : 'right', 13);
    rect(g, 280, 120, 146, 76, '#eef3fc', 10); say(g, 'time', 294, 140, muted, 'left', 12.5); say(g, `${t.toFixed(1)} s`, 414, 140, ink, 'right', 17, '900'); say(g, 'swings', 294, 174, muted, 'left', 12.5); say(g, `${Math.floor(t / T)}`, 414, 174, ink, 'right', 17, '900');
  },
  b(g, p) {
    const f = L => 2 * PI * Math.sqrt(L / p.gravity), ys = ticks(f(1.5)), [X, Y] = axes(g, [46, 40, 370, 210], [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5], ys, 'length (m)', 'time for one swing (s)');
    curve(g, f, X, Y, 0, 1.5, ORANGE, 4);
    if (p.length <= 0.75) { const q = p.length * 2; circ(g, X(q), Y(f(q)), 5, '#fff', ORANGE); const e = X(q) > 260, tx = e ? Math.min(412, X(q) + 30) : X(q) - 10, al = e ? 'right' : 'left'; say(g, 'twice the length:', tx, Y(f(q)) + (e ? 46 : 24), muted, al, 12.5); say(g, 'only 1.4 times the time', tx, Y(f(q)) + (e ? 62 : 40), muted, al, 12.5); }
    path(g, [[X(p.length), Y(0)], [X(p.length), Y(f(p.length))], [X(0), Y(f(p.length))]], '#f2b58a', 2, [4, 5]); dot(g, X(p.length), Y(f(p.length)), ORANGE); say(g, `${f(p.length).toFixed(2)} s`, X(p.length) - 10, Y(f(p.length)) - 15, INK2, 'right', 14, '900');
  },
  msg: () => 'A longer pendulum takes longer over each swing. The bob is always pulled back towards its lowest point.'
});

// ---------- adding two forces ----------
export const vectors = twoPanels('vectors', {
  chips: p => { const R = Math.hypot(p.a + p.b * Math.cos(p.angle * RAD), p.b * Math.sin(p.angle * RAD)); return [[`A = ${p.a} N`, `A = ${p.a} N`, C1], [`B = ${p.b} N`, `B = ${p.b} N`, C2], [`Angle between them ${p.angle}°`, `${p.angle}°`, C5], [`Resultant ${R.toFixed(1)} N`, `R = ${R.toFixed(1)} N`, C3]]; },
  a(g, p, t) {
    const { a, b } = p, th = p.angle * RAD, bx = b * Math.cos(th), by = b * Math.sin(th), rx = a + bx, ry = by, R = Math.hypot(rx, ry), phi = Math.atan2(ry, rx), flat = p.angle === 0 || p.angle === 180;
    const mn = Math.min(0, bx, rx), mx = Math.max(a, rx, bx), Wd = mx - mn, Hd = Math.max(by, 0.001), s = Math.min(44, 390 / Wd, flat ? 44 : 214 / Hd), ox = 25 + (390 - Wd * s) / 2 - mn * s, oy = flat ? 150 : 268 - (230 - Hd * s) / 2;
    const X = u => ox + u * s, Y = v => oy - v * s, u = t === 0 ? 5 : t % 5, k = u < 1.2 ? 0 : u < 2.6 ? (u - 1.2) / 1.4 : 1, e = k * k * (3 - 2 * k), done = e >= 1, S = e * a;
    rect(g, 0, 0, 440, 296, '#ffffff'); for (let x = ox - Math.floor(ox / s) * s; x <= 440; x += s) line(g, x, 0, x, 296, '#dfe8f5', 1); for (let y = oy - Math.floor(oy / s) * s; y <= 296; y += s) line(g, 0, y, 440, y, '#dfe8f5', 1);
    if (flat) {   // forces along one line are drawn on lines side by side, so neither hides the other
      arrow(g, X(0), oy, X(a), oy, BLUE, 5); say(g, `A = ${a} N`, X(a / 2), oy + 17, BLUE, 'center'); arrow(g, X(S), oy - 44, X(S + bx), oy - 44, orange, 5); say(g, `B = ${b} N`, X(S + bx / 2), oy - 60, INK2, 'center');
      if (done) { path(g, [[X(a), oy], [X(a), oy - 44]], '#9aa8bd', 1.5, [4, 4]); path(g, [[X(rx), oy - 44], [X(rx), oy + 54]], '#9aa8bd', 1.5, [4, 4]); if (R > 0.05) { arrow(g, X(0), oy + 54, X(rx), oy + 54, PURPLE, 6); say(g, `R = ${R.toFixed(1)} N`, X(rx / 2), oy + 73, PURPLE, 'center', 14, '900'); } else say(g, 'the forces balance: R = 0', 220, oy + 73, PURPLE, 'center', 14, '900'); }
    } else {
      if (done) {
        path(g, [[X(0), Y(0)], [X(bx), Y(by)]], '#f2b58a', 2, [6, 5]); path(g, [[X(bx), Y(by)], [X(rx), Y(ry)]], '#9db4f0', 2, [6, 5]); path(g, [[X(a), Y(0)], [X(a) + 48, Y(0)]], '#9aa8bd', 1.5, [4, 4]);
        g.beginPath(); g.arc(X(a), Y(0), 22, -th, 0); g.strokeStyle = orange; g.lineWidth = 2; g.stroke(); if (b > 1) say(g, p.angle + '°', X(a) + 38 * Math.cos(th / 2), Y(0) - 38 * Math.sin(th / 2), INK2, 'center', 12.5);
      }
      arrow(g, X(0), Y(0), X(a), Y(0), BLUE, 5); say(g, `A = ${a} N`, X(a / 2), oy + 16, BLUE, 'center'); arrow(g, X(S), Y(0), X(S + bx), Y(by), orange, 5);
      say(g, `B = ${b} N`, Math.min(406, X(S + bx / 2) + 32 * Math.sin(th)), Y(by / 2) + 20 * Math.cos(th), INK2, 'center');
      if (done) { arrow(g, X(0), Y(0), X(rx), Y(ry), PURPLE, 6); say(g, `R = ${R.toFixed(1)} N`, Math.max(38, X(rx / 2) - 32 * Math.sin(phi)), Y(ry / 2) - 26 * Math.cos(phi), PURPLE, 'center', 14, '900'); }
    }
    circ(g, X(0), Y(0), 4, ink); rect(g, 6, 6, 134, 20, '#ffffff', 5); say(g, '1 square = 1 N', 12, 17, muted, 'left', 12.5);
  },
  b(g, p) {
    const f = d => Math.sqrt(p.a ** 2 + p.b ** 2 + 2 * p.a * p.b * Math.cos(d * RAD)), ys = ticks(p.a + p.b), [X, Y] = axes(g, [46, 40, 370, 210], [0, 45, 90, 135, 180], ys, 'angle between A and B (°)', 'size of the resultant (N)');
    curve(g, f, X, Y, 0, 180, PURPLE, 4); path(g, [[X(p.angle), Y(0)], [X(p.angle), Y(f(p.angle))]], '#b9a9e6', 2, [4, 5]); dot(g, X(p.angle), Y(f(p.angle)), PURPLE);
    const rule = p.angle === 0 ? ['Same direction: add', `${p.a} + ${p.b} = ${p.a + p.b} N`] : p.angle === 180 ? ['Opposite: subtract', `${Math.max(p.a, p.b)} − ${Math.min(p.a, p.b)} = ${Math.abs(p.a - p.b)} N`] : p.angle === 90 ? ['Right angle: Pythagoras', `√(${p.a * p.a} + ${p.b * p.b}) = ${f(90).toFixed(1)} N`] : ['Any other angle:', 'draw to scale, then measure'];
    say(g, rule[0], 412, 54, ink, 'right', 13.5, '850'); say(g, rule[1], 412, 74, PURPLE, 'right', 13.5, '850');
  },
  msg: () => 'Slide B so its tail sits on A’s tip: the resultant runs from the start of A to the end of B.'
});

// ---------- forces on a cart ----------
const cart = p => { const fr = Math.min(p.friction, p.push), net = p.push - fr; return { fr, net, a: net / p.mass, W: p.mass * G }; };
export const motionAt = t => t === 0 ? 1.5 : Math.min(4, t % 5.5);   // each run lasts 4 s, then rests a moment
export const motion = twoPanels('motion', {
  chips: p => { const c = cart(p); return [[`Net force ${c.net.toFixed(1)} N`, `Net ${c.net.toFixed(1)} N`, C1], [`Acceleration ${c.a.toFixed(2)} m/s²`, `a = ${c.a.toFixed(2)} m/s²`, C4], [`Mass ${p.mass} kg`, `${p.mass} kg`, C5]]; },
  a(g, p, t) {
    const c = cart(p), u = motionAt(t), y = 172, cx = 210, w = 92 + 5 * p.mass, h = 26 + 4 * p.mass, gone = c.a * u * u / 2 * 26, top = y - 13 - h;
    rect(g, 0, y + 12, 440, 9, '#a6bbd2', 0); for (let i = -1; i < 12; i++) { const x = ((i * 44 - gone) % 528 + 528) % 528 - 44; line(g, x, y + 32, x + 20, y + 32, '#becada', 3); }
    if (c.a) for (let i = 0; i < 3; i++) line(g, cx - w / 2 - 14 - 4 * u * c.a, top + 8 + i * 12, cx - w / 2 - 8, top + 8 + i * 12, '#cdd9ee', 3);
    rect(g, cx - w / 2, top, w, h, '#6c83eb', 9); for (const k of [-1, 1]) { circ(g, cx + k * w * 0.32, y, 13, '#2b496c'); at(g, cx + k * w * 0.32, y, gone / 13, () => line(g, -8, 0, 8, 0, '#8ba2c6', 3)); } say(g, `${p.mass} kg`, cx, top + h / 2 + 1, '#ffffff', 'center', 14, '900');
    // the push acts on the cart's back; friction acts at its wheels, along the ground
    if (p.push) { arrow(g, cx - w / 2 - 6 - p.push * 8, top + h / 2, cx - w / 2 - 2, top + h / 2, BLUE, 6); say(g, `push ${p.push} N`, Math.min(cx - w / 2 - 34, cx - w / 2 - 6 - p.push * 4), top + h / 2 - 17, BLUE, 'center'); }
    if (c.fr) { arrow(g, cx + w / 2 + 4 + c.fr * 8, y + 7, cx + w / 2 + 4, y + 7, orange, 6); say(g, `friction ${c.fr} N`, cx + w / 2 + 10 + c.fr * 4, y - 12, INK2, c.fr < 6 ? 'left' : 'center'); }
    const k = 0.92 * c.W; arrow(g, cx, y + 21, cx, y + 21 + Math.max(24, k), SLATE, 5); say(g, `weight ${c.W.toFixed(0)} N`, cx + 13, y + 20 + Math.max(28, k), SLATE, 'left'); arrow(g, cx, top - 1, cx, top - 1 - Math.max(24, k), PURPLE, 5); say(g, `push of the ground ${c.W.toFixed(0)} N`, cx + 13, top + 6 - Math.max(24, k), PURPLE, 'left');
    say(g, 'up and down: a smaller scale', 432, 284, muted, 'right', 12.5, '700');
  },
  b(g, p, t) {
    const c = cart(p), u = motionAt(t), ys = ticks(Math.max(4, 4 * c.a)), [X, Y] = axes(g, [46, 40, 370, 210], [0, 1, 2, 3, 4], ys, 'time (s)', 'speed (m/s)');
    path(g, [[X(0), Y(0)], [X(4), Y(4 * c.a)]], '#a9d8c9', 3, [7, 6]); path(g, [[X(0), Y(0)], [X(u), Y(c.a * u)]], TEAL, 4); dot(g, X(u), Y(c.a * u), TEAL); say(g, `${(c.a * u).toFixed(1)} m/s`, Math.max(60, X(u) - 12), Math.max(52, Y(c.a * u) - 14), TEAL, u > 1 ? 'right' : 'left', 14, '900');
    say(g, c.a ? `the slope is the acceleration, ${c.a.toFixed(2)} m/s²` : 'no resultant force: the speed doesn’t change', 412, c.a ? Y(0) - 14 : Y(ys[1]), muted, 'right', 12.5);
  },
  msg: p => p.push === 0 ? 'No push, so no friction: with zero resultant force the cart stays as it is (Newton’s first law).' : p.push <= p.friction ? ['Friction balances the push, so the cart stays at rest: a = 0.', true] : 'The cart speeds up because the push is bigger than the friction. More mass means less acceleration.'
});

// ---------- falling through air ----------
export const fall = twoPanels('fall', {
  chips: p => [[`Mass ${p.mass} kg`, `${p.mass} kg`, C1], [p.place === 0 ? 'On the Moon: no air' : `Area facing the air ${p.area.toFixed(1)} m²`, p.place === 0 ? 'Moon: no air' : `${p.area.toFixed(1)} m²`, C3], ['Played at 2× speed', '2× speed', C4]],
  a(g, p, t) {
    const moon = p.place === 0, gr = moon ? 1.6 : G, W = p.mass * gr, vt = moon ? 1e4 : Math.sqrt(2 * W / (1.2 * p.area)), u = t === 0 ? 4 : Math.min(20, (t * 2) % 24), v = vt * Math.tanh(gr * u / vt), gone = moon ? gr * u * u / 2 : vt * vt / gr * Math.log(Math.cosh(gr * u / vt)), D = moon ? 0 : W * (v / vt) ** 2, acc = gr * (1 - (v / vt) ** 2), cx = 160, cy = 140, hw = 8 + 18 * Math.sqrt(p.area);
    rect(g, 0, 0, 440, 296, moon ? '#e6e6f0' : '#dfeefb'); for (let i = 0; i < 9; i++) { const yy = ((i * 73 + 30 - gone * 9) % 340 + 340) % 340 - 20, xx = 14 + (i * 97) % 412; line(g, xx, yy, xx, yy + Math.min(46, 4 + v * 0.7), moon ? '#cfcfdc' : '#b9d3ea', 3); }
    g.beginPath(); g.ellipse(cx, cy, hw, 11, 0, 0, 2 * PI); g.fillStyle = '#8055c4'; g.fill(); circ(g, cx, cy - 3, 9, '#ffd9b8', '#c47a45');
    const len = moon ? 24 : 78; arrow(g, cx, cy + 13, cx, cy + 13 + len, orange, 6); say(g, `weight ${W.toFixed(0)} N`, cx + 14, cy + 12 + len / 2, INK2, 'left', 13.5, '850');
    if (D / W > 0.03) arrow(g, cx, cy - 14, cx, cy - 14 - 78 * D / W, teal, 6); say(g, moon ? 'no air resistance' : `air resistance ${D.toFixed(0)} N`, cx + 14, cy - 50, TEAL, 'left', 13.5, '850');
    say(g, `speed ${v.toFixed(1)} m/s`, 14, 252, ink, 'left', 14, '900'); say(g, `acceleration ${acc.toFixed(1)} m/s²`, 14, 275, ink, 'left', 13); say(g, `fallen ${gone.toFixed(0)} m`, 428, 275, muted, 'right', 13);
  },
  b(g, p, t) {
    const moon = p.place === 0, gr = moon ? 1.6 : G, vt = moon ? 1e4 : Math.sqrt(2 * p.mass * G / (1.2 * p.area)), u = t === 0 ? 20 : Math.min(20, (t * 2) % 24), f = s => vt * Math.tanh(gr * s / vt);
    const [X, Y] = axes(g, [46, 40, 370, 210], [0, 5, 10, 15, 20], [0, 20, 40, 60, 80], 'time (s)', 'speed (m/s)');
    path(g, [[X(0), Y(0)], [X(80 / 9.8), Y(80)]], '#9aa8bd', 3, [7, 6]); say(g, moon ? 'Earth, without air' : 'no air', X(8.4), Y(75), muted, 'left', 12.5);
    if (moon) { say(g, 'no terminal velocity:', 412, Y(52), INK2, 'right', 13); say(g, 'the speed keeps growing', 412, Y(45), INK2, 'right', 13); } else { line(g, X(0), Y(vt), X(20), Y(vt), orange, 2, [4, 5]); say(g, `terminal velocity ${vt.toFixed(1)} m/s`, 412, Y(vt) - 12, INK2, 'right', 13, '850'); }
    curve(g, f, X, Y, 0, Math.max(0.01, u), PURPLE, 4); dot(g, X(u), Y(f(u)), PURPLE);
  },
  msg: p => p.place === 0 ? ['With no air, her mass and area make no difference: a hammer and a feather would fall beside her.', true] : 'Air resistance grows with speed until it equals the weight; then she falls at a steady terminal velocity.'
});

// ---------- energy on a curved track ----------
// Bars and track keep one scale whatever the settings, so 1 m and 4 m can be compared.
export const energyNow = (p, t) => { const w = 1.6, left = p.height * Math.pow(1 - p.friction / 100, 2 * w * t / PI), y = left * Math.cos(w * t) ** 2; return { left, y, x: -Math.sqrt(left / 5) * Math.cos(w * t), pe: G * y, ke: G * (left - y), heat: G * (p.height - left) }; };
export const energy = twoPanels('energy', {
  chips: p => [[`Start height ${p.height} m`, `${p.height} m up`, C1], [`Speed at the bottom ${Math.sqrt(2 * G * p.height * (1 - p.friction / 100)).toFixed(1)} m/s`, `Bottom ${Math.sqrt(2 * G * p.height * (1 - p.friction / 100)).toFixed(1)} m/s`, C4], [`Loses ${p.friction}% on the way down`, `Loses ${p.friction}%`, C5]],
  a(g, p, t) {
    const e = energyNow(p, t), cx = 226, hw = 186, yb = 258, S = 44, Y = q => yb - S * 5 * (q / hw) ** 2;
    for (let m = 0; m <= 5; m++) { line(g, 34, yb - m * S, 420, yb - m * S, '#e0e8f4', 1); say(g, m + ' m', 28, yb - m * S, muted, 'right', 12.5, '700'); }
    path(g, Array.from({ length: 63 }, (_, i) => [cx - hw + i * hw / 31, Y(-hw + i * hw / 31) + 6]), '#7b92c1', 10);
    line(g, cx - hw, yb - p.height * S, 420, yb - p.height * S, orange, 1.5, [5, 5]); say(g, 'starting height', cx, yb - p.height * S - 11, INK2, 'center', 12.5);
    const x = cx + hw * e.x, y = Y(hw * e.x), slope = Math.atan(-2 * S * 5 * e.x / hw); ball(g, x + 13 * Math.sin(-slope) * -1, y - 13 * Math.cos(slope), 13);
  },
  b: (g, p, t) => { const e = energyNow(p, t); bars(g, [['kinetic energy', e.ke, `${e.ke.toFixed(1)} J`, BLUE], ['potential energy', e.pe, `${e.pe.toFixed(1)} J`, orange], ['lost as heat', e.heat, `${e.heat.toFixed(1)} J`, '#9aa7b8'], ['total', G * p.height, `${(G * p.height).toFixed(1)} J`, TEAL]], 49, 20, 36, 326, 62); say(g, 'for each kilogram', 428, 14, muted, 'right', 12.5, '700'); },
  msg: () => 'Potential energy is largest at the top and kinetic energy at the bottom; friction turns some into heat. The total stays the same.'
});

// ---------- a stretched spring ----------
export const spring = twoPanels('spring', {
  chips: p => [[`Extension x = F ÷ k = ${(100 * p.load / p.k).toFixed(1)} cm`, `x = ${(100 * p.load / p.k).toFixed(1)} cm`, C1], [`Spring constant ${p.k} N/m`, `${p.k} N/m`, C3], [`Energy stored ½Fx = ${(p.load * p.load / p.k / 2).toFixed(2)} J`, `${(p.load * p.load / p.k / 2).toFixed(2)} J`, C2]],
  a(g, p, t) {
    const X = p.load / p.k, u = t % 6.5, q = Math.max(0, Math.min(1, (u - 0.2) / 1.8)), e = t === 0 ? 1 : q * q * (3 - 2 * q), s = X * e, S = 310, cx = 200, y0 = 74, ye = y0 + s * S, pull = p.k * s;
    rect(g, 110, 8, 180, 12, GROUND, 4); const L = ye - 32, pts = [[cx, 20], [cx, 26]]; for (let i = 0; i < 22; i++) pts.push([cx + (i % 2 ? -14 : 14), 26 + L * (i + 0.5) / 22]); pts.push([cx, ye - 6], [cx, ye + 3]); path(g, pts, PURPLE, 3);
    rect(g, cx - 27, ye + 3, 54, 34, '#6c83eb', 7); say(g, p.load + ' N', cx, ye + 21, '#ffffff', 'center', 14, '900');
    rect(g, 74, y0, 24, 0.5 * S, '#fff4d6', 2); for (let c = 0; c <= 50; c += 5) { const yy = y0 + c / 100 * S; line(g, 74, yy, c % 10 ? 83 : 90, yy, '#8a7a4d', c % 10 ? 1 : 1.6); if (c % 10 === 0) say(g, c, 68, yy, muted, 'right', 12.5, '700'); } say(g, 'cm', 86, y0 - 11, muted, 'center', 12.5, '700');
    line(g, 98, y0, cx + 60, y0, '#9aa8bd', 1.5, [5, 4]); say(g, 'unstretched', cx + 64, y0, muted, 'left', 12.5, '750'); line(g, 98, ye, cx - 30, ye, orange, 1.5, [4, 3]);
    if (s * S > 16) { line(g, cx - 46, y0, cx - 46, ye, orange, 2.5); line(g, cx - 51, y0, cx - 41, y0, orange, 2.5); line(g, cx - 51, ye, cx - 41, ye, orange, 2.5); say(g, 'x', cx - 58, (y0 + ye) / 2, INK2, 'center', 14, '900'); }
    arrow(g, cx + 46, ye + 37, cx + 46, ye + 29 - pull * 7, PURPLE, 4); say(g, `spring pulls ${pull.toFixed(1)} N`, cx + 58, ye + 12, PURPLE, 'left', 13, '850'); say(g, e >= 1 ? 'pull = load' : 'lowering the load…', cx + 58, ye + 30, muted, 'left', 12.5, '750');
  },
  b(g, p, t) {
    const X0 = p.load / p.k, u = t % 6.5, q = Math.max(0, Math.min(1, (u - 0.2) / 1.8)), s = X0 * (t === 0 ? 1 : q * q * (3 - 2 * q)), F = p.k * s, xm = Math.min(0.5, 10 / p.k), [X, Y] = axes(g, [46, 40, 370, 210], [0, 10, 20, 30, 40, 50], [0, 2, 4, 6, 8, 10], 'extension (cm)', 'force (N)');
    path(g, [[X(0), Y(0)], [X(100 * xm), Y(p.k * xm)]], '#b9a9e6', 3, [7, 6]);
    if (s > 0) { shape2(g, [[X(0), Y(0)], [X(100 * s), Y(F)], [X(100 * s), Y(0)]], 'rgba(237,150,96,0.35)'); path(g, [[X(0), Y(0)], [X(100 * s), Y(F)]], PURPLE, 4); } dot(g, X(100 * s), Y(F), PURPLE);
    const far = 100 * s > 28; say(g, 'energy stored so far', X(100 * s) + (far ? -12 : 14), far ? Y(0) - 34 : Math.max(62, Math.min(Y(0) - 32, Y(F / 2) - 8)), INK2, far ? 'right' : 'left', 12.5); say(g, `${(F * s / 2).toFixed(2)} J`, X(100 * s) + (far ? -12 : 14), far ? Y(0) - 14 : Math.max(80, Math.min(Y(0) - 14, Y(F / 2) + 10)), INK2, far ? 'right' : 'left', 15, '900');
  },
  msg: () => 'The line’s gradient is the spring constant; the shaded area under it is the energy stored in the spring.'
});

// ---------- a lever ----------
export const lever = twoPanels('lever', {
  chips: p => { const E = p.load * p.loadArm / p.effortArm, MA = p.effortArm / p.loadArm; return [[`Effort needed ${E.toFixed(1)} N`, `Effort ${E.toFixed(1)} N`, C2], [`Mechanical advantage ${MA.toFixed(2)}`, `MA = ${MA.toFixed(2)}`, C4], [`The effort end moves ${MA.toFixed(1)}× as far`, `moves ${MA.toFixed(1)}×`, C5]]; },
  a(g, p, t) {
    const E = p.load * p.loadArm / p.effortArm, S = 146, fx = 174, fy = 168, th = 0.1 * Math.sin(t * 0.9), c = Math.cos(th), s = Math.sin(th), lx = fx - p.loadArm * S * c, ly = fy - p.loadArm * S * s, rx = fx + p.effortArm * S * c, ry = fy + p.effortArm * S * s, el = Math.max(18, Math.min(90, 12 + E * 0.35));
    rect(g, 10, 212, 420, 8, '#a6bbd2', 4); shape2(g, [[fx, fy + 5], [fx - 26, 212], [fx + 26, 212]], GROUND); say(g, 'fulcrum', fx + 32, 200, muted, 'left', 12.5, '750');
    line(g, lx, ly, rx, ry, '#c89d6a', 11); rect(g, lx - 27, ly - 52, 54, 46, '#6c83eb', 8); say(g, p.load + ' N', lx, ly - 29, '#ffffff', 'center', 14, '900'); say(g, 'load', lx, ly - 64, BLUE, 'center');
    arrow(g, rx, ry - 10 - el, rx, ry - 8, orange, 6); say(g, `effort ${E.toFixed(1)} N`, Math.min(rx, 384), ry - 24 - el, INK2, 'center', 13.5, '850');
    span(g, fx - p.loadArm * S, 246, fx, 246, `${p.loadArm.toFixed(1)} m`, BLUE, 16); span(g, fx, 246, fx + p.effortArm * S, 246, `${p.effortArm.toFixed(1)} m`, INK2, 16); say(g, 'load arm', Math.min(fx - 34, fx - p.loadArm * S / 2), 280, BLUE, 'center', 12.5); say(g, 'effort arm', Math.max(fx + 41, fx + p.effortArm * S / 2), 280, INK2, 'center', 12.5);
  },
  b(g, p) {
    const f = a => p.load * p.loadArm / a, E = f(p.effortArm), top = Math.min(f(0.2), Math.max(3 * p.load, E * 1.1)), ys = ticks(top), ym = ys[ys.length - 1], [X, Y] = axes(g, [46, 40, 370, 210], [0, 0.4, 0.8, 1.2, 1.6], ys, 'effort arm (m)', 'effort needed (N)');
    curve(g, a => Math.min(ym, f(a)), X, Y, Math.max(0.2, p.load * p.loadArm / ym), 1.6, orange, 4); line(g, X(0), Y(p.load), X(1.6), Y(p.load), BLUE, 2, [5, 5]); say(g, `the load, ${p.load} N`, 412, Y(p.load) - 11, BLUE, 'right', 12.5);
    path(g, [[X(p.effortArm), Y(0)], [X(p.effortArm), Y(E)], [X(0), Y(E)]], '#f2b58a', 2, [4, 5]); dot(g, X(p.effortArm), Y(E), ORANGE); say(g, `${E.toFixed(1)} N`, X(p.effortArm) + (p.effortArm > 1.3 ? -4 : 11), Math.max(56, Y(E) - (E < p.load && E > p.load * 0.55 ? -18 : 14)), INK2, p.effortArm > 1.3 ? 'right' : 'left', 14, '900');
  },
  msg: () => 'A longer effort arm needs a smaller effort, but the effort end moves further: the work in equals the work out.'
});

// ---------- a block and tackle ----------
export const pulley = twoPanels('pulley', {
  chips: p => { const n = Math.round(p.strands), eta = 1 - p.friction / 100, E = p.load / (n * eta); return [[`Effort needed ${E.toFixed(1)} N`, `Effort ${E.toFixed(1)} N`, C2], [`Mechanical advantage ${(p.load / E).toFixed(2)}`, `MA = ${(p.load / E).toFixed(2)}`, C4], [`Efficiency ${(eta * 100).toFixed(0)}%`, `Eff. ${(eta * 100).toFixed(0)}%`, C3]]; },
  a(g, p, t) {
    // One rope runs over every wheel in turn. With an even number of strands it starts at the top block, with an odd number at the bottom one.
    const n = Math.max(1, Math.round(p.strands)), E = p.load / (n * (1 - p.friction / 100)), sp = 28, x0 = 206 - n * sp / 2, X = i => x0 + i * sp, r = Math.min(34, 128 / n) * (0.5 - 0.5 * Math.cos(t * 0.8)), top = 46, bot = 176 - r, hand = 96 + n * r, rope = '#a5702c', cx = (X(0) + X(n - 1)) / 2;
    rect(g, X(0) - 70, 4, n * sp + 160, 10, GROUND, 4); line(g, (X(0) + X(n)) / 2, 14, (X(0) + X(n)) / 2, 26, ink, 3); rect(g, X(0) - 10, 26, n * sp + 20, 40, '#d6e0f2', 8);
    if (n > 1) { rect(g, X(0) - 10, bot - 18, (n - 1) * sp + 20, 38, '#d6e0f2', 8); line(g, cx, bot + 20, cx, bot + 34, ink, 3); }
    const wheel = (x, y) => { circ(g, x, y, sp / 2 - 1, '#ffffff', SLATE); at(g, x, y, r / 6, () => { line(g, -7, 0, 7, 0, '#9fb2ce', 2.5); line(g, 0, -7, 0, 7, '#9fb2ce', 2.5); }); circ(g, x, y, 3, ink); };
    for (let i = 0; i < n; i++) { const up = (n - 1 - i) % 2 === 0; wheel((X(i) + X(i + 1)) / 2, up ? top : bot); }
    for (let i = 0; i < n; i++) line(g, X(i), i === 0 && n % 2 === 0 ? 62 : top, X(i), n === 1 ? bot + 34 : bot, rope, 3);
    for (let i = 0; i < n; i++) { const up = (n - 1 - i) % 2 === 0, m = (X(i) + X(i + 1)) / 2; g.beginPath(); g.arc(m, up ? top : bot, sp / 2, up ? PI : 0, up ? 2 * PI : PI); g.strokeStyle = rope; g.lineWidth = 3; g.stroke(); }
    line(g, X(n), top, X(n), hand, rope, 3); circ(g, X(n), hand, 7, '#ffd9b8', '#c47a45'); const el = Math.max(16, Math.min(56, 10 + E * 0.25)); arrow(g, X(n), hand + 8, X(n), hand + 8 + el, orange, 6); say(g, 'effort', X(n) + 13, hand + 4, INK2, 'left', 13); say(g, `${E.toFixed(1)} N`, X(n) + 13, hand + 21, INK2, 'left', 14, '900');
    rect(g, cx - 32, bot + 34, 64, 38, '#6c83eb', 8); say(g, p.load + ' N', cx, bot + 54, '#ffffff', 'center', 14, '900'); say(g, 'load', cx - 40, bot + 54, BLUE, 'right');
    say(g, `${n} strand${n === 1 ? '' : 's'}`, X(0) - 16, 112, '#8a5a1c', 'right', 13.5, '850'); say(g, n === 1 ? 'holds the load' : 'hold the load', X(0) - 16, 129, '#8a5a1c', 'right', 12.5);
  },
  b(g, p) {
    const n = Math.round(p.strands), E = p.load / (n * (1 - p.friction / 100)), row = (y, name, v, max, shown, c) => { say(g, name, 92, y, ink, 'right', 13, '750'); rect(g, 100, y - 9, 250, 18, '#e6edf8', 5); rect(g, 100, y - 9, Math.max(4, 250 * Math.min(1, v / max)), 18, c, 5); say(g, shown, 358, y + 1, ink, 'left', 13.5, '850'); };
    const mF = Math.max(p.load, E), mW = Math.max(p.load, E * n);
    say(g, 'Forces', 14, 16, muted, 'left', 12.5); row(38, 'load', p.load, mF, `${p.load} N`, BLUE); row(62, 'effort', E, mF, `${E.toFixed(1)} N`, orange);
    say(g, 'Distances, when the load rises 1 m', 14, 96, muted, 'left', 12.5); row(118, 'load rises', 1, Math.max(n, 1), '1 m', BLUE); row(142, 'rope pulled', n, Math.max(n, 1), `${n} m`, orange);
    say(g, 'Work = force × distance', 14, 176, muted, 'left', 12.5); row(198, 'work out', p.load, mW, `${p.load} J`, BLUE); row(222, 'work in', E * n, mW, `${(E * n).toFixed(0)} J`, orange); row(246, 'heat', E * n - p.load, mW, `${(E * n - p.load).toFixed(0)} J`, '#9aa7b8');
    say(g, p.friction ? 'friction: more work in than out' : 'no friction: work in = work out', 428, 278, muted, 'right', 12.5);
  },
  msg: p => p.friction > 0 ? 'Friction in the pulleys means a bigger effort: the mechanical advantage is less than the number of strands.' : 'More supporting strands: a smaller effort, but more rope to pull for each metre the load rises.'
});

// ---------- moments on a beam ----------
export const moments = twoPanels('moments', {
  chips: p => { const ma = p.w1 * p.d1, mb = p.w2 * p.d2, net = mb - ma; return [[`Left ${p.w1} N × ${p.d1.toFixed(1)} m = ${ma.toFixed(2)} N m`, `Left ${ma.toFixed(2)} N m`, C1], [`Right ${p.w2} N × ${p.d2.toFixed(1)} m = ${mb.toFixed(2)} N m`, `Right ${mb.toFixed(2)} N m`, C2], [Math.abs(net) < 0.005 ? 'Balanced' : `Resultant ${Math.abs(net).toFixed(2)} N m ${net > 0 ? 'clockwise' : 'anticlockwise'}`, Math.abs(net) < 0.005 ? 'Balanced' : `Net ${Math.abs(net).toFixed(2)}`, Math.abs(net) < 0.005 ? C4 : '#fdeaea']]; },
  a(g, p, t) {
    const net = p.w2 * p.d2 - p.w1 * p.d1, bal = Math.abs(net) < 0.005, tau = t % 6, u = Math.max(0, tau - 0.6), th = bal || t === 0 ? 0 : Math.sign(net) * Math.min(0.2, (0.05 + 0.1 * Math.abs(net)) * u * u), S = 192, cx = 220, by = 112, c = Math.cos(th), s = Math.sin(th), bx = r => cx + r * S * c, yy = r => by + r * S * s;
    rect(g, 20, 276, 400, 8, '#a6bbd2', 4); shape2(g, [[cx, by], [cx - 20, 276], [cx + 20, 276]], GROUND); line(g, bx(-1.05), yy(-1.05), bx(1.05), yy(1.05), '#c89d6a', 11);
    for (let i = -10; i <= 10; i++) { const r = i / 10, h = i % 5 ? 4 : 6; line(g, bx(r) + h * s, yy(r) - h * c, bx(r) - h * s, yy(r) + h * c, '#8a6a3f', i % 5 ? 1 : 2); } circ(g, cx, by, 6, '#ffffff', ink);
    const hang = (r, w, col) => { const x = bx(r), y = yy(r), z = 24 + w * 1.6; line(g, x, y, x, y + 24, ink, 2); rect(g, x - z / 2 - 5, y + 24, z + 10, z, col, 6); say(g, w + ' N', x, y + 25 + z / 2, '#ffffff', 'center', 13.5, '900'); }; hang(-p.d1, p.w1, BLUE); hang(p.d2, p.w2, ORANGE);
    span(g, cx - p.d1 * S, 48, cx, 48, `${p.d1.toFixed(1)} m`, BLUE, -14); span(g, cx, 48, cx + p.d2 * S, 48, `${p.d2.toFixed(1)} m`, INK2, -14);
    if (tau < 0.6 && !bal && t) say(g, 'held level, then let go', cx, 14, muted, 'center', 12.5);
  },
  b(g, p) {
    const ma = p.w1 * p.d1, mb = p.w2 * p.d2, net = mb - ma, cx = 220, m = 20, arc = (x, y, cw, c) => { g.beginPath(); g.arc(x, y, 20, cw ? -2.6 : -0.54, cw ? 0.6 : -3.74, !cw); g.strokeStyle = c; g.lineWidth = 4; g.stroke(); const e = cw ? 0.6 : -3.74, ex = x + 20 * Math.cos(e), ey = y + 20 * Math.sin(e), d = cw ? 1 : -1; arrow(g, ex + d * 6 * Math.sin(e), ey - d * 6 * Math.cos(e), ex - d * 3 * Math.sin(e), ey + d * 3 * Math.cos(e), c, 3); };
    arc(110, 38, false, BLUE); arc(330, 38, true, ORANGE); say(g, 'anticlockwise', 110, 74, BLUE, 'center', 13.5, '850'); say(g, 'clockwise', 330, 74, INK2, 'center', 13.5, '850');
    rect(g, cx - 200, 96, 400, 30, '#e6edf8', 6); rect(g, cx - Math.min(200, ma * m), 96, Math.min(200, ma * m), 30, BLUE, 4); rect(g, cx, 96, Math.min(200, mb * m), 30, ORANGE, 4); line(g, cx, 88, cx, 134, ink, 2.5);
    say(g, `${ma.toFixed(2)} N m`, 110, 146, BLUE, 'center', 16, '900'); say(g, `${mb.toFixed(2)} N m`, 330, 146, INK2, 'center', 16, '900');
    say(g, 'resultant moment', cx, 190, muted, 'center', 12.5); if (Math.abs(net) < 0.005) say(g, 'zero: the beam balances', cx, 214, '#1c7a55', 'center', 17, '900'); else { rect(g, net > 0 ? cx : cx + net * m, 204, Math.min(200, Math.abs(net) * m), 22, RED, 4); line(g, cx, 198, cx, 232, ink, 2.5); say(g, `${Math.abs(net).toFixed(2)} N m ${net > 0 ? 'clockwise' : 'anticlockwise'}`, cx, 252, RED, 'center', 15, '900'); }
  },
  msg: p => Math.abs(p.w2 * p.d2 - p.w1 * p.d1) < 0.005 ? 'The clockwise and anticlockwise moments are equal, so the beam stays level.' : 'The moments are not equal, so the beam turns towards the side with the bigger moment.'
});

// ---------- a sound wave ----------
// Slowed to 0.3 of real time. Particles bunch at compressions and spread at rarefactions; the pressure graph below shares their line.
export const sound = twoPanels('sound', {
  chips: p => [[`${p.freq} vibrations per second (slowed down)`, `${p.freq} per second`, C1], [`Period T = 1 ÷ f = ${(1 / p.freq).toFixed(2)} s`, `T = ${(1 / p.freq).toFixed(2)} s`, C4], [`Amplitude ${p.amp.toFixed(1)}×`, `Amp. ${p.amp.toFixed(1)}×`, C5]],
  a(g, p, t) {
    const x0 = 78, x1 = 430, lam = 640 / p.freq, k = 2 * PI / lam, w = 0.6 * PI * p.freq, A = Math.min(p.amp * 12, 0.85 / k), P = Math.min(34, 46 * A * k), yb = 232, ph = x => k * (x - x0) - w * t;
    rect(g, 14, 42, 40, 118, '#2f4c7d', 9); circ(g, 46, 101, 27, '#748bca', '#304968'); circ(g, 46 - 0.6 * A * Math.sin(w * t), 101, 17, '#b1c1fb');
    circ(g, 88, 14, 4.5, '#2f5fd0'); say(g, 'compression', 98, 14, ink, 'left', 12.5, '750'); circ(g, 206, 14, 4.5, '#a9d3e3', '#6c9fd6'); say(g, 'rarefaction', 216, 14, ink, 'left', 12.5, '750');
    g.save(); g.beginPath(); g.rect(x0 - 6, 24, 440, 150); g.clip();
    for (let row = 0; row < 6; row++) for (let col = -1; col < 34; col++) { const bx = x0 + col * 11.5 + (row % 2) * 5, f = ph(bx), c = -Math.cos(f); circ(g, bx + A * Math.sin(f), 42 + row * 23.5, 3.4, c > 0.4 ? '#2f5fd0' : c < -0.4 ? '#a9d3e3' : '#6c9fd6'); }
    g.restore(); arrow(g, 336, 180, 426, 180, teal, 3); say(g, 'the wave travels', 328, 180, TEAL, 'right', 12.5);
    line(g, x0, yb, x1, yb, '#b9c9dd', 1.5); say(g, 'air', 68, yb - 8, muted, 'right', 12.5, '750'); say(g, 'pressure', 68, yb + 9, muted, 'right', 12.5, '750');
    path(g, Array.from({ length: 118 }, (_, i) => { const x = x0 + i * 3; return [x, yb + P * Math.cos(ph(x))]; }), PURPLE, 3);
    let xc = x0 + (((PI + w * t) / k) % lam + lam) % lam; while (xc < x0 + 6) xc += lam;
    if (xc + lam <= x1) { const y = 280; for (const x of [xc, xc + lam]) line(g, x, yb - P, x, y + 6, '#9db0c8', 1.5, [4, 4]); const s = 'one wavelength, λ', short = lam < 130, m = xc + lam / 2; arrow(g, m, y, xc + 2, y, PURPLE, 2); arrow(g, m, y, xc + lam - 2, y, PURPLE, 2); const W = short ? 18 : 116; rect(g, m - W / 2, y - 9, W, 18, '#ffffff', 5); say(g, short ? 'λ' : s, m, y, PURPLE, 'center', 13, '850'); }
  },
  b(g, p, t) {
    const [X, Y] = axes(g, [46, 40, 370, 210], [0, 0.25, 0.5, 0.75, 1], [-2, -1, 0, 1, 2], 'time (s)', 'air pressure at the loudspeaker'), T = 1 / p.freq, u = (0.3 * t) % 1, f = s => -p.amp * Math.cos(2 * PI * p.freq * s);
    path(g, Array.from({ length: 241 }, (_, i) => [X(i / 240), Y(f(i / 240))]), PURPLE, 3); dot(g, X(u), Y(f(u)), PURPLE);
    if (p.freq > 1) { const a = X(T / 2), b = X(1.5 * T), y = Y(1.86); line(g, a, Y(p.amp), a, y, '#9db0c8', 1.5, [4, 4]); line(g, b, Y(p.amp), b, y, '#9db0c8', 1.5, [4, 4]); line(g, a, y, b, y, INK2, 2.5); say(g, `one period, T = ${T.toFixed(2)} s`, p.freq > 2 ? b + 8 : (a + b) / 2, y + (p.freq > 2 ? 1 : 14), INK2, p.freq > 2 ? 'left' : 'center', 13, '850'); }
    else say(g, 'one period, T = 1.00 s', X(0.5), Y(1.8), INK2, 'center', 13, '850');
  },
  msg: () => 'Each particle only vibrates back and forth; the compressions travel. A higher frequency puts them closer together.'
});

// ---------- an echo ----------
export const echo = twoPanels('echo', {
  chips: (p, t) => { const te = 2 * p.distance / p.speed, u = t === 0 ? te : Math.min(te, t % (te + 1.4)); return [[`Timer ${u.toFixed(2)} s`, `Timer ${u.toFixed(2)} s`, C5], [`Echo time t = 2d ÷ v = ${te.toFixed(2)} s`, `Echo ${te.toFixed(2)} s`, C1], [`There and back: ${2 * p.distance} m`, `${2 * p.distance} m`, C4]]; },
  a(g, p, t) {
    const { distance: d, speed: v } = p, t1 = d / v, te = 2 * t1, u = t === 0 ? t1 * 1.45 : t % (te + 1.4), wet = v >= 1200, xs = 58, ys = 148, xw = 92 + d / 400 * 296, gy = 216, D = xw - xs;
    if (wet) { rect(g, 0, 20, 440, gy - 20, '#d3e7f8'); say(g, 'under water', 14, 36, '#3d7cb8', 'left', 12.5); } rect(g, 0, gy, 440, 8, '#a6bbd2');
    if (wet) { rect(g, 14, 126, 36, 40, '#2f4c7d', 7); circ(g, 50, ys, 7, '#b1c1fb'); say(g, 'sonar', 32, gy + 22, ink, 'center'); } else { person(g, 34, gy, 1.2); say(g, 'you', 34, gy + 22, ink, 'center'); }
    rect(g, xw, 40, 26, gy - 40, wet ? '#7d8a99' : '#b98d6d', 3); for (let y = 58; y < gy; y += 18) line(g, xw, y, xw + 26, y, wet ? '#66727f' : '#9c7356', 1); say(g, wet ? 'rock' : 'wall', xw + 13, gy + 22, ink, 'center');
    g.save(); g.beginPath(); g.rect(0, 20, xw, gy - 20); g.clip();
    const arcs = (cx, r, dir, c) => { for (let j = 0; j < 3; j++) { const q = r - j * 10; if (q <= 4) continue; const sp = Math.min(0.9, 64 / q); g.beginPath(); g.arc(cx, ys, q, dir - sp, dir + sp); g.strokeStyle = c; g.globalAlpha = 1 - j * 0.3; g.lineWidth = 4; g.stroke(); g.globalAlpha = 1; } };
    if (u < t1) arcs(xs, D * u / t1, 0, orange); else if (u < te) arcs(2 * xw - xs, D + D * (u - t1) / t1, PI, BLUE); g.restore();
    if (u < Math.min(0.35, t1)) say(g, wet ? 'Ping!' : 'Clap!', 74, 92, INK2, 'left', 17, '900'); else if (u >= te && u < te + 0.8) say(g, te < 0.1 ? '(blends in)' : 'Echo!', 74, 92, BLUE, 'left', 17, '900');
    span(g, xs, 262, xw, 262, `d = ${d} m`, ink, 18); if (xw < 340) { circ(g, xw + 44, 60, 5, orange); say(g, 'out', xw + 54, 60, INK2); circ(g, xw + 44, 80, 5, BLUE); say(g, 'back', xw + 54, 80, BLUE); }
  },
  b(g, p, t) {
    const { distance: d, speed: v } = p, t1 = d / v, te = 2 * t1, u = t === 0 ? te : Math.min(te, t % (te + 1.4)), xs = ticks(te * 1.02), ys = ticks(d * 1.12), [X, Y] = axes(g, [50, 40, 366, 210], xs, ys, 'time (s)', 'distance of the sound from you (m)');
    path(g, [[X(0), Y(0)], [X(t1), Y(d)], [X(te), Y(0)]], '#cfd9ea', 3, [6, 6]); path(g, [[X(0), Y(0)], [X(Math.min(u, t1)), Y(v * Math.min(u, t1))]], orange, 4); if (u > t1) path(g, [[X(t1), Y(d)], [X(u), Y(2 * d - v * u)]], BLUE, 4);
    dot(g, X(u), Y(u < t1 ? v * u : 2 * d - v * u), u < t1 ? ORANGE : BLUE); say(g, wet(v) ? 'reaches the rock' : 'reaches the wall', X(t1), Y(d) - 12, ink, 'center', 12.5); say(g, `echo at ${te.toFixed(2)} s`, X(t1), Y(0) - 14, BLUE, 'center', 13.5, '900');
  },
  msg: p => 2 * p.distance / p.speed < 0.1 ? 'Under 0.1 s apart, the reflection blends into the clap (reverberation): no separate echo is heard.' : wet(p.speed) ? 'The pulse goes to the rock and back, so the distance to the rock is d = vt ÷ 2.' : 'The sound goes to the wall and back, so the distance to the wall is d = vt ÷ 2.'
});
const wet = v => v >= 1200;

// ---------- sunshine and a sea breeze ----------
export const sun = twoPanels('sun', {
  chips: p => { const s = Math.sin(p.height * RAD); return [[`Sunshine per m²: ${(100 * s).toFixed(0)}% of overhead`, `${(100 * s).toFixed(0)}% per m²`, C1], [`Lit ground ${(1 / s).toFixed(2)} m wide`, `${(1 / s).toFixed(2)} m wide`, C5], [`After ${p.hours} h: land +${(2.5 * p.hours * s).toFixed(1)} °C, sea +${(0.5 * p.hours * s).toFixed(1)} °C`, `After ${p.hours} h`, C2]]; },
  a(g, p, t) {
    const th = p.height * RAD, s = Math.sin(th), c = Math.cos(th), gy = 226, bw = 58, hw = bw / 2 / s, px = Math.min(258, 424 - hw), R = 168, sx = px - R * c, sy = gy - R * s, nx = -s, ny = c;
    rect(g, 0, 0, 440, gy, '#e4f1fc'); rect(g, 0, gy, 440, 70, '#e6d3b3');
    shape2(g, [[sx + nx * bw / 2, sy + ny * bw / 2], [px - hw, gy], [px + hw, gy], [sx - nx * bw / 2, sy - ny * bw / 2]], 'rgba(255,205,80,0.45)');
    for (let j = -2; j <= 2; j++) { const o = j * 0.4 * bw / 2, lm = (R * s - c * o) / s; for (let L = 24 + (t * 50) % 48; L < lm; L += 48) circ(g, sx + nx * o + c * L, sy + ny * o + s * L, 4, orange); }
    rect(g, px - hw, gy - 3, 2 * hw, 8, '#ff8a3d', 3); circ(g, sx, sy, 20, '#ffca62', '#f1a342'); g.beginPath(); g.arc(px, gy, 38, PI, PI + th); g.strokeStyle = PURPLE; g.lineWidth = 2.5; g.stroke();
    say(g, p.height + '°', px - 58 * Math.cos(th / 2) - 6, gy - 58 * Math.sin(th / 2) - 2, PURPLE, 'center', 14, '900');
    span(g, px - hw, 246, px + hw, 246, `${(1 / s).toFixed(2)} m of ground`, INK2, 17); say(g, 'for a beam 1 m wide', px, 280, muted, 'center', 12.5);
  },
  b(g, p, t) {
    const s = Math.sin(p.height * RAD), dl = 2.5 * p.hours * s, ds = 0.5 * p.hours * s, diff = dl - ds, gy = 226; rect(g, 0, 0, 440, gy, '#e4f1fc'); rect(g, 0, gy, 214, 70, '#cfa671'); rect(g, 214, gy + 6, 226, 64, '#5fa3d9'); line(g, 222, gy + 18, 430, gy + 18, '#8cc0e8', 2);
    say(g, 'land', 107, gy + 22, '#ffffff', 'center', 14, '900'); say(g, `+${dl.toFixed(1)} °C`, 107, gy + 44, '#ffffff', 'center', 17, '900'); say(g, 'sea', 327, gy + 30, '#ffffff', 'center', 14, '900'); say(g, `+${ds.toFixed(1)} °C`, 327, gy + 50, '#ffffff', 'center', 17, '900');
    for (let i = 0; i < 6; i++) arrow(g, 26 + i * 72, 8, 26 + i * 72 + 22 * Math.cos(p.height * RAD), 8 + 24 * s, '#f1a342', 2);
    if (diff <= 0.3) { say(g, 'no breeze yet: land and sea', 220, 118, muted, 'center'); say(g, 'are at the same temperature', 220, 137, muted, 'center'); return; }
    const w = 2.5 + Math.min(4, diff * 0.3); arrow(g, 104, 204, 104, 74, RED, w); arrow(g, 122, 60, 316, 60, GROUND, w); arrow(g, 334, 74, 334, 204, BLUE, w); arrow(g, 316, 206, 124, 206, teal, w + 1);
    say(g, 'warm air', 92, 128, RED, 'right', 13); say(g, 'rises', 92, 146, RED, 'right', 13); say(g, 'cool air', 346, 128, BLUE, 'left', 13); say(g, 'sinks', 346, 146, BLUE, 'left', 13); say(g, 'sea breeze', 220, 186, TEAL, 'center', 15, '900');
    const per = 712; for (let j = 0; j < 6; j++) { let q = (t * 14 * Math.min(diff, 10) + j * per / 6) % per, X, Y; if (q < 146) { X = 104; Y = 206 - q; } else if (q < 376) { X = 104 + q - 146; Y = 60; } else if (q < 522) { X = 334; Y = 60 + q - 376; } else { X = Math.max(104, 334 - (q - 522) * 1.21); Y = 206; } circ(g, X, Y, 4, '#8aa0c0'); }
  },
  msg: p => p.height < 45 ? 'Low Sun: the same beam is spread over more ground, so each square metre gets less energy.' : 'By day the land warms faster than the sea, so cooler air flows in from the sea: a sea breeze.'
});

// ---------- an orbit ----------
export const orbit = twoPanels('orbit', {
  chips: p => [[`Speed ${Math.sqrt(1 / p.radius).toFixed(2)}× the start`, `Speed ${Math.sqrt(1 / p.radius).toFixed(2)}×`, C4], [`Pull ${(1 / p.radius ** 2).toFixed(2)}×`, `Pull ${(1 / p.radius ** 2).toFixed(2)}×`, C2], [`One orbit takes ${Math.pow(p.radius, 1.5).toFixed(2)}× as long`, `Period ${Math.pow(p.radius, 1.5).toFixed(2)}×`, C1]],
  a(g, p, t) {
    const R = p.radius, k = 1 / R, r = 88 * R, cx = 176, cy = 150, a = t * p.speed * 0.7 * Math.pow(k, 1.5) + 0.7, x = cx + r * Math.cos(a), y = cy - r * Math.sin(a), gl = Math.max(16, Math.min(56, 34 * k * k)), tl = Math.max(20, Math.min(70, 48 * Math.sqrt(k)));
    g.beginPath(); g.arc(cx, cy, r, 0, 2 * PI); g.strokeStyle = '#b7c9e2'; g.lineWidth = 2.5; g.setLineDash([8, 7]); g.stroke(); g.setLineDash([]); circ(g, cx, cy, 30, '#f5b66d', '#ce8842'); circ(g, cx - 9, cy - 9, 8, '#fed58d'); circ(g, x, y, 13, '#6888e0', '#365995');
    arrow(g, x, y, x - gl * Math.cos(a), y + gl * Math.sin(a), orange, 5); arrow(g, x, y, x - tl * Math.sin(a), y - tl * Math.cos(a), teal, 5); key(g, [['velocity', teal], ['gravity’s pull', orange]], 318, 20);
  },
  b(g, p) {
    const f = r => Math.pow(r, 1.5), [X, Y] = axes(g, [46, 40, 370, 210], [0, 0.5, 1, 1.5], [0, 0.5, 1, 1.5, 2], 'radius of the orbit (start = 1)', 'time for one orbit (start = 1)');
    curve(g, f, X, Y, 0, 1.5, BLUE, 4); curve(g, r => Math.min(2, 1 / (r * r)), X, Y, 0.7072, 1.5, orange, 3, [7, 5]); path(g, [[X(p.radius), Y(0)], [X(p.radius), Y(f(p.radius))], [X(0), Y(f(p.radius))]], '#9db4f0', 2, [4, 5]); dot(g, X(p.radius), Y(f(p.radius)), BLUE); dot(g, X(p.radius), Y(Math.min(2, 1 / p.radius ** 2)), ORANGE);
    say(g, 'time for one orbit', 412, Y(0.16), BLUE, 'right', 12.5); say(g, 'pull of gravity', X(0.66), Y(1.9), INK2, 'right', 12.5);
  },
  msg: () => 'Further out, gravity is weaker, so the body moves more slowly and takes longer to go round.'
});

// ---------- a projectile ----------
export const projectile = twoPanels('projectile', {
  chips: p => { const vy = p.speed * Math.sin(p.angle * RAD), T = 2 * vy / p.gravity; return [[`Range ${(p.speed * Math.cos(p.angle * RAD) * T).toFixed(1)} m`, `Range ${(p.speed * Math.cos(p.angle * RAD) * T).toFixed(1)} m`, C1], [`Highest point ${(vy * vy / 2 / p.gravity).toFixed(1)} m`, `Top ${(vy * vy / 2 / p.gravity).toFixed(1)} m`, C4], [`In the air for ${T.toFixed(2)} s`, `${T.toFixed(2)} s`, C2]]; },
  a(g, p, t) {
    const vx = p.speed * Math.cos(p.angle * RAD), vy = p.speed * Math.sin(p.angle * RAD), T = 2 * vy / p.gravity, R = vx * T, H = vy * vy / 2 / p.gravity, u = t === 0 ? T * 0.35 : (t * 0.9) % T, S = Math.max(R / 360, H / 190, 0.05), step = [1, 2, 5, 10, 20, 50, 100].find(k => k >= S * 380 / 5), x0 = 48, y0 = 250, X = x => x0 + x / S, Y = y => y0 - y / S, h = s => vy * s - p.gravity * s * s / 2;
    for (let m = 0; m <= S * 380; m += step) { line(g, X(m), 20, X(m), y0, m ? '#e0e8f4' : GROUND, m ? 1 : 2); say(g, m, X(m), y0 + 15, muted, 'center', 12.5, '700'); } for (let m = step; m <= S * 225; m += step) { line(g, x0, Y(m), 430, Y(m), '#e0e8f4', 1); say(g, m, x0 - 7, Y(m), muted, 'right', 12.5, '700'); }
    line(g, x0, y0, 430, y0, GROUND, 4); say(g, 'distance (m)', 430, 284, ink, 'right', 12.5); say(g, 'height (m)', 8, 12, ink, 'left', 12.5);
    path(g, Array.from({ length: 61 }, (_, i) => [X(vx * T * i / 60), Y(h(T * i / 60))]), '#7e9ed0', 3, [8, 5]); const bx = X(vx * u), by = Y(h(u)), v = vy - p.gravity * u;
    ball(g, bx, by, 11); arrow(g, bx, by, bx + vx * 2, by, BLUE, 4); if (Math.abs(v) > 1.5) arrow(g, bx, by, bx, by - v * 2, TEAL, 4); arrow(g, bx - 4, by, bx - 4, by + 3.4 * p.gravity, orange, 5); key(g, [['across: steady', BLUE], ['up or down', TEAL], ['gravity’s pull', orange]], 322, 26);
  },
  b(g, p, t) {
    const vy = p.speed * Math.sin(p.angle * RAD), T = 2 * vy / p.gravity, u = t === 0 ? T : (t * 0.9) % T, h = s => Math.max(0, vy * s - p.gravity * s * s / 2), H = vy * vy / 2 / p.gravity, xs = ticks(Math.max(4, T)), [X, Y] = axes(g, [46, 40, 370, 210], xs, ticks(H), 'time (s)', 'height (m)');
    curve(g, h, X, Y, 0, T, '#f2c3a5', 3, [7, 6]); curve(g, h, X, Y, 0, Math.max(0.01, u), ORANGE, 4); dot(g, X(u), Y(h(u)), ORANGE); say(g, `lands at ${T.toFixed(2)} s`, Math.max(120, X(T) - 6), Y(0) - 14, INK2, 'right', 13.5, '900');
  },
  msg: () => 'With no air resistance, the sideways speed stays the same while gravity changes the up-and-down speed.'
});

// ---------- floating and sinking ----------
export const buoyancy = twoPanels('buoyancy', {
  chips: p => { const fl = p.rho <= p.fluid, f = Math.min(1, p.rho / p.fluid); return [[fl ? `Floats: ${(100 * f).toFixed(0)}% below the surface` : 'Sinks: weight is bigger than the upthrust', fl ? `Floats: ${(100 * f).toFixed(0)}% under` : 'Sinks', fl ? C4 : '#fdeaea'], [`Object ${p.rho.toFixed(1)} g/cm³`, `Object ${p.rho.toFixed(1)}`, C2], [`Liquid ${p.fluid.toFixed(1)} g/cm³`, `Liquid ${p.fluid.toFixed(1)}`, C1]]; },
  a(g, p, t) {
    const fl = p.rho <= p.fluid, f = fl ? Math.max(0.02, p.rho / p.fluid) : 1, top = 112, base = 282, S = 78, x = 130, y = fl ? top - S * (1 - f) + Math.sin(t * 1.6) * 1.5 : base - S;
    rect(g, 26, 34, 388, 256, '#cfdbe8', 10); rect(g, 34, 34, 372, 248, '#ffffff'); rect(g, 34, top, 372, 170, '#bbe0f6'); for (let i = 0; i < 12; i++) circ(g, 48 + i * 31, top + 14 + Math.sin(i + t) * 4, 2.5, '#e4f5ff');
    rect(g, x, y, 100, S, '#efaa7e', 8); if (fl) rect(g, x, top, 100, y + S - top, '#d98f63', 4); line(g, 34, top, 406, top, '#52b2ec', 3); say(g, '1 litre', x - 10, y + S / 2, '#9c5b34', 'right', 12.5);
    const k = 3.4, W = G * p.rho, U = G * Math.min(p.rho, p.fluid), cy = y + S / 2; arrow(g, x + 38, cy, x + 38, Math.min(292, cy + W * k), '#c2410c', 6); arrow(g, x + 62, cy, x + 62, cy - U * k, TEAL, 6);
    say(g, `upthrust ${U.toFixed(1)} N`, 256, 58, TEAL, 'left', 15, '900'); say(g, `weight ${W.toFixed(1)} N`, 256, 82, '#c2410c', 'left', 15, '900');
  },
  b(g, p) {
    const f = r => 100 * Math.min(1, r / p.fluid), [X, Y] = axes(g, [50, 40, 366, 210], [0, 0.4, 0.8, 1.2, 1.6, 2, 2.4], [0, 25, 50, 75, 100], 'density of the object (g/cm³)', 'share below the surface (%)');
    rect(g, X(p.fluid), Y(100), X(2.4) - X(p.fluid), Y(0) - Y(100), 'rgba(192,69,90,0.10)'); line(g, X(p.fluid), Y(0), X(p.fluid), Y(100), '#c0455a', 2, [4, 5]); say(g, 'floats', X(p.fluid) - 10, Y(10), TEAL, 'right', 13.5, '850'); say(g, 'sinks', X(p.fluid) + 10, Y(10), RED, 'left', 13.5, '850'); say(g, `liquid: ${p.fluid.toFixed(1)}`, X(p.fluid) + 10, Y(20), muted, 'left', 12.5);
    path(g, [[X(0), Y(0)], [X(p.fluid), Y(100)], [X(2.4), Y(100)]], BLUE, 4); dot(g, X(p.rho), Y(f(p.rho)), BLUE);
  },
  msg: () => 'A floating object sinks until the liquid it pushes aside weighs as much as the object.'
});

// ---------- flow through a pipe with a neck ----------
export const fluid = twoPanels('fluid', {
  chips: p => { const v = p.speed * (4 / p.narrow) ** 2; return [[`Inlet speed ${p.speed} m/s`, `In: ${p.speed} m/s`, C1], [`Neck speed ${v.toFixed(1)} m/s`, `Neck: ${v.toFixed(1)} m/s`, C4], [`Neck ${p.narrow.toFixed(1)} cm across`, `${p.narrow.toFixed(1)} cm`, C5]]; },
  a(g, p, t) {
    const cy = 140, R = 74, r = R * p.narrow / 4, half = x => x < 140 ? R : x < 190 ? R + (r - R) * (0.5 - 0.5 * Math.cos((x - 140) / 50 * PI)) : x < 270 ? r : x < 320 ? r + (R - r) * (0.5 - 0.5 * Math.cos((x - 270) / 50 * PI)) : R, xs = Array.from({ length: 89 }, (_, i) => i * 5);
    shape2(g, [...xs.map(x => [x, cy - half(x)]), ...[...xs].reverse().map(x => [x, cy + half(x)])], '#caeafa'); for (const k of [-1, 1]) path(g, xs.map(x => [x, cy + k * half(x)]), '#5f88b2', 5);
    // Drops keep their share of the pipe's width and move at the local speed, so they spread out along the neck.
    const v = x => p.speed * (R / half(x)) ** 2; let T = 0; const tab = [[0, 0]]; for (let x = 0; x < 440; x += 4) { T += 4 / (v(x) * 26); tab.push([T, x + 4]); }
    for (let i = 0; i < 26; i++) { const u = (t + i * T / 26) % T; let j = 1; while (j < tab.length - 1 && tab[j][0] < u) j++; const [t0, x0] = tab[j - 1], [t1, x1] = tab[j], x = x0 + (x1 - x0) * (u - t0) / (t1 - t0); circ(g, x, cy + ((i * 7) % 5 - 2) / 2.6 * half(x), 4, '#2f78c8'); }
    arrow(g, 26, cy, 26 + 9 * p.speed + 14, cy, BLUE, 5); arrow(g, 196, cy, Math.min(330, 196 + 9 * v(230) + 14), cy, teal, 5); say(g, `${p.speed} m/s`, 26, cy - 18, BLUE, 'left', 14, '900'); say(g, `${v(230).toFixed(1)} m/s`, 230, cy - r - 18, TEAL, 'center', 15, '900');
    say(g, '4.0 cm across', 14, 234, muted, 'left', 12.5); say(g, `${p.narrow.toFixed(1)} cm across`, 230, cy + r + 20, muted, 'center', 12.5); say(g, 'the same volume passes every point each second', 220, 276, ink, 'center', 13);
  },
  b(g, p) {
    const f = d => p.speed * (4 / d) ** 2, ys = ticks(f(1.5)), [X, Y] = axes(g, [46, 40, 370, 210], [1.5, 2, 2.5, 3, 3.5, 4], ys, 'width of the neck (cm)', 'speed in the neck (m/s)'); curve(g, f, X, Y, 1.5, 4, TEAL, 4); line(g, X(1.5), Y(p.speed), X(4), Y(p.speed), BLUE, 2, [5, 5]); say(g, `inlet speed ${p.speed} m/s`, 412, Y(p.speed) + (Y(0) - Y(p.speed) > 26 ? 13 : -11), BLUE, 'right', 12.5);
    path(g, [[X(p.narrow), Y(0)], [X(p.narrow), Y(f(p.narrow))]], '#9fd4cf', 2, [4, 5]); dot(g, X(p.narrow), Y(f(p.narrow)), TEAL); say(g, `${f(p.narrow).toFixed(1)} m/s`, X(p.narrow) + 11, Y(f(p.narrow)) - 12, TEAL, 'left', 14, '900');
  },
  msg: () => 'The same volume passes every point each second: area × speed stays the same along the pipe.'
});

// ---------- a converging lens (New Cartesian signs: distances to the left of the lens are negative) ----------
export const lens = twoPanels('lens', {
  chips: p => { const u = p.object, f = p.focal, same = Math.abs(u - f) < 1e-6, v = f * u / (u - f), m = -v / u; return [[`u = −${u} cm`, `u = −${u}`, C2], [same ? 'No image: the rays leave parallel' : `v = ${v > 0 ? '+' : '−'}${Math.abs(v).toFixed(1)} cm`, same ? 'no image' : `v = ${v > 0 ? '+' : '−'}${Math.abs(v).toFixed(1)}`, C4], [`f = +${f} cm`, `f = +${f}`, C1], [same ? 'Object at the focus' : `m = ${m > 0 ? '+' : '−'}${Math.abs(m).toFixed(2)}: ${v > 0 ? 'real, inverted' : 'virtual, upright'}`, same ? 'at the focus' : v > 0 ? 'real, inverted' : 'virtual, upright', C3]]; },
  a(g, p) {
    const S = 5, u = p.object * S, f = p.focal * S, cx = 216, cy = 146, H = 42, ox = cx - u, top = cy - H, R1 = '#e8833a', R2 = '#3a8fb7', R3 = '#7a5cc7', go = (x0, y0, x1, y1, c, dash) => { const dx = x1 - x0, dy = y1 - y0; line(g, x0, y0, x0 + dx * 12, y0 + dy * 12, c, 2.5, dash); };
    line(g, 0, cy, 440, cy, GROUND, 2); g.beginPath(); g.ellipse(cx, cy, 8, 112, 0, 0, 2 * PI); g.fillStyle = '#8bc6e7'; g.fill(); g.strokeStyle = '#5b9cc4'; g.lineWidth = 1.5; g.stroke();
    for (const [k, n] of [[-1, 'F₁'], [1, 'F₂']]) { circ(g, cx + k * f, cy, 5, BLUE); say(g, n, cx + k * f + k * 8, cy - k * 17, BLUE, 'center', 13, '850'); }
    line(g, ox, top, cx, top, R1, 2.5); go(cx, top, cx + f, cy, R1); go(ox, top, cx, cy, R2);
    const same = Math.abs(u - f) < 1e-6, v = f * u / (u - f), iy = cy + H * v / u, yl = cy + H * f / (u - f);
    if (!same) {
      if (yl > cy - 112 && yl < cy + 112) { line(g, ox, top, cx, yl, R3, 2.5); line(g, cx, yl, 440, yl, R3, 2.5); }
      if (v < 0) { for (const [x, y, c] of [[cx, top, R1], [ox, top, R2]]) line(g, x, y, cx + v, iy, c, 1.6, [6, 6]); }
      const x = cx + v; if (x > 6 && x < 434 && iy > 4 && iy < 292) { arrow(g, x, cy, x, iy, teal, 6); const s = v > 0 ? 'image (real)' : 'image (virtual)', w = v > 0 ? 88 : 104, tx = Math.max(w / 2 + 6, Math.min(434 - w / 2, v > 0 ? x + 10 : x)), ty = v > 0 ? Math.min(284, Math.max(cy + 62, iy + 20)) : Math.max(13, iy - 13); rect(g, tx - w / 2, ty - 10, w, 20, '#fff', 6); say(g, s, tx, ty, TEAL, 'center', 13, '850'); }
      else say(g, v > 0 ? 'the image is off to the right' : 'the image is off to the left', 12, 284, ink, 'left', 13);
    } else { say(g, 'the rays leave parallel', 12, 268, ink, 'left', 13); say(g, 'and never meet', 12, 285, ink, 'left', 13); }
    arrow(g, ox, cy, ox, top, orange, 6); say(g, 'object', ox > 56 ? ox - 9 : ox + 9, cy - H / 2 - 4, INK2, ox > 56 ? 'right' : 'left', 13, '850');
  },
  b(g, p) {
    const f = p.focal, u = p.object, v = f * u / (u - f), [X, Y] = axes(g, [50, 40, 366, 210], [0, 10, 20, 30, 40], [0, 10, 20, 30, 40], 'object to lens (cm)', 'real image to lens (cm)'); rect(g, X(0), Y(40), X(f) - X(0), Y(0) - Y(40), 'rgba(122,95,192,0.12)'); line(g, X(f), Y(0), X(f), Y(40), PURPLE, 2, [4, 5]);
    say(g, `focal length ${f} cm`, 412, Y(37), PURPLE, 'right', 13); say(g, 'no real', X(f / 2), Y(12), PURPLE, 'center', 12.5); say(g, 'image', X(f / 2), Y(8), PURPLE, 'center', 12.5); curve(g, q => f * q / (q - f), X, Y, f * 40 / (40 - f), 40, TEAL, 4);
    if (v > 0 && v <= 40) { path(g, [[X(u), Y(0)], [X(u), Y(v)], [X(0), Y(v)]], '#9fd4cf', 2, [4, 5]); dot(g, X(u), Y(v), TEAL); say(g, `${v.toFixed(1)} cm`, X(u) + 10, Y(v) - 13, TEAL, X(u) > 360 ? 'right' : 'left', 14, '900'); } else say(g, u === f ? 'no image: the rays are parallel' : v > 40 ? 'the image is more than 40 cm away' : 'inside the focus: a virtual image', 412, Y(20), ink, 'right', 13);
  },
  msg: p => Math.abs(p.object - p.focal) < 1e-6 ? ['Object at the focus: the refracted rays never meet. Distances to the left of the lens are negative.', true] : 'Three rays meet at the image. Distances to the left of the lens are negative (New Cartesian signs).'
});

// ---------- two charges ----------
export const charge = twoPanels('charge', {
  chips: p => { const F = 90 * Math.abs(p.q1 * p.q2) / p.gap ** 2; return [[`Force on each sphere ${F.toFixed(1)} µN`, `${F.toFixed(1)} µN on each`, C1], [`Separation ${p.gap.toFixed(1)} cm`, `${p.gap.toFixed(1)} cm`, C5], [p.q1 * p.q2 === 0 ? 'No force' : p.q1 * p.q2 > 0 ? 'They repel' : 'They attract', p.q1 * p.q2 === 0 ? 'No force' : p.q1 * p.q2 > 0 ? 'Repel' : 'Attract', C4]]; },
  a(g, p) {
    const F = 90 * Math.abs(p.q1 * p.q2) / p.gap ** 2, x1 = 220 - p.gap * 21, x2 = 220 + p.gap * 21, rep = p.q1 * p.q2 > 0, len = 18 + Math.min(62, F * 0.5), sign = q => (q > 0 ? '+' : q < 0 ? '−' : '') + Math.abs(q), col = q => q > 0 ? '#e5736f' : q < 0 ? '#4f8bd0' : '#9aa7b8';
    const ball2 = (x, q) => { circ(g, x, 150, 34, col(q), '#567aa0'); say(g, sign(q), x, 145, '#ffffff', 'center', 22, '900'); say(g, 'nC', x, 164, '#ffffff', 'center', 12.5); }; ball2(x1, p.q1); ball2(x2, p.q2);
    if (F) { const go = (x, d, c) => { arrow(g, x - d * len / 2, 88, x + d * len / 2, 88, c, 6); say(g, `${F.toFixed(1)} µN`, x, 66, c === orange ? INK2 : BLUE, 'center', 13.5, '900'); }; go(x1, rep ? -1 : 1, orange); go(x2, rep ? 1 : -1, BLUE); }
    span(g, x1, 214, x2, 214, `${p.gap.toFixed(1)} cm`, ink, 18); say(g, p.q1 * p.q2 === 0 ? 'An uncharged sphere: no force' : rep ? 'Like charges repel' : 'Unlike charges attract', 220, 268, ink, 'center', 17, '900');
  },
  b(g, p) {
    const k = 90 * Math.abs(p.q1 * p.q2), f = r => k / r ** 2, [X, Y] = axes(g, [50, 40, 366, 210], [2, 3, 4, 5, 6], ticks(k ? f(2.5) : 4), 'separation (cm)', 'force on each (µN)'); if (!k) { say(g, 'no force at any distance', 233, 140, muted, 'center', 14); return; } curve(g, f, X, Y, 2.5, 6, orange, 4);
    const q = p.gap <= 3 ? p.gap * 2 : p.gap / 2; if (q >= 2.5 && q <= 6) { circ(g, X(q), Y(f(q)), 5, '#fff', orange); say(g, q > p.gap ? 'twice the distance: a quarter' : 'half the distance: four times', q > p.gap ? 412 : X(q) + 12, q > p.gap ? Y(0) - 13 : Y(f(q)), muted, q > p.gap ? 'right' : 'left', 12.5); }
    path(g, [[X(p.gap), Y(0)], [X(p.gap), Y(f(p.gap))]], '#f2b58a', 2, [4, 5]); dot(g, X(p.gap), Y(f(p.gap)), ORANGE);
  },
  msg: () => 'Twice the distance gives a quarter of the force. Like charges repel; unlike charges attract.'
});

// ---------- a series circuit ----------
export const circuit = twoPanels('circuit', {
  chips: p => { const I = p.closed ? p.voltage / p.resistance : 0; return [[`Current I = V ÷ R = ${I.toFixed(2)} A`, `I = ${I.toFixed(2)} A`, C1], [`Voltage ${p.closed ? p.voltage : 0} V`, `${p.closed ? p.voltage : 0} V`, C5], [`Power V × I = ${(I * (p.closed ? p.voltage : 0)).toFixed(1)} W`, `${(I * (p.closed ? p.voltage : 0)).toFixed(1)} W`, C2]]; },
  a(g, p, t) {
    const on = p.closed === 1, I = on ? p.voltage / p.resistance : 0, W = '#4d7194', K = '#1f3b5c', x0 = 74, x1 = 396, y0 = 92, y1 = 246, L = (a, b, c, d) => line(g, a, b, c, d, W, 5);
    L(x0, y0, 150, y0); L(270, y0, 306, y0); L(356, y0, x1, y0); L(x1, y0, x1, 146); L(x1, 192, x1, y1); L(x1, y1, 252, y1); L(212, y1, x0, y1); L(x0, y1, x0, 178); L(x0, 158, x0, y0);
    line(g, x0 - 24, 162, x0 + 24, 162, K, 3); line(g, x0 - 12, 175, x0 + 12, 175, K, 8); say(g, '+', x0 + 32, 156, K, 'left', 17, '900'); say(g, `${p.voltage} V`, x0 - 30, 192, ink, 'right', 14, '900'); say(g, 'cell', x0 - 30, 175, ink, 'right', 12.5);
    const z = [[150, y0]]; for (let i = 0; i < 8; i++) z.push([157.5 + i * 15, i % 2 ? y0 + 11 : y0 - 11]); z.push([270, y0]); path(g, z, K, 3.5); say(g, `resistor ${p.resistance} Ω`, 210, y0 + 28, ink, 'center', 13.5, '850');
    circ(g, 306, y0, 4.5, K); circ(g, 356, y0, 4.5, K); if (on) line(g, 306, y0, 356, y0, K, 4); else line(g, 306, y0, 346, y0 - 28, orange, 4); say(g, on ? 'closed' : 'open', 331, y0 + 21, ink, 'center', 12.5);
    circ(g, x1, 169, 22, on ? '#fff3b1' : '#ffffff', K); line(g, x1 - 15, 154, x1 + 15, 184, K, 3); line(g, x1 + 15, 154, x1 - 15, 184, K, 3); say(g, 'lamp', x1 - 30, 170, ink, 'right', 13);
    circ(g, 232, y1, 20, '#ffffff', K); say(g, 'A', 232, y1 + 1, K, 'center', 16, '900'); say(g, `${I.toFixed(2)} A`, 232, y1 + 36, ink, 'center', 15, '900');
    line(g, 150, y0, 150, 40, W, 2.5); line(g, 270, y0, 270, 40, W, 2.5); line(g, 150, 40, 190, 40, W, 2.5); line(g, 230, 40, 270, 40, W, 2.5); circ(g, 210, 40, 20, '#ffffff', K); say(g, 'V', 210, 41, K, 'center', 16, '900'); say(g, `${on ? p.voltage.toFixed(1) : '0.0'} V`, 280, 40, ink, 'left', 15, '900');
    if (on) { const P = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], len = 2 * (x1 - x0 + y1 - y0); for (let i = 0; i < 14; i++) { let d = ((i / 14 + t * 0.07 * I) % 1) * len, k = 0; while (true) { const [a, b] = [P[k], P[(k + 1) % 4]], l = Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]); if (d <= l) { circ(g, a[0] + (b[0] - a[0]) * d / l, a[1] + (b[1] - a[1]) * d / l, 4.5, '#14aaa5'); break; } d -= l; k++; } } }
  },
  b(g, p) {
    const f = v => v / p.resistance, V = p.closed ? p.voltage : 0, [X, Y] = axes(g, [50, 40, 366, 210], [0, 3, 6, 9, 12], ticks(f(12)), 'voltage (V)', 'current (A)'); curve(g, f, X, Y, 0, 12, BLUE, 4); path(g, [[X(V), Y(0)], [X(V), Y(f(V))], [X(0), Y(f(V))]], '#9db4f0', 2, [4, 5]); dot(g, X(V), Y(f(V)), BLUE);
    say(g, p.closed ? `${f(V).toFixed(2)} A` : 'switch open: no current', V > 9 ? 412 : X(V) + (V ? 12 : 60), V > 9 ? Y(f(V)) + 26 : Math.min(Y(0) - 12, Y(f(V)) + 16), BLUE, V > 9 ? 'right' : 'left', 14, '900'); say(g, `gradient = 1 ÷ ${p.resistance} Ω`, 60, 54, muted, 'left', 12.5);
  },
  msg: () => 'Standard symbols: cell, resistor, switch, lamp, ammeter and voltmeter. Dots show conventional current.'
});

// ---------- heat through a wall ----------
export const heat = twoPanels('heat', {
  chips: p => [[`Temperature difference ${p.hot - p.cool} °C`, `${p.hot - p.cool} °C apart`, C2], [`Insulation ${p.insulation}`, `Insulation ${p.insulation}`, C1], [`Rate of flow ${((p.hot - p.cool) / (1 + p.insulation)).toFixed(1)}`, `Flow ${((p.hot - p.cool) / (1 + p.insulation)).toFixed(1)}`, C5]],
  a(g, p, t) {
    const w = 16 + p.insulation * 12, x0 = 220 - w / 2, n = Math.max(0, Math.round((p.hot - p.cool) / (3 + p.insulation * 2.2))); rect(g, 14, 40, x0 - 14, 216, '#ffd9c7', 12); rect(g, x0 + w, 40, 426 - x0 - w, 216, '#cfe6ff', 12); rect(g, x0, 28, w, 240, p.insulation ? '#d9c9a3' : '#9aa7b8', 4); for (let i = 1; i < p.insulation; i++) line(g, x0 + i * w / p.insulation, 28, x0 + i * w / p.insulation, 268, '#c2ad7c', 1.5);
    say(g, 'warmer', 84, 62, '#9c4433', 'center', 13.5, '850'); say(g, `${p.hot} °C`, 84, 148, '#ad4739', 'center', 26, '900'); say(g, 'cooler', 356, 62, '#315b9d', 'center', 13.5, '850'); say(g, `${p.cool} °C`, 356, 148, '#315b9d', 'center', 26, '900'); say(g, p.insulation ? 'insulation' : 'thin wall', 220, 282, muted, 'center', 12.5);
    for (let i = 0; i < n; i++) circ(g, 120 + ((t * (16 + 60 / (1 + p.insulation)) + i * 200 / Math.max(1, n)) % 200), 84 + (i * 47) % 150, 5, orange); if (n) arrow(g, 150, 226, 292, 226, INK2, 4);
  },
  b(g, p) { const f = i => (p.hot - p.cool) / (1 + i), [X, Y] = axes(g, [46, 40, 370, 210], [0, 2, 4, 6, 8], ticks(Math.max(4, f(0))), 'insulation', 'rate of heat flow'); curve(g, f, X, Y, 0, 8, orange, 4); path(g, [[X(p.insulation), Y(0)], [X(p.insulation), Y(f(p.insulation))]], '#f2b58a', 2, [4, 5]); dot(g, X(p.insulation), Y(f(p.insulation)), ORANGE); say(g, f(p.insulation).toFixed(1), X(p.insulation) + (p.insulation > 6 ? 0 : 12), Y(f(p.insulation)) - 14, INK2, p.insulation > 6 ? 'center' : 'left', 14, '900'); },
  msg: () => 'Thermal energy moves from warmer to cooler; stronger insulation slows it down.'
});
