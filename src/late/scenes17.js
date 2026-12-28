// Chemistry, batch 2 (T1, C3, C4, A1): reading instruments, chromatography on paper and in a column, distillation, and the
// separation bench. The numbers are those of src/app/engine/chem2.js.
import { twoPanels, fmt } from './frame.js';
import { say, thermo, shape2, tone, C1, C2, C3, C4, C5, BLUE, ORANGE, TEAL, RED, SLATE, GROUND } from './kit.js';
import { play } from './scenes9.js';
import { DISH, toolOf, trueOf, slip, reading, inkOf, rfs, climbed, patches, mixOf, runOf, headT, purity, BANDS, speeds, VOID, leaves, halfWidth, gapOf, BLENDS, WAYS, apart, works } from '../app/engine/chem2.js';

const GLASS = '#5d7699', WATER = '#cfe6f7', frac = v => v - Math.floor(v), rnd = (i, k) => frac(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453);
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const wash = (g, a, f) => { g.globalAlpha = a; f(); g.globalAlpha = 1; };
// An open glass: its two sides and its floor.
const glass = (g, x, y, w, h, k = 3) => path(g, [[x, y], [x, y + h], [x + w, y + h], [x + w, y]], GLASS, k);
const words = (g, list, x, y, dy, c, align = 'left', size = 12.5, weight = '750') => list.forEach((s, i) => say(g, s, x, y + i * dy, c, align, size, weight));

// ---------- T1: a cylinder, a burette, a thermometer, a balance ----------
const digits = (p, v) => fmt(v, toolOf(p).read < 0.1 ? 2 : 1);
const eye = (g, x, y, a) => { g.save(); g.translate(x, y); g.rotate(a); g.beginPath(); g.moveTo(-17, 0); g.quadraticCurveTo(0, -15, 17, 0); g.quadraticCurveTo(0, 15, -17, 0); g.fillStyle = '#ffffff'; g.fill(); g.strokeStyle = SLATE; g.lineWidth = 2.5; g.stroke(); circ(g, 6, 0, 6.5, '#6b4a2f'); circ(g, 7.5, 0, 3, '#14202f'); g.restore(); };
export const instruments = twoPanels('instruments', {
  chips: p => { const t = toolOf(p), b = t.name === 'balance'; return [[`A ${t.name}`, t.name, C1], [b ? (p.zero ? 'Zero pressed with the empty dish' : 'Zero not pressed') : p.eye ? `Eye ${fmt(Math.abs(p.eye))} cm too ${p.eye > 0 ? 'high' : 'low'}` : 'Eye at the level', b ? (p.zero ? 'Zero pressed' : 'Zero not pressed') : p.eye ? `Eye ${fmt(Math.abs(p.eye))} cm ${p.eye > 0 ? 'high' : 'low'}` : 'Eye level', C2], [`You read ${digits(p, reading(p))} ${t.unit}`, `${digits(p, reading(p))} ${t.unit}`, C4]]; },
  a(g, p) {
    const t = toolOf(p), v = trueOf(p), q = v / t.full, k = Math.round(p.tool);
    line(g, 20, 278, 420, 278, GROUND, 4);
    if (k === 3) {
      say(g, 'FROM THE FRONT', 220, 18, ink, 'center', 14, '900');
      rect(g, 96, 214, 248, 62, '#dbe4f1', 10); rect(g, 122, 226, 124, 38, '#e8f5da', 6); say(g, `${digits(p, reading(p))} g`, 184, 246, '#203a10', 'center', 21, '900');
      rect(g, 262, 230, 66, 30, p.zero ? '#0b7d7f' : '#ffffff', 8); say(g, 'zero', 295, 245, p.zero ? '#ffffff' : ink, 'center', 13, '850');
      rect(g, 210, 196, 20, 20, '#aab9cf'); rect(g, 116, 188, 208, 10, '#8fa2be', 5);
      const h = 14 + 66 * q; shape2(g, [[220 - 26 - 40 * q, 176], [220, 176 - h], [220 + 26 + 40 * q, 176]], '#fbfdff', '#8297ba', 2);
      g.beginPath(); g.moveTo(136, 158); g.quadraticCurveTo(146, 188, 176, 188); g.lineTo(264, 188); g.quadraticCurveTo(294, 188, 304, 158); g.closePath(); g.fillStyle = tone('#cfe0f4', '#2d4466'); g.fill(); g.strokeStyle = GLASS; g.lineWidth = 3; g.stroke();
      say(g, 'powder', 220, 160 - h, ink, 'center', 13, '800'); say(g, 'dish', 318, 164, ink, 'left', 13, '800'); return;
    }
    say(g, 'FROM THE SIDE', 220, 18, ink, 'center', 14, '900');
    const x = 330, top = k === 1 ? 44 : 52, bot = k === 1 ? 236 : 248, W = [46, 16, 14][k], Y = f => t.up > 0 ? bot - f * (bot - top) : top + f * (bot - top), y = Y(q), col = k === 2 ? '#e05a4f' : '#7db9ec';
    if (k === 1) { rect(g, x - W / 2, y, W, bot - y + 8, col); path(g, [[x - W / 2, top - 12], [x - W / 2, bot + 8], [x, bot + 18], [x + W / 2, bot + 8], [x + W / 2, top - 12]], GLASS, 2.5); line(g, x, bot + 18, x, bot + 34, GLASS, 5); rect(g, x - 14, bot + 14, 28, 8, SLATE, 4); }
    else if (k === 2) { rect(g, x - W / 2, top - 14, W, bot - top + 14, '#ffffff', 7); line(g, x, y, x, bot + 4, col, 5); circ(g, x, bot + 12, 12, col, GLASS); path(g, [[x - W / 2, bot + 2], [x - W / 2, top - 8], [x + W / 2, top - 8], [x + W / 2, bot + 2]], GLASS, 2.5); }
    else { rect(g, x - W / 2, y, W, bot - y, col); path(g, [[x - W / 2 - 5, top - 14], [x - W / 2, top - 8], [x - W / 2, bot], [x + W / 2, bot], [x + W / 2, top - 14]], GLASS, 3); line(g, x - 40, 274, x + 40, 274, GLASS, 7); line(g, x, bot, x, 272, GLASS, 12); }
    for (let i = 0; i <= 10; i++) { const yy = Y(i / 10); line(g, x - W / 2, yy, x - W / 2 + (i % 5 ? 6 : 9), yy, ink, 1.4); if (i % 5 === 0) say(g, fmt(t.full * i / 10), x + W / 2 + 8, yy, ink, 'left', 12.5, '750'); }
    say(g, t.unit, x + W / 2 + 8, (Y(0.5) + Y(1)) / 2, muted, 'left', 12.5, '750');
    // the eye, and its line of sight to the middle of the level
    const ey = clamp(y - p.eye * 4.3, 30, 266), ex = 74; line(g, ex + 20, ey + (y - ey) * 20 / (x - ex), x, y, RED, 2.5, [7, 5]); circ(g, x, y, 4, RED);
    if (p.eye) line(g, 24, y, x - W / 2 - 6, y, '#9fb0ca', 1.5, [4, 5]);
    eye(g, ex, ey, Math.atan2(y - ey, x - ex));
    say(g, p.eye ? `${fmt(Math.abs(p.eye))} cm too ${p.eye > 0 ? 'high' : 'low'}` : 'at the level', 24, ey + (p.eye < 0 ? 28 : -28) < 34 ? ey + 28 : ey + (p.eye < 0 ? 28 : -28), p.eye ? '#b23a4c' : '#0b6b52', 'left', 13, '850');
  },
  b(g, p) {
    const t = toolOf(p), v = trueOf(p), r = reading(p), k = Math.round(p.tool), off = Math.abs(r - v) > t.read / 4;
    if (k === 3) {
      say(g, 'WHAT THE NUMBER MEANS', 220, 18, ink, 'center', 14, '900');
      const rows = p.zero ? [['the dish', 'counted as zero', muted], ['the powder', `${fmt(v, 2)} g`, TEAL]] : [['the dish', `${fmt(DISH, 2)} g`, '#a84f1c'], ['the powder', `${fmt(v, 2)} g`, TEAL]];
      rows.forEach(([a, b, c], i) => { rect(g, 40, 54 + i * 52, 360, 42, i ? '#e0faf2' : '#fff0e6', 8); say(g, a, 58, 75 + i * 52, ink, 'left', 15, '800'); say(g, b, 382, 75 + i * 52, c, 'right', 17, '900'); });
      line(g, 40, 164, 400, 164, SLATE, 2); say(g, 'the balance shows', 58, 190, ink, 'left', 15, '850'); say(g, `${fmt(r, 2)} g`, 382, 190, ink, 'right', 21, '900');
      words(g, p.zero ? ['Put the empty dish on, press zero, then add the powder.', 'Now the balance shows the powder alone.'] : ['The dish has its own mass. Subtract it,', 'or press zero with the empty dish on the pan.'], 220, 236, 20, ink, 'center', 13); return;
    }
    say(g, 'WHAT YOU SEE', 20, 18, ink, 'left', 14, '900');
    const seen = v + t.up * t.per * slip(p), half = [7.6, 0.96, 7.6][k], x0 = 74, x1 = 236, top = 36, bot = 282, Y = u => (top + bot) / 2 - t.up * (u - seen) / half * (bot - top) / 2, y = Y(seen);
    g.save(); g.beginPath(); g.rect(20, top, 250, bot - top); g.clip();
    rect(g, x0, top, x1 - x0, bot - top, k === 2 ? '#ffffff' : '#f2f9ff');
    if (k === 2) { rect(g, 142, y, 26, bot - y, '#e05a4f'); line(g, 142, top, 142, bot, '#c7d3e6', 1.5); line(g, 168, top, 168, bot, '#c7d3e6', 1.5); }
    else { g.beginPath(); g.moveTo(x0, y - 11); g.quadraticCurveTo(x0 + 10, y, x0 + 34, y); g.lineTo(x1 - 34, y); g.quadraticCurveTo(x1 - 10, y, x1, y - 11); g.lineTo(x1, bot); g.lineTo(x0, bot); g.closePath(); g.fillStyle = '#b9dcf8'; g.fill(); }
    const n0 = Math.ceil((seen - half) / t.mark - 1e-6), n1 = Math.floor((seen + half) / t.mark + 1e-6);
    for (let n = n0; n <= n1; n++) { const u = n * t.mark, yy = Y(u); if (u < -1e-9 || u > t.full + 1e-9) continue; const ten = n % 10 === 0, five = n % 5 === 0; line(g, x0, yy, x0 + (ten ? 58 : five ? 42 : 27), yy, ink, ten ? 2.4 : 1.5); if (ten) say(g, fmt(u), x0 - 8, yy, ink, 'right', 16, '850'); }
    line(g, x0, top, x0, bot, GLASS, 4); line(g, x1, top, x1, bot, GLASS, 4);
    line(g, x0 + 4, y, x1 + 24, y, RED, 2, [7, 4]);
    g.restore();
    const X = 292; say(g, 'You read', X, 62, muted, 'left', 13, '800'); say(g, digits(p, r), X, 90, off ? '#b23a4c' : '#0b6b52', 'left', 27, '900'); say(g, t.unit, X, 116, ink, 'left', 14, '800');
    say(g, 'It really is', X, 158, muted, 'left', 13, '800'); say(g, `${digits(p, v)} ${t.unit}`, X, 180, ink, 'left', 17, '900');
    words(g, ['Smallest mark', `${fmt(t.mark)} ${t.unit}, so read`, `to ${fmt(t.read)} ${t.unit}`], X, 226, 18, ink);
  },
  msg: p => { const t = toolOf(p), off = Math.abs(reading(p) - trueOf(p)) > t.read / 4; if (t.name === 'balance') return p.zero ? 'With zero pressed, the balance leaves out the dish.' : 'The number is the dish and the powder together.';
    return !p.eye ? `Eye at the level: read the ${t.name === 'thermometer' ? 'top of the red thread' : 'bottom of the curve'}.` : !off ? 'The mistake is too small to show in this reading. Bring your eye to the level anyway.' : `From ${p.eye > 0 ? 'above' : 'below'}, the level lines up with a mark that is too ${p.eye > 0 === t.up > 0 ? 'large' : 'small'}.`; }
});

// ---------- C3: a strip of paper with a spot of ink ----------
export const wickAt = t => play(t, 6, 4);
const smear = (g, x, y, w, h, c, a = 0.85) => wash(g, a, () => { g.beginPath(); g.ellipse(x, y, w, h, 0, 0, 7); g.fillStyle = c; g.fill(); });
export const paper = twoPanels('paper', {
  chips: p => [[`A spot of ${inkOf(p).name}`, inkOf(p).name, C1], [p.alcohol === 0 ? 'Solvent: water' : p.alcohol === 100 ? 'Solvent: alcohol' : `Solvent: ${fmt(p.alcohol)}% alcohol in water`, p.alcohol === 0 ? 'Water' : `${fmt(p.alcohol)}% alcohol`, C3], [p.line ? `The solvent has climbed ${fmt(p.front)} cm` : 'The spot is under the solvent', p.line ? `${fmt(p.front)} cm` : 'Spot too low', C4]],
  a(g, p, t) {
    const { q } = wickAt(t), cm = 17.5, x0 = 146, x1 = 246, y0 = 226, F = p.front * q, ds = inkOf(p).dyes, r = rfs(p), under = !p.line, tint = p.alcohol > 50 ? '#eadcf7' : WATER;
    say(g, 'IN THE GLASS', 20, 18, ink, 'left', 14, '900');
    const level = under ? 206 : 246;
    rect(g, 96, level, 200, 280 - level, tint);
    rect(g, x0, 36, x1 - x0, 230, '#fffdf4', 3); wash(g, 0.5, () => rect(g, x0, y0 - F * cm, x1 - x0, 266 - (y0 - F * cm), tint)); g.strokeStyle = '#c9bd98'; g.lineWidth = 1.5; g.strokeRect(x0, 36, x1 - x0, 230);
    line(g, x0, y0, x1, y0, '#7b8699', 1.6); if (F > 0) line(g, x0, y0 - F * cm, x1, y0 - F * cm, '#6aa7d8', 2, [6, 4]);
    if (under) { ds.forEach(([, c], i) => smear(g, 146 + 50 * i, 256, 30 + 10 * q, 10, c, 0.4 * (r[i] > 0.02 ? q : 0))); ds.forEach(([, c], i) => smear(g, 196, y0, 7, 6, c, r[i] > 0.02 ? 0.5 * (1 - q) + 0.05 : 0.6)); }
    else ds.map((d, i) => [d, r[i] * F]).sort((a, b) => b[1] - a[1]).forEach(([[, c], d]) => smear(g, 196, y0 - d * cm, 9 + Math.min(8, d), 6 + Math.min(4, d * 0.45), c));
    glass(g, 96, 60, 200, 220);
    line(g, 82, 280, 312, 280, GROUND, 4); line(g, 84, 34, 308, 34, '#b08256', 6);
    for (let i = 0; i <= 10; i += 2) { const y = y0 - i * cm; line(g, 330, y, 340, y, ink, 1.6); say(g, String(i), 346, y, ink, 'left', 12.5, '750'); } line(g, 330, y0, 330, y0 - 10 * cm, ink, 1.6); say(g, 'cm', 346, y0 - 10 * cm - 18, muted, 'left', 12.5, '750');
    say(g, 'start line', 88, y0, ink, 'right', 12.5, '750'); if (!under) say(g, 'solvent', 88, 262, ink, 'right', 12.5, '750'); else say(g, 'solvent', 88, 262, '#b23a4c', 'right', 12.5, '800');
  },
  b(g, p) {
    const ds = inkOf(p).dyes, r = rfs(p), d = climbed(p), n = patches(p), x0 = 40, x1 = 400, X = v => x0 + (x1 - x0) * v / 10;
    say(g, 'THE STRIP, LAID FLAT AND MEASURED', 20, 18, ink, 'left', 14, '900');
    rect(g, x0 - 16, 40, x1 - x0 + 32, 66, '#fffdf4', 4); g.strokeStyle = '#c9bd98'; g.lineWidth = 1.5; g.strokeRect(x0 - 16, 40, x1 - x0 + 32, 66);
    line(g, x0, 42, x0, 104, '#7b8699', 1.6);
    if (!p.line) { words(g, ['The spot was under the solvent.', 'The ink ran off into the glass,', 'and nothing climbed the paper.'], 220, 160, 24, '#b23a4c', 'center', 15, '850'); say(g, 'Draw the start line above the solvent.', 220, 252, ink, 'center', 13.5, '800'); return; }
    line(g, X(p.front), 42, X(p.front), 104, '#6aa7d8', 2, [6, 4]);
    ds.map((q, i) => [q[1], d[i]]).sort((a, b) => b[1] - a[1]).forEach(([c, v]) => smear(g, X(v), 73, 7 + Math.min(6, v), 13, c));
    for (let i = 0; i <= 10; i++) { line(g, X(i), 106, X(i), 113, ink, 1.4); if (i % 2 === 0) say(g, String(i), X(i), 124, ink, 'center', 12.5, '750'); } say(g, 'cm', X(9), 124, muted, 'center', 12.5, '750');
    ds.map((q, i) => [q[0], q[1], d[i], r[i]]).sort((a, b) => b[2] - a[2]).forEach(([name, c, v, s], i) => { const y = 156 + i * 28; circ(g, 34, y, 7, c); say(g, name, 50, y, ink, 'left', 14, '850'); say(g, `${fmt(v, 1)} cm`, 170, y, ink, 'right', 14, '850'); say(g, s < 0.02 ? 'does not move with this solvent' : `${fmt(s, 2)} of the solvent’s way`, 192, y, muted, 'left', 13, '750'); });
    const m = d.every(v => v < 0.3); say(g, m ? 'The ink stays where it was' : n === 1 ? (ds.length === 1 ? 'One patch: one colour in this ink' : 'One patch: not separated') : `${n} separate patches`, 20, 268, m || (n === 1 && ds.length > 1) ? '#b23a4c' : '#0b6b52', 'left', 17, '900');
  },
  msg: p => { const n = patches(p), k = inkOf(p).dyes.length, m = climbed(p).every(v => v < 0.3); return !p.line ? 'Keep the spot above the solvent, or the ink washes off into the glass.' : m ? 'These colours don’t dissolve in this solvent, so it runs past them. Try more alcohol.' : n < k ? 'Some colours are still too close together. Let the solvent climb further, or change it.' : k === 1 ? 'Only one patch, however far the solvent climbs: one colour.' : 'Each colour travels its own share of the solvent’s way, so they come apart.'; }
});

// ---------- C3, A1: a flask, a column, a condenser and a beaker ----------
const drop = (g, x, y, r, c) => { g.beginPath(); g.moveTo(x, y - r * 1.8); g.quadraticCurveTo(x + r * 1.5, y + r * 0.2, x, y + r); g.quadraticCurveTo(x - r * 1.5, y + r * 0.2, x, y - r * 1.8); g.fillStyle = c; g.fill(); };
export const still = twoPanels('still', {
  chips: p => { const m = mixOf(p); return [[m.vle ? `100 mL: ${m.share} mL of ${m.low}, the rest water` : '100 mL of salt water', m.vle ? `${m.share}% ${m.low}` : 'salt water', C1], [`${fmt(headT(p))} °C at the top`, `${fmt(headT(p))} °C`, C2], [`Collected: ${fmt(p.got)} mL, ${fmt(purity(p))}% ${m.low}`, `${fmt(purity(p))}% ${m.low}`, C4]]; },
  a(g, p, t) {
    const m = mixOf(p), left = (100 - p.got) / 100, tall = 22 + p.col * 12.5, neck = 188, top = neck - tall, cx = 92, tint = m.vle ? m.colour : WATER;
    // the flask on its heating mantle
    rect(g, cx - 56, 250, 112, 28, '#5a6b86', 8); say(g, 'electric heater', cx, 264, '#ffffff', 'center', 12.5, '800');
    const R = 38, cy = 218, lvl = cy + R - 2 * R * (0.16 + 0.62 * left); g.save(); g.beginPath(); g.arc(cx, cy, R, 0, 7); g.clip(); rect(g, cx - R, cy - R, 2 * R, 2 * R, '#ffffff'); rect(g, cx - R, lvl, 2 * R, 2 * R, tint);
    if (!m.vle) for (let i = 0; i < 14; i++) circ(g, cx - 26 + (i * 37 % 52), Math.min(cy + R - 5, lvl + 5 + rnd(i, 3) * (cy + R - lvl - 8)), 1.6, '#7c93b5');
    for (let i = 0; i < 7; i++) { const u = frac(t * (0.7 + rnd(i, 1) * 0.5) + rnd(i, 2)); circ(g, cx - 24 + rnd(i, 4) * 48, cy + R - 4 - u * Math.max(4, cy + R - lvl - 6), 2 + 1.6 * u, '#ffffffcc', '#8fb4d8'); }
    g.restore(); circ(g, cx, cy, R, '#ffffff00', GLASS); rect(g, cx - 9, neck - 6, 18, 12, '#ffffff');
    // the neck or the column, with beads in it
    rect(g, cx - 13, top - 26, 26, tall + 22, '#ffffff'); if (p.col) { for (let y = neck - 6; y > top + 3; y -= 9) for (const d of [-6.5, 3]) circ(g, cx + d + ((neck - y) / 9 % 2) * 3.4, y, 4, '#dbe8f6', '#8ea6c6'); }
    path(g, [[cx - 13, neck], [cx - 13, top - 26], [cx + 13, top - 26], [cx + 13, top - 15]], GLASS, 2.5); path(g, [[cx + 13, top - 1], [cx + 13, neck]], GLASS, 2.5);
    // the thermometer at the top
    line(g, cx, top - 52, cx, top - 6, '#ffffff', 7); line(g, cx, top - 36, cx, top - 6, '#e05a4f', 3); circ(g, cx, top - 6, 4.5, '#e05a4f'); path(g, [[cx - 4, top - 6], [cx - 4, top - 54], [cx + 4, top - 54], [cx + 4, top - 6]], GLASS, 1.3);
    // the condenser: a tube down to the beaker inside a jacket of cold water
    const ax = cx + 13, ay = top - 8, bx = 334, by = Math.max(176, ay + 34), ux = bx - ax, uy = by - ay, L = Math.hypot(ux, uy), nx = -uy / L, ny = ux / L, P = (s, w) => [ax + ux * s + nx * w, ay + uy * s + ny * w];
    shape2(g, [P(0.2, -13), P(0.88, -13), P(0.88, 13), P(0.2, 13)], '#cfe6f7', '#6aa7d8', 2); shape2(g, [P(0, -6), P(1, -6), P(1, 6), P(0, 6)], '#ffffff', GLASS, 2);
    for (let i = 0; i < 5; i++) { const u = frac(t * 0.28 + i / 5); wash(g, 0.7 * (1 - u), () => circ(g, ...P(u * 0.5, 0), 3, '#c3cfe2')); if (u > 0.3) drop(g, ...P(u, 3), 2.4, BLUE); }
    const wi = P(0.8, 13), wo = P(0.28, -13); arrow(g, wi[0] + 4, wi[1] + 32, wi[0], wi[1] + 4, BLUE, 2.5); arrow(g, wo[0], wo[1] - 3, wo[0] + 5, wo[1] - 26, BLUE, 2.5);
    say(g, 'cold water in', wi[0] - 2, wi[1] + 42, '#2f55c4', 'right', 12.5, '750'); say(g, 'out', wo[0] + 12, wo[1] - 22, '#2f55c4', 'left', 12.5, '750');
    // the beaker
    const y0 = 276, H = 74, x0 = 312, x1 = 392, h = H * p.got / 100, pure = purity(p) / 100; line(g, 296, 278, 408, 278, GROUND, 4);
    rect(g, x0, y0 - h, x1 - x0, h, m.vle ? m.colour : WATER); if (m.vle && pure < 0.99) wash(g, 1 - pure, () => rect(g, x0, y0 - h, x1 - x0, h, WATER));
    const u = frac(t * 0.9), yd = by + 6; if (t) drop(g, bx + 6, yd + (y0 - h - yd) * u * u, 3, BLUE); glass(g, x0, 188, x1 - x0, y0 - 188);
    say(g, `${fmt(p.got)} mL`, x1 + 6, clamp(y0 - h, 200, 262), ink, 'left', 13, '850');
    say(g, p.col ? `a column with ${fmt(p.col)} ${p.col === 1 ? 'layer' : 'layers'} of glass beads` : 'no column', 428, 18, ink, 'right', 13, '800');
  },
  b(g, p) {
    const m = mixOf(p), run = runOf(p), x0 = 54, x1 = 418, y0 = 178, y1 = 40, lo = 50, X = v => x0 + (x1 - x0) * v / 100, Y = T => y0 - (y0 - y1) * (T - lo) / 55;
    say(g, 'temperature at the top (°C)', 14, 16, ink, 'left', 13, '850');
    for (let T = 60; T <= 100; T += 10) { line(g, x0, Y(T), x1, Y(T), '#dfe8f5', 1); say(g, String(T), x0 - 8, Y(T), muted, 'right', 12.5, '700'); }
    for (let v = 0; v <= 100; v += 20) { line(g, X(v), y0, X(v), y1, '#dfe8f5', 1); say(g, String(v), X(v), y0 + 14, muted, 'center', 12.5, '700'); }
    line(g, x0, y0, x1, y0, SLATE, 2); line(g, x0, y0, x0, y1 - 6, SLATE, 2); say(g, 'liquid collected (mL)', x1, y0 + 33, ink, 'right', 12.5, '750');
    if (m.vle) { const b = m.vle[m.vle.length - 1][2]; line(g, x0, Y(b), x1, Y(b), '#d9a07c', 1.6, [6, 5]); say(g, `pure ${m.low} boils at ${fmt(b, 0)} °C`, x1 - 4, Y(b) - 11, '#a84f1c', 'right', 12.5, '800'); }
    path(g, run.map(r => [X(r[0]), Y(r[1])]), ORANGE, 3.5); circ(g, X(p.got), Y(headT(p)), 7, '#ffffff', ORANGE); circ(g, X(p.got), Y(headT(p)), 3.5, ORANGE);
    // what the beaker holds
    const pure = purity(p), w = x1 - 22, k = w * pure / 100; say(g, 'IN THE BEAKER', 22, 232, ink, 'left', 13, '900');
    rect(g, 22, 244, w, 28, WATER, 6); rect(g, 22, 244, Math.max(k, 6), 28, m.vle ? tone(m.vol > 60 ? '#eda57f' : '#b99ae0', m.vol > 60 ? '#8a4a2a' : '#5f4590') : '#a9d3f3', 6);
    say(g, `${m.low} ${fmt(pure)}%`, 32, 258, ink, 'left', 14, '900'); if (100 - pure > 16) say(g, `water ${fmt(100 - pure)}%`, x1 - 8, 258, ink, 'right', 13, '800'); else if (m.vle && 100 - pure > 0.05) say(g, `water ${fmt(100 - pure)}%`, x1, 232, muted, 'right', 13, '800');
  },
  msg: p => { const m = mixOf(p), T = headT(p); if (!m.vle) return 'Only the water boils off. All of the salt stays in the flask.'; const over = p.got > (p.col ? m.share / 0.97 : m.share);
    return over ? `Nearly all of the ${m.low} has come over. What drips now is mostly water: change the beaker earlier.` : p.col >= 4 ? `Every layer of beads boils and condenses the vapour once more, so nearly pure ${m.low} reaches the top.` : T - m.vle[m.vle.length - 1][2] > 4 ? `The vapour carries water with it. A column would sort them again on the way up.` : `The liquid that boils first, ${m.low}, comes over first.`; }
});

// ---------- A1: a column of silica ----------
export const pouredAt = t => play(t, 7, 4);
const TUBE = 25, MOST = 400;   // mL in a test tube, and the most that can be poured
const bell = (v, m, w) => Math.exp(-2 * ((v - m) / w) ** 2);
// The part of a band that has come out by v mL (the bell curve added up, to within a hundredth).
const upTo = (v, m, w) => 1 / (1 + Math.exp(-3.4 * (v - m) / w));
export const column = twoPanels('column', {
  chips: p => { const v = leaves(p), n = v.filter((m, i) => m + halfWidth(p, m) <= p.poured).length; return [[`Solvent with ${fmt(p.acetone)}% acetone`, `${fmt(p.acetone)}% acetone`, C3], [`${fmt(p.length)} cm of silica`, `${fmt(p.length)} cm`, C1], [`${fmt(p.poured)} mL poured: ${n} of 3 colours out`, `${n} of 3 out`, C4]]; },
  a(g, p, t) {
    const V = p.poured * pouredAt(t).q, x0 = 60, x1 = 104, top = 44, px = 5.6, y0 = top + 14, y1 = y0 + p.length * px, r = speeds(p), out = leaves(p);
    say(g, 'THE COLUMN', 20, 16, ink, 'left', 14, '900');
    rect(g, x0, y0 - 16, x1 - x0, 16, '#e6dcf4'); rect(g, x0, y0, x1 - x0, y1 - y0, '#fbf9f2'); for (let i = 0; i < p.length * 5; i++) circ(g, x0 + 4 + rnd(i, 1) * (x1 - x0 - 8), y0 + 3 + rnd(i, 2) * (y1 - y0 - 6), 1.1, '#d8d1bd');
    g.save(); g.beginPath(); g.rect(x0, y0, x1 - x0, y1 - y0); g.clip();
    BANDS.forEach(([, c], i) => { const d = V / VOID * r[i], w = Math.max(0.35, d * 2 / Math.sqrt(9 * p.length)); if (d - w > p.length) return; const yy = y0 + d * px, h = w * px; wash(g, 0.85, () => rect(g, x0, yy - h, x1 - x0, 2 * h + 1, c)); wash(g, 0.3, () => rect(g, x0, yy - h * 1.35, x1 - x0, 2.7 * h + 1, c)); });
    g.restore(); rect(g, x0, y1, x1 - x0, 7, '#c9d3e4'); path(g, [[x0, top - 10], [x0, y1 + 8], [82, y1 + 20], [x1, y1 + 8], [x1, top - 10]], GLASS, 3); line(g, 82, y1 + 20, 82, y1 + 32, GLASS, 5); rect(g, 68, y1 + 17, 28, 7, SLATE, 3);
    if (t && V < p.poured) drop(g, 82, y1 + 38 + 14 * frac(t * 2.4), 2.6, BLUE);
    say(g, 'solvent', 118, y0 - 10, ink, 'left', 12.5, '750'); say(g, 'silica', 118, y0 + 24, ink, 'left', 12.5, '750'); say(g, 'cotton plug', 118, y1 + 6, ink, 'left', 12.5, '750');
    // the tubes, each with 25 mL of what ran out
    say(g, 'TEST TUBES, 25 mL EACH', 218, 16, ink, 'left', 14, '900');
    for (let i = 0; i < 16; i++) {
      const x = 222 + (i % 4) * 52, y = 34 + Math.floor(i / 4) * 64, full = clamp((V - i * TUBE) / TUBE);
      if (full) { const h = 34 * full; rect(g, x + 2, y + 44 - h, 20, h, '#f1f5fb', 4); BANDS.forEach(([, c], j) => { const w = halfWidth(p, out[j]), a = upTo(Math.min(V, (i + 1) * TUBE), out[j], w) - upTo(i * TUBE, out[j], w); if (a > 0.03) wash(g, Math.min(0.9, 0.12 + a), () => rect(g, x + 2, y + 44 - h, 20, h, c, 4)); }); }
      path(g, [[x, y], [x, y + 38], [x + 5, y + 46], [x + 19, y + 46], [x + 24, y + 38], [x + 24, y]], GLASS, 2); say(g, String(i + 1), x + 30, y + 40, full ? ink : muted, 'left', 12.5, '750');
    }
  },
  b(g, p, t) {
    const V = p.poured * pouredAt(t).q, x0 = 34, x1 = 420, y0 = 214, y1 = 62, X = v => x0 + (x1 - x0) * v / MOST, out = leaves(p);
    say(g, 'COLOUR IN WHAT RUNS OUT', 14, 16, ink, 'left', 14, '900');
    for (let v = 0; v <= MOST; v += 100) { line(g, X(v), y0, X(v), y1 - 12, '#dfe8f5', 1); say(g, String(v), X(v), y0 + 14, muted, 'center', 12.5, '700'); }
    line(g, x0, y0, x1, y0, SLATE, 2); line(g, x0, y0, x0, y1 - 12, SLATE, 2); say(g, 'solvent that has run through (mL)', x1, y0 + 34, ink, 'right', 12.5, '750');
    let lastX = -99; const names = [];
    BANDS.forEach(([name, c], i) => {
      const w = halfWidth(p, out[i]), h = clamp(26 / w, 0.24, 1) * (y0 - y1 - 14), pts = []; for (let k = -30; k <= 30; k++) { const v = out[i] + w * 1.6 * k / 30; if (v >= 0 && v <= MOST) pts.push([X(v), y0 - h * bell(v, out[i], w)]); }
      if (pts.length > 1) { wash(g, 0.3, () => shape2(g, [[pts[0][0], y0], ...pts, [pts[pts.length - 1][0], y0]], c)); path(g, pts, c, 3); }
      if (out[i] <= MOST) { const [a] = name.split(' '), xx = Math.max(X(out[i]), lastX + 52), yy = y0 - h - 13; names.push([a, Math.min(xx, 396), yy, tone(['#a85a10', '#2c7a34', '#8a7000'][i], c)]); lastX = xx; }
    });
    if (V < MOST) wash(g, 0.75, () => rect(g, X(V), y1 - 12, x1 - X(V), y0 - y1 + 11, '#ffffff')); line(g, X(V), y0, X(V), y1 - 14, BLUE, 2.5, [6, 4]); names.forEach(([a, x, y, c]) => say(g, a, x, y, c, 'center', 13, '850'));
    const gap = gapOf(p), late = out[2] + halfWidth(p, out[2]);
    say(g, gap > 0 ? `Clear solvent between green and yellow: ${fmt(gap)} mL` : 'Green and yellow run out together', 20, 270, gap > 0 ? '#0b6b52' : '#b23a4c', 'left', 15, '900'); say(g, late > MOST ? 'over 400 mL for all three' : `${fmt(late)} mL for all three`, 420, 40, ink, 'right', 13, '800');
  },
  msg: p => { const gap = gapOf(p); return gap <= 0 ? 'So much acetone washes everything off at once: fast, but not separated.' : p.poured < leaves(p)[2] - halfWidth(p, leaves(p)[2]) ? 'What clings least to the silica leaves first. The yellow is still on the column.' : 'What clings least leaves first, so the colours come out one after another.'; }
});

// ---------- C4: four mixtures, four ways ----------
export const workedAt = t => play(t, 6, 4);
const mins = p => `${fmt(p.time)} ${p.time === 1 ? 'minute' : 'minutes'}`;
const OIL = '#f2c14e', MUD = '#a9784c', SAND = '#d9b97f';
// The mixture in a box (x, y, w, h), f of the way to being apart.
function blend(g, k, x, y, w, h, f, t, how) {
  if (k === 0) {   // oil in drops that join on top
    rect(g, x, y, w, h, WATER); const o = h * 0.36, d = o * f; if (d > 1) rect(g, x, y, w, d, OIL);
    if (f < 0.97) for (let i = 0; i < 26; i++) { const r = 2 + rnd(i, 1) * 3; circ(g, x + r + rnd(i, 2) * (w - 2 * r), y + d + r + rnd(i, 3) * Math.max(0, h - d - 2 * r) * (1 - 0.5 * f), r * (1 - 0.6 * f), OIL); }
  } else if (k === 1) {   // white camphor among sand
    const H = h * 0.42; for (let i = 0; i < 150; i++) circ(g, x + 2 + rnd(i, 1) * (w - 4), y + h - 2 - rnd(i, 2) * H, 2, SAND); for (let i = 0; i < 34; i++) if (i / 34 >= f) rect(g, x + 3 + rnd(i, 5) * (w - 9), y + h - 5 - rnd(i, 6) * (H - 2), 5, 5, '#ffffff', 1);
  } else if (k === 2) {   // clay, all through or in a layer (or in flocs)
    rect(g, x, y, w, h, WATER); wash(g, 0.78 * (1 - f) + 0.02, () => rect(g, x, y, w, h, MUD));
    if (how === 'floc' && f > 0.01 && f < 0.97) for (let i = 0; i < 22; i++) { const u = clamp(f * 1.5 - rnd(i, 4) * 0.5); circ(g, x + 6 + rnd(i, 2) * (w - 12), y + 6 + (h - 14) * (rnd(i, 3) * (1 - u) + u), 3.5 + 1.6 * rnd(i, 7), '#8a5f38'); }
    if (f > 0.02) rect(g, x, y + h - h * 0.17 * f, w, h * 0.17 * f, '#8a5f38');
  } else { rect(g, x, y, w, h, WATER); for (let i = 0; i < 40; i++) circ(g, x + 3 + frac(rnd(i, 1) + 0.03 * Math.sin(t + i)) * (w - 6), y + 3 + rnd(i, 2) * (h - 6), 1.5, i % 2 ? '#c9682f' : '#3f6deb'); }
}
const WHY = [
  ['They don’t mix, and oil is less dense: it floats.', 'Neither of them turns straight from solid to vapour.', 'Spinning makes the drops of oil gather faster.', 'Alum isn’t needed: the oil rises by itself.'],
  ['Both are solids. They would only block the tap.', 'Camphor turns to vapour. Sand doesn’t.', 'There is no liquid for anything to sink through.', 'Alum works on fine mud in water, not on dry solids.'],
  ['The clay is so fine that it needs more than a day to sink.', 'Clay doesn’t turn to vapour. The water would only dry up.', 'Clay is denser than water: the spin drives it down.', 'Alum makes the fine clay clump, and the clumps sink.'],
  ['Dissolved salt never settles, so there is only one layer.', 'Salt doesn’t turn to vapour here. Distil it instead.', 'Its particles are far too small to be driven down.', 'Alum can’t clump what is dissolved.']
];
export const separate = twoPanels('separate', {
  chips: p => [[BLENDS[Math.round(p.blend)], BLENDS[Math.round(p.blend)], C1], [WAYS[Math.round(p.way)], ['funnel', 'gentle heat', 'centrifuge', 'alum'][Math.round(p.way)], C5], [`After ${mins(p)}: ${fmt(apart(p))}% separated`, `${fmt(apart(p))}% apart`, C4]],
  a(g, p, t) {
    const { q } = workedAt(t), k = Math.round(p.blend), w = Math.round(p.way), f = apart({ ...p, time: p.time * q }) / 100;
    say(g, WAYS[w].toUpperCase(), 220, 18, ink, 'center', 14, '900'); if (w !== 2) line(g, 20, 278, 420, 278, GROUND, 4);
    if (w === 0) {
      const cx = 200, y0 = 52, y1 = 176; g.save(); g.beginPath(); g.moveTo(cx - 58, y0); g.quadraticCurveTo(cx - 62, 118, cx - 7, y1); g.lineTo(cx + 7, y1); g.quadraticCurveTo(cx + 62, 118, cx + 58, y0); g.closePath(); g.clip(); blend(g, k, cx - 62, y0 + 12, 124, y1 - y0 - 12, f, t); g.restore();
      g.beginPath(); g.moveTo(cx - 58, y0); g.quadraticCurveTo(cx - 62, 118, cx - 7, y1); g.lineTo(cx - 7, y1 + 24); g.moveTo(cx + 58, y0); g.quadraticCurveTo(cx + 62, 118, cx + 7, y1); g.lineTo(cx + 7, y1 + 24); g.strokeStyle = GLASS; g.lineWidth = 3; g.stroke(); path(g, [[cx - 58, y0], [cx - 10, y0 - 8]], GLASS, 3); path(g, [[cx + 58, y0], [cx + 10, y0 - 8]], GLASS, 3); rect(g, cx - 11, y0 - 18, 22, 13, SLATE, 4);
      rect(g, cx - 20, y1 + 5, 40, 9, SLATE, 4); say(g, 'tap', cx + 28, y1 + 10, ink, 'left', 12.5, '750'); line(g, 316, 60, 316, 276, GROUND, 6); line(g, 262, 96, 316, 96, GROUND, 5);
      glass(g, cx - 34, 222, 68, 54); if (k === 0 && f > 0.6) { rect(g, cx - 32, 252, 64, 22, WATER); line(g, cx, y1 + 24, cx, 250, '#7db3e6', 3); say(g, 'water first', cx - 42, 262, ink, 'right', 12.5, '750'); say(g, 'oil stays above the tap', 14, 40, '#8a6400', 'left', 12.5, '800'); }
    } else if (w === 1) {
      rect(g, 116, 236, 208, 40, '#5a6b86', 8); say(g, 'electric hot plate', 220, 257, '#ffffff', 'center', 12.5, '800'); g.save(); g.beginPath(); g.moveTo(138, 196); g.quadraticCurveTo(150, 234, 176, 234); g.lineTo(264, 234); g.quadraticCurveTo(290, 234, 302, 196); g.closePath(); g.clip(); blend(g, k, 138, 200, 164, 34, f, t); g.restore();
      g.beginPath(); g.moveTo(138, 196); g.quadraticCurveTo(150, 234, 176, 234); g.lineTo(264, 234); g.quadraticCurveTo(290, 234, 302, 196); g.strokeStyle = GLASS; g.lineWidth = 3; g.stroke();
      path(g, [[132, 194], [210, 88], [210, 46]], GLASS, 3); path(g, [[308, 194], [230, 88], [230, 46]], GLASS, 3); rect(g, 211, 40, 18, 14, '#ffffff', 5); say(g, 'cotton plug', 240, 46, ink, 'left', 12.5, '750'); say(g, 'cool glass', 318, 130, ink, 'left', 12.5, '750');
      if (k === 1) { for (let i = 0; i < 44 * f; i++) { const s = i % 2 ? 1 : -1, u = 0.12 + 0.74 * rnd(i, 8); rect(g, 220 + s * (10 + 78 * u) - (s > 0 ? 8 : -3), 88 + 106 * u - 2, 5, 5, '#ffffff', 1); circ(g, 220 + s * (10 + 78 * u) - (s > 0 ? 5 : -5), 88 + 106 * u, 2.6, '#b8c6da'); } if (f < 1) for (let i = 0; i < 8; i++) { const u = frac(t * 0.4 + i / 8); wash(g, 0.6 * (1 - u), () => circ(g, 180 + rnd(i, 3) * 80, 196 - 80 * u, 3, '#aebdd4')); } if (f > 0.05) say(g, 'camphor again', 122, 130, ink, 'right', 12.5, '800'); }
    } else if (w === 2) {
      const cx = 132, cy = 148, a = t * 9; circ(g, cx, cy, 98, '#dbe4f1', GROUND); circ(g, cx, cy, 88, '#f7faff');
      for (let i = 0; i < 4; i++) { g.save(); g.translate(cx, cy); g.rotate(a + i * Math.PI / 2); rect(g, 26, -10, 54, 20, '#ffffff', 8); g.save(); g.beginPath(); g.rect(28, -8, 50, 16); g.clip(); g.translate(28, 8); g.rotate(-Math.PI / 2); blend(g, k, 0, 0, 16, 50, f, 0); g.restore(); g.strokeStyle = GLASS; g.lineWidth = 2; g.strokeRect(27, -9, 52, 18); g.restore(); }
      circ(g, cx, cy, 14, SLATE); say(g, 'seen from above', cx, 270, ink, 'center', 12.5, '750');
      say(g, 'one tube', 330, 50, ink, 'center', 12.5, '750'); g.save(); g.beginPath(); g.moveTo(304, 66); g.lineTo(304, 236); g.quadraticCurveTo(306, 260, 330, 260); g.quadraticCurveTo(354, 260, 356, 236); g.lineTo(356, 66); g.closePath(); g.clip(); blend(g, k, 304, 92, 52, 168, f, t); g.restore();
      g.beginPath(); g.moveTo(304, 66); g.lineTo(304, 236); g.quadraticCurveTo(306, 260, 330, 260); g.quadraticCurveTo(354, 260, 356, 236); g.lineTo(356, 66); g.strokeStyle = GLASS; g.lineWidth = 3; g.stroke(); arrow(g, 376, 110, 376, 210, RED, 3); words(g, ['away from', 'the middle'], 366, 236, 16, '#b23a4c', 'left', 12.5);
    } else {
      blend(g, k, 132, 76, 176, 200, f, t, 'floc'); glass(g, 132, 52, 176, 224, 4);
      const drops = q * p.time < 1.2 && t; for (let i = 0; i < 7; i++) if (drops) rect(g, 196 + rnd(i, 1) * 50, 46 + 40 * frac(t * 0.8 + i / 7), 5, 5, '#ffffff', 1); say(g, 'a pinch of alum, stirred in', 14, 40, ink, 'left', 12.5, '750');
      if (k === 2 && f > 0.4) say(g, 'mud in clumps', 318, 262, ink, 'left', 12.5, '800'); if (k === 2 && f > 0.9) say(g, 'clear water', 318, 130, ink, 'left', 12.5, '800');
    }
  },
  b(g, p) {
    const k = Math.round(p.blend), w = Math.round(p.way), v = apart(p), ok = works(p);
    say(g, 'HOW MUCH IS SEPARATED', 20, 18, ink, 'left', 14, '900'); rect(g, 20, 34, 400, 24, '#e6edf8', 7); if (v > 0.3) rect(g, 20, 34, Math.max(8, 4 * v), 24, ok ? '#2fa58a' : ORANGE, 7); say(g, `${fmt(v)}% after ${mins(p)}`, 20, 76, ink, 'left', 14, '850');
    line(g, 20, 96, 420, 96, '#dfe8f5', 1.5);
    say(g, 'WHAT IS DIFFERENT?', 20, 114, ink, 'left', 14, '900');
    const rows = [['Which one is denser?', ['water', 'sand', 'clay', '—']], ['Does either turn to vapour as a solid?', ['no', 'camphor', 'no', 'no']], ['How large are the pieces?', ['drops', 'grains', '0.001 mm', 'single ions']]], use = [0, 1, 0, 2][w];
    rows.forEach(([a, b], i) => { const y = 138 + i * 27; if (i === use) rect(g, 14, y - 12, 412, 24, '#fff4d6', 6); say(g, a, 22, y, ink, 'left', 13, i === use ? '850' : '700'); say(g, b[k], 418, y, i === use ? '#8a6400' : muted, 'right', 13, '850'); });
    rect(g, 14, 224, 412, 60, ok ? '#e0faf2' : '#ffe9ec', 10); say(g, ok ? 'This way works' : 'This way doesn’t work', 28, 242, ok ? '#0b6b52' : '#b23a4c', 'left', 15, '900'); say(g, WHY[k][w], 28, 266, ink, 'left', 13, '750');
  },
  msg: p => Math.round(p.blend) === 3 ? 'What is dissolved doesn’t settle. Distil it, or let it crystallise.' : works(p) ? 'A method works when it uses a difference between the two substances.' : 'No difference that this method can use. Look for another one in the table.'
});
