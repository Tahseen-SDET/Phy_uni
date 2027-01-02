// Biology, the optional lessons on seeds, breath and food: a seed that sprouts (X1), sugar with and without oxygen (X2), tests for food (X4), a plate (X5).
// The numbers are those of src/app/engine/bio8.js.
import { twoPanels, axes, curve, fmt } from './frame.js';
import { say, tone, thermo, C1, C2, C3, C4, C5, ORANGE } from './kit.js';
import { SEEDS2, growDays, storeLeft, plantMass, dryMass, rootLong, sproutStage, FULL, burnt, unburnt, energy, co2, lactic, alcohol, FOODS, TESTS, vitC, dropsC, amountOf, shows, found, share, ironEaten, ironShare, ironIn, IRON } from '../app/engine/bio8.js';
import { blob, oval, mito } from './bio.js';

const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900'), foot = (g, s, x = 220) => say(g, s, x, 284, ink, 'center', 13, '900'), frac = v => v - Math.floor(v);
const LEAF = '#0b6b52', RUST = '#b23a4c', INDIGO = '#2b5fc0', STEM = '#5f9a45', ROOT = '#c9a468';
const mark = (g, x, y, y0, c = RUST) => { line(g, x, y0, x, y, c, 1.5, [4, 4]); circ(g, x, y, 8, '#fff'); circ(g, x, y, 5.5, c); };
const bend = (g, P, c, w) => { blob(g, P, null, c, w, true); };

// ---------- X1: a seed that sprouts ----------
export const germinate = twoPanels('germinate', {
  chips: p => [[`Day ${fmt(p.days)} at ${fmt(p.temp)} °C`, `day ${fmt(p.days)}, ${fmt(p.temp)} °C`, C1], [`Food store: ${fmt(storeLeft(p), 0)} mg`, `store ${fmt(storeLeft(p), 0)} mg`, C5], [`All together, dry: ${fmt(dryMass(p), 0)} mg`, `dry ${fmt(dryMass(p), 0)} mg`, C4]],
  a(g, p, t) {
    const b = Math.round(p.kind) === 0, u = growDays(p), G = 150, x = 210, w = Math.round(p.water), full = storeLeft(p) / SEEDS2[b ? 0 : 1].store, sway = Math.sin(t * 0.9); head(g, `${b ? 'A BEAN' : 'A GRAIN OF MAIZE'}, CUT FROM THE SIDE`);
    rect(g, 20, G, 400, 120, tone(w ? '#b98d5e' : '#d9b98f', w ? '#5f4429' : '#7d6443'), 4); if (w === 2) { rect(g, 20, G - 22, 400, 24, tone('#9fd0ee', '#2c5f82'), 2); } for (let i = 0; i < 34; i++) circ(g, 28 + frac(i * 0.7549) * 384, G + 8 + frac(i * 0.5698) * 106, 1.6, '#8a5f34', null);
    const r = Math.min(92, rootLong(p) * 0.72), y0 = G + 18; if (r > 1) { bend(g, [[x, y0], [x + 3, y0 + r * 0.4], [x - 3, y0 + r * 0.75], [x + 1, y0 + r]], ROOT, 5); for (let k = 1; k < r / 16; k++) for (const s of [-1, 1]) { const y = y0 + k * 15, L = Math.min(34, (r - k * 15) * 0.55); if (L > 4) bend(g, [[x, y], [x + s * L * 0.5, y + 5], [x + s * L, y + 12]], ROOT, 2); } }
    if (b) {
      const h = Math.max(0, Math.min(88, (u - 3) * 19)), up = G + 14 - h, hook = u > 3 && u < 5, k = 0.5 + 0.5 * full;
      if (h > 0) bend(g, hook ? [[x, y0], [x - 1, up + 8], [x + 9, up - 9], [x + 20, up + 2]] : [[x, y0], [x + 2, (y0 + up) / 2], [x + sway, up]], STEM, 6);
      const cx = hook ? x + 24 : x, cy = h > 0 ? up + (hook ? 10 : 4) : y0 - 2, open = Math.max(0, Math.min(1, (u - 5) / 2)); for (const s of [-1, 1]) blob(g, oval(cx + s * (5 + 13 * open), cy + 2 * open, 15 * k, 9 * k, s * (62 - 58 * open) , 9), u > 6 ? '#b8cf86' : '#f0dfb4', u > 6 ? '#5f8f3a' : '#a8803f', 2);
      if (u > 6) { const q = Math.min(1, (u - 6) / 3); bend(g, [[x + sway, up], [x + sway, up - 16 * q]], STEM, 4); for (const s of [-1, 1]) blob(g, [[x + sway, up - 15 * q], [x + s * 18 * q, up - 30 * q], [x + s * 40 * q, up - 22 * q], [x + s * 22 * q, up - 9 * q]], '#7fc06a', '#3f7f32', 1.8); }
    } else {
      const k = 0.55 + 0.45 * full; blob(g, [[x - 20, y0 - 8], [x - 8, y0 - 16], [x + 8, y0 - 14], [x + 16 * k, y0 - 2], [x + 6, y0 + 9], [x - 12, y0 + 7]], '#f3cf62', '#a8801a', 2); blob(g, oval(x + 4, y0 - 2, 5, 8, 0, 8), '#fff6d8', '#a8801a', 1.4);
      const h = Math.max(0, Math.min(92, (u - 2.4) * 18)); if (h > 0) { bend(g, [[x + 4, y0 - 6], [x + 3, y0 - 6 - h * 0.5], [x + 3, y0 - 6 - h]], '#8fbf6a', 7); if (u > 4) { const q = Math.min(1, (u - 4) / 4), y = y0 - 6 - h; for (const s of [-1, 1]) blob(g, [[x + 3, y + 12], [x + 3 + s * 22 * q, y - 18 * q], [x + 3 + s * 56 * q, y - 20 * q + 3 * sway], [x + 3 + s * 30 * q, y - 4 * q]], '#7fc06a', '#3f7f32', 1.8); } }
    }
    say(g, w === 0 ? 'dry soil' : w === 1 ? 'damp soil' : 'under water', 32, G + 108, '#ffffff', 'left', 12.5, '900'); foot(g, sproutStage(p));
  },
  b(g, p) {
    head(g, 'HOW HEAVY, WITHOUT ITS WATER?'); const [X, Y] = axes(g, [60, 50, 352, 172], [0, 2, 4, 6, 8, 10, 12, 14], [0, 100, 200, 300, 400], 'days', 'mg'), c = v => Math.min(400, v);
    curve(g, d => storeLeft(p, d), X, Y, 0, 14, '#c9862a', 2.6); curve(g, d => c(plantMass(p, d)), X, Y, 0, 14, STEM, 2.6); curve(g, d => c(dryMass(p, d)), X, Y, 0, 14, INDIGO, 3.8); mark(g, X(p.days), Y(c(dryMass(p))), Y(0));
    say(g, 'blue: all together', X(7.5), 66, INDIGO, 'center', 12, '900'); say(g, 'food store', 66, Y(Math.min(330, storeLeft(p, 1.5))) + 22, '#a8651a', 'left', 12, '900'); say(g, 'young plant', 408, growDays(p, 11) ? Math.min(206, Y(c(plantMass(p, 11))) + 30) : Y(40) - 12, LEAF, 'right', 12, '900'); foot(g, growDays(p) ? 'It gets lighter until its leaves are green.' : 'Nothing is used up, nothing grows.');
  },
  msg: p => !growDays(p, 1) ? 'A seed needs water, air and warmth. If one of them is missing, it doesn’t sprout. It doesn’t need soil or light.' : growDays(p) < SEEDS2[Math.round(p.kind)].green ? 'The young plant lives on the food that its mother has packed in. A part of it is used up for energy and breathed out.' : 'From now on the green leaves make more food than the plant uses, and it gets heavier.'
});

// ---------- X2: sugar with and without oxygen ----------
export const breath = twoPanels('breath', {
  chips: p => [[`${fmt(p.sugar)} g of sugar, ${fmt(p.oxygen)} L of oxygen`, `${fmt(p.sugar)} g, ${fmt(p.oxygen)} L`, C1], [`Energy: ${fmt(energy(p), 0)} kJ`, `${fmt(energy(p), 0)} kJ`, C5], [Math.round(p.cells) ? `Alcohol: ${fmt(alcohol(p), 1)} g` : `Lactic acid: ${fmt(lactic(p), 1)} g`, Math.round(p.cells) ? `alcohol ${fmt(alcohol(p), 1)} g` : `lactic acid ${fmt(lactic(p), 1)} g`, unburnt(p) ? C2 : C4]],
  a(g, p, t) {
    const y = Math.round(p.cells), B = burnt(p), R = unburnt(p), on = B / p.sugar; head(g, y ? 'INSIDE A YEAST CELL' : 'INSIDE A MUSCLE CELL');
    blob(g, y ? oval(222, 138, 116, 84, 0, 14, 0.03, 2) : [[92, 96], [112, 64], [222, 58], [336, 64], [352, 96], [352, 180], [336, 212], [222, 218], [112, 212], [92, 180]], tone(y ? '#f9efd2' : '#fbe3de', y ? '#4f4327' : '#4f2a28'), y ? '#a8803f' : '#b8605a', 3);
    for (let i = 0; i < 4; i++) mito(g, [150, 222, 292, 222][i], [170, 186, 170, 96][i], [20, -4, -24, 6][i], 1.25, on);
    const flow = (x1, y1, x2, y2, n, c, r, v) => { for (let i = 0; i < n; i++) { const u = frac(i / n + t * v); circ(g, x1 + (x2 - x1) * u, y1 + (y2 - y1) * u + 3 * Math.sin(i * 2 + t * 2), r, c, '#ffffff'); } };
    for (let i = 0; i < Math.round(p.sugar / 2); i++) { const u = frac(i / 5 + t * 0.12), x = 26 + u * 90, y1 = 92 + i * 3; g.beginPath(); for (let k = 0; k < 6; k++) g.lineTo(x + 8 * Math.cos(k * Math.PI / 3), y1 + 8 * Math.sin(k * Math.PI / 3)); g.closePath(); g.fillStyle = '#e0913a'; g.fill(); g.strokeStyle = '#8a4a1a'; g.lineWidth = 1.4; g.stroke(); }
    say(g, 'sugar', 46, 70, ORANGE, 'center', 12.5, '900'); if (p.oxygen) flow(26, 178, 118, 168, Math.ceil(Math.min(p.oxygen, 8) * 0.8), '#3f6deb', 4.5, 0.16); say(g, p.oxygen ? 'oxygen' : 'no oxygen', 48, 204, p.oxygen ? INDIGO : RUST, 'center', 12.5, '900');
    if (co2(p)) flow(330, 100, 416, 88, Math.ceil(co2(p) * 0.85), '#8795ab', 4.5, 0.16); if (B) flow(330, 124, 416, 124, Math.ceil(B * 0.6), '#5fa8d8', 3.6, 0.16); if (R) flow(330, 176, 416, 186, Math.ceil(R * 0.8), y ? '#8a5fb0' : '#c0455a', 4.5, 0.13);
    say(g, `${fmt(co2(p), 1)} L CO₂`, 434, 68, ink, 'right', 12.5, '900'); if (B) say(g, 'and water', 434, 144, INDIGO, 'right', 12.5, '900'); if (R) say(g, y ? 'alcohol' : 'lactic acid', 434, 208, y ? '#7a4fa8' : RUST, 'right', 12.5, '900');
    rect(g, 60, 232, 320, 18, tone('#e6edf8', '#22344f'), 6); rect(g, 60, 232, Math.max(4, 320 * energy(p) / 160), 18, '#f2b90d', 6); say(g, `energy: ${fmt(energy(p), 0)} of ${fmt(FULL * p.sugar)} kJ that are in the sugar`, 220, 263, ink, 'center', 12.5, '900'); foot(g, R < 1e-9 ? 'All of the sugar is burned to the end.' : B < 1e-9 ? 'The sugar is only split, not burned.' : 'A part is burned, and the rest only split.');
  },
  b(g, p) {
    head(g, 'ENERGY FROM THE SUGAR'); const [X, Y] = axes(g, [60, 50, 352, 172], [0, 2, 4, 6, 8, 10], [0, 40, 80, 120, 160], 'oxygen, litres', 'kJ'), q = o => energy({ ...p, oxygen: o });
    curve(g, o => energy({ ...p, sugar: 10, oxygen: o }), X, Y, 0, 10, '#a9b5c9', 1.8); curve(g, q, X, Y, 0, 10, '#c98a00', 3.8); mark(g, X(p.oxygen), Y(q(p.oxygen)), Y(0)); say(g, 'thin: 10 g of sugar', 68, 62, muted, 'left', 11.5, '850'); foot(g, `1 g of sugar needs 0.8 L of oxygen and gives 16 kJ.`);
  },
  msg: p => unburnt(p) < 1e-9 ? 'With enough oxygen the sugar becomes carbon dioxide and water, and all of its energy is set free.' : Math.round(p.cells) ? 'Without oxygen yeast lives on a small part of the energy. The rest stays in the alcohol, which is why alcohol burns.' : 'Without oxygen a muscle gets only a twentieth of the energy. The rest stays in the lactic acid until oxygen comes again.'
});

// ---------- X4: tests for food ----------
const tube = (g, x, y, h, c, top) => { rect(g, x - 17, y, 34, h, tone('#ffffff', '#16283c'), 15); rect(g, x - 15, y + h * 0.36, 30, h * 0.64 - 2, c, 14); if (top) rect(g, x - 15, y + h * 0.36, 30, h * 0.16, top, 4); g.strokeStyle = '#6f87a5'; g.lineWidth = 2.6; g.beginPath(); g.moveTo(x - 17, y); g.lineTo(x - 17, y + h - 17); g.arc(x, y + h - 17, 17, Math.PI, 0, true); g.lineTo(x + 17, y); g.stroke(); line(g, x - 21, y, x + 21, y, '#6f87a5', 3); };
const keep = c => tone(c, c);   // the same colour at night
const wet = c => tone(c, { '#e6f1f8': '#35506b', '#f6f3e4': '#4d5d68' }[c] || c);   // a clear liquid lets the dark through
const BEFORE = ['#b9772a', '#3f8fdc', '#6fa9e6', '#e6f1f8', '#3552b8'];
export const foodtest = twoPanels('foodtest', {
  chips: p => { const T = TESTS[Math.round(p.test)], F = FOODS[Math.round(p.food)]; return [[F.name.replace(/^./, c => c.toUpperCase()), F.name, C1], [`${T.name}: finds ${T.finds}`, T.name, C3], [`It ${shows(p)[0].replace(/^(blue-black|green|yellow|brick|pale|violet|milky|the)/, m => m === 'the' ? 'turns clear: the' : `turns ${m}`)}`, shows(p)[0], found(p) ? C4 : C2]]; },
  a(g, p, t) {
    const T = Math.round(p.test), F = FOODS[Math.round(p.food)], s = shows(p), hot = T === 1, k = Math.min(1, t / 2.5); head(g, 'BEFORE AND AFTER');
    blob(g, oval(76, 214, 48, 11, 0, 14), tone('#eef3fa', '#2c4560'), '#8fa3bd', 2); blob(g, oval(76, 203, 34, 15, 0, 11, 0.08, 3), keep(F.tint), '#8a7a5a', 2); say(g, F.name, 76, 244, ink, 'center', 12.5, '900');
    tube(g, 190, 70, 130, wet(BEFORE[T])); say(g, 'before', 190, 226, muted, 'center', 12.5, '900'); tube(g, 330, 70, 130, wet(k < 1 ? BEFORE[T] : s[1])); if (k >= 1 && T === 3 && found(p)) for (let i = 0; i < 9; i++) circ(g, 318 + frac(i * 0.7549) * 24, 124 + frac(i * 0.5698) * 62, 2.4, keep('#cfd8e2'), null);
    say(g, 'with the food', 330, 226, muted, 'center', 12.5, '900'); line(g, 222, 132, 290, 132, ink, 2.4); line(g, 281, 126, 290, 132, ink, 2.4); line(g, 281, 138, 290, 132, ink, 2.4);
    if (hot) { rect(g, 296, 150, 68, 54, tone('#9fd0ee66', '#3f7fa866'), 4); for (let i = 0; i < 4; i++) { const u = frac(t * 0.6 + i * 0.27); circ(g, 304 + i * 17, 198 - u * 40, 2.6, '#ffffff', '#5f9fd0'); } say(g, 'in hot water, 5 minutes', 330, 48, RUST, 'center', 12, '900'); } if (T === 4) { const u = frac(t * 0.9); circ(g, 330, 62 + u * 40, 4, keep(F.tint), '#8a7a5a'); say(g, dropsC(p) ? `${fmt(dropsC(p), 1)} drops` : 'no vitamin C', 330, 48, ink, 'center', 12.5, '900'); }
    foot(g, k < 1 ? 'wait for it …' : found(p) ? `${s[0]}: there is ${TESTS[T].finds} in it` : `${s[0]}: no ${TESTS[T].finds}`);
  },
  b(g, p) {
    const T = Math.round(p.test), F = FOODS[Math.round(p.food)];
    if (T === 4) { head(g, 'HOW MANY DROPS UNTIL THE BLUE GOES?'); const [X, Y] = axes(g, [60, 50, 352, 172], [0, 10, 20, 30, 40, 50, 60], [0, 25, 50, 75, 100], 'minutes of boiling', 'drops'), c = v => Math.min(100, v); if (dropsC(p)) { curve(g, m => c(dropsC(p, m)), X, Y, 0, 60, INDIGO, 3.8); mark(g, X(p.boil), Y(c(dropsC(p))), Y(0)); foot(g, `vitamin C left: ${fmt(vitC(p), 0)} mg in 100 g`); } else { say(g, 'However much you add, the blue stays.', 236, 136, RUST, 'center', 13, '900'); foot(g, `There is no vitamin C in ${F.name}.`); } return; }
    head(g, `WHAT IS IN 100 g OF ${F.name.toUpperCase()}?`); const rows = [['starch', F.c[0], '#3f4a9a', 0], ['glucose and its like', F.c[1], '#c9602a', 1], ['table sugar', F.c[2], '#b79a6a', -1], ['protein', F.c[3], '#7a4fc0', 2], ['fat', F.c[4], '#d9a516', 3]];
    rows.forEach(([n, v, c, k], i) => { const y = 44 + i * 45, L = Math.min(250, v * 5.1); if (k === T) { rect(g, 14, y - 8, 412, 42, tone('#eaf1ff', '#22375a'), 8); } say(g, n, 24, y, ink, 'left', 12.5, k === T ? '900' : '750'); rect(g, 24, y + 10, 250, 14, tone('#e6edf8', '#22344f'), 5); if (L > 0.5) rect(g, 24, y + 10, Math.max(L, 4), 14, c, 5); say(g, v ? `${fmt(v)} g` : 'none', 286, y + 18, ink, 'left', 12.5, '900'); }); foot(g, 'The rest is mostly water, and some fibre.');
  },
  msg: p => found(p) ? 'A test colour shows that a substance is there. How strong the colour is tells you roughly how much.' : Math.round(p.food) === 7 && Math.round(p.test) === 1 ? 'Table sugar doesn’t turn Benedict’s solution red, although it is sweet. So a test that stays blue doesn’t mean “no sugar”.' : 'No change is a result too. Always run the same test with plain water, to know what “no” looks like.'
});

// ---------- X5: a plate for one day ----------
const bowl = (g, x, y, r, fill) => { blob(g, oval(x, y, r, r * 0.82, 0, 14), tone('#dfe6ee', '#5b6f8a'), '#8795ab', 2); blob(g, oval(x, y, r * 0.78, r * 0.62, 0, 12), fill, null); };
export const plate = twoPanels('plate', {
  chips: p => [[`Iron eaten: ${fmt(ironEaten(p), 1)} mg`, `iron ${fmt(ironEaten(p), 1)} mg`, C1], [`${fmt(ironShare(p), 0)}% of it gets into the blood`, `${fmt(ironShare(p), 0)}% gets in`, C5], [`That is ${fmt(ironIn(p), 2)} mg`, `${fmt(ironIn(p), 2)} mg`, ironIn(p) >= 1 ? C4 : C2]],
  a(g, p) {
    head(g, 'ON THE PLATES OF ONE DAY'); blob(g, oval(206, 158, 172, 108, 0, 18), tone('#f1f5fa', '#33475f'), '#8795ab', 3); blob(g, oval(206, 158, 156, 95, 0, 18), tone('#fbfdff', '#263a52'), '#c3d0e0', 1.5);
    blob(g, oval(146, 178, 44, 22, 0, 12, 0.06, 2), keep('#fbf7ea'), '#c9bd98', 2); for (let i = 0; i < 16; i++) { const a = i * 2.4; line(g, 146 + (i * 7 % 60) - 30, 170 + (i * 5) % 18, 149 + (i * 7 % 60) - 30, 168 + (i * 5) % 18, keep('#d9cfa8'), 2); } blob(g, oval(228, 196, 42, 24, -6, 14), keep('#e9d3a8'), '#a8834a', 2); blob(g, oval(224, 192, 5, 3, 0, 7), '#b98a4a', null); blob(g, oval(242, 200, 6, 3, 0, 7), '#b98a4a', null);
    for (let i = 0; i < p.dal; i++) bowl(g, 88 + i * 52, 116 - (i % 2) * 16, 23, '#e0b83a'); for (let i = 0; i < p.greens; i++) { bowl(g, 262 + i * 42, 104 + i * 28, 23, '#4f8f3a'); blob(g, oval(258 + i * 42, 102 + i * 28, 7, 3, 30, 7), '#7fc06a', null); }
    for (let i = 0; i < p.milk; i++) { const x = 392, y = 236 - i * 58; g.beginPath(); g.moveTo(x - 15, y - 46); g.lineTo(x - 11, y); g.lineTo(x + 11, y); g.lineTo(x + 15, y - 46); g.closePath(); g.fillStyle = tone('#eef5fb', '#2c4560'); g.fill(); rect(g, x - 11, y - 34, 22, 32, keep('#fbfaf5'), 2); g.strokeStyle = '#6f9fc2'; g.lineWidth = 2; g.stroke(); }
    for (let i = 0; i < p.fruit; i++) { blob(g, oval(286 + i * 24, 212 - i * 15, 13, 12, 0, 10), '#f2a93a', '#b9741a', 1.8); line(g, 286 + i * 24, 200 - i * 15, 290 + i * 24, 195 - i * 15, '#5f8f3a', 2.6); }
    if (Math.round(p.tea)) { rect(g, 24, 218, 34, 30, '#b8743a', 6); g.strokeStyle = '#7a4a22'; g.lineWidth = 2; g.strokeRect(24, 218, 34, 30); g.beginPath(); g.arc(61, 232, 9, -1.4, 1.4); g.stroke(); say(g, 'tea', 41, 260, ink, 'center', 12.5, '900'); } foot(g, 'rice and roti as much as you are hungry for');
  },
  b(g, p) {
    head(g, 'IS THERE ENOUGH FOR A GROWING BODY?'); const rows = [['protein', share('protein', p), 'builds muscle and blood'], ['calcium', share('calcium', p), 'bones and teeth'], ['vitamin A', share('vitA', p), 'eyes and skin'], ['vitamin C', share('vitC', p), 'skin and gums'], ['fibre', share('fibre', p), 'keeps the gut moving'], ['iron in the blood', Math.min(1, ironIn(p) / IRON), 'carries oxygen']];
    rows.forEach(([n, v, w], i) => { const y = 38 + i * 38; say(g, n, 20, y, ink, 'left', 12.5, '900'); say(g, w, 424, y, muted, 'right', 11.5, '800'); rect(g, 20, y + 9, 330, 13, tone('#e6edf8', '#22344f'), 5); rect(g, 20, y + 9, Math.max(4, 330 * v), 13, v > 0.95 ? '#2f8f5a' : v > 0.55 ? '#d9a516' : '#c9602a', 5); say(g, v > 0.95 ? 'enough' : v > 0.55 ? 'not quite' : 'too little', 424, y + 17, v > 0.95 ? LEAF : v > 0.55 ? '#8a6508' : RUST, 'right', 12, '900'); }); foot(g, 'Rough values for somebody of fourteen.');
  },
  msg: p => Math.round(p.tea) ? 'Tea and coffee hold iron back. Drink them an hour before or after the meal, and not with it.' : p.fruit ? 'Vitamin C from fruit opens the door for the iron in dal and greens: two or three times as much gets in.' : p.dal + p.greens + p.milk === 0 ? 'Rice and roti give energy, but they can’t do everything. A growing body needs things to build with.' : 'No single food has everything. Different colours on the plate help each other.'
});
