// Chemistry's animations (Phase 8). The first: a substance stirred into water, lit by a torch in a dark room. The pieces
// are drawn far too big and too few; the numbers are those of src/app/engine/chem.js.
import { twoPanels, fmt } from './frame.js';
import { say, tone, C1, C2, C4 } from './kit.js';
import { play } from './scenes9.js';
import { sizeOf, kindOf, percent, beam, beamWord, sinks } from '../app/engine/chem.js';

const as = c => tone(c, c);   // a dark room looks the same in both themes
const R = [1.1, 1.7, 2.5, 3.6, 5.4, 8], N = [230, 150, 95, 56, 30, 15];
// Where each piece starts: the same scatter every time.
const frac = v => v - Math.floor(v), seat = i => [frac(Math.sin(i * 12.9898 + 1.7) * 43758.5453), frac(Math.sin(i * 78.233 + 4.1) * 12543.713)];
export const sunkAt = (p, t) => { const s = sizeOf(p).nm; return s >= 50000 ? play(t, 4, 4) : s >= 5000 ? play(t, 9, 4) : { q: 0, run: 0 }; };
const KIND = { solution: ['#8fe3c8', 'a solution'], colloid: ['#ffd56b', 'a colloid'], suspension: ['#ffb08a', 'a suspension'] };

export const solution = twoPanels('solution', {
  chips: p => [[`${fmt(p.solute)} g in ${fmt(p.water)} g of water`, `${fmt(p.solute)} g in ${fmt(p.water)} g`, C1], [`Pieces of ${sizeOf(p).say}, like ${sizeOf(p).of}`, sizeOf(p).say, C2], [`${fmt(percent(p))}% by mass`, `${fmt(percent(p))}%`, C4]],
  a(g, p, t) {
    const k = kindOf(p), i = Math.round(p.size), b = beam(p), x0 = 142, x1 = 318, y0 = 74, y1 = 258, mid = 158, S = sunkAt(p, t), glow = Math.min(0.92, Math.pow(b / 100, 0.36) * 0.62) * (1 - S.q);   // sunk pieces leave clear water, and no beam
    rect(g, 0, 0, 440, 296, as('#17233b'), 12);
    // torch, and the spot of light on a card
    rect(g, 16, mid - 13, 46, 26, as('#7387a8'), 6); shape(g, [[62, mid - 13], [80, mid - 20], [80, mid + 20], [62, mid + 13]], as('#a9b8d1')); rect(g, 78, mid - 18, 5, 36, as('#fff3b8'), 2);
    rect(g, 404, 92, 10, 132, as('#c9d3e4'), 2); circ(g, 404, mid, 15, as(`rgba(255,243,184,${(0.95 - 0.6 * Math.min(1, glow)).toFixed(2)})`));
    // glass and water
    rect(g, x0, y0, x1 - x0, y1 - y0, k === 'solution' ? as('#24446e') : k === 'colloid' ? as('#2c4a70') : as('#33496a'));
    if (glow > 0.012) { rect(g, x0, mid - 16, x1 - x0, 32, as(`rgba(255,236,150,${glow.toFixed(3)})`)); rect(g, x0, mid - 9, x1 - x0, 18, as(`rgba(255,247,205,${(glow * 0.55).toFixed(3)})`)); }
    // the pieces: more of them when more is added, and jostled by the water when they are small
    const count = Math.round(N[i] * Math.min(1.6, 0.45 + 0.055 * p.solute * 100 / p.water)), r = R[i], jig = i < 4 ? 5 - i : 0.6;
    for (let n = 0; n < count; n++) {
      const [u, v] = seat(n), floor = y1 - r - 1 - (n % 3) * r * 1.5, x = x0 + 6 + u * (x1 - x0 - 12) + jig * Math.sin(t * (1.6 + n % 5 * 0.4) + n), up = y0 + 8 + v * (y1 - y0 - 16) + jig * Math.cos(t * (1.4 + n % 7 * 0.3) + 2 * n);
      const y = Math.min(floor, up + S.q * (y1 - y0) * (0.75 + 0.5 * ((n * 0.37) % 1))), lit = glow > 0.05 && Math.abs(y - mid) < 17;
      circ(g, x, y, r, lit ? as('#fffbe2') : [as('#9fc4ee'), as('#a9c9ee'), as('#8fa9d8'), as('#e6ecf6'), as('#c9a585'), as('#d9b36c')][i]);
    }
    line(g, x0, y0 - 22, x0, y1, as('#dfe9f7'), 4); line(g, x1, y0 - 22, x1, y1, as('#dfe9f7'), 4); line(g, x0, y1, x1, y1, as('#dfe9f7'), 5); line(g, x0, y0, x1, y0, as('#9cc4ec'), 2);
    say(g, KIND[k][1].toUpperCase(), 230, 24, as(KIND[k][0]), 'center', 16, '900');
    say(g, 'torch', 40, mid + 34, as('#b9c7de'), 'center', 12.5, '750'); say(g, 'card', 398, 240, as('#b9c7de'), 'center', 12.5, '750');
    const s = sinks(p);
    say(g, S.q > 0.97 ? 'they have sunk: the water is clear again' : `${s ? 'just stirred' : 'seen from the side'}: ${beamWord(p)}`, 220, 282, as('#ffe9a6'), 'center', 13, '800');
    if (s) say(g, `the pieces sink ${s}`, 230, 43, as('#ffc9ae'), 'center', 12, '750');
  },
  b(g, p) {
    const c = percent(p), x0 = 22, y0 = 44, d = 21.5;
    say(g, 'Every 100 g of the mixture', x0, 24, ink, 'left', 14, '850');
    for (let n = 0; n < 100; n++) {
      const x = x0 + (n % 10) * d, y = y0 + (9 - Math.floor(n / 10)) * d, f = Math.max(0, Math.min(1, c - n));
      rect(g, x, y, d - 3, d - 3, '#cfe4fb', 3); if (f > 0) rect(g, x, y + (d - 3) * (1 - f), d - 3, (d - 3) * f, '#d9773b', f > 0.9 ? 3 : 1);
    }
    const X = 256;
    rect(g, X, 52, 13, 13, '#d9773b', 3); say(g, `${fmt(c)} g substance`, X + 20, 59, ink, 'left', 13.5, '800');
    rect(g, X, 78, 13, 13, '#cfe4fb', 3); say(g, `${fmt(100 - c)} g water`, X + 20, 85, ink, 'left', 13.5, '800');
    say(g, 'one square is 1 g', X, 112, muted, 'left', 12, '700');
    say(g, 'All of it', X, 152, muted, 'left', 12.5, '800'); say(g, `${fmt(p.solute)} g + ${fmt(p.water)} g`, X, 172, ink, 'left', 14, '800'); say(g, `= ${fmt(p.solute + p.water)} g`, X, 192, ink, 'left', 14, '850');
    say(g, `${fmt(p.solute)} ÷ ${fmt(p.solute + p.water)} × 100`, X, 226, ink, 'left', 14, '800'); say(g, `= ${fmt(c)}%`, X, 249, '#b5562a', 'left', 19, '900');
  },
  msg: p => kindOf(p) === 'colloid' && beam(p) < 0.05 ? 'Pieces this small throw very little light. You would need a strong lamp and a very dark room.' : ({ solution: 'The pieces are far smaller than a wave of light. They let it through, so the beam can’t be seen.', colloid: 'These pieces throw light to the side, so the beam shows. They are still too light to sink.', suspension: 'Pieces this heavy sink. Shake or stir, and they spread out again for a while.' })[kindOf(p)]
});
function shape(g, pts, fill) { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); g.fillStyle = fill; g.fill(); }
