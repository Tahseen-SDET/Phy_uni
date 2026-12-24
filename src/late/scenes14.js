// The space animations (Phase 7, X23 and X24): the Earth's tilt through the year, the Moon's phases, planets on their orbits,
// the life of a star, and the red shift of a galaxy. Two panels each, never to scale; the physics is in phys7.js.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';
import { BLUE, ORANGE, TEAL, GROUND, SLATE, RED, PURPLE, C1, C2, C3, C4, C5, say, dot, shape2, tone } from './kit.js';
import { play } from './scenes9.js';
import { declination, daylight, noonSun, MONTH, litPart, phaseOf, orbitSpeed, orbitYears, PLANETS, starYears, starEnd, runsAway, shifted, hubbleAge, MLY } from '../app/engine/phys7.js';

const INK = '#263c5f', SOFT = '#657d9c', RUST = '#b5562a', PI = Math.PI, RAD = PI / 180;
// The sky is dark in both themes, so its colours are fixed.
const F = c => tone(c, c);
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const sky = (g, w = 440, h = 296) => { rect(g, 0, 0, w, h, F('#0d1a33')); for (let i = 0; i < 46; i++) circ(g, (i * 97.3) % w, (i * 57.7) % h, i % 5 ? 0.8 : 1.4, F('#9fb4dd')); };
const sun = (g, x, y, r) => { circ(g, x, y, r * 1.35, 'rgba(255,205,80,0.22)'); circ(g, x, y, r, F('#ffd04a')); };
export const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
export const hours = v => { const m = Math.round(v * 60), h = Math.floor(m / 60); return m % 60 ? `${h} h ${m % 60} min` : `${h} h`; };

// ---------- X23: the seasons ----------
export const seasons = twoPanels('seasons', {
  chips: p => [[`${hours(daylight(p))} of daylight`, `${hours(daylight(p))} of day`, C5], [`21 ${MONTHS[p.month - 1]}`, `21 ${MONTHS[p.month - 1].slice(0, 3)}`, C1], [`Sun at noon ${fmt(noonSun(p), 0)}° high`, `Noon Sun ${fmt(noonSun(p), 0)}°`, C2]],
  a(g, p, t) {
    sky(g); const L = m => PI * (m - 6) / 6, P = m => [220 - 150 * Math.cos(L(m)), 106 + 58 * Math.sin(L(m))], tilt = p.tilt * RAD;   // June on the left, December on the right
    g.strokeStyle = F('#4a649a'); g.lineWidth = 1.5; g.beginPath(); g.ellipse(220, 106, 150, 58, 0, 0, 7); g.stroke(); sun(g, 220, 106, 17);
    const globe = (x, y, r, big) => { const a = Math.atan2(106 - y, 220 - x); circ(g, x, y, r, F('#22375f')); g.save(); g.beginPath(); g.arc(x, y, r, 0, 7); g.clip(); g.beginPath(); g.arc(x, y, r, a - PI / 2, a + PI / 2); g.fillStyle = F('#69b3ea'); g.fill(); g.restore(); const ax = Math.sin(tilt), ay = -Math.cos(tilt); line(g, x - ax * r * 1.5, y - ay * r * 1.5, x + ax * r * 1.5, y + ay * r * 1.5, F('#ff9d7a'), big ? 3 : 2); };
    for (const m of [3, 6, 9, 12]) if (m !== p.month) { const [x, y] = P(m); g.save(); g.globalAlpha = 0.55; globe(x, y, 9); g.restore(); } for (const m of [3, 6, 9, 12]) { const [x, y] = P(m); say(g, MONTHS[m - 1].slice(0, 3), x, y + (m === 3 ? 27 : m === 9 ? -27 : 32), m === p.month ? F('#ffd04a') : F('#8fa5cc'), 'center', 12.5, '850'); }
    globe(...P(p.month), 15, true);
    // the Earth close up. w0: the Sun is on the left (1) or on the right (−1), so that the axis leans the same way as above
    const d = declination(p) * RAD, w0 = d > 0.001 ? -1 : 1, cx = w0 > 0 ? 344 : 244, cy = 234, R = 50, ph = p.lat * RAD; g.save(); g.beginPath(); g.rect(0, 176, 440, 120); g.clip(); rect(g, 0, 176, 440, 120, F('#12213f'));
    circ(g, cx, cy, R, F('#22375f')); g.save(); g.beginPath(); g.arc(cx, cy, R, w0 > 0 ? PI / 2 : -PI / 2, w0 > 0 ? 3 * PI / 2 : PI / 2); g.fillStyle = F('#69b3ea'); g.fill(); g.restore(); for (const y of [214, 234, 254, 274]) w0 > 0 ? arrow(g, 192, y, 280, y, F('#ffd04a'), 2) : arrow(g, 426, y, 312, y, F('#ffd04a'), 2);
    const nx = Math.sin(Math.abs(d)), ny = -Math.cos(d), c = [cx + nx * R * Math.sin(ph), cy + ny * R * Math.sin(ph)], h = R * Math.cos(ph), u = [w0 * Math.cos(d), w0 * Math.sin(Math.abs(d))]; const A = [c[0] - u[0] * h, c[1] - u[1] * h], B = [c[0] + u[0] * h, c[1] + u[1] * h]; line(g, ...A, ...B, F('#7787a8'), 4); if ((cx - A[0]) * w0 > 0) { const f = (cx - B[0]) * w0 > 0 ? 1 : (cx - A[0]) / (B[0] - A[0]); line(g, ...A, A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f, F('#fff2b0'), 4.5); }
    line(g, cx - nx * R * 1.2, cy - ny * R * 1.2, cx + nx * R * 1.2, cy + ny * R * 1.2, F('#ff9d7a'), 2.5); const q = (t * 0.5) % 2, w = q < 1 ? q : 2 - q; circ(g, A[0] + (B[0] - A[0]) * w, A[1] + (B[1] - A[1]) * w, 4.5, F('#ff6b4a'), '#ffffff'); g.restore();
    say(g, 'sunlight', w0 > 0 ? 236 : 369, 194, F('#ffd04a'), 'center', 13, '850'); say(g, `the circle at ${p.lat}° N`, 14, 254, F('#dbe6fb'), 'left', 13, '800'); say(g, 'pale part: day', 14, 274, F('#8fa5cc'), 'left', 12.5, '750'); say(g, `axis tilted ${fmt(p.tilt)}°`, 14, 194, F('#ff9d7a'), 'left', 13, '850');
  },
  b(g, p) {
    const [X, Y] = axes(g, [46, 40, 372, 200], [1, 3, 5, 7, 9, 11, 13], [0, 4, 8, 12, 16, 20, 24], 'month (1 = 21 January)', 'hours of daylight'), f = (m, lat = p.lat) => daylight({ ...p, month: m }, lat);
    line(g, X(1), Y(12), X(13), Y(12), '#b9a48c', 1.5); curve(g, m => f(m, 0), X, Y, 1, 13, '#c5d2ee', 2.5); curve(g, m => f(m), X, Y, 1, 13, BLUE, 4); dot(g, X(p.month), Y(f(p.month)), ORANGE); const y = Y(f(p.month)); say(g, hours(f(p.month)), clamp(X(p.month), 96, 360), y + (y < 84 ? 24 : -20), RUST, 'center', 14, '900');
    say(g, `${p.lat}° N`, 412, 58, BLUE, 'right', 13.5, '900'); say(g, 'pale: the equator', 58, 58, SOFT, 'left', 12.5, '750');
  },
  msg: () => 'The axis points the same way all year. So each half leans towards the Sun for half of the year, and away for the other half.'
});

// ---------- X23: the Moon's phases ----------
export const moonAt = (p, t) => { const s = play(t, 1 + p.day * 0.22, 3); return { day: p.day * s.q, run: s.run }; };
export const moon = twoPanels('moon', {
  chips: p => [[phaseOf(p.day)[0].toUpperCase() + phaseOf(p.day).slice(1), phaseOf(p.day), C1], [`${fmt(litPart(p), 0)}% of its face lit`, `${fmt(litPart(p), 0)}% lit`, C5], [`Day ${fmt(p.day)} of 29.5`, `Day ${fmt(p.day)}`, C4]],
  a(g, p, t) {
    sky(g); const { day } = moonAt(p, t), a = 2 * PI * day / MONTH, cx = 200, cy = 148, R = 104, at = d => { const b = 2 * PI * d / MONTH; return [cx + R * Math.cos(b), cy - R * Math.sin(b)]; }, half = (x, y, r) => { circ(g, x, y, r, F('#3a4a6e')); g.beginPath(); g.arc(x, y, r, -PI / 2, PI / 2); g.fillStyle = F('#f4efd9'); g.fill(); };
    for (const y of [40, 94, 148, 202, 256]) arrow(g, 432, y, 366, y, F('#ffd04a'), 2.5); say(g, 'sunlight', 426, 20, F('#ffd04a'), 'right', 13, '850'); g.strokeStyle = F('#4a649a'); g.lineWidth = 1.5; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.stroke();
    circ(g, cx, cy, 20, F('#22375f')); g.beginPath(); g.arc(cx, cy, 20, -PI / 2, PI / 2); g.fillStyle = F('#69b3ea'); g.fill(); say(g, 'Earth', cx, cy + 34, F('#dbe6fb'), 'center', 13, '850');
    const [x, y] = [cx + R * Math.cos(a), cy - R * Math.sin(a)]; path(g, [[cx, cy], [x, y]], F('#8fa5cc'), 1.5, [4, 5]); half(x, y, 14); say(g, 'Moon', x, y + (y > 200 ? 28 : -24), F('#dbe6fb'), 'center', 13, '850'); say(g, 'seen from above', 12, 282, F('#8fa5cc'), 'left', 12, '750');
  },
  b(g, p, t) {
    sky(g); const { day } = moonAt(p, t), f = (day % MONTH) / MONTH, cx = 220, cy = 132, R = 82, c = Math.cos(2 * PI * f), wax = f < 0.5; circ(g, cx, cy, R, F('#2a3856')); g.fillStyle = F('#f4efd9'); g.beginPath(); g.arc(cx, cy, R, -PI / 2, PI / 2, !wax); g.ellipse(cx, cy, Math.abs(c) * R, R, 0, PI / 2, -PI / 2, wax ? c > 0 : c < 0); g.fill();
    for (const [x, y, r] of [[-30, -20, 14], [18, 26, 18], [-8, 44, 9], [34, -34, 11]]) circ(g, cx + x, cy + y, r, 'rgba(120,125,140,0.22)'); say(g, 'The Moon as you see it from India', 220, 22, F('#dbe6fb'), 'center', 13.5, '850'); say(g, phaseOf(day), 220, 240, F('#ffd04a'), 'center', 19, '900');
    const n = Math.round(f * 8) % 8, when = ['rises and sets with the Sun', 'low in the west after sunset', 'high at sunset, sets at midnight', 'up in the afternoon and most of the night', 'rises at sunset, up all night', 'rises in the late evening', 'rises at midnight, high at sunrise', 'low in the east before sunrise'][n]; say(g, when, 220, 268, F('#dbe6fb'), 'center', 13.5, '800');
  },
  msg: () => 'Half of the Moon is always lit. The phase is how much of that half faces us.'
});

// ---------- X23: orbits ----------
// Position on an ellipse with the Sun at one focus, after a part q of the orbit's time (Kepler's equation).
export function kepler(ecc, q) { const M = 2 * PI * q; let E = M; for (let i = 0; i < 12; i++) E -= (E - ecc * Math.sin(E) - M) / (1 - ecc * Math.cos(E)); return { x: Math.cos(E) - ecc, y: Math.sqrt(1 - ecc * ecc) * Math.sin(E), r: 1 - ecc * Math.cos(E) }; }
export const planetTurn = p => 4 + 3 * Math.log10(1 + 9 * orbitYears(p.r));   // seconds on the screen for one orbit
export const planetAt = (p, t) => kepler(p.ecc, (t / planetTurn(p)) % 1);
export const speedNow = (p, k) => orbitSpeed(p.r) * Math.sqrt(2 / k.r - 1);
const span2 = y => y < 1.5 ? `${fmt(y * 365.25, 0)} days` : `${fmt(y)} years`;
export const planets = twoPanels('planets', {
  chips: p => [[`Speed ${fmt(orbitSpeed(p.r))} km/s`, `${fmt(orbitSpeed(p.r))} km/s`, C2], [`One orbit ${span2(orbitYears(p.r))}`, span2(orbitYears(p.r)), C1], [`${fmt(p.r)} AU from the Sun`, `${fmt(p.r)} AU`, C5]],
  a(g, p, t) {
    sky(g); const k = planetAt(p, t || 0.0001), A = 118 * Math.min(1, 1.36 / (1 + p.ecc * 0.36)), sx = 220 + A * p.ecc, cy = 142; g.strokeStyle = F('#6f8cc4'); g.lineWidth = 2; g.beginPath(); g.ellipse(220, cy, A, A * Math.sqrt(1 - p.ecc ** 2), 0, 0, 7); g.stroke(); sun(g, sx, cy, 14);
    // equal times: the area swept in a twelfth of the orbit is the same everywhere
    for (const q0 of [0, 0.5]) { const pts = [[sx, cy]]; for (let i = 0; i <= 12; i++) { const m = kepler(p.ecc, q0 - 1 / 24 + i / 144); pts.push([sx + m.x * A, cy - m.y * A]); } shape2(g, pts, q0 ? 'rgba(105,179,234,0.35)' : 'rgba(255,157,122,0.45)'); }
    const x = sx + k.x * A, y = cy - k.y * A, m2 = planetAt(p, (t || 0.0001) + 0.01), dx = (m2.x - k.x), dy = -(m2.y - k.y), l = Math.hypot(dx, dy) || 1, v = speedNow(p, k), len = clamp(14 + 34 * v / orbitSpeed(p.r), 16, 84); arrow(g, x, y, x + dx / l * len, y + dy / l * len, F('#ff9d7a'), 3); circ(g, x, y, 8, F('#69b3ea'), '#ffffff');
    say(g, `${fmt(v)} km/s now`, 14, 24, F('#ff9d7a'), 'left', 14.5, '900'); say(g, p.ecc ? 'fastest where it is nearest to the Sun' : 'a circle: the same speed all the way', 426, 278, F('#dbe6fb'), 'right', 13, '800'); if (p.ecc > 0.05) say(g, 'both coloured slices take the same time', 14, 278 - 20, F('#8fa5cc'), 'left', 12, '750');
  },
  b(g, p) {
    const [X, Y] = axes(g, [50, 40, 366, 206], [0, 5, 10, 15, 20, 25, 30], [0, 10, 20, 30, 40, 50], 'distance from the Sun (AU)', 'speed (km/s)'); curve(g, r => orbitSpeed(r), X, Y, 0.36, 3, BLUE, 4); curve(g, r => orbitSpeed(r), X, Y, 3, 30, BLUE, 4);
    PLANETS.forEach(([n, r], i) => { circ(g, X(r), Y(orbitSpeed(r)), 5, TEAL, '#ffffff'); if (i > 3) say(g, n, X(r), Y(orbitSpeed(r)) + (i > 4 ? -14 : 18), SOFT, i === 7 ? 'right' : 'center', 12, '800'); else say(g, n, X(r) + 10, Y(orbitSpeed(r)) + [0, 0, 3, 7][i], SOFT, 'left', 12, '800'); }); dot(g, X(p.r), Y(orbitSpeed(p.r)), ORANGE);
    say(g, 'farther out: slower, and a longer way round', 412, 58, INK, 'right', 13, '850');
  },
  msg: () => 'The Sun’s pull gets weaker with distance, so far planets need less speed to stay in orbit.'
});

// ---------- X24: the life of a star ----------
export const lifeText = m => { const y = starYears(m) * 1e9; return y >= 1e12 ? `${fmt(y / 1e12)} trillion years` : y >= 1e9 ? `${fmt(y / 1e9)} billion years` : `${fmt(y / 1e6)} million years`; };
const STAGE = m => m < 0.5 ? [['cloud of gas', 0.12], ['red dwarf', 0.7], ['white dwarf', 1]] : m < 8 ? [['cloud of gas', 0.12], ['steady star', 0.58], ['red giant', 0.76], ['planetary nebula', 0.88], ['white dwarf', 1]] : [['cloud of gas', 0.12], ['steady star', 0.52], ['red supergiant', 0.72], ['supernova', 0.84], [starEnd(m), 1]];
const colourOf = m => m < 0.5 ? '#ff7a4a' : m < 0.9 ? '#ffab54' : m < 1.5 ? '#ffe07a' : m < 4 ? '#fff6e0' : '#a9c8ff';
export const lifeAt = t => play(t, 13, 3);
export const stageNow = (p, t) => { const q = t ? lifeAt(t).q : 0.35, S = STAGE(p.mass), i = S.findIndex(s => q <= s[1] + 1e-9); return { q, i, S, u: (q - (i ? S[i - 1][1] : 0)) / (S[i][1] - (i ? S[i - 1][1] : 0)) }; };
export const starlife = twoPanels('starlife', {
  chips: p => [[`Steady for ${lifeText(p.mass)}`, lifeText(p.mass), C2], [`${fmt(p.mass)} × the Sun’s mass`, p.mass === 1 ? '1 Sun' : `${fmt(p.mass)} Suns`, C5], [`Ends as a ${starEnd(p.mass)}`, starEnd(p.mass), C1]],
  a(g, p, t) {
    sky(g); const { i, S, u } = stageNow(p, t), n = S[i][0], x = 220, y = 128, r = 14 + 12 * Math.cbrt(p.mass), glow = (R, c, a) => { const G = g.createRadialGradient(x, y, 1, x, y, R); G.addColorStop(0, c); G.addColorStop(1, 'rgba(13,26,51,0)'); g.save(); g.globalAlpha = a; g.fillStyle = G; g.fillRect(0, 0, 440, 260); g.restore(); };
    if (n === 'cloud of gas') { for (let k = 0; k < 40; k++) { const a = k * 2.4, d = (120 - 86 * u) * Math.sqrt((k % 13 + 1) / 13); circ(g, x + d * Math.cos(a), y + d * 0.75 * Math.sin(a), 10 - 4 * u, `rgba(190,150,215,${(0.16 + 0.12 * u).toFixed(2)})`); } glow(30 + 30 * u, '#ff9a6a', 0.7 * u); }
    else if (n === 'steady star' || n === 'red dwarf') { glow(r * 2.4, colourOf(p.mass), 0.6); circ(g, x, y, r, F(colourOf(p.mass))); if (r > 20) { arrow(g, x - r - 34, y, x - r - 6, y, F('#8fb4ff'), 3); arrow(g, x + 6, y, x + r - 4, y, F('#c0455a'), 3); } }
    else if (n.startsWith('red')) { const R = r + (n === 'red supergiant' ? 88 - r : 74 - r) * Math.min(1, u * 1.6); glow(R * 1.25, '#ff6a3a', 0.55); circ(g, x, y, R, F('#e8663c')); circ(g, x, y, 5, F('#fff2c0')); }
    else if (n === 'planetary nebula') { for (let k = 0; k < 3; k++) { g.strokeStyle = [F('#5fc7c0'), F('#8fb4ff'), F('#e58ac0')][k]; g.lineWidth = 9 - 5 * u; g.globalAlpha = 0.65 * (1 - 0.6 * u); g.beginPath(); g.ellipse(x, y, 30 + 80 * u + k * 9, 24 + 64 * u + k * 8, 0.3, 0, 7); g.stroke(); g.globalAlpha = 1; } circ(g, x, y, 5, F('#ffffff')); }
    else if (n === 'supernova') { glow(50 + 190 * u, '#fff2c0', 1 - 0.5 * u); for (let k = 0; k < 26; k++) { const a = k * 0.2417 * 2, d = 20 + 150 * u * (0.6 + (k % 5) / 9); line(g, x + d * 0.6 * Math.cos(a), y + d * 0.6 * Math.sin(a), x + d * Math.cos(a), y + d * Math.sin(a), k % 2 ? F('#ffd04a') : F('#ff8a5a'), 3); } }
    else if (n === 'white dwarf') { glow(26, '#dce8ff', 0.8); circ(g, x, y, 6, F('#f4f8ff')); } else if (n === 'neutron star') { glow(20, '#a9c8ff', 0.9); circ(g, x, y, 3.5, F('#ffffff')); const a = t * 5; for (const s of [1, -1]) line(g, x, y, x + s * 110 * Math.cos(a), y + s * 44 * Math.sin(a), 'rgba(150,190,255,0.55)', 5); }
    else { circ(g, x, y, 30, F('#000000')); g.strokeStyle = F('#ffb45a'); g.lineWidth = 5; g.beginPath(); g.ellipse(x, y, 62, 17, -0.15, 0, 7); g.stroke(); circ(g, x, y, 24, F('#000000')); }
    say(g, n, 220, 24, F('#ffd04a'), 'center', 18, '900'); const w = 400 / S.length; S.forEach(([s], k) => { const xx = 20 + w * (k + 0.5); if (k) arrow(g, xx - w / 2 - 6, 272, xx - w / 2 + 6, 272, F('#8fa5cc'), 2); circ(g, xx, 272, k === i ? 7 : 4, k === i ? F('#ffd04a') : F('#6f8cc4')); });
    if ((n === 'steady star') && r > 20) say(g, 'gravity pulls in, pressure pushes out', 220, 246, F('#dbe6fb'), 'center', 13, '800'); else say(g, { 'cloud of gas': 'gravity pulls it together, and it heats up', 'red dwarf': 'small, cool and very slow to use its hydrogen', 'red giant': 'hydrogen in the core runs out: it swells and cools', 'red supergiant': 'heavier and heavier elements form in its core', 'planetary nebula': 'the outer layers drift away', supernova: 'the core collapses and the rest explodes', 'white dwarf': 'a hot core as small as the Earth, slowly cooling', 'neutron star': 'more than the Sun’s mass in a ball 20 km wide', 'black hole': 'not even light gets out' }[n], 220, 246, F('#dbe6fb'), 'center', 13, '800');
  },
  b(g, p) {
    const lx = m => 58 + (Math.log10(m) + 1) / 2.7 * 356, ly = y => 40 + 206 * (1 - (Math.log10(y) + 3) / 6.5), T = [[0.1, '0.1'], [1, '1'], [10, '10'], [40, '40']], U = [[0.001, '1 million'], [0.01, '10 million'], [0.1, '100 million'], [1, '1 billion'], [10, '10 billion'], [100, '100 billion'], [1000, '1 trillion']];
    U.forEach(([v, s]) => { line(g, 82, ly(v), 414, ly(v), '#dce8f8', 1); say(g, s, 78, ly(v), SOFT, 'right', 11, '750'); }); T.forEach(([v, s]) => { line(g, lx(v), 40, lx(v), 246, '#dce8f8', 1); say(g, s, lx(v), 260, SOFT, 'center', 12, '750'); }); say(g, 'years as a steady star', 14, 22, INK, 'left', 12.5, '850'); say(g, 'mass (Sun = 1)', 414, 278, INK, 'right', 12.5, '850');
    path(g, Array.from({ length: 41 }, (_, i) => { const m = 10 ** (-0.6 + i * 2.2 / 40); return [Math.max(82, lx(m)), ly(starYears(m))]; }).filter(q => q[1] > 40), BLUE, 4); dot(g, lx(1), ly(10), '#e0a42e'); say(g, 'Sun', lx(1) - 10, ly(10) + 16, SOFT, 'right', 12.5, '850'); dot(g, Math.max(82, lx(p.mass)), ly(starYears(p.mass)), ORANGE); say(g, lifeText(p.mass), p.mass > 4 ? lx(p.mass) - 14 : clamp(lx(p.mass) + 14, 96, 296), p.mass > 4 ? clamp(ly(starYears(p.mass)) + 12, 60, 236) : ly(starYears(p.mass)) - 14, RUST, p.mass > 4 ? 'right' : 'left', 13.5, '900');
  },
  msg: () => 'Heavier stars have more hydrogen, but burn it far faster, so they die young.'
});

// ---------- X24: red shift ----------
const LAB = [410, 434, 486, 656];
export const flyAt = t => play(t, 6, 2.5);
export const redshift = twoPanels('redshift', {
  chips: p => [[`Moving away at ${fmt(runsAway(p), 0).replace(/\B(?=(\d{3})+$)/g, ' ')} km/s`, `${fmt(runsAway(p), 0).replace(/\B(?=(\d{3})+$)/g, ' ')} km/s away`, C2], [`${fmt(p.dist)} million light-years`, `${fmt(p.dist)} million ly`, C1], [`H₀ = ${p.hubble}: about ${fmt(hubbleAge(p.hubble))} billion years`, `Age about ${fmt(hubbleAge(p.hubble))} bn y`, C4]],
  a(g, p, t) {
    sky(g, 440, 116); const s = flyAt(t).q, x = 74 + 300 * p.dist / 3000 * (0.55 + 0.45 * s) + 20, z = runsAway(p) / 3e5; for (let k = 0; k < 60; k++) { const a = k * 0.42, d = 1.5 + k * 0.42; circ(g, x + d * Math.cos(a) * 1.25, 56 + d * Math.sin(a) * 0.62, 1.6, k % 3 ? F('#a9c8ff') : F('#ffe9b0')); } circ(g, x, 56, 5, F('#fff2c0')); if (p.dist) arrow(g, x + 34, 56, Math.min(434, x + 40 + 190 * z + 8), 56, F('#ff8a5a'), 3.5); circ(g, 24, 56, 9, F('#69b3ea')); say(g, 'us', 24, 82, F('#dbe6fb'), 'center', 13, '850'); say(g, 'a galaxy', x, 100, F('#dbe6fb'), 'center', 13, '850');
    const W = nm => 30 + (nm - 380) / 460 * 390, strip = (y, f, name) => { const G = g.createLinearGradient(W(390), 0, W(720), 0); ['#6a3fb0', '#3f6deb', '#3fb0c0', '#3f9f5a', '#e6d23a', '#e08a2e', '#c2352a'].forEach((c, i) => G.addColorStop(i / 6, c)); rect(g, W(380), y, 390, 34, F('#1a1216')); g.fillStyle = G; g.fillRect(W(390), y, W(720) - W(390), 34); LAB.forEach(l => line(g, W(f(l)), y, W(f(l)), y + 34, F('#000000'), 4)); say(g, name, 30, y - 11, INK, 'left', 13, '850'); };
    strip(144, l => l, 'hydrogen in a laboratory'); strip(214, l => shifted(p, l), 'the same lines from the galaxy'); LAB.forEach(l => path(g, [[W(l), 180], [W(shifted(p, l)), 212]], SOFT, 1.5, [3, 3]));
    say(g, '656 nm', W(656), 133, SOFT, 'center', 12, '800'); say(g, `656 nm → ${fmt(shifted(p, 656), 0)} nm: longer by ${fmt(100 * z)}%`, 220, 274, RUST, 'center', 14, '900');
  },
  b(g, p) {
    const [X, Y] = axes(g, [62, 40, 354, 206], [0, 500, 1000, 1500, 2000, 2500, 3000], [0, 20000, 40000, 60000, 80000], 'distance (million light-years)', 'speed away from us (km/s)'), f = d => runsAway({ ...p, dist: d }); for (let i = 0; i < 26; i++) { const d = 90 + i * 113, e = 1 + 0.16 * Math.sin(i * 7.3) * (1 - i / 40); circ(g, X(d), Y(70 * d / MLY * e), 3.4, '#a9b8cc'); }
    curve(g, f, X, Y, 0, 3000, BLUE, 3.5); dot(g, X(p.dist), Y(f(p.dist)), ORANGE); say(g, 'gradient = Hubble constant', 74, 58, INK, 'left', 13, '850'); say(g, 'grey: galaxies, scattered as real ones are', 412, 232, SOFT, 'right', 12, '750');
  },
  msg: () => 'Twice as far, twice as fast: space itself is stretching, and it stretches the light on its way.'
});
