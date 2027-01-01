// Biology, the trial lessons (C2, C3, C10): a protein on its way out of a cell, a cell in salt water, and pollen on its way to
// the next flower. The numbers are those of src/app/engine/bio1.js, the drawings those of bio.js.
import { twoPanels, axes, ticks, curve, fmt } from './frame.js';
import { say, tone, C1, C2, C3, C4, C5, BLUE, ORANGE, PURPLE, SLATE, TEAL } from './kit.js';
import { whereAt, leftCell, offName, EVEN, isPotato, bursts, change, waterWay, finalG, byBee, BEE, windGrains, onStigma, neededM } from '../app/engine/bio1.js';
import { blob, oval, nucleus, mito, chloro, golgi, er, flower, bee, ACYT, ACYTE, CYT, CYTE, WALL, WALLF, VAC, VACE, ERC, GOL, VES, VESE } from './bio.js';

const frac = v => v - Math.floor(v), rnd = (i, k) => frac(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453), head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900');
const GREEN = '#0b6b52', RUST = '#b23a4c', clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), pct = v => `${fmt(Math.round(v))}%`;
const signed = (v, d = 0) => `${v > 0.05 ? '+' : ''}${fmt(v, d)}`.replace(/^-/, '−');
const tip = (g, x1, y1, x2, y2, c, w = 4) => { const a = Math.atan2(y2 - y1, x2 - x1), s = 8 + w * 1.5; line(g, x1, y1, x2 - s * 0.7 * Math.cos(a), y2 - s * 0.7 * Math.sin(a), c, w); g.beginPath(); g.moveTo(x2, y2); g.lineTo(x2 - s * Math.cos(a - 0.45), y2 - s * Math.sin(a - 0.45)); g.lineTo(x2 - s * Math.cos(a + 0.45), y2 - s * Math.sin(a + 0.45)); g.closePath(); g.fillStyle = c; g.fill(); };

// ---------- C2: a protein's way out ----------
const PLACES = [['rough ER', ERC], ['Golgi body', GOL], ['vesicles', PURPLE], ['outside', GREEN]], DOT = '#e0395f';
const HOME = [(i, t) => [118 + 62 * rnd(i, 1) + 3 * Math.sin(t * 1.3 + i), 122 + 96 * rnd(i, 2) + 3 * Math.cos(t * 1.1 + i)], (i, t) => [218 + 50 * rnd(i, 1) + 2 * Math.sin(t * 1.6 + i), 136 + 56 * rnd(i, 2)], null, (i, t) => [396 + 32 * rnd(i, 1) + 4 * Math.sin(t + i), 62 + 176 * rnd(i, 2) + 5 * Math.cos(t * 0.9 + i)]];
export const cell = twoPanels('cell', {
  chips: p => [[`${fmt(p.t)} minutes after it was made`, `${fmt(p.t)} min`, C1], [`Mitochondria: ${fmt(p.energy)}% at work`, `energy ${fmt(p.energy)}%`, p.energy < 50 ? C2 : C4], [offName(p) === 'nothing' ? 'Every part works' : `Switched off: ${offName(p)}`, offName(p) === 'nothing' ? 'all parts work' : `off: ${offName(p)}`, offName(p) === 'nothing' ? C3 : C2]],
  a(g, p, t) {
    head(g, 'INSIDE A GLAND CELL'); const W = whereAt(p), N = 40, O = offName(p), e = p.energy / 100;
    blob(g, [[20, 150], [40, 70], [120, 42], [230, 36], [330, 48], [374, 100], [380, 160], [366, 226], [310, 264], [200, 272], [90, 262], [34, 220]], ACYT, ACYTE, 4); say(g, 'outside', 412, 40, GREEN, 'center', 13, '900');
    nucleus(g, 74, 160, 40, O === 'the nucleus'); er(g, 124, 172, 90, 2.6, 4, O !== 'the ribosomes');
    golgi(g, 242, 166, -90, 2.2, O === 'the Golgi body'); for (const [x, y, r] of [[120, 74, 14], [206, 66, -10], [196, 246, 8], [292, 246, -12], [86, 232, 30]]) mito(g, x, y, r + (e > 0 ? 3 * Math.sin(t * 2 * e + x) : 0), 0.95, e);
    const edges = [0, 1, 2, 3].map(i => W.slice(i).reduce((a, b) => a + b, 0) / 100 * N), total = Math.round(W.reduce((a, b) => a + b, 0) / 100 * N);
    const place = i => i < edges[3] ? 3 : i < edges[2] ? 2 : i < edges[1] ? 1 : 0, ves = [];   // the first ones to start are the first ones out
    for (let i = 0; i < total; i++) { const k = place(i); if (k === 2) { ves.push(i); continue; } circ(g, ...HOME[k](i, t), 4.2, DOT, tone('#ffffff', '#14233f')); }
    for (let v = 0; v * 4 < ves.length; v++) { const u = frac(0.16 * v + t * 0.05 * e), x = 296 + 66 * u, y = 92 + ((v * 53) % 140) + 3 * Math.sin(t + v); circ(g, x, y, 12, VES, VESE); ves.slice(v * 4, v * 4 + 4).forEach((_, j) => circ(g, x + [-4, 4, -4, 4][j], y + [-4, -4, 4, 4][j], 3.4, DOT)); }
    say(g, 'nucleus', 74, 212, ink, 'center', 12.5, '850'); say(g, 'rough ER', 146, 96, ink, 'center', 12.5, '850'); say(g, 'Golgi body', 244, 116, ink, 'center', 12.5, '850'); say(g, 'vesicles', 326, 72, ink, 'center', 12.5, '850');
    const now = O === 'the ribosomes' ? 'no ribosomes: no protein is made' : O === 'the Golgi body' ? 'nothing leaves the ER' : p.energy < 5 ? 'no energy: everything stands still' : `each red dot: ${fmt(100 / N)}% of the protein`; rect(g, 80, 274, 280, 21, tone('#ffffffe0', '#0f1b33e0'), 6); say(g, now, 220, 285, O === 'nothing' && p.energy >= 5 ? muted : RUST, 'center', 13, '850');
  },
  b(g, p) {
    head(g, 'WHERE THE PROTEIN IS'); const B = [56, 62, 362, 170], [X, Y] = axes(g, B, [0, 20, 40, 60, 80, 100, 120], [0, 25, 50, 75, 100], 'minutes since it was made', '% of the protein'), W = whereAt(p), none = W.every(v => v === 0);
    if (!none) PLACES.forEach(([, c], i) => curve(g, t => whereAt(p, t)[i], X, Y, 0, 120, c, 3.6));
    line(g, X(p.t), B[1], X(p.t), B[1] + B[3], ink, 2, [5, 5]); if (!none) PLACES.forEach(([, c], i) => { circ(g, X(p.t), Y(W[i]), 7, '#fff'); circ(g, X(p.t), Y(W[i]), 5, c); });
    PLACES.forEach(([n, c], i) => { const x = [8, 114, 232, 336][i]; circ(g, x + 6, 281, 5.5, c); say(g, `${n} ${pct(W[i])}`, x + 15, 281, ink, 'left', 12, '850'); });
  },
  msg: p => offName(p) === 'the nucleus' ? 'The nucleus holds the plans. The cell has copies of them that last for hours, so at first nothing seems to change.' : 'Made on the rough ER, finished and sorted in the Golgi body, packed into vesicles, sent out. Every step needs energy.'
});

// ---------- C3: a cell in salt water ----------
const drop = (g, x, y) => { circ(g, x, y, 4, '#3f8fdc', '#ffffff'); }, grain = (g, x, y) => { rect(g, x - 3.2, y - 3.2, 6.4, 6.4, tone('#7d8797', '#c6d2e6'), 1.5); };
export const osmosis = twoPanels('osmosis', {
  chips: p => [[`${fmt(p.salt)} g of salt in 100 mL outside`, `${fmt(p.salt)}% salt outside`, C1], [isPotato(p) ? 'A potato cell, with a wall' : 'A red blood cell, no wall', isPotato(p) ? 'potato cell' : 'red blood cell', C5], [p.boiled ? 'Boiled first: no membrane left' : bursts(p) ? 'It bursts' : `${isPotato(p) ? 'Mass' : 'Volume'}: ${signed(change(p))}%`, p.boiled ? 'boiled' : bursts(p) ? 'bursts' : `${signed(change(p))}%`, bursts(p) || change(p) < -1 ? C2 : C4]],
  a(g, p, t) {
    head(g, isPotato(p) ? 'A POTATO CELL AFTER AN HOUR' : 'A RED BLOOD CELL AFTER A MINUTE'); const c = change(p), way = waterWay(p), boiled = Math.round(p.boiled), full = clamp(1 + c / 100 * (isPotato(p) ? 1.25 : 1), 0.5, 1.6);
    rect(g, 14, 32, 412, 232, '#dcecf9', 10); const n = Math.round(p.salt * 11); let box;
    if (isPotato(p)) {
      box = [104, 66, 232, 164]; blob(g, [[104, 76], [112, 67], [220, c > 1 ? 61 : 66], [328, 67], [336, 76], [c > 1 ? 342 : 336, 148], [336, 220], [328, 229], [220, c > 1 ? 235 : 230], [112, 229], [104, 220], [c > 1 ? 98 : 104, 148]], WALLF, WALL, 7);
      const s = Math.sqrt(full), hw = Math.min(110, 110 * s * (c < 0 ? 0.97 : 1)), hh = Math.min(76, 76 * s * (c < 0 ? 0.97 : 1)), x = 220, y = 148; blob(g, c < -6 ? oval(x, y, hw, hh, 0, 12, 0.05, 4) : [[x - hw + 8, y - hh], [x, y - hh], [x + hw - 8, y - hh], [x + hw, y - hh + 8], [x + hw, y], [x + hw, y + hh - 8], [x + hw - 8, y + hh], [x, y + hh], [x - hw + 8, y + hh], [x - hw, y + hh - 8], [x - hw, y], [x - hw, y - hh + 8]], CYT, boiled ? null : CYTE, 3);
      blob(g, oval(x + 8, y, 66 * s, 46 * s, 0, 12, 0.04, 2), VAC, boiled ? null : VACE, 2); nucleus(g, x - hw + 24, y - 20, 15); box = [x - hw, y - hh, 2 * hw, 2 * hh];
      if (boiled) for (let i = 0; i < 16; i++) { const a = i / 16 * 2 * Math.PI; line(g, x + hw * 0.96 * Math.cos(a), y + hh * 0.96 * Math.sin(a), x + hw * 0.96 * Math.cos(a + 0.2), y + hh * 0.96 * Math.sin(a + 0.2), CYTE, 2.5); }
       if (!boiled) say(g, 'vacuole', 228, 148, ink, 'center', 13, '850'); else say(g, 'membrane in pieces', 228, 148, RUST, 'center', 13, '900');
    } else {
      const r = 58 * Math.cbrt(full), x = 220, y = 146;
      if (bursts(p)) { for (let i = 0; i < 9; i++) { const a = i / 9 * 2 * Math.PI + 0.2; blob(g, [[x + 66 * Math.cos(a), y + 66 * Math.sin(a)], [x + 74 * Math.cos(a + 0.2), y + 74 * Math.sin(a + 0.2)], [x + 68 * Math.cos(a + 0.42), y + 68 * Math.sin(a + 0.42)]], null, '#c93c4c', 4, true); } for (let i = 0; i < 46; i++) { const a = 6.28 * rnd(i, 1), d = (20 + 120 * rnd(i, 2)) * (0.8 + 0.2 * Math.sin(t + i)); circ(g, x + d * Math.cos(a), clamp(y + d * 0.7 * Math.sin(a), 42, 254), 3, '#e5737f'); } say(g, 'burst', x, y, RUST, 'center', 18, '900'); }
      else if (c < -8) { const pts = Array.from({ length: 18 }, (_, i) => { const a = i / 18 * 2 * Math.PI, q = r * (i % 2 ? 0.86 : 1.16); return [x + q * Math.cos(a), y + q * 0.94 * Math.sin(a)]; }); blob(g, pts, boiled ? '#e9b3a8' : '#ef8d90', '#b23a4c', 3.5); }
      else { blob(g, oval(x, y, r * 1.12, r * (c > 15 ? 1.1 : 0.9), 0, 14), '#ef8d90', boiled ? null : '#b23a4c', 3.5); blob(g, oval(x, y, r * 0.5, r * (c > 15 ? 0.2 : 0.34), 0, 10), '#e5737f'); if (boiled) { g.setLineDash([9, 8]); blob(g, oval(x, y, r * 1.12, r * 0.9, 0, 14), null, '#b23a4c', 3.5); g.setLineDash([]); } }
      box = [x - r * 1.1, y - r, 2.2 * r, 2 * r]; say(g, 'only a membrane, no wall', 220, 50, RUST, 'center', 13, '900');
    }
    const [bx, by, bw, bh] = box, inside = (x, y) => x > bx - 12 && x < bx + bw + 12 && y > by - 12 && y < by + bh + 12;
    for (let i = 0, k = 0; k < n && i < 400; i++) { const x = 26 + 388 * rnd(i, 3), y = 62 + 192 * rnd(i, 4); if (!boiled && inside(x, y)) continue; k++; grain(g, x + 3 * Math.sin(t * 0.8 + i), y + 3 * Math.cos(t * 0.7 + i)); }
    // Water goes both ways all the time. Of the drawn drops, more go the way the arrows show.
    const M = 14, goIn = Math.round(M * (way === 0 ? 0.5 : way > 0 ? 0.5 + 0.43 * clamp(Math.abs(c) / 9) : 0.5 - 0.43 * clamp(Math.abs(c) / 25)));
    if (!bursts(p)) for (let i = 0; i < M; i++) { const a = (i + 0.5) / M * 2 * Math.PI, cx = bx + bw / 2, cy = by + bh / 2, u = frac(t * 0.28 + rnd(i, 5)), v = i * 5 % M < goIn ? 1.42 - 0.72 * u : 0.7 + 0.72 * u, x = cx + bw / 2 * v * Math.cos(a), y = cy + bh / 2 * v * Math.sin(a); if (x > 20 && x < 420 && y > 36 && y < 260) drop(g, x, y); }
    if (way && !boiled && !bursts(p)) for (const s of [-1, 1]) { const e = s < 0 ? bx : bx + bw, w = 4 + 5 * clamp(Math.abs(c) / 25); way > 0 ? tip(g, e + s * 48, 148, e - s * 12, 148, BLUE, w) : tip(g, e - s * 16, 148, e + s * 46, 148, BLUE, w); }
    if (isPotato(p)) { rect(g, 184, 37, 72, 18, tone('#ffffffe0', '#0f1b33e0'), 6); say(g, 'cell wall', 220, 47, '#4f7a2a', 'center', 13, '900'); }
    say(g, boiled ? 'Nothing holds the salt back: no osmosis' : bursts(p) ? 'Too much water came in' : way > 0 ? 'More water goes in than out' : way < 0 ? 'More water goes out than in' : 'As much water goes in as out', 220, 281, way && !boiled ? '#2b5fc0' : ink, 'center', 14, '900');
  },
  b(g, p) {
    const pot = isPotato(p), Q = s => change({ ...p, salt: s }); head(g, pot ? 'A 20 g STRIP, WEIGHED AGAIN' : 'HOW MUCH LARGER OR SMALLER');
    const ys = pot ? [-40, -30, -20, -10, 0, 10, 20] : [-60, -40, -20, 0, 20, 40, 60], B = [58, 54, 356, 176], [X, Y] = axes(g, B, [0, 1, 2, 3, 4, 5], ys, 'salt in 100 mL outside (g)', pot ? 'change in mass (%)' : 'change in volume (%)');
    line(g, X(EVEN), B[1], X(EVEN), B[1] + B[3], TEAL, 2, [6, 5]); say(g, 'as strong as inside: 0.9', X(EVEN) + 7, B[1] + 9, TEAL, 'left', 12.5, '850');
    curve(g, Q, X, Y, 0, 5, ORANGE, 4); circ(g, X(p.salt), Y(change(p)), 8, '#fff'); circ(g, X(p.salt), Y(change(p)), 5.5, RUST);
    say(g, pot ? `20 g becomes ${fmt(finalG(p), 1)} g` : bursts(p) ? 'It bursts at 1.6 times its size' : `${fmt(1 + change(p) / 100, 2)} times its size`, 220, 284, change(p) < -1 || bursts(p) ? RUST : GREEN, 'center', 14, '900');
  },
  msg: p => p.boiled ? 'Boiling destroys the membrane. Salt and water both pass, and there is no osmosis.' : isPotato(p) ? 'Water goes to where there is more salt. The wall stops the cell from bursting.' : 'Without a wall, a cell swells until it bursts. That is why a drip has 0.9% of salt in it, like blood.'
});

// ---------- C10: pollen on its way ----------
const many = v => v >= 9.95 ? fmt(Math.round(v)) : v >= 0.95 ? fmt(v, 1) : v >= 0.01 ? fmt(v, 2) : 'fewer than 0.01';
export const pollen = twoPanels('pollen', {
  chips: p => [[byBee(p) ? 'Carried by a bee' : 'Carried by the wind', byBee(p) ? 'by a bee' : 'by the wind', C5], [`Next flower ${fmt(p.d)} m away`, `${fmt(p.d)} m away`, C1], [`${many(onStigma(p))} grains on one stigma`, `${many(onStigma(p))} grains`, onStigma(p) >= 1 ? C4 : C2]],
  a(g, p, t) {
    const B = byBee(p); head(g, B ? 'FROM FLOWER TO FLOWER' : 'INTO THE AIR, EVERYWHERE'); rect(g, 0, 238, 440, 58, '#d4e8c2'); const x1 = 76, x2 = 150 + 220 * Math.sqrt(p.d / 50), y = 192, k = 1.05;
    flower(g, x1, y, k, B ? 'bee' : 'wind'); flower(g, x2, y, k, B ? 'bee' : 'wind');
    if (B) { const c = frac(t * 0.12), go = clamp(c / 0.62), rest = c > 0.62, x = x1 + 6 + (x2 - x1 - 12) * (rest ? 1 : go), yy = 132 - 46 * Math.sin(Math.PI * (rest ? 1 : go)) + 3 * Math.sin(t * 9); g.setLineDash([3, 7]); g.beginPath(); for (let i = 0; i <= 30; i++) { const u = i / 30, a = x1 + (x2 - x1) * u, b = 128 - 46 * Math.sin(Math.PI * u); i ? g.lineTo(a, b) : g.moveTo(a, b); } g.strokeStyle = '#8a9bb8'; g.lineWidth = 2; g.stroke(); g.setLineDash([]); bee(g, x, yy, 1.05, t); for (let i = 0; i < (rest ? 9 : 4); i++) circ(g, x2 - 9 + 18 * rnd(i, 1), y - 48 - 6 * rnd(i, 2), 2.6, '#e0a91b', '#8a6508'); }
    else { const n = Math.round(clamp(20 + 11 * p.made, 20, 130)); for (let i = 0; i < n; i++) { const u = frac(t * (0.03 + 0.03 * rnd(i, 1)) + rnd(i, 2)), a = x1 + 18 + 380 * u * (0.35 + 0.65 * rnd(i, 3)), b = 205 - (40 + 110 * rnd(i, 4)) * Math.sin(Math.PI * (0.25 + 0.75 * u)) + 6 * Math.sin(t * 2 + i); circ(g, a, b, 2.3, '#e0a91b', '#8a6508'); } for (const [a, b] of [[170, 72], [276, 62], [346, 92]]) { const s = 8 * Math.sin(t + a); blob(g, [[a - 34 + s, b], [a - 10 + s, b - 6], [a + 14 + s, b + 3], [a + 36 + s, b - 4]], null, '#8fb0d8', 3, true); } const L = Math.min(7, Math.round(onStigma(p))); for (let i = 0; i < L; i++) circ(g, x2 - 15 + 30 * rnd(i, 5), y - 44 - 9 * rnd(i, 6), 2.8, '#e0a91b', '#8a6508'); }
    const yb = 262; line(g, x1, yb, x2, yb, ink, 2); line(g, x1, yb - 5, x1, yb + 5, ink, 2); line(g, x2, yb - 5, x2, yb + 5, ink, 2); say(g, `${fmt(p.d)} m`, (x1 + x2) / 2, yb + 14, ink, 'center', 14, '900');
    say(g, B ? 'large petals, scent, nectar' : 'no petals, loose anthers, feathery stigma', 20, 38, muted, 'left', 12.5, '800');
  },
  b(g, p) {
    head(g, 'GRAINS ON ONE STIGMA'); const B = [56, 54, 360, 150], top = ticks(Math.max(windGrains(p.made, 2, p.area), BEE * 1.15)), T = top[top.length - 1], [X, Y] = axes(g, B, [0, 10, 20, 30, 40, 50], top, 'distance to the next flower (m)', 'grains');
    const near = Math.max(1, Math.sqrt(windGrains(p.made, 1, p.area) / T)); curve(g, d => windGrains(p.made, d, p.area), X, Y, near, 50, byBee(p) ? '#a9b6cb' : BLUE, byBee(p) ? 2.5 : 4); line(g, X(0), Y(BEE), X(50), Y(BEE), byBee(p) ? ORANGE : '#dcb79c', byBee(p) ? 4 : 2.5); say(g, 'by bee', X(50) - 4, Y(BEE) - 11, byBee(p) ? '#a8501f' : muted, 'right', 13, '900'); const hi = Math.min(T * 0.62, windGrains(p.made, near, p.area)); say(g, 'by wind', X(Math.sqrt(windGrains(p.made, 1, p.area) / hi)) + 11, Y(hi) - 7, byBee(p) ? muted : '#2b5fc0', 'left', 13, '900');
    const v = Math.min(T, onStigma(p)); circ(g, X(p.d), Y(v), 8, '#fff'); circ(g, X(p.d), Y(v), 5.5, RUST);
    say(g, byBee(p) ? 'A bee flies straight to the next flower.' : `For one grain to land here, the plant has to make`, 220, 258, ink, 'center', 13.5, '850'); say(g, byBee(p) ? 'Distance hardly matters' : `${neededM(p) >= 1 ? fmt(neededM(p)) + ' million' : fmt(Math.round(neededM(p) * 1000)) + ' thousand'} grains`, 220, 280, byBee(p) ? GREEN : RUST, 'center', 16, '900');
  },
  msg: p => byBee(p) ? 'Petals, scent and nectar cost the plant a lot. But a bee wastes little pollen.' : 'Twice as far away, a quarter of the grains: they are spread over four times the ground.'
});
