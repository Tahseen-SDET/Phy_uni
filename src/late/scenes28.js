// Biology, the unit on the variety of life: a key (C14), a jar of hay and pond water (C15), from the pond to dry land (C16),
// how thick a body can be (C17), and warm and cold bodies (C18). The numbers are those of src/app/engine/bio6.js.
import { twoPanels, axes, curve, fmt } from './frame.js';
import { say, tone, thermo, C1, C2, C3, C4, C5, ORANGE } from './kit.js';
import { oneByOne, fits, possible, needed, bacteria, slippers, GREEN as GROUPS, reach, spreads, PLANS, innermost, deepest, WARM, lizard, birdFood, lizardFood } from '../app/engine/bio6.js';
import { blob, oval } from './bio.js';
import { life } from './life.js';

const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900'), frac = v => v - Math.floor(v), foot = (g, s, x = 205) => say(g, s, x, 284, ink, 'center', 13, '900');
const LEAF = '#0b6b52', RUST = '#b23a4c', INDIGO = '#2b5fc0', VIOLET = '#8a5fb0';
const mark = (g, x, y, y0, c = RUST) => { line(g, x, y0, x, y, c, 1.5, [4, 4]); circ(g, x, y, 8, '#fff'); circ(g, x, y, 5.5, c); };

// ---------- C14: sorting with a key ----------
const ASK = ['Is it red?', 'Has it spots?', 'Has it long feelers?', 'Has it a pale head?', 'Has it two tails?', 'Has it long legs?'];
function beetle(g, x, y, k, i, off) {
  const b = n => i >> n & 1, f = (u, v) => [x + u * k, y + v * k], D = '#33261a'; g.globalAlpha = off ? 0.13 : 1;
  for (const s of [-1, 1]) { for (const [u, d] of [[-4, -5], [3, 0], [9, 5]]) { const l = b(5) ? 9 : 4; line(g, ...f(s * 8, u), ...f(s * (8 + l), u + d * 0.8), D, 1.3 * k); } const l = b(2) ? 13 : 5; line(g, ...f(s * 2, -12), ...f(s * (2 + l * 0.6), -12 - l), D, 1.2 * k); if (b(4)) line(g, ...f(s * 3, 14), ...f(s * 6, 22), D, 1.8 * k); }
  blob(g, oval(x, y - 9.5 * k, 6 * k, 5 * k, 0, 8), b(3) ? '#f3dfb0' : D, D, k); blob(g, oval(x, y + 4 * k, 10 * k, 12 * k, 0, 10), b(0) ? '#dd5a5f' : '#6fa8dc', D, 1.3 * k); line(g, ...f(0, -7), ...f(0, 15), D, 1 * k);
  if (b(1)) for (const s of [-1, 1]) for (const v of [-1, 8]) circ(g, x + s * 4.6 * k, y + v * k, 2.1 * k, D, null); g.globalAlpha = 1;
}
export const sortkey = twoPanels('sortkey', {
  chips: p => [[`${Math.round(p.kinds)} kinds of beetles`, `${Math.round(p.kinds)} kinds`, C1], [`After ${Math.round(p.asked)} question${Math.round(p.asked) === 1 ? '' : 's'}: ${possible(p)} left`, `${Math.round(p.asked)} asked: ${possible(p)} left`, C5], [oneByOne(p) ? `Up to ${needed(p)} questions needed` : `${needed(p)} questions are enough`, `${needed(p)} questions`, C4]],
  a(g, p) {
    const N = Math.round(p.kinds), n = Math.round(p.asked), left = possible(p); head(g, 'WHICH KINDS ARE STILL POSSIBLE?');
    const cols = N <= 4 ? 4 : N <= 12 ? 4 : N <= 24 ? 6 : N <= 40 ? 8 : 10, rows = Math.ceil(N / cols), cw = Math.min(100, 408 / cols), ch = Math.min(74, 224 / rows), k = Math.min(cw / 38, ch / 46, 1.7), X = 220 - cw * cols / 2, Y = 146 - ch * rows / 2;
    for (let i = 0; i < N; i++) { const x = X + cw * (i % cols + 0.5), y = Y + ch * (Math.floor(i / cols) + 0.5), on = fits(i, p); if (left === 1 && on) circ(g, x, y, Math.min(cw, ch) * 0.52, tone('#fff4d6', '#4a3c14'), ORANGE); beetle(g, x, y, k, i, !on); }
    const last = n && (oneByOne(p) ? `Question ${n}: is it number ${n < 3 ? n : n + 1}? No.` : n <= 6 ? `Question ${n}: ${ASK[n - 1]} ${n === 2 ? 'Yes' : 'No'}.` : 'Only one is left: no need to ask on.'); say(g, last || 'Nothing asked yet: it could be any of them.', 220, 280, ink, 'center', 13, '900');
  },
  b(g, p) {
    const o = oneByOne(p); head(g, 'HOW MANY QUESTIONS ARE NEEDED?'); const [X, Y] = axes(g, [60, 50, 352, 172], [0, 16, 32, 48, 64], o ? [0, 16, 32, 48, 64] : [0, 2, 4, 6, 8], 'number of kinds', 'questions');
    const top = o ? 64 : 8; curve(g, v => Math.min(top, v - 1), X, Y, 1, o ? 64 : 9, ORANGE, o ? 3.5 : 2); curve(g, v => Math.ceil(Math.log2(Math.max(1, v)) - 1e-9), X, Y, 1, 64, LEAF, o ? 2 : 3.5);
    say(g, 'one by one', X(o ? 40 : 9.5), Y(o ? 50 : 7.4), ORANGE, o ? 'right' : 'left', 12.5, '900'); say(g, 'halves', X(o ? 62 : 44), Y(o ? 11 : 7), LEAF, 'right', 12.5, '900'); mark(g, X(p.kinds), Y(Math.min(top, needed(p))), Y(0));
    foot(g, o ? 'Each “no” rules out only one kind.' : 'Twice as many kinds: only one question more.', 220);
  },
  msg: p => oneByOne(p) ? 'Asking for one kind after the other rules out just one each time. You may need nearly as many questions as there are kinds.' : 'A good question rules out half of what is left, whether the answer is yes or no.'
});

// ---------- C15: a jar with hay and pond water ----------
export const pond = twoPanels('pond', {
  chips: p => { const b = bacteria(p), s = slippers(p); return [[`Day ${fmt(p.day)}, ${fmt(p.hay)} g of hay`, `day ${fmt(p.day)}, ${fmt(p.hay)} g`, C1], [`${b < 0.1 ? 'Hardly any' : fmt(b, 1) + ' million'} bacteria in 1 mL`, b < 0.1 ? 'hardly any bacteria' : `${fmt(b, 1)} million bacteria`, C4], [`${Math.round(s)} paramecia in 1 mL`, `${Math.round(s)} paramecia`, C3]]; },
  a(g, p, t) {
    const X = 205, Y = 152, R = 116, dead = Math.round(p.boil) === 1, b = bacteria(p), s = slippers(p); head(g, 'A DROP FROM THE JAR'); circ(g, X, Y, R, tone('#fbfdf4', '#1f2f38'), '#33415c'); g.save(); g.beginPath(); g.arc(X, Y, R - 3, 0, 7); g.clip();
    for (let i = 0; i < Math.round(p.hay * 1.2); i++) { const a = i * 1.9 + 0.4, y = Y + 60 - i * 17 + 30 * Math.sin(i * 2.3); blob(g, [[X - 120, y + 24 * Math.sin(a)], [X, y + 8 * Math.cos(a)], [X + 120, y - 24 * Math.sin(a)]], null, '#d9c48a', 4, true); }
    const n = Math.min(140, Math.round(b * 3.5)); for (let i = 0; i < n; i++) { const d = R * 0.93 * Math.sqrt(frac(i * 0.7549 + 0.35)), a = 6.283 * frac(i * 0.5698 + 0.1) + 0.06 * Math.sin(t * 2 + i), x = X + d * Math.cos(a) + 2 * Math.sin(t * 3 + i * 5), y = Y + d * Math.sin(a) + 2 * Math.cos(t * 2.6 + i * 3), r = i * 1.3 + Math.sin(t + i); line(g, x - 3.4 * Math.cos(r), y - 3.4 * Math.sin(r), x + 3.4 * Math.cos(r), y + 3.4 * Math.sin(r), '#4f78a8', 3); }
    const m = s >= 0.5 ? Math.min(11, Math.max(1, Math.round(s / 45))) : 0; for (let i = 0; i < m; i++) { const w = 0.35 + 0.08 * (i % 3), a = i * 2.1 + t * w * (i % 2 ? 1 : -1), d = 24 + (i * 31) % 72, x = X + d * Math.cos(a) * 1.05, y = Y + d * Math.sin(a), rot = (a + (i % 2 ? 1 : -1) * Math.PI / 2) * 180 / Math.PI; life(g, 'slipper', x, y, 0.48, rot); }
    g.restore(); g.beginPath(); g.arc(X, Y, R, 0, 7); g.strokeStyle = '#33415c'; g.lineWidth = 3; g.stroke(); foot(g, dead ? 'boiled and closed: nothing lives in it' : b > 3 * 4 * p.hay ? 'rods: bacteria that eat the soaked hay' : s > 60 ? 'large slippers: paramecia that eat bacteria' : 'small rods: bacteria; slippers: paramecia');
  },
  b(g, p) {
    head(g, 'TWO WEEKS IN THE JAR'); const [X, Y] = axes(g, [56, 50, 318, 170], [0, 2, 4, 6, 8, 10, 12, 14], [0, 10, 20, 30, 40], 'day', 'million bacteria in 1 mL'), Z = v => Y(v / 25); for (const v of [0, 250, 500, 750, 1000]) say(g, v, 380, Z(v), VIOLET, 'left', 12, '800'); say(g, 'paramecia', 430, 36, VIOLET, 'right', 12, '900');
    curve(g, d => bacteria(p, d), X, Y, 0, 14, INDIGO, 3.5); curve(g, d => slippers(p, d) / 25, X, Y, 0, 14, VIOLET, 3.5); circ(g, X(p.day), Y(bacteria(p)), 6, INDIGO, '#fff'); circ(g, X(p.day), Z(slippers(p)), 6, VIOLET, '#fff'); line(g, X(p.day), Y(0), X(p.day), Y(40), RUST, 1.2, [4, 4]);
    foot(g, Math.round(p.boil) ? 'Living things come only from living things.' : 'First the eaten, then those that eat them.', 220);
  },
  msg: p => Math.round(p.boil) ? 'Boiling killed everything in the jar, and the lid keeps everything else out. So the water stays clear.' : ['Few living things are there yet, and there is food for many.', 'The bacteria multiply as long as the hay feeds them.', 'The paramecia find plenty to eat and multiply. The bacteria become fewer.', 'The paramecia have eaten nearly all the bacteria. Now they go hungry themselves.'][p.day < 2 ? 0 : p.day < 4.5 ? 1 : p.day < 7.5 ? 2 : 3]
});

// ---------- C16: from the pond to dry land ----------
const PLANTS = [['spirogyra', 0.42, 10], ['moss', 0.7, 0], ['fern', 0.62, 4], ['pine', 0.72, 0], ['mustard', 0.62, 2]], HUE = ['#2b8fa8', '#6b9a2f', '#2f8f4f', '#1f6a4a', '#c9930a'];
export const landward = twoPanels('landward', {
  chips: p => { const G = GROUPS[Math.round(p.group)]; return [[`It rains on ${fmt(p.rain)} day${Math.round(p.rain) === 1 ? '' : 's'} a month`, `${fmt(p.rain)} day${Math.round(p.rain) === 1 ? '' : 's'} of rain`, C1], [`${G.name[0].toUpperCase() + G.name.slice(1)}`, G.name, C4], [`Up to ${spreads(p) >= 100 ? 'the top, 100' : fmt(spreads(p), 0)} m from the pond`, `up to ${fmt(spreads(p), 0)} m`, C5]]; },
  a(g, p) {
    const i = Math.round(p.group), X = m => 92 + 3.3 * m, G = m => 172 - 46 * (m / 100) ** 1.3, R = spreads(p); head(g, 'FROM THE POND TO THE DRY HILL');
    blob(g, [[16, 150], [60, 150], [90, 152], [84, 186], [40, 190], [16, 188]], '#a9d8ea', null); const gr = [[92, 176]]; for (let m = 0; m <= 100; m += 10) gr.push([X(m), G(m)]); g.beginPath(); g.moveTo(74, 190); g.lineTo(86, 172); for (const [x, y] of gr.slice(1)) g.lineTo(x, y); g.lineTo(424, 190); g.closePath(); g.fillStyle = '#c9a77a'; g.fill(); g.strokeStyle = '#8a5f34'; g.lineWidth = 2; g.stroke();
    const [nm, k, dy] = PLANTS[i]; for (const x of [34, 62]) life(g, 'spirogyra', x, x === 34 ? 166 : 178, 0.4); if (i) for (let m = 3; m <= Math.min(R - 1, 92); m += i === 1 ? 9 : i === 2 ? 12 : 16) life(g, nm, X(m), G(m) + dy * 0 + (i === 2 ? 1 : 0), k);
    GROUPS.forEach((q, j) => { const r = reach(p.rain, q.need), y = 206 + j * 14; g.globalAlpha = j === i ? 1 : 0.5; rect(g, 92, y - 5, Math.max(3, 3.3 * r), 10, HUE[j], 4); g.globalAlpha = 1; say(g, ['algae', 'mosses', 'ferns', 'pines', 'flowers'][j], 84, y, j === i ? ink : muted, 'right', 11.5, '850'); });
    for (const m of [0, 50, 100]) say(g, `${m} m`, X(m), 281, muted, m === 100 ? 'right' : m ? 'center' : 'left', 11.5, '800');
  },
  b(g, p) {
    const G = GROUPS[Math.round(p.group)], c = HUE[Math.round(p.group)]; head(g, 'HOW FAR FROM THE POND?'); const [X, Y] = axes(g, [60, 50, 352, 172], [0, 3, 6, 9, 12, 15], [0, 25, 50, 75, 100], 'days of rain in a month', 'm');
    GROUPS.forEach((q, j) => { if (q !== G) curve(g, r => reach(r, q.need), X, Y, 0, 15, '#a9b5c9', 1.6); }); curve(g, r => reach(r, G.need), X, Y, 0, 15, c, 3.8); mark(g, X(p.rain), Y(spreads(p)), Y(0)); say(g, G.name, X(14.6), Y(Math.round(p.group) ? 86 : 9), c, 'right', 13, '900');
    foot(g, Math.round(p.group) < 3 ? 'Their male cells have to swim to the egg.' : 'Pollen needs no water on its way.', 220);
  },
  msg: p => ['Algae live in the water. Without it they dry out within minutes.', 'Mosses have no pipes and no true roots, and their male cells swim. They need wet ground again and again.', 'Ferns have roots and pipes. But their male cells must still swim, so they too need wet days.', 'Pines bring their pollen through the air and wrap their young plants in seeds. They can leave the water behind.', 'Plants with flowers have pollen, seeds and fine pipes. They live nearly everywhere, even in deserts.'][Math.round(p.group)]
});

// ---------- C17: how thick can a body be? ----------
const mix = v => { const a = [0x5f, 0x67, 0x7c], b = [0xf2, 0x8b, 0x82], k = Math.max(0, Math.min(1, v)) ** 0.7; return `rgb(${a.map((c, i) => Math.round(c + (b[i] - c) * k)).join(',')})`; };
const inSlab = (z, d, max) => d <= max ? 1 - 4 * z * (d - z) / max ** 2 : z < max / 2 ? (1 - 2 * z / max) ** 2 : d - z < max / 2 ? (1 - 2 * (d - z) / max) ** 2 : 0;
export const thick = twoPanels('thick', {
  chips: p => { const P = PLANS[Math.round(p.plan)], v = innermost(p); return [[`${P.name[0].toUpperCase() + P.name.slice(1)}`, P.name, C1], [`${fmt(p.thick, 2)} mm thick`, `${fmt(p.thick, 2)} mm`, C5], [v > 0 ? `${fmt(v, 0)}% of the oxygen gets to the middle` : 'No oxygen in the middle', `middle: ${fmt(v, 0)}%`, v > 20 ? C4 : C2]]; },
  a(g, p) {
    const i = Math.round(p.plan), d = p.thick, K = 61, h = d * K, X = 190, Y = 146, M = PLANS[i].max; head(g, 'A SLICE THROUGH THE BODY'); rect(g, 20, 34, 400, 236, tone('#e3f2fb', '#1c3144'), 10);
    if (i === 0) { const n = 24; for (let j = 0; j < n; j++) rect(g, 40, Y - h / 2 + j * h / n, 300, h / n + 0.6, mix(inSlab((j + 0.5) / n * d, d, M)), 0); g.strokeStyle = '#8a3f3a'; g.lineWidth = 2; g.strokeRect(40, Y - h / 2, 300, h); const q = Math.max(2, Math.round(h / 12)); for (let j = 1; j < q; j++) line(g, 40, Y - h / 2 + j * h / q, 340, Y - h / 2 + j * h / q, '#ffffff88', 1); for (let x = 54; x < 340; x += 14) line(g, x, Y - h / 2, x, Y + h / 2, '#ffffff88', 1); }
    else if (i === 1) { for (let j = 0; j < 22; j++) { const r = h / 2 * (1 - j / 22), z = d / 2 * j / 22; circ(g, X, Y, r, mix(d <= M ? 1 - ((d / 2) ** 2 - (d / 2 - z) ** 2) * 4 / M ** 2 : (1 - Math.min(1, z / (M / 2))) ** 2), null); } g.beginPath(); g.arc(X, Y, h / 2, 0, 7); g.strokeStyle = '#8a3f3a'; g.lineWidth = 2; g.stroke(); }
    else if (i === 2) { const w = Math.max(3, h / 10); g.beginPath(); g.arc(X, Y, h / 2 - w / 2, 0, 7); g.lineWidth = w; g.strokeStyle = mix(innermost(p) / 100); g.stroke(); for (const r of [h / 2, h / 2 - w]) { g.beginPath(); g.arc(X, Y, Math.max(1, r), 0, 7); g.lineWidth = 1.6; g.strokeStyle = '#8a3f3a'; g.stroke(); } if (h > 60) say(g, 'water', X, Y, INDIGO, 'center', 12.5, '900'); }
    else { circ(g, X, Y, h / 2, mix(0.97), null); g.beginPath(); g.arc(X, Y, h / 2, 0, 7); g.strokeStyle = '#8a3f3a'; g.lineWidth = 2; g.stroke(); const s = 13; for (let u = -8; u <= 8; u++) for (let v = -8; v <= 8; v++) { const x = u * s + (v % 2 ? s / 2 : 0), y = v * s * 0.87; if (Math.hypot(x, y) < h / 2 - 3) circ(g, X + x, Y + y, 2.3, '#b3202e', null); } }
    const r = i === 0 ? 352 : X + h / 2 + 12; line(g, r, Y - h / 2, r, Y + h / 2, ink, 1.8); line(g, r - 5, Y - h / 2, r + 5, Y - h / 2, ink, 1.8); line(g, r - 5, Y + h / 2, r + 5, Y + h / 2, ink, 1.8); say(g, `${fmt(d, 2)} mm`, r + 9, Y, '#17305a', 'left', 12.5, '900');
    say(g, 'water with oxygen', 32, 50, INDIGO, 'left', 12.5, '900'); if (i !== 1) life(g, ['flatworm', '', 'hydra', 'earthworm'][i], 376, i === 2 ? 262 : 250, i === 2 ? 0.5 : 0.62); say(g, i === 1 ? 'no animal is built like this' : `like ${PLANS[i].like}`, i === 1 ? 410 : i === 2 ? 336 : 322, 258, '#17305a', 'right', 12.5, '850');
    for (let j = 0; j < 10; j++) rect(g, 140 + j * 16, 277, 16, 9, mix(1 - j / 9), 0); say(g, 'much oxygen', 133, 282, ink, 'right', 11.5, '850'); say(g, 'none', 307, 282, ink, 'left', 11.5, '850');
  },
  b(g, p) {
    head(g, 'OXYGEN AT THE INNERMOST CELL'); const [X, Y] = axes(g, [60, 50, 352, 172], [0, 0.5, 1, 1.5, 2, 2.5, 3], [0, 25, 50, 75, 100], 'thickness (mm)', '%'), i = Math.round(p.plan);
    PLANS.forEach((q, j) => { if (j !== i) curve(g, d => innermost({ plan: j, thick: d }), X, Y, 0, 3, '#a9b5c9', 1.6); }); curve(g, d => innermost({ plan: i, thick: d }), X, Y, 0, 3, LEAF, 3.8); mark(g, X(p.thick), Y(innermost(p)), Y(0));
    foot(g, i < 2 ? 'Twice as thick: the loss is four times as large.' : i === 2 ? 'Each cell lies close to the water.' : 'The blood carries oxygen to every cell.', 220);
  },
  msg: p => ['Oxygen creeps in from both sides, and each cell on the way takes some. So a body without blood has to be thin and flat.', 'In a round, solid body the way to the middle is long. Beyond 1.4 mm the innermost cells would suffocate.', 'The wall is thin, and there is water on both sides of it. So a hydra needs no blood.', 'Fine pipes run close to every cell, and a pump keeps the blood moving. Now a body can be as thick as it likes.'][Math.round(p.plan)]
});

// ---------- C18: warm and cold bodies ----------
export const warmth = twoPanels('warmth', {
  chips: p => [[`Air: ${fmt(p.air)} °C`, `air ${fmt(p.air)} °C`, C1], [`Sparrow: ${WARM} °C, ${fmt(birdFood(p), 1)} g of food a day`, `sparrow ${fmt(birdFood(p), 1)} g a day`, C2], [`Lizard: ${fmt(lizard(p))} °C, ${fmt(lizardFood(p), 1)} g a day`, `lizard ${fmt(lizardFood(p), 1)} g a day`, C4]],
  a(g, p) {
    const s = Math.round(p.sun); head(g, 'HOW WARM ARE THEY INSIDE?'); rect(g, 20, 34, 192, 236, tone('#fdf3ec', '#3a2c26'), 10); rect(g, 228, 34, 192, 236, tone('#eef7ec', '#22362b'), 10);
    if (s) { circ(g, 392, 62, 13, '#f7c93d', '#d99a12'); for (let i = 0; i < 8; i++) line(g, 392 + 17 * Math.cos(i * 0.785), 62 + 17 * Math.sin(i * 0.785), 392 + 22 * Math.cos(i * 0.785), 62 + 22 * Math.sin(i * 0.785), '#d99a12', 2); }
    const fl = 1 + (p.coat - 5) * 0.022; line(g, 36, 236, 150, 236, '#8a5f34', 5); life(g, 'sparrow', 98, 210, 1.0 * fl); blob(g, [[240, 252], [250, 236], [290, 230], [340, 231], [366, 240], [372, 252]], '#b8b2a6', '#7a7468', 2); life(g, 'lizard', 306, 216, 0.84);
    thermo(g, 184, 232, 150, WARM, -15, 60); thermo(g, 398, 232, 120, lizard(p), -15, 60); say(g, `${WARM} °C`, 166, 58, '#c0392b', 'right', 16, '900'); say(g, `${fmt(lizard(p))} °C`, s ? 330 : 380, 90, lizard(p) < 15 ? INDIGO : '#c0392b', 'right', 16, '900'); say(g, 'a sparrow', 90, 90, ink, 'center', 13, '900'); say(g, 'a lizard', 286, 58, ink, 'center', 13, '900');
    const T = lizard(p); foot(g, T < 10 ? 'The lizard is stiff with cold. The sparrow is wide awake.' : T > 44 ? 'Too hot: the lizard has to hide in the shade.' : 'The sparrow heats itself. The lizard borrows its warmth.', 220);
  },
  b(g, p) {
    head(g, 'HOW MUCH FOOD A DAY?'); const [X, Y] = axes(g, [60, 50, 352, 172], [-10, 0, 10, 20, 30, 40], [0, 5, 10, 15, 20, 25], 'air temperature (°C)', 'g'); curve(g, a => Math.min(25, birdFood(p, a)), X, Y, -10, 40, ORANGE, 3.6); curve(g, a => lizardFood(p, a), X, Y, -10, 40, LEAF, 3.6); const a = Math.min(40, p.air);
    circ(g, X(a), Y(Math.min(25, birdFood(p))), 6, ORANGE, '#fff'); circ(g, X(a), Y(lizardFood(p)), 6, LEAF, '#fff'); say(g, 'sparrow', X(13), Y(birdFood(p, 13)) - 16, ORANGE, 'left', 13, '900'); say(g, 'lizard', X(4), Y(0) - 11, LEAF, 'left', 13, '900');
    foot(g, 'Both weigh 25 g.', 220);
  },
  msg: p => p.air < 15 && !(Math.round(p.sun) && p.air > 5) ? 'In the cold a bird burns much food to keep warm. The lizard saves it, but it can hardly move.' : 'A warm body costs food every day. In return it works at any hour and in any season.'
});
