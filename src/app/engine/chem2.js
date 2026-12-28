// The numbers behind the animations of batch 2: reading instruments (T1), chromatography on paper (C3) and in a column (A1),
// distillation (C3, A1) and the separation bench (C4). The predictions, the drawings and the descriptions all use these.

import { through } from './chem.js';

const pick = (list, i) => list[Math.max(0, Math.min(list.length - 1, Math.round(i)))];
const near = (v, step) => Math.round(v / step) * step;

// "Reading instruments". `full` is what the instrument reads at 100%; `mark` the smallest division and `read` the smallest
// step that can be read between the marks; `per` the units in 1 cm of the scale, and `back` how far the level lies behind the
// scale (cm). A burette's numbers grow downwards.
export const TOOLS = [
  { name: 'measuring cylinder', unit: 'mL', full: 100, mark: 1, read: 0.5, per: 5.5, back: 1.33, up: 1 },
  { name: 'burette', unit: 'mL', full: 50, mark: 0.1, read: 0.05, per: 1, back: 0.56, up: -1 },
  { name: 'thermometer', unit: '°C', full: 100, mark: 1, read: 0.5, per: 5, back: 0.3, up: 1 },
  { name: 'balance', unit: 'g', full: 50, mark: 0.01, read: 0.01 }
];
export const DISH = 31.4, EYE = 30;   // the empty dish on the balance (g), and the distance from the eye to the scale (cm)
export const toolOf = p => pick(TOOLS, p.tool);
export const trueOf = p => toolOf(p).full * p.amount / 100;
// Seen from above or below, the level lines up with a mark that is too high or too low (parallax).
export const slip = p => { const t = toolOf(p); return t.per ? p.eye * t.back / (EYE + t.back) : 0; };   // cm along the scale
export const reading = p => { const t = toolOf(p); return t.per ? near(trueOf(p) + t.up * t.per * slip(p), t.read) : near(trueOf(p) + (p.zero ? 0 : DISH), t.read); };
export const misread = p => reading(p) - trueOf(p);

// "Chromatography on paper". For each colour, the share of the solvent's way that it travels, in pure water and in pure
// alcohol. The values stand for one kind of paper; another paper gives others.
export const INKS = [
  { name: 'black felt pen', dyes: [['blue', '#2f63d8', 0.88, 0.5], ['pink', '#d8437f', 0.56, 0.34], ['yellow', '#e0a800', 0.26, 0.18]] },
  { name: 'green food colour', dyes: [['blue', '#2f8fd8', 0.86, 0.3], ['yellow', '#e0a800', 0.6, 0.14]] },
  { name: 'blue school ink', dyes: [['blue', '#2b4fc4', 0.72, 0.3]] },
  { name: 'permanent marker', dyes: [['blue', '#2f63d8', 0.004, 0.84], ['red', '#cf3b3b', 0.004, 0.62], ['yellow', '#e0a800', 0.004, 0.34]] },
  { name: 'spinach leaf', dyes: [['orange', '#e8862a', 0.004, 0.94], ['yellow', '#d8b400', 0.004, 0.76], ['green', '#3d9a45', 0.004, 0.52]] }
];
export const inkOf = p => pick(INKS, p.ink);
const logit = r => Math.log(r / (1 - r)), back = x => 1 / (1 + Math.exp(-x));
const between = (a, b, u) => back(logit(a) + (logit(b) - logit(a)) * u);
// Each colour's share of the solvent's way (its Rf; under a hundredth it doesn't move), and how far it has come (cm). With the start line under the solvent the
// ink washes off into the beaker, and nothing climbs.
export const rfs = p => inkOf(p).dyes.map(([, , w, a]) => { const r = between(w, a, p.alcohol / 100); return r < 0.01 ? 0 : r; });
export const climbed = p => rfs(p).map(r => p.line ? r * p.front : 0);
export const farthest = p => Math.max(...climbed(p));
// Patches less than half a centimetre apart look like one.
export const patches = p => { if (!p.line) return 0; const d = climbed(p).sort((a, b) => a - b); return d.reduce((n, v, i) => n + (i && v - d[i - 1] < 0.5 ? 0 : 1), 0); };

// "Distillation". 100 mL of a mixture is boiled, and the vapour cooled into a beaker. `low` is the liquid that boils first
// (`share` mL of the 100). VLE: the share of its molecules in the boiling liquid, in the vapour above it, and the
// temperature (°C), measured at ordinary pressure (Perry's Chemical Engineers' Handbook).
export const MIXES = [
  { name: 'salt water', low: 'water', high: 'salt', colour: '#cfe6f7' },
  { name: 'acetone and water', low: 'acetone', high: 'water', share: 50, vol: 73.5, colour: '#f7d3c2',
    vle: [[0, 0, 100], [0.01, 0.253, 87.8], [0.02, 0.425, 83], [0.05, 0.624, 76.5], [0.1, 0.755, 66.2], [0.2, 0.815, 62.1], [0.3, 0.83, 61], [0.4, 0.839, 60.4], [0.5, 0.849, 60], [0.6, 0.859, 59.5], [0.7, 0.874, 58.9], [0.8, 0.898, 58.2], [0.9, 0.935, 57.5], [0.95, 0.963, 57], [1, 1, 56.1]] },
  { name: 'alcohol and water', low: 'alcohol', high: 'water', share: 40, vol: 58.4, colour: '#e7d6f5',
    vle: [[0, 0, 100], [0.019, 0.17, 95.5], [0.0721, 0.3891, 89], [0.0966, 0.4375, 86.7], [0.1238, 0.4704, 85.3], [0.1661, 0.5089, 84.1], [0.2337, 0.5445, 82.7], [0.2608, 0.558, 82.3], [0.3273, 0.5826, 81.5], [0.3965, 0.6122, 80.7], [0.5079, 0.6564, 79.8], [0.5732, 0.6841, 79.3], [0.6763, 0.7385, 78.7], [0.7472, 0.7815, 78.4], [0.8943, 0.8943, 78.2], [1, 1, 78.3]] }
];
export const mixOf = p => pick(MIXES, p.mix);
const WATER = 18.07;   // mL of a mole of water
MIXES.forEach(m => { if (m.vle) { m.y = through(m.vle.map(q => [q[0], q[1]])); m.T = through(m.vle.map(q => [q[0], q[2]])); } });
const toVol = (x, m) => x * m.vol / (x * m.vol + (1 - x) * WATER);
const kept = {};
// The run of one distillation, mL by mL: [mL collected, temperature at the top, purity of what has been collected (%)]. Every
// step of the column boils and condenses the vapour once more.
export function runOf(p) {
  const m = mixOf(p), key = m.name + p.col; if (kept[key]) return kept[key];
  if (!m.vle) return kept[key] = Array.from({ length: 96 }, (_, i) => [i, 100, 100]);
  let low = m.share / m.vol, high = (100 - m.share) / WATER, got = 0, all = 0; const out = [], d = 0.1;
  for (let i = 0; i <= 950; i++) {
    let x = low / (low + high), T = 0; for (let k = 0; k <= p.col; k++) { T = m.T(x); x = m.y(x); }
    const v = toVol(x, m); if (i % 10 === 0) out.push([i / 10, T, 100 * (all ? got / all : v)]);
    const a = Math.min(low, d * v / m.vol), w = Math.min(high, (d - a * m.vol) / WATER); low = Math.max(1e-30, low - a); high = Math.max(1e-30, high - w); got += a * m.vol; all += a * m.vol + w * WATER;
  }
  return kept[key] = out;
}
const now = (p, k) => { const r = runOf(p), i = Math.min(r.length - 1, Math.floor(p.got)), j = Math.min(r.length - 1, i + 1); return r[i][k] + (r[j][k] - r[i][k]) * (p.got - i); };
export const headT = p => now(p, 1);
export const purity = p => now(p, 2);

// "A column of silica": the green juice of a leaf, washed through with a solvent (petroleum ether with some acetone). A colour
// that clings less to the silica travels faster. The share of the solvent's speed with 10% and with 60% of acetone:
export const BANDS = [['orange carotene', '#e8862a', 0.93, 0.98], ['green chlorophyll', '#3d9a45', 0.15, 0.85], ['yellow xanthophyll', '#d8b400', 0.05, 0.7]];
export const speeds = p => BANDS.map(([, , a, b]) => between(a, b, (p.acetone - 10) / 50));
export const VOID = 1.5;   // mL of solvent between the grains in each cm of the column
// The solvent poured (mL) when the middle of each band leaves the column, and half the width of the band (mL).
export const leaves = p => speeds(p).map(r => p.length * VOID / r);
export const halfWidth = (p, v) => 2 * v / Math.sqrt(9 * p.length);
export const lastOut = p => { const v = leaves(p); return v[2] + halfWidth(p, v[2]); };
// The clear solvent (mL) between the end of one band and the start of the next; below zero they overlap.
export const gapOf = p => { const v = leaves(p); return v[2] - halfWidth(p, v[2]) - v[1] - halfWidth(p, v[1]); };

// "The separation bench": four mixtures, four ways. How much is apart after some minutes (0 to 1), and why.
export const BLENDS = ['oil and water', 'camphor and sand', 'muddy water', 'salt water'];
export const WAYS = ['separating funnel', 'gentle heat, cool funnel', 'centrifuge', 'alum, then wait'];
const clamp = v => Math.max(0, Math.min(1, v));
const RATE = [
  [t => 1 - Math.exp(-t / 0.7), () => 0, t => clamp(t / 0.5), t => 1 - Math.exp(-t / 0.7)],
  [() => 0, t => clamp(t / 8), () => 0, () => 0],
  [t => t / 1900, () => 0, t => clamp(t / 2), t => clamp((t - 1) / 7)],
  [() => 0, () => 0, () => 0, () => 0]
];
export const apart = p => 100 * pick(RATE, p.blend)[Math.round(p.way)](p.time);
export const works = p => pick(RATE, p.blend)[Math.round(p.way)](10) > 0.5;
