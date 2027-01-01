// Biology, human reproduction as CBSE's Class 9 teaches it: the days of the menstrual cycle (C12), and a baby from one cell to birth (C13).
// Plain textbook drawings. The numbers are those of src/app/engine/bio5.js.
import { twoPanels, axes, curve, fmt } from './frame.js';
import { say, tone, C1, C2, C3, C4, C5, ORANGE } from './kit.js';
import { PERIOD, ovulation, lining, phase, nextPeriod, GROWTH, babyLong, babyMass, stageOf, third, news } from '../app/engine/bio5.js';
import { blob, oval, NUC, NUCE } from './bio.js';

const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900'), up = s => s[0].toUpperCase() + s.slice(1);
const GREEN = '#0b6b52', RUST = '#b23a4c', INDIGO = '#2b5fc0', WALL = '#f0b6a6', WALLE = '#a8584a', LIN = '#e0637a', OVARY = '#f4dcae', OVARYE = '#a9823a', EGG = '#fff3c4', SKIN = '#f3c9a5', SKINE = '#a8693f';
const met = p => Math.round(p.met) === 1;

// ---------- C12: the days of the cycle ----------
export const cycle = twoPanels('cycle', {
  chips: p => [[`Day ${Math.min(Math.round(p.day), Math.round(p.length))} of ${Math.round(p.length)}`, `day ${Math.min(Math.round(p.day), Math.round(p.length))} of ${Math.round(p.length)}`, C1], [`Ovulation on day ${ovulation(p)}`, `ovulation: day ${ovulation(p)}`, C5], [nextPeriod(p) ? `The next period begins on day ${nextPeriod(p)}` : 'No period: the egg was fertilised', nextPeriod(p) ? `next period: day ${nextPeriod(p)}` : 'no period', nextPeriod(p) ? C2 : C4]],
  a(g, p, t) {
    head(g, 'THE WOMB AND ITS LINING'); const q = { ...p, day: Math.min(p.day, p.length) }, d = Math.round(q.day), o = ovulation(q), X = 200, L = lining(q) * 1.9, M = pts => pts.map(([a, b]) => [2 * X - a, b]);
    const tube = [[X + 50, 84], [X + 84, 62], [X + 122, 62], [X + 146, 82], [X + 150, 102]]; for (const P of [tube, M(tube)]) { blob(g, P, null, WALLE, 13, true); blob(g, P, null, WALL, 9, true); }
    for (const x of [X + 140, X - 140]) { blob(g, oval(x, 128, 23, 15, x > X ? 12 : -12, 12), OVARY, OVARYE, 2); circ(g, x - 9, 131, 3.2, EGG, OVARYE); circ(g, x + 4, 124, 2.6, EGG, OVARYE); }
    blob(g, [[X - 18, 210], [X - 18, 190], [X - 42, 158], [X - 62, 112], [X - 54, 76], [X - 24, 62], [X, 60], [X + 24, 62], [X + 54, 76], [X + 62, 112], [X + 42, 158], [X + 18, 190], [X + 18, 210]], WALL, WALLE, 2.4); blob(g, [[X - 17, 206], [X - 19, 236], [X - 17, 262], [X + 17, 262], [X + 19, 236], [X + 17, 206]], '#f7d3c8', WALLE, 2);
    blob(g, [[X - 5, 186], [X - 6 - L * 0.5, 158], [X - 20 - L, 112], [X - 22 - L, 92 - L * 0.35], [X, 90 - L * 0.55], [X + 22 + L, 92 - L * 0.35], [X + 20 + L, 112], [X + 6 + L * 0.5, 158], [X + 5, 186]], LIN, '#a8344c', 1.6); blob(g, [[X - 2, 196], [X - 4, 160], [X - 16, 112], [X - 17, 100], [X, 98], [X + 17, 100], [X + 16, 112], [X + 4, 160], [X + 2, 196]], tone('#fff4f1', '#4a2630'), null);
    if (d <= PERIOD) for (let i = 0; i < 6; i++) { const u = (i / 6 + t * 0.12) % 1; circ(g, X + 3 * Math.sin(i * 2 + u * 6), 150 + u * 108, 3.4, '#b3132e', null); }
    const at = u => { const n = tube.length - 1, v = Math.max(0, Math.min(0.999, 1 - u)) * n, i = Math.floor(v), f = v - i; return [tube[i][0] + (tube[i + 1][0] - tube[i][0]) * f, tube[i][1] + (tube[i + 1][1] - tube[i][1]) * f]; };
    if (d < o) { const r = 3 + 7 * Math.max(0, (d - 2) / Math.max(1, o - 2)); circ(g, X + 150, 126, r, '#fdf6df', OVARYE); circ(g, X + 150, 126, Math.max(1.8, r * 0.36), EGG, '#7a5a12'); }
    else if (d === o) { circ(g, X + 158, 111, 5, EGG, '#7a5a12'); for (const k of [-1, 0, 1]) line(g, X + 146 + k * 6, 117, X + 148 + k * 7, 110, ORANGE, 2); }
    else if (met(q)) { const s = d - o; if (s < 6) { const [x, y] = at(s / 6), n = Math.min(7, 2 ** Math.min(3, s - 1)); for (let i = 0; i < n; i++) { const a = i * 2.4, r = n === 1 ? 0 : 2.8 * Math.sqrt(i); circ(g, x + r * Math.cos(a), y + r * Math.sin(a), n === 1 ? 5 : 3.2, '#ffe08a', '#7a5a12'); } } else { circ(g, X + 21 + L * 0.35, 104, Math.min(9, 4 + 0.6 * (s - 6)), '#ffe08a', '#7a5a12'); } }
    else if (d <= o + 1) { const [x, y] = at(0.3); circ(g, x, y, 5, EGG, '#7a5a12'); }
    const tag = (s, x1, y1, x2, y2, al = 'left', c = ink) => { line(g, x1, y1, x2, y2, c, 1.3); say(g, s, x2 + (al === 'left' ? 4 : -4), y2 + 1, c, al, 12, '900'); }; tag('tube', X + 108, 60, X + 128, 42); tag('ovary', X + 140, 142, X + 148, 164); tag('wall of the womb', X + 50, 146, X + 82, 190); tag('lining', X - 24 - L * 0.5, 122, 92, 172, 'right', RUST); tag('neck of the womb', X - 17, 200, 138, 214, 'right'); tag('vagina', X + 18, 240, X + 44, 242);
    say(g, up(phase(q)), 220, 285, ink, 'center', 13, '900');
  },
  b(g, p) {
    const q = { ...p, day: Math.min(p.day, p.length) }, o = ovulation(q), L = Math.round(q.length); head(g, 'HOW THICK IS THE LINING?'); const [X, Y] = axes(g, [56, 50, 356, 168], [1, 7, 14, 21, 28, 35], [0, 5, 10, 15], 'day', 'mm');
    rect(g, X(1), Y(15), X(PERIOD) - X(1), Y(0) - Y(15), tone('#fbdfe4', '#4c2230')); say(g, 'period', (X(1) + X(PERIOD)) / 2, Y(15) + 12, RUST, 'center', 12, '900'); line(g, X(o), Y(0), X(o), Y(15), GREEN, 2, [6, 5]); say(g, 'ovulation', X(o) + (o > 16 ? -5 : 5), Y(15) + 12, GREEN, o > 16 ? 'right' : 'left', 12, '900');
    curve(g, d => lining(q, d), X, Y, 1, L, LIN, 3.5); if (!met(q)) { arrow(g, X(o) + 4, Y(2), X(L), Y(2), INDIGO, 2); say(g, '14 days', (X(o) + X(L)) / 2, Y(2) - 11, INDIGO, 'center', 12, '900'); } const v = lining(q); circ(g, X(q.day), Y(v), 8, '#fff'); circ(g, X(q.day), Y(v), 5.5, RUST);
    say(g, met(q) ? 'The lining stays: it feeds the young embryo.' : `From ovulation to the next period: about 14 days.`, 220, 264, ink, 'center', 13, '900'); say(g, 'Real cycles differ from person to person and from month to month.', 220, 284, muted, 'center', 11.5, '800');
  },
  msg: p => met(p) ? 'The fertilised egg divides on its way. After about a week it settles in the lining. The lining stays, and there is no period.' : 'The lining is built up for a guest. If none comes, it isn’t needed, and it leaves the body. Then it is built anew.'
});

// ---------- C13: from one cell to a baby ----------
// A curled-up unborn child, H high, looking to the left; `big` is the share of the head (larger when young). turn: head down.
export function unborn(g, x, y, H, big = 1, turnOver = false) {
  const k = H / 100, s = turnOver ? -1 : 1, q = (a, b) => [x + k * a, y + k * b * s], P = pts => pts.map(([a, b]) => q(a, b)), w = Math.max(1, 1.8 * Math.sqrt(k)), limb = (pts, t) => { blob(g, P(pts), null, SKINE, t * k + 2 * w, true); blob(g, P(pts), null, SKIN, t * k, true); };
  limb([[10, 32], [-6, 24], [-24, 14]], 13); limb([[-24, 14], [-20, 28], [-12, 40], [-24, 46]], 9);
  blob(g, P([[2, -20], [18, -14], [29, 4], [28, 26], [16, 41], [-2, 42], [-12, 30], [-13, 12], [-10, -4]]), SKIN, SKINE, w); limb([[4, -4], [-8, 8], [-22, 0], [-25, -8]], 8);
  blob(g, oval(...q(-5, -29), 21 * k * big, 20 * k * big, 0, 14), SKIN, SKINE, w); if (H > 40) { const e = q(-17, -29); blob(g, [[e[0] - 4 * k, e[1]], [e[0], e[1] + 2.4 * k * s], [e[0] + 4 * k, e[1]]], null, SKINE, w, true); blob(g, P([[-26, -25], [-29, -22], [-26, -20]]), SKIN, SKINE, w * 0.8, true); blob(g, P([[1, -33], [6, -30], [3, -24]]), null, SKINE, w, true); }
  return q;
}
export const baby = twoPanels('baby', {
  chips: p => [[`Week ${fmt(p.week, 0)} after fertilisation`, `week ${fmt(p.week, 0)}`, C1], [`${up(stageOf(p))}, trimester ${third(p)}`, `${stageOf(p).split(',')[0]}, trimester ${third(p)}`, C3], [babyMass(p) >= 1 ? `${fmt(babyMass(p), 0)} g, ${fmt(babyLong(p), 0)} cm long` : `Lighter than 1 g, ${babyLong(p) < 0.1 ? 'smaller than 1 mm' : `${fmt(babyLong(p), 1)} cm long`}`, babyMass(p) >= 1 ? `${fmt(babyMass(p), 0)} g, ${fmt(babyLong(p), 0)} cm` : 'under 1 g', C4]],
  a(g, p, t) {
    head(g, 'IN THE WOMB'); const w = p.week, L = babyLong(p), X = 176, Y = 154, R = 34 + 66 * Math.min(1, (w + 2) / 36), H = 5 + 152 * L / 51, W = R * 0.9, B = R * 1.05, rock = w > 9 ? Math.sin(t * 0.8) * 1.5 : 0;
    blob(g, oval(X, Y, W + 9, B + 9, 0, 16), WALL, WALLE, 2.4); blob(g, oval(X, Y, W, B, 0, 16), tone('#dff0fb', '#1c3a5c'), '#7fb2dd', 2); blob(g, [[X + W * 0.34, Y - B * 0.9], [X + W * 0.74, Y - B * 0.64], [X + W * 0.95, Y - B * 0.14], [X + W * 0.76, Y - B * 0.1], [X + W * 0.56, Y - B * 0.46], [X + W * 0.26, Y - B * 0.74]], '#c8475c', '#7d1f31', 2);
    if (w >= 4) { const q = unborn(g, X - 2 + rock, Y + 3, H, w < 9 ? 1.25 : 1.2 - 0.14 * Math.min(1, (w - 9) / 29), w >= 34), n = q(-11, 20); blob(g, [n, [n[0] - H * 0.12 - 3, n[1] + 6], [X + W * 0.1, Y + (w >= 34 ? -B * 0.72 : B * 0.72)], [X + W * 0.62, Y + B * 0.2], [X + W * 0.72, Y - B * 0.34]], null, '#a3475a', Math.max(2, H / 30), true); } else circ(g, X + W * 0.5, Y - B * 0.45, 3, '#ffe08a', '#7a5a12');
    if (w < 9) { const x = 352, y = 92; circ(g, x, y, 52, tone('#fffdf6', '#22314f'), '#33415c'); if (w < 0.5) { circ(g, x, y, 30, '#ffe9a8', '#a9823a'); circ(g, x, y, 10, NUC, NUCE); } else if (w < 3) { for (let i = 0; i < 24; i++) { const a = i * 2.4, r = 6.6 * Math.sqrt(i); circ(g, x + r * Math.cos(a), y + r * Math.sin(a), 7, '#ffe08a', '#a9823a'); } } else unborn(g, x, y, 70, 1.25); say(g, `enlarged ${w < 0.5 ? '400' : w < 3 ? '200' : w < 5 ? '20' : '4'} times`, x, 158, muted, 'center', 11.5, '850'); }
    const tag = (s, x1, y1, yy, c = ink) => { line(g, x1, y1, 300, yy, c, 1.3); say(g, s, 305, yy + 1, c, 'left', 12.5, '900'); }; tag('placenta', X + W * 0.72, Y - B * 0.4, 186, '#a3475a'); tag('cord', X + W * 0.6, Y + B * 0.22, 208, '#a3475a'); tag('water', X + W * 0.62, Y + B * 0.56, 230, INDIGO); tag('wall of the womb', X + W * 0.5 + 4, Y + B * 0.86 + 6, 252, WALLE);
    say(g, news(p), 220, 288, ink, 'center', 12, '900');
  },
  b(g, p) {
    const m = Math.round(p.show) === 0; head(g, m ? 'HOW HEAVY IS IT?' : 'HOW LONG IS IT, FROM HEAD TO HEEL?'); const [X, Y] = axes(g, [66, 50, 346, 168], [0, 5, 10, 15, 20, 25, 30, 35, 38].filter(v => v !== 35), m ? [0, 1000, 2000, 3000, 4000] : [0, 10, 20, 30, 40, 50, 60], 'weeks after fertilisation', m ? 'mass (g)' : 'length (cm)');
    for (const [a, b] of [[11, 1], [25, 2]]) line(g, X(a), Y(0), X(a), Y(m ? 4000 : 60), muted, 1.2, [3, 5]); [[5.5, '1st'], [18, '2nd'], [31.5, '3rd trimester']].forEach(([x, s]) => say(g, s, X(x), 60, muted, 'center', 11.5, '850'));
    const f = w => m ? babyMass({ week: w }) : babyLong({ week: w }); curve(g, f, X, Y, 0, GROWTH.at(-1)[0], m ? RUST : INDIGO, 3.5); const v = f(p.week); line(g, X(p.week), Y(0), X(p.week), Y(v), muted, 1.5, [4, 4]); circ(g, X(p.week), Y(v), 8, '#fff'); circ(g, X(p.week), Y(v), 5.5, m ? RUST : INDIGO);
    say(g, m ? 'Most of the mass comes in the last third.' : 'The length grows more evenly than the mass.', 220, 284, ink, 'center', 13, '900');
  },
  msg: p => p.week < 9 ? 'In the first two months all the organs are laid out. This is the time when medicines, alcohol and smoke do the most harm.' : p.week < 25 ? 'The cord brings oxygen and food from the placenta. The blood of mother and child stay apart.' : 'Now the child puts on most of its weight. The water round it softens every knock.'
});
