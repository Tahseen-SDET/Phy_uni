// Biology, the unit on cycles and biotechnology: a carbon atom's journey and rain on a hill (C19), a lake with too much fertiliser (C20).
// The numbers are those of src/app/engine/bio7.js.
import { twoPanels, axes, curve, fmt } from './frame.js';
import { say, tone, C1, C2, C3, C4, C5, ORANGE } from './kit.js';
import { PPM0, perYear, ppm, runOff, soaked, river, highest, algae, oxygen, fishLeft } from '../app/engine/bio7.js';
import { blob, oval } from './bio.js';
import { life } from './life.js';

const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900'), foot = (g, s, x = 205) => say(g, s, x, 284, ink, 'center', 13, '900'), frac = v => v - Math.floor(v);
const LEAF = '#0b6b52', RUST = '#b23a4c', INDIGO = '#2b5fc0', VIOLET = '#8a5fb0', EARTH = '#8a5f34';
const mark = (g, x, y, y0, c = RUST) => { line(g, x, y0, x, y, c, 1.5, [4, 4]); circ(g, x, y, 8, '#fff'); circ(g, x, y, 5.5, c); };
const signed = v => `${v > 0 ? '+' : ''}${fmt(v, 1)}`;

// ---------- C19: a carbon atom's journey ----------
const STORE = { air: [150, 40, 130, 42], land: [24, 128, 120, 52], sea: [286, 128, 130, 52], coal: [150, 222, 130, 40] };
const ROUTE = [['air', 'land'], ['land', 'air'], ['air', 'sea'], ['sea', 'air'], ['air', 'land'], ['land', 'air']];
const arrowTo = (g, x1, y1, x2, y2, c, w) => { const a = Math.atan2(y2 - y1, x2 - x1), h = 7 + w; line(g, x1, y1, x2 - h * 0.8 * Math.cos(a), y2 - h * 0.8 * Math.sin(a), c, w); g.beginPath(); g.moveTo(x2, y2); g.lineTo(x2 - h * Math.cos(a - 0.45), y2 - h * Math.sin(a - 0.45)); g.lineTo(x2 - h * Math.cos(a + 0.45), y2 - h * Math.sin(a + 0.45)); g.closePath(); g.fillStyle = c; g.fill(); };
export const carbon = twoPanels('carbon', {
  chips: p => [[`${p.years ? `In ${fmt(p.years)} years` : 'Today'}`, p.years ? `in ${fmt(p.years)} years` : 'today', C1], [`${fmt(ppm(p), 0)} ppm carbon dioxide`, `${fmt(ppm(p), 0)} ppm`, C2], [`${signed(perYear(p))} ppm a year`, `${signed(perYear(p))} a year`, C5]],
  a(g, p, t) {
    head(g, 'WHERE IS THE CARBON?'); const w = p.woods, air = 900 + perYear(p) * 2.13 * p.years;
    const P = { a1: [158, 84, 96, 124], a2: [112, 124, 176, 86], s1: [268, 84, 332, 124], s2: [314, 126, 250, 86] };
    arrowTo(g, ...P.a1, LEAF, 4); arrowTo(g, ...P.a2, RUST, 4); arrowTo(g, ...P.s1, INDIGO, 4); arrowTo(g, ...P.s2, INDIGO, 4); if (p.burn) arrowTo(g, 215, 220, 215, 86, ORANGE, 1.5 + p.burn * 0.45);
    const box = ([x, y, a, b], c, s1, s2) => { rect(g, x, y, a, b, tone('#ffffff', '#1a2a3c'), 8); g.strokeStyle = c; g.lineWidth = 2.4; g.strokeRect(x, y, a, b); say(g, s1, x + a / 2, y + (s2 ? b / 2 - 9 : b / 2), ink, 'center', 13, '900'); if (s2) say(g, s2, x + a / 2, y + b / 2 + 10, ink, 'center', 12.5, '850'); };
    box(STORE.air, '#8795ab', `air: ${fmt(air, 0)}`); box(STORE.land, LEAF, 'plants: 450', 'soil: 1700'); box(STORE.sea, INDIGO, 'sea', '38 000'); box(STORE.coal, ORANGE, 'coal, oil, gas', '10 000');
    say(g, '130', 112, 98, LEAF, 'right', 12.5, '900'); say(g, '130', 154, 118, RUST, 'left', 12.5, '900'); say(g, '80', 316, 98, INDIGO, 'left', 12.5, '900'); say(g, '80', 270, 118, INDIGO, 'right', 12.5, '900'); say(g, `burned: ${fmt(p.burn)}`, 224, 196, ORANGE, 'left', 12.5, '900'); if (w) say(g, w > 0 ? `forests cut: ${fmt(w)}` : `forests planted: ${fmt(-w)}`, 84, 198, w > 0 ? RUST : LEAF, 'center', 12.5, '900');
    const u = t * 0.22, i = Math.floor(u) % ROUTE.length, f = Math.min(1, frac(u) * 1.6), R = [P.a1, P.a2, P.s1, P.s2, P.a1, P.a2][i], x = R[0] + (R[2] - R[0]) * f, y = R[1] + (R[3] - R[1]) * f; circ(g, x, y, 7.5, '#fff', '#17305a'); circ(g, x, y, 4.6, '#17305a', null);
    say(g, 'thousand million tonnes of carbon; arrows: a year', 215, 280, muted, 'center', 12, '850');
  },
  b(g, p) {
    head(g, 'CARBON DIOXIDE IN THE AIR'); const [X, Y] = axes(g, [60, 50, 352, 172], [0, 15, 30, 45, 60, 75], [300, 400, 500, 600, 700, 800], 'years from now', 'ppm'), v = y => Math.min(800, Math.max(300, ppm(p, y)));
    line(g, X(0), Y(PPM0), X(75), Y(PPM0), '#a9b5c9', 1.6, [6, 5]); say(g, 'today: 425', X(74), Y(PPM0) + 13, muted, 'right', 12, '850'); curve(g, y => Math.min(800, PPM0 + 11 * 0.46 / 2.13 * y), X, Y, 0, 75, '#a9b5c9', 1.8); curve(g, v, X, Y, 0, 75, RUST, 3.8); mark(g, X(p.years), Y(v(p.years)), Y(300));
    const k = p.burn + p.woods; foot(g, k > 0 ? 'More goes in than comes out: it rises.' : k === 0 ? 'As much out as in: it stays.' : 'More comes out than goes in: it falls.', 220);
  },
  msg: p => p.burn + p.woods > 0 ? 'Plants and the sea give back nearly all they take. What comes from underground is extra, and about half of it stays in the air.' : 'Only when nothing extra goes in does the carbon dioxide stop rising. What is there already stays for a very long time.'
});

// ---------- C19: rain on a hill ----------
export const hillrain = twoPanels('hillrain', {
  chips: p => [[`${fmt(p.rain)} mm of rain`, `${fmt(p.rain)} mm rain`, C1], [`${fmt(p.trees)}% forest`, `${fmt(p.trees)}% forest`, C4], [`${fmt(runOff(p), 0)} mm run off, ${fmt(soaked(p), 0)} mm seep in`, `${fmt(runOff(p), 0)} mm run off`, C2], [`River at most ${fmt(highest(p), 0)} cm`, `river ${fmt(highest(p), 0)} cm`, C5]],
  a(g, p, t) {
    const G = x => 92 + (x - 20) * 0.3 + 10 * Math.sin((x - 20) / 70), h = p.hours, wet = h < 2, lev = Math.min(70, river(p) * 0.18); head(g, 'A HILL AND ITS RIVER');
    g.beginPath(); g.moveTo(20, 268); for (let x = 20; x <= 330; x += 6) g.lineTo(x, G(x)); g.lineTo(340, 232); g.lineTo(420, 232); g.lineTo(420, 268); g.closePath(); g.fillStyle = tone('#c9a77a', '#7a5f3f'); g.fill(); g.strokeStyle = EARTH; g.lineWidth = 2; g.stroke();
    rect(g, 338, 232 - lev, 82, lev, '#5fa8d8', 2); line(g, 336, 232, 336, 156, muted, 1.2); for (const v of [100, 200, 300]) { line(g, 332, 232 - v * 0.18, 340, 232 - v * 0.18, muted, 1.4); }
    const n = Math.round(p.trees / 12.5); for (let i = 0; i < n; i++) { const x = 40 + ((i * 3) % 8) * 35; life(g, 'pine', x, G(x) + 2, 0.4); }
    const gw = 10 + 26 * (1 - Math.exp(-h / 6)) * soaked(p) / 80; blob(g, [[24, 262], [24, 258 - gw], [150, 256 - gw], [290, 254 - gw * 0.6], [332, 250], [332, 262]], '#7fb6dd', null); say(g, 'groundwater', 120, 254, '#17305a', 'center', 12.5, '900');
    for (const [x, y, k] of [[214, 42, 0.9], [296, 46, 1.05], [378, 42, 0.9]]) blob(g, [[-34, 8], [-38, -4], [-26, -12], [-16, -20], [0, -22], [12, -16], [26, -16], [38, -4], [34, 8], [0, 11]].map(([u, v]) => [x + u * k, y + v * k]), wet ? '#8797ad' : '#e6edf6', '#8fa3bd', 1.8);
    if (wet) for (let i = 0; i < Math.round(p.rain * 0.5); i++) { const x = 60 + frac(i * 0.7549) * 340, d = x < 334 ? G(x) : 200, y = 62 + frac(i * 0.5698 + t * 1.4) * (d - 64); line(g, x, y, x - 2, y + 8, '#3f8fdc', 2); }
    const s = Math.min(1, runOff(p) / 60) * Math.exp(-h / 8); if (h > 0 && s > 0.03) for (let i = 0; i < 12; i++) { const u = frac(i / 12 + t * 0.3), x = 40 + u * 290; circ(g, x, G(x) - 3, 1.6 + 3 * s, '#3f8fdc', null); }
    say(g, 'river', 379, 246, '#ffffff', 'center', 12.5, '900'); foot(g, h === 0 ? 'The rain begins.' : wet ? 'It pours.' : s > 0.03 ? 'Water runs down the slope.' : 'The river lives on groundwater now.');
  },
  b(g, p) {
    head(g, 'HOW HIGH IS THE RIVER?'); const top = 400, [X, Y] = axes(g, [60, 50, 352, 172], [0, 12, 24, 36, 48], [0, 100, 200, 300, 400], 'hours after the rain began', 'cm'), c = v => Math.min(top, v);
    curve(g, h => c(river({ ...p, trees: 0 }, h)), X, Y, 0, 48, '#a9b5c9', 1.8); curve(g, h => c(river({ ...p, trees: 100 }, h)), X, Y, 0, 48, '#a9b5c9', 1.8); curve(g, h => c(river(p, h)), X, Y, 0, 48, INDIGO, 3.8); mark(g, X(p.hours), Y(c(river(p))), Y(0)); foot(g, p.trees < 40 ? 'Bare ground: a high, sudden wave.' : 'Forest: a low wave, and more water later.', 220);
  },
  msg: p => p.trees < 40 ? 'The ground lets little in. The water rushes into the river at once, and little is left for the dry days.' : 'Leaves, roots and loose soil hold the rain back. The river rises slowly, and springs feed it for weeks.'
});

// ---------- C20: a lake with too much fertiliser ----------
export const lake = twoPanels('lake', {
  chips: p => [[`Day ${fmt(p.day)}, fertiliser ${fmt(p.feed)}`, `day ${fmt(p.day)}, ${fmt(p.feed)}`, C1], [`Green algae: ${fmt(algae(p), 0)} mg/L`, `algae ${fmt(algae(p), 0)} mg/L`, C4], [`Oxygen in deep water: ${fmt(oxygen(p), 1)} mg/L`, `oxygen ${fmt(oxygen(p), 1)} mg/L`, oxygen(p) < 3 ? C2 : C5]],
  a(g, p, t) {
    const A = algae(p), O = oxygen(p), n = fishLeft(p), q = Math.min(1, A / 30); head(g, 'A CUT THROUGH THE LAKE');
    rect(g, 20, 82, 400, 184, tone('#cfe8f5', '#1d3c50'), 4); g.globalAlpha = 0.15 + 0.75 * q; rect(g, 20, 82, 400, 20 + 44 * q, '#5f9a3a', 4); g.globalAlpha = 1;
    blob(g, [[14, 82], [40, 84], [60, 130], [110, 214], [200, 244], [300, 232], [372, 150], [400, 84], [428, 82], [428, 274], [14, 274]], tone('#c9a77a', '#7a5f3f'), EARTH, 2); rect(g, 14, 264, 414, 12, tone('#c9a77a', '#7a5f3f'), 0);
    if (Math.round(p.belt)) for (let i = 0; i < 7; i++) { const x = 20 + i * 7; for (const d of [-3, 0, 3]) line(g, x, 84, x + d, 58 - (i % 2) * 5, '#4f8f3a', 2); } say(g, 'field', 40, 42, LEAF, 'center', 12.5, '900');
    const k = Math.round(p.feed / 3 * (Math.round(p.belt) ? 0.2 : 1)); for (let i = 0; i < k; i++) { const u = frac(i * 0.37 + t * 0.16); circ(g, 46 + u * 90, 80 + u * 46 + 4 * Math.sin(i * 2), 2.6, '#c9602a', null); }
    for (let i = 0; i < Math.round(q * 46); i++) circ(g, 64 + frac(i * 0.7549) * 320, 88 + frac(i * 0.5698 + 0.03 * t) * (14 + 40 * q), 2.4, '#3f7a24', null);
    const dead = Math.max(0, Math.min(40, Math.round(8 * (8 - O)))); for (let i = 0; i < dead; i++) { const x = 120 + frac(i * 0.618) * 220, b = 214 + 24 * Math.sin((x - 110) / 250 * Math.PI); circ(g, x, b - frac(i * 0.381) * 12, 2.2, '#5a4a2a', null); }
    for (let i = 0; i < 10; i++) { const up = i >= n, x = up ? 90 + i * 29 : 130 + frac(i * 0.37 + 0.012 * t) * 180, y = up ? 88 + 3 * Math.sin(t * 1.3 + i) : 160 + 46 * frac(i * 0.57) + 4 * Math.sin(t + i), s = up ? -1 : 1; blob(g, [[x - 11, y], [x - 17, y - 5 * s], [x - 15, y], [x - 17, y + 5 * s]], up ? '#aab4bf' : '#e0913a', '#6b4420', 1); blob(g, oval(x, y, 11, 5, 0, 9), up ? '#c3ccd6' : '#f0a24a', '#6b4420', 1.2); circ(g, x + 7, y - 1.2 * s, 1.2, '#1f2937', null); }
    foot(g, n < 10 ? `${10 - n} of 10 fish have died` : A > 15 ? 'green soup on top, all fish alive so far' : 'clear water, all fish alive', 220);
  },
  b(g, p) {
    head(g, 'ALGAE AND OXYGEN'); const [X, Y] = axes(g, [56, 50, 318, 170], [0, 20, 40, 60, 80], [0, 10, 20, 30, 40, 50], 'day', 'algae, mg/L'), Z = v => Y(v * 5); for (const v of [0, 2, 4, 6, 8, 10]) say(g, v, 382, Z(v), INDIGO, 'left', 12, '800'); say(g, 'oxygen, mg/L', 434, 36, INDIGO, 'right', 12, '900');
    line(g, X(0), Z(4), X(80), Z(4), '#a9b5c9', 1.5, [6, 5]); say(g, 'fish need this', X(79), Z(4) - 9, muted, 'right', 11.5, '850'); curve(g, d => Math.min(50, algae(p, d)), X, Y, 0, 80, '#3f8f3a', 3.6); curve(g, d => oxygen(p, d) * 5, X, Y, 0, 80, INDIGO, 3.6); line(g, X(p.day), Y(0), X(p.day), Y(50), RUST, 1.2, [4, 4]); circ(g, X(p.day), Y(Math.min(50, algae(p))), 6, '#3f8f3a', '#fff'); circ(g, X(p.day), Z(oxygen(p)), 6, INDIGO, '#fff');
    foot(g, p.feed > 5 && !Math.round(p.belt) ? 'First green, then no air.' : 'Little food for algae: the lake stays clear.', 220);
  },
  msg: p => oxygen(p) < 3 ? 'Bacteria break down the dead algae and use up the oxygen. The fish don’t die of poison: they suffocate.' : algae(p) > 15 ? 'Fertiliser makes the algae multiply. They shade the water below, and they will soon die and sink.' : Math.round(p.belt) ? 'A strip of reeds and bushes along the shore keeps most of the fertiliser back.' : 'Algae need nitrogen and phosphorus. With little of both the water stays clear.'
});
