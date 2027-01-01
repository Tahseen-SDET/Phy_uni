// Biology, the unit on reproduction: budding yeast and a mould on bread (C9), and pollen tubes on their way to the ovules (C11).
// The numbers are those of src/app/engine/bio4.js.
import { twoPanels, axes, curve, fmt } from './frame.js';
import { say, tone, C1, C2, C3, C4, C5, ORANGE } from './kit.js';
import { isMould, warm, doubling, limitOf, yeast, mouldWide, sporesOf, OVULES, STYLE, tubeSpeed, pace, tubeLength, arrived, seeds } from '../app/engine/bio4.js';
import { blob, oval, NUC, NUCE } from './bio.js';

const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900'), frac = v => v - Math.floor(v), many = v => v >= 1e6 ? `${fmt(v / 1e6, v < 1e7 ? 1 : 0)} million` : Math.round(v).toLocaleString('en-GB');
const GREEN = '#0b6b52', RUST = '#b23a4c', INDIGO = '#2b5fc0', YEAST = '#f4dfae', YEASTE = '#b58a35';

// ---------- C9: one parent is enough ----------
const SHOWN = 120;
export const clones = twoPanels('clones', {
  chips: p => isMould(p) ? [[`After ${fmt(p.hours)} hours at ${fmt(p.temp)} °C`, `${fmt(p.hours)} h, ${fmt(p.temp)} °C`, C1], [`The mould is ${fmt(mouldWide(p), 0)} mm wide`, `${fmt(mouldWide(p), 0)} mm wide`, C4], [sporesOf(p) ? `About ${many(sporesOf(p))} spores` : 'No spores yet', sporesOf(p) ? `${many(sporesOf(p))} spores` : 'no spores yet', C5]]
    : [[`After ${fmt(p.hours)} hours at ${fmt(p.temp)} °C`, `${fmt(p.hours)} h, ${fmt(p.temp)} °C`, C1], [`${many(yeast(p))} cell${Math.round(yeast(p)) === 1 ? '' : 's'}`, `${many(yeast(p))} cell${Math.round(yeast(p)) === 1 ? '' : 's'}`, C4], [!warm(p.temp) ? 'Too cold or too hot to bud' : !p.sugar ? 'No sugar, no buds' : yeast(p) > 0.9 * limitOf(p) ? 'The sugar is used up' : `Doubles every ${fmt(doubling(p), 1)} hours`, !warm(p.temp) ? 'no budding' : !p.sugar ? 'no sugar' : yeast(p) > 0.9 * limitOf(p) ? 'sugar used up' : `doubles in ${fmt(doubling(p), 1)} h`, C3]],
  a(g, p, t) {
    if (isMould(p)) {
      head(g, 'A SLICE OF BREAD FROM ABOVE'); const K = 2.15, X = 205, Y = 158, w = mouldWide(p) * K / 2;
      blob(g, [[86, 78], [110, 52], [160, 50], [205, 58], [250, 50], [300, 52], [324, 78], [314, 112], [316, 250], [94, 250], [96, 112]], '#b9783a', '#8a5a2a', 2); blob(g, [[96, 82], [116, 62], [162, 60], [205, 68], [248, 60], [294, 62], [314, 82], [304, 114], [306, 240], [104, 240], [106, 114]], '#f2dcb2', null);
      for (let i = 0; i < 46; i++) { const u = frac(i * 0.7549 + 0.1), v = frac(i * 0.5698 + 0.2); circ(g, 116 + u * 178, 74 + v * 158, 1.6 + 1.6 * frac(i * 0.91), '#e0c28c', null); }
      if (w > 0) { blob(g, oval(X, Y, w + 1, w + 1, 0, 18, 0.03), tone('#ffffff', '#eef2f4'), '#c9d3d8', 1.2); for (let i = 0; i < 40; i++) { const a = i * Math.PI / 20; line(g, X + w * 0.55 * Math.cos(a), Y + w * 0.55 * Math.sin(a), X + (w + 2) * Math.cos(a), Y + (w + 2) * Math.sin(a), '#b9c5cb', 1); } }
      const old = w - 4 * K; if (old > 0) { blob(g, oval(X, Y, old, old, 0, 16, 0.05, 2), '#5f8f78', '#3f6b55', 1.6); for (let i = 0; i < 90; i++) { const r = old * 0.92 * Math.sqrt((i + 0.5) / 90), a = i * 2.39996; circ(g, X + r * Math.cos(a), Y + r * Math.sin(a), 1.7, '#2f5443', null); } for (let i = 0; i < 12; i++) { const u = frac(t * 0.09 + i / 12), a = -0.9 + 0.35 * Math.sin(i * 2.1); circ(g, X + old * 0.4 + u * 150 * Math.cos(a), Y - 10 + u * 150 * Math.sin(a) + 6 * Math.sin(t + i), 2.4, '#3f6b55', null); } say(g, 'spores fly off', 424, 40, GREEN, 'right', 12.5, '900'); }
      line(g, 330, 250, 330 + 20 * K, 250, ink, 3); say(g, '20 mm', 330 + 10 * K, 264, ink, 'center', 11.5, '850'); say(g, w > 0 ? (old > 0 ? 'white: young threads; green: ripe spores' : 'only young, white threads') : 'nothing to see yet: the spores are waking up', 205, 284, ink, 'center', 13, '900'); return;
    }
    head(g, 'A DROP UNDER THE MICROSCOPE'); const X = 205, Y = 152, R = 116, N = yeast(p), n = Math.min(SHOWN, Math.max(1, Math.round(N))), r = Math.min(20, 104 / Math.sqrt(n) * 0.82), grow = !!warm(p.temp) && p.sugar > 0 && N < 0.9 * limitOf(p);
    circ(g, X, Y, R, tone('#fffdf3', '#f3ecd6'), '#33415c'); g.save(); g.beginPath(); g.arc(X, Y, R - 3, 0, 7); g.clip();
    for (let i = 0; i < n; i++) { const d = n === 1 ? 0 : (R - 6 - r * 1.7) * Math.sqrt((i + 0.3) / (n - 0.7)), a = i * 2.39996 + 0.5, x = X + d * Math.cos(a), y = Y + d * Math.sin(a), b = frac(i * 0.618 + t * 0.12), rb = grow ? r * 0.62 * b : 0, c = a + 0.6; if (rb > 1) blob(g, oval(x + (r + rb * 0.6) * 0.82 * Math.cos(c), y + (r + rb * 0.6) * 0.82 * Math.sin(c), rb, rb, 0, 8), YEAST, YEASTE, Math.max(1, r * 0.1)); blob(g, oval(x, y, r * 0.86, r * 0.76, 40 * i, 9, 0.03, i), YEAST, YEASTE, Math.max(1, r * 0.11)); if (r > 6) blob(g, oval(x - r * 0.16, y + r * 0.1, r * 0.26, r * 0.24, 0, 7), NUC, NUCE, 1); }
    g.restore(); g.beginPath(); g.arc(X, Y, R, 0, 7); g.strokeStyle = '#33415c'; g.lineWidth = 3; g.stroke(); say(g, N > SHOWN ? `too many to draw: ${many(N)} in the drop` : grow ? 'each bud grows into a cell of its own' : 'no new buds now', 205, 284, ink, 'center', 13, '900');
  },
  b(g, p) {
    const m = isMould(p), top = m ? 50 : Math.max(500, limitOf(p)); head(g, m ? 'HOW WIDE IS THE MOULD?' : 'HOW MANY CELLS ARE THERE?'); const [X, Y] = axes(g, [66, 50, 346, 170], [0, 12, 24, 36, 48, 60, 72], m ? [0, 10, 20, 30, 40, 50] : top > 1000 ? [0, 500, 1000, 1500, 2000].filter(v => v <= top) : top > 500 ? [0, 250, 500, 750, 1000].filter(v => v <= top) : [0, 100, 200, 300, 400, 500], 'time (h)', m ? 'mm across' : 'cells');
    if (!m && p.sugar) { line(g, X(0), Y(limitOf(p)), X(72), Y(limitOf(p)), ORANGE, 2, [7, 5]); say(g, 'food for no more', X(72), Y(limitOf(p)) + 14, ORANGE, 'right', 12, '900'); }
    curve(g, h => m ? mouldWide(p, h) : yeast(p, h), X, Y, 0, 72, GREEN, 3.5); const v = m ? mouldWide(p) : yeast(p); line(g, X(p.hours), Y(0), X(p.hours), Y(v), RUST, 1.5, [4, 4]); circ(g, X(p.hours), Y(v), 8, '#fff'); circ(g, X(p.hours), Y(v), 5.5, RUST);
    say(g, m ? 'Every spore can become a mould like its parent.' : 'All have the same genes as the first cell.', 220, 284, ink, 'center', 13, '900');
  },
  msg: p => isMould(p) ? ['The threads spread at an even pace. In the old middle they make spores, and the air carries them to the next slice.', 'In the cold the mould spreads very slowly. It isn’t dead: it waits.'][+(warm(p.temp) < 0.15)] : !warm(p.temp) || !p.sugar ? 'Without warmth and food the cells don’t bud. Most of them can wait for a long time.' : 'Each cell buds again and again: 1, 2, 4, 8, 16. Only when the sugar runs out does it stop.'
});

// ---------- C11: pollen tubes on their way ----------
const TUBE = '#e08a2e', OVT = 190, TOP = 58, KT = (OVT - TOP) / STYLE;      // pixels for a millimetre of style
export const tubes = twoPanels('tubes', {
  chips: p => [[`${Math.round(p.grains)} grain${Math.round(p.grains) === 1 ? '' : 's'} on the stigma`, `${Math.round(p.grains)} grains`, C5], [`After ${fmt(p.hours)} hours at ${fmt(p.temp)} °C`, `${fmt(p.hours)} h, ${fmt(p.temp)} °C`, C1], [`${seeds(p)} of ${OVULES} ovules will be seeds`, `${seeds(p)} of ${OVULES} seeds`, C4]],
  a(g, p) {
    head(g, 'A PISTIL CUT LENGTHWISE'); const X = 190, n = Math.round(p.grains);
    blob(g, [[X - 21, 56], [X - 20, 110], [X - 21, 172], [X - 44, 196], [X - 58, 226], [X - 44, 258], [X, 272], [X + 44, 258], [X + 58, 226], [X + 44, 196], [X + 21, 172], [X + 20, 110], [X + 21, 56]], '#cfe8b0', '#5c8f3f', 2.4); blob(g, [[X - 32, 56], [X - 24, 46], [X, 43], [X + 24, 46], [X + 32, 56], [X + 20, 64], [X, 62], [X - 20, 64]], '#e3ee9a', '#8a9f35', 2.2); blob(g, oval(X, 226, 46, 34, 0, 14), '#f3f8e4', '#8cb86a', 1.8);
    const order = Array.from({ length: n }, (_, i) => i).sort((a, b) => pace(b) - pace(a)), late = arrived(p), got = seeds(p), O = k => [X + (k % 2 ? 1 : -1) * 24, 203 + Math.floor(k / 2) * 12];
    for (let k = 0; k < OVULES; k++) { const [x, y] = O(k), on = k < got; blob(g, oval(x, y, 11.5, 5.4, k % 2 ? 8 : -8, 9), on ? '#f2a65a' : '#ffffff', on ? '#a85c12' : '#7f9a6a', 1.6); circ(g, x + (k % 2 ? -4 : 4), y, 1.9, on ? '#7a3d06' : '#c0455a', null); }
    order.forEach((i, k) => {
      const gx = X + (n === 1 ? 0 : -27 + 54 * i / (n - 1)), gy = 42 - 3 * Math.cos((gx - X) / 20) - (i % 2) * 5, l = tubeLength(p, i), lane = X + (n === 1 ? 0 : -14 + 28 * i / (n - 1)), y = TOP + l * KT;
      if (l > 0.4) { const P = [[gx, gy + 3], [(gx + lane) / 2, TOP - 4]]; const e = Math.min(y, OVT - 6); for (let q = TOP; q < e; q += 14) P.push([lane + 1.6 * Math.sin(q / 9 + i), q]); P.push([lane, e]); if (k < got) { const [ox, oy] = O(k); P.push([X + (k % 2 ? 1 : -1) * 6, 192 + Math.floor(k / 2) * 11], [ox - (k % 2 ? 1 : -1) * 9, oy]); } blob(g, P, null, TUBE, 2, true); if (k >= got) circ(g, ...P.at(-1), 2.6, '#a85c12', null); }
      circ(g, gx, gy, 5, '#f4c542', '#a8801a');
    });
    const tag = (s, x1, y1, yy, c = ink) => { line(g, x1, y1, 274, yy, c, 1.4); say(g, s, 279, yy + 1, c, 'left', 12.5, '900'); }; tag('pollen grains', X + 30, 40, 40, '#8a6a12'); tag('stigma', X + 28, 56, 64); tag('style', X + 20, 118, 112); tag('pollen tube', X + 6, 92, 88, TUBE); tag('ovary', X + 54, 232, 226); tag('ovule', X + 35, 205, 196, got ? '#a85c12' : ink);
    line(g, 92, TOP, 92, OVT, muted, 1.6); line(g, 88, TOP, 96, TOP, muted, 1.6); line(g, 88, OVT, 96, OVT, muted, 1.6); say(g, `${STYLE} mm`, 86, 124, muted, 'right', 12.5, '900');
    say(g, late > OVULES ? `${late} tubes have arrived, for ${OVULES} ovules` : `${late} tube${late === 1 ? ' has' : 's have'} arrived so far`, 205, 288, ink, 'center', 13, '900');
  },
  b(g, p) {
    head(g, 'HOW LONG ARE THE TUBES?'); const [X, Y] = axes(g, [60, 50, 352, 168], [0, 12, 24, 36, 48], [0, 10, 20, 30, 40, 50], 'time (h)', 'mm'); line(g, X(0), Y(STYLE), X(48), Y(STYLE), GREEN, 2, [7, 5]); say(g, 'the ovules', X(0) + 8, Y(STYLE) - 10, GREEN, 'left', 12, '900');
    const v = tubeSpeed(p), f = k => h => Math.min(STYLE, v * k * h); if (v && p.grains) { curve(g, f(1), X, Y, 0, 48, TUBE, 3.5); curve(g, f(0.7), X, Y, 0, 48, '#b98bd0', 3, [3, 4]); const at = Math.min(46, 30 / v); say(g, 'fastest', X(at) - 8, Y(f(1)(at)) - 2, TUBE, 'right', 12, '900'); if (20 / (0.7 * v) < 38) say(g, 'slowest', X(20 / (0.7 * v)) + 8, Y(20) + 8, '#8a5fb0', 'left', 12, '900'); } const u = f(1)(p.hours); if (p.grains) { line(g, X(p.hours), Y(0), X(p.hours), Y(u), RUST, 1.5, [4, 4]); circ(g, X(p.hours), Y(u), 8, '#fff'); circ(g, X(p.hours), Y(u), 5.5, RUST); }
    say(g, !v ? 'Too cold or too hot: no tube grows.' : !Math.round(p.grains) ? 'No pollen, no tube, no seed.' : `The fastest tube grows ${fmt(v, 1)} mm an hour.`, 220, 262, ink, 'center', 13.5, '900'); say(g, 'Each ovule needs a tube of its own.', 220, 284, muted, 'center', 12.5, '850');
  },
  msg: p => seeds(p) >= OVULES ? 'Every ovule has its own pollen grain. More pollen can’t make more seeds in this fruit.' : arrived(p) ? 'Each tube brings its cells to one ovule. An ovule without a tube stays empty and shrivels.' : 'A grain that lands on the stigma grows a tube down through the style. This takes hours.'
});
