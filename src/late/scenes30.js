// Biology, microbes and genes at work: a fermenter (A3), a gene moved into a bacterium (A4); seeds in salt water (T2).
// The numbers are those of src/app/engine/bio7.js.
import { twoPanels, axes, curve, fmt } from './frame.js';
import { say, tone, C1, C2, C3, C4, C5, ORANGE } from './kit.js';
import { germs, sugarLeft, phase, SCISSORS, joined, clonesOf, insulin, DISH, dish, rootTrue, rootMean, sprouted } from '../app/engine/bio7.js';
import { blob, oval } from './bio.js';

const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900'), foot = (g, s, x = 205) => say(g, s, x, 284, ink, 'center', 13, '900'), frac = v => v - Math.floor(v);
const LEAF = '#0b6b52', RUST = '#b23a4c', INDIGO = '#2b5fc0', STEEL = '#8795ab';
const mark = (g, x, y, y0, c = RUST) => { line(g, x, y0, x, y, c, 1.5, [4, 4]); circ(g, x, y, 8, '#fff'); circ(g, x, y, 5.5, c); };

// ---------- A3: a fermenter ----------
const PHASES = { 'waking up': 'They wake up and get ready.', 'doubling again and again': 'They double again and again.', 'the sugar is used up': 'The sugar is gone: growth stops.', 'dying off': 'No food: they slowly die off.', 'nothing grows': 'Too hot or too cold: nothing grows.' };
export const ferment = twoPanels('ferment', {
  chips: p => [[`After ${fmt(p.hours)} h at ${fmt(p.temp)} °C`, `${fmt(p.hours)} h, ${fmt(p.temp)} °C`, C1], [`Bacteria: ${fmt(germs(p), germs(p) < 1 ? 2 : 1)} g/L`, `${fmt(germs(p), germs(p) < 1 ? 2 : 1)} g/L`, C4], [`Sugar left: ${fmt(sugarLeft(p), 1)} g/L`, `sugar ${fmt(sugarLeft(p), 1)} g/L`, C5]],
  a(g, p, t) {
    const X = germs(p), S = sugarLeft(p), q = Math.min(1, X / 10), air = Math.round(p.air); head(g, 'THE FERMENTER');
    rect(g, 96, 56, 196, 206, tone('#dbe9f7', '#24405e'), 20); g.strokeStyle = STEEL; g.lineWidth = 2; g.strokeRect(96, 56, 196, 206);
    rect(g, 110, 46, 168, 204, tone('#fbfdff', '#10202f'), 14); rect(g, 112, 78, 164, 170, tone('#f3ecd2', '#4a4230'), 10); g.globalAlpha = 0.1 + 0.8 * q; rect(g, 112, 78, 164, 170, '#b9a24a', 10); g.globalAlpha = 1; g.strokeStyle = tone('#536b88', '#a9bdd6'); g.lineWidth = 3; g.strokeRect(110, 46, 168, 204);
    line(g, 194, 24, 194, 214, '#60708a', 4); rect(g, 178, 24, 32, 16, '#60708a', 4); const w = 34 * Math.cos(t * 2.4); for (const y of [150, 210]) { line(g, 194 - w, y, 194 + w, y, '#60708a', 5); }
    if (air) { line(g, 60, 240, 150, 240, INDIGO, 3); line(g, 130, 240, 250, 240, INDIGO, 3); for (let i = 0; i < 16; i++) { const u = frac(i * 0.7549 + t * 0.32); circ(g, 130 + frac(i * 0.5698) * 126 + 3 * Math.sin(t * 3 + i), 236 - u * 152, 2 + 2 * u, tone('#ffffff', '#9fc0e0'), '#5f9fd0'); } }
    for (let i = 0; i < Math.round(S * 1.2); i++) { const x = 120 + frac(i * 0.7549 + 0.02 * t) * 146, y = 88 + frac(i * 0.5698) * 140; rect(g, x, y, 5, 5, '#e0913a', 1); }
    const n = Math.round(6 + 70 * Math.min(1, Math.log10(1 + X / 0.01) / 3.2)); for (let i = 0; i < n; i++) { const x = 122 + frac(i * 0.5698 + 0.015 * t) * 142, y = 90 + frac(i * 0.7549 + 0.11) * 144, a = i * 1.7 + t * 0.5; line(g, x - 4 * Math.cos(a), y - 4 * Math.sin(a), x + 4 * Math.cos(a), y + 4 * Math.sin(a), '#2f7d4a', 4); }
    say(g, air ? 'air in' : 'no air', 54, 224, air ? INDIGO : RUST, 'center', 12.5, '900'); say(g, 'stirrer', 218, 30, ink, 'left', 12.5, '900');
    say(g, 'water outside', 302, 92, ink, 'left', 12.5, '850'); say(g, `keeps it at ${fmt(p.temp)} °C`, 302, 110, ink, 'left', 12.5, '850'); rect(g, 306, 146, 9, 9, '#e0913a', 1); say(g, 'sugar', 322, 151, ink, 'left', 12.5, '850'); line(g, 306, 174, 315, 170, '#2f7d4a', 4); say(g, 'bacteria', 322, 173, ink, 'left', 12.5, '850');
    foot(g, PHASES[phase(p)], 220);
  },
  b(g, p) {
    head(g, 'HOW MANY BACTERIA?'); const X = h => 66 + h / 36 * 346, Y = v => 222 - (v + 3) / 5 * 172, L = v => Y(Math.max(-3, Math.log10(Math.max(1e-9, v))));   // each line up is ten times as many
    [[-3, '0.001'], [-2, '0.01'], [-1, '0.1'], [0, '1'], [1, '10'], [2, '100']].forEach(([v, s]) => { line(g, 66, Y(v), 412, Y(v), v === -3 ? '#8a9bb8' : '#dce8f8', v === -3 ? 2 : 1); say(g, s, 59, Y(v), muted, 'right', 11, '750'); });
    for (let h = 0; h <= 36; h += 6) { line(g, X(h), 50, X(h), 222, h ? '#dce8f8' : '#8a9bb8', h ? 1 : 2); say(g, h, X(h), 235, muted, 'center', 11, '750'); } say(g, 'hours', 412, 251, ink, 'right', 12, '800'); say(g, 'bacteria, g/L', 36, 35, ink, 'left', 12, '800');
    curve(g, h => Math.log10(Math.max(1e-3, germs({ ...p, temp: 37, air: 1, sugar: 20 }, h))), X, Y, 0, 36, '#a9b5c9', 1.8); curve(g, h => Math.max(-3, Math.log10(Math.max(1e-3, germs(p, h)))), X, Y, 0, 36, LEAF, 3.8); mark(g, X(p.hours), L(germs(p)), Y(-3));
    say(g, 'each line up: ten times as many', X(36), 58, muted, 'right', 11.5, '850'); foot(g, 'thin line: 37 °C, 20 g of sugar, with air', 220);
  },
  msg: p => phase(p) === 'nothing grows' ? 'The enzymes of these bacteria need warmth, but not too much. Cold stops them, and heat destroys them.' : sugarLeft(p) < 0.5 ? 'One thing runs out first, here the sugar. Then the best temperature is no help.' : 'As long as there is enough of everything, each bacterium becomes two, again and again.'
});

// ---------- A4: a gene is moved into a bacterium ----------
const PAIR = { A: 'T', T: 'A', G: 'C', C: 'G' }, GENE = '#d9773b', RING = '#3f6deb', HUMAN = '#7b8799';
const ends = (g, x, y, word, c, side) => {   // a cut end: one strand sticks out, with its letters
  const k = 13; for (let i = 0; i < 4; i++) { const u = x + side * (i + 0.5) * k; rect(g, u - 5.5, side < 0 ? y - 13 : y + 1, 11, 12, c, 2); say(g, side < 0 ? word[3 - i] : PAIR[word[i]], u, side < 0 ? y - 6.5 : y + 7.5, '#ffffff', 'center', 10.5, '900'); }
};
const strand = (g, x1, x2, y, c) => { rect(g, x1, y - 13, x2 - x1, 12, c, 2); rect(g, x1, y + 1, x2 - x1, 12, c, 2); for (let x = x1 + 8; x < x2 - 4; x += 12) line(g, x, y - 12, x, y + 12, '#ffffff88', 1); };
export const genemove = twoPanels('genemove', {
  chips: p => [[`Gene: ${SCISSORS[Math.round(p.gene)].name}, ring: ${SCISSORS[Math.round(p.ring)].name}`, `${SCISSORS[Math.round(p.gene)].name} / ${SCISSORS[Math.round(p.ring)].name}`, C1], [joined(p) ? 'The gene is in the ring' : 'The gene is not in the ring', joined(p) ? 'gene is in' : 'gene not in', joined(p) ? C4 : C2], [insulin(p) < 0.001 ? `After ${fmt(p.hours)} h: no insulin` : `After ${fmt(p.hours)} h: ${fmt(insulin(p), insulin(p) < 1 ? 3 : 1)} mg of insulin in a litre`, insulin(p) < 0.001 ? 'no insulin' : `${fmt(insulin(p), insulin(p) < 1 ? 3 : 1)} mg/L`, C5]],
  a(g, p, t) {
    const ok = joined(p), same = Math.round(p.gene) === Math.round(p.ring), a = SCISSORS[Math.round(p.gene)].end, b = SCISSORS[Math.round(p.ring)].end; head(g, 'CUT, FIT, GLUE');
    say(g, 'human gene for insulin', 132, 44, GENE, 'center', 12.5, '900'); ends(g, 72, 70, a, GENE, -1); strand(g, 72, 176, 70, GENE); ends(g, 176, 70, a, GENE, 1);
    const cx = 330, cy = 92, R = 42, arc = (A, B, c, w, r = R) => { g.beginPath(); g.lineCap = 'butt'; g.arc(cx, cy, r, A, B); g.strokeStyle = c; g.lineWidth = w; g.stroke(); g.lineCap = 'round'; };
    if (ok) { arc(-0.9 - Math.PI / 2, 0.9 - Math.PI / 2, GENE, 11); arc(0.9 - Math.PI / 2, 1.5 * Math.PI - 0.9, RING, 11); say(g, 'closed', cx, cy - 2, ink, 'center', 12.5, '900'); say(g, 'with the gene', cx, cy + 14, ink, 'center', 11, '850'); }
    else { arc(-0.55 - Math.PI / 2 + 1.1, 1.5 * Math.PI - 0.55, RING, 11); say(g, same ? 'fits, but' : 'ends don’t', cx, cy - 2, RUST, 'center', 12, '900'); say(g, same ? 'no glue' : 'fit', cx, cy + 13, RUST, 'center', 12, '900'); }
    say(g, 'ring of a bacterium', cx, 148, RING, 'center', 12.5, '900');
    say(g, 'gene ends:', 20, 112, ink, 'left', 12.5, '850'); say(g, 'ring needs:', 20, 136, ink, 'left', 12.5, '850'); for (const [w, y, c] of [[a, 112, GENE], [b.split('').map(x => PAIR[x]).join(''), 136, RING]]) w.split('').forEach((s, i) => { rect(g, 104 + i * 22, y - 10, 19, 20, c, 4); say(g, s, 113.5 + i * 22, y + 1, '#ffffff', 'center', 12.5, '900'); });
    say(g, same ? 'they pair' : 'they don’t pair', 200, 124, same ? LEAF : RUST, 'left', 12, '900');
    rect(g, 20, 162, 400, 106, tone('#eef6ea', '#1c3324'), 10); const N = clonesOf(p.hours), n = Math.max(1, Math.min(66, Math.round(N < 16 ? N : 16 + 50 * Math.log10(N / 16) / 4.8)));
    for (let i = 0; i < n; i++) { const x = n === 1 ? 220 : 42 + frac(0.5 + i * 0.7549) * 356, y = n === 1 ? 214 : 182 + frac(0.5 + i * 0.5698) * 68, r = n < 9 ? 1.5 : 1; blob(g, oval(x, y, 15 * r, 8 * r, 20 * Math.sin(i * 3 + t * 0.4), 9), tone('#cfe8c4', '#3f6b48'), '#3f8f5f', 1.6); circ(g, x, y, 4.2 * r, null, RING); g.beginPath(); if (ok) { g.arc(x, y, 4.2 * r, -2.4, -0.7); g.strokeStyle = GENE; g.lineWidth = 2.6; g.stroke(); } if (ok && p.hours > 0) for (const d of [0, 1]) circ(g, x + (d ? 11 : -11) * r, y + 3 * Math.sin(t + i + d), 1.7, '#8a3fb0', null); }
    say(g, `${N < 1000 ? fmt(N) : `${fmt(Math.round(N / 1000))} thousand`} ${N < 1.5 ? 'bacterium with its ring' : 'bacteria, all with the same ring'}`, 220, 284, ink, 'center', 13, '900');
  },
  b(g, p) {
    head(g, 'INSULIN FROM THE BACTERIA'); const [X, Y] = axes(g, [56, 50, 356, 172], [0, 2, 4, 6, 8, 10, 12, 14, 16], [0, 10, 20, 30, 40, 50], 'hours', 'mg in a litre'), Q = { gene: 0, ring: 0, glue: 1 };
    curve(g, h => insulin(Q, h), X, Y, 0, 16, '#a9b5c9', 1.8); curve(g, h => insulin(p, h), X, Y, 0, 16, joined(p) ? '#8a3fb0' : RUST, 3.8); mark(g, X(p.hours), Y(insulin(p)), Y(0)); foot(g, joined(p) ? 'They double every half hour.' : 'They grow, but they can’t make insulin.', 220);
  },
  msg: p => joined(p) ? 'The bacterium reads the human gene as if it were its own, because all living things use the same four letters.' : Math.round(p.gene) !== Math.round(p.ring) ? 'The two cuts have different letters at their ends, so they don’t stick to each other. Use the same scissors twice.' : 'The ends find each other, but they don’t hold. The enzyme ligase has to glue them.'
});

// ---------- T2: seeds in salt water ----------
const SALTS = [0, 0.25, 0.5, 0.75, 1, 1.25];
export const sprout = twoPanels('sprout', {
  chips: p => [[`Salt: ${fmt(p.salt)} g in 100 mL`, `salt ${fmt(p.salt)} g`, C1], [`${sprouted(p)} of ${DISH[Math.round(p.seeds)]} seeds have sprouted`, `${sprouted(p)} of ${DISH[Math.round(p.seeds)]}`, C4], [`Roots: ${fmt(rootMean(p), 1)} mm on average`, `${fmt(rootMean(p), 1)} mm`, C5]],
  a(g, p, t) {
    const R = dish(p), n = Math.min(20, R.length), row = n <= 10 ? n : 10, big = n <= 10 ? 2 : 1; head(g, 'THE DISH AFTER THREE DAYS');
    for (let r = 0; r < Math.ceil(n / row); r++) { const y = 62 + r * 104; rect(g, 20, y - 6, 400, n <= 10 ? 180 : 98, tone('#eaf3fb', '#1c3144'), 8); rect(g, 20, y - 6, 400, 18, tone('#ffffff', '#31485e'), 6);
      for (let i = 0; i < row; i++) { const q = R[r * row + i], x = 20 + (i + 0.5) * 400 / row, L = Math.min(80 * big, q * 1.35 * big), w = 3 * Math.sin(t * 1.1 + i * 1.7 + r); if (q === undefined) continue;
        if (q) { g.beginPath(); g.moveTo(x, y + 8); g.bezierCurveTo(x + 3 + w * 0.4, y + 8 + L * 0.35, x - 4 + w * 0.7, y + 8 + L * 0.7, x + w, y + 8 + L); g.strokeStyle = tone('#c9a468', '#e6cf9c'); g.lineWidth = 3.4; g.stroke(); }
        blob(g, oval(x, y + 2, 8.5 * (n <= 10 ? 1.3 : 1), 7 * (n <= 10 ? 1.3 : 1), 12, 9), q ? '#7fae4a' : '#8a7a4a', q ? '#3f6f24' : '#5a4a2a', 1.6); line(g, x - 2, y - 1, x + 2, y - 1, '#f4f9ea', 1.8); } }
    { const k = 20 * 1.35 * big, v = n <= 10 ? 252 : 262; line(g, 30, v, 30 + k, v, ink, 2); line(g, 30, v - 5, 30, v + 5, ink, 2); line(g, 30 + k, v - 5, 30 + k, v + 5, ink, 2); say(g, '20 mm', 38 + k, v, ink, 'left', 12.5, '850'); }
    foot(g, R.length > 20 ? `20 of the ${R.length} seeds are drawn` : sprouted(p) ? 'No two seeds are quite alike.' : 'Nothing has sprouted.', 220);
  },
  b(g, p) {
    head(g, 'MEAN LENGTH OF THE ROOTS'); const [X, Y] = axes(g, [56, 50, 356, 172], SALTS, [0, 10, 20, 30, 40], 'salt, g in 100 mL', 'mm'), c = v => Math.min(40, v);
    curve(g, x => rootTrue({ ...p, salt: x }), X, Y, 0, 1.25, '#a9b5c9', 2.2); for (const s of SALTS) for (let k = 0; k < 5; k++) if (k !== Math.round(p.turn)) { const v = rootMean({ ...p, salt: s, turn: k }); if (v) circ(g, X(s) + (k - 2) * 2.4, Y(c(v)), 3.2, null, '#8795ab'); }
    for (const s of SALTS) { const v = rootMean({ ...p, salt: s }); if (v) circ(g, X(s), Y(c(v)), 5, LEAF, '#fff'); } const v = rootMean(p); line(g, X(p.salt), Y(0), X(p.salt), Y(c(v)), RUST, 1.4, [4, 4]); circ(g, X(p.salt), Y(c(v)), 7.5, null, RUST);
    say(g, `green: try ${Math.round(p.turn) + 1}, small dots: the other tries`, 408, 62, muted, 'right', 11.5, '850'); foot(g, p.seeds < 1.5 ? 'Few seeds: each try gives another answer.' : p.seeds > 2.5 ? 'Many seeds: the tries agree.' : 'The tries lie closer together.', 220);
  },
  msg: p => p.seeds < 1.5 ? 'With so few seeds one lazy or one strong seed changes the average. Take more of them.' : p.temp > 36 || p.temp < 14 ? 'Temperature matters as well. So it has to be the same for all dishes when you test the salt.' : 'Salt outside holds the water back. The more salt, the harder it is for the seed to drink.'
});
