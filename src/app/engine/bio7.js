// The numbers behind the animations of the unit on cycles and biotechnology: carbon in the air and rain on a hill (C19), a lake with too much
// fertiliser (C20), a fermenter (A3), and a gene put into a bacterium (A4). Simple, rounded models.

// ---------- C19: a carbon atom's journey ----------
export const PPM0 = 425, STAYS = 0.46, GT = 2.13;                        // ppm of carbon dioxide in 2025; share that stays in the air; thousand million tonnes of carbon in 1 ppm
export const perYear = p => (p.burn + p.woods) * STAYS / GT;             // ppm a year
export const ppm = (p, y = p.years) => Math.max(280, PPM0 + perYear(p) * y);
// ---------- C19: rain on a hill ----------
export const soaked = p => Math.min(p.rain, (10 + 0.9 * p.trees) * (1 - Math.exp(-p.rain / (10 + 0.9 * p.trees))));   // mm that leaves and soil take up
export const runOff = p => p.rain - soaked(p);                           // mm
const wave = (h, peak, width) => h <= 0 ? 0 : (h / peak) ** 2 * Math.exp(2 * (1 - h / peak)) / width;
export const river = (p, h = p.hours) => 20 + runOff(p) * 12 * wave(h, 4 + p.trees * 0.05, 4) + soaked(p) * 0.35 * (1 - Math.exp(-h / 20)) * Math.exp(-h / 400);   // height of the river in cm, h hours after the rain: a wave, and water from the springs
export const highest = p => { let m = 0; for (let h = 0; h <= 48; h += 0.25) m = Math.max(m, river(p, h)); return m; };

// ---------- C20: a lake that gets too much fertiliser ----------
const lakes = new Map();
function lake(feed, belt) {                                              // green algae (mg in a litre), oxygen in deep water (mg in a litre), each day
  const k = `${feed}|${belt}`; if (lakes.has(k)) return lakes.get(k);
  let N = 1 + feed * (1 - 0.8 * belt), A = 0.5, D = 0, O = 8; const out = [[A, O]], dt = 0.05;
  for (let i = 1; i <= 1600; i++) { const g = 0.45 * A * N / (N + 4), die = 0.06 * A * (1 + A / 30), rot = 0.1 * D; N = Math.max(0, N - g * 0.25 * dt); A += (g - die) * dt; D += (die - rot) * dt; O += (0.25 * (8 - O) - rot * 1.5) * dt; O = Math.max(0, O); if (i % 20 === 0) out.push([A, O]); }
  lakes.set(k, out); return out;
}
const of = j => (p, d = p.day) => { const r = lake(p.feed, Math.round(p.belt)), x = Math.max(0, Math.min(80, d)), i = Math.min(79, Math.floor(x)); return r[i][j] + (r[i + 1][j] - r[i][j]) * (x - i); };
export const algae = of(0), oxygen = of(1);
export const fishLeft = (p, d = p.day) => { let m = 9; for (let i = 0; i <= d; i++) m = Math.min(m, oxygen(p, i)); return Math.round(Math.max(0, Math.min(1, (m - 1) / 3)) * 10); };   // of 10 fish: below 4 mg they begin to die, at 1 mg none is left
