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

// ---------- A3: a fermenter ----------
const tanks = new Map(), warmthOf = T => T <= 8 || T >= 48 ? 0 : T <= 37 ? ((T - 8) / 29) ** 1.6 : (48 - T) / 11;
function tank(temp, sugar, air) {                                        // bacteria and sugar (grams in a litre), every half hour
  const k = `${temp}|${sugar}|${air}`; if (tanks.has(k)) return tanks.get(k);
  let X = 0.01, S = sugar; const out = [[X, S]], dt = 0.01, top = 1.1 * warmthOf(temp) * (air ? 1 : 0.5), yield_ = air ? 0.5 : 0.1;
  for (let i = 1; i <= 3600; i++) { const g = top * (1 - Math.exp(-i * dt / 2)) ** 2 * S / (S + 0.3) * X; S = Math.max(0, S - g / yield_ * dt); X = Math.max(0, X + (g - (S < 0.1 ? 0.045 : temp >= 48 ? 0.3 : 0.002) * X) * dt); if (i % 50 === 0) out.push([X, S]); }
  tanks.set(k, out); return out;
}
const tk = j => (p, h = p.hours) => { const r = tank(p.temp, p.sugar, Math.round(p.air)), x = Math.max(0, Math.min(72, h * 2)), i = Math.min(71, Math.floor(x)); return r[i][j] + (r[i + 1][j] - r[i][j]) * (x - i); };
export const germs = tk(0), sugarLeft = tk(1), speedOf = p => warmthOf(p.temp) * (Math.round(p.air) ? 1 : 0.5);
export const phase = (p, h = p.hours) => h < 2 ? 'waking up' : sugarLeft(p, h) > 0.5 ? (speedOf(p) ? 'doubling again and again' : 'nothing grows') : h < 14 && germs(p, h) > 0.96 * Math.max(germs(p, h - 1), germs(p, h)) ? 'the sugar is used up' : 'dying off';

// ---------- A4: a gene is put into a bacterium ----------
export const SCISSORS = [{ name: 'EcoRI', end: 'AATT' }, { name: 'BamHI', end: 'GATC' }, { name: 'HindIII', end: 'AGCT' }];
export const joined = p => Math.round(p.gene) === Math.round(p.ring) && Math.round(p.glue) === 1;
export const clonesOf = h => { const q = 2 ** (h * 2), K = 1e6; return K * q / (K - 1 + q); };   // bacteria from one, doubling every half hour, room for a million in the drop
export const insulin = (p, h = p.hours) => joined(p) ? 50 * clonesOf(h) / 1e6 : 0;   // mg in a litre

// ---------- T2: seeds in salt water ----------
export const DISH = [5, 10, 20, 50, 100], warmSeed = T => T <= 8 || T >= 42 ? 0 : T <= 30 ? ((T - 8) / 22) ** 1.2 : 1 - ((T - 30) / 12) ** 2;
export const rootTrue = p => 30 * warmSeed(p.temp) * Math.max(0, 1 - 0.85 * p.salt);   // mm after three days: the mean of very many seeds
const dice = (a, b, c, d) => { let h = (a * 374761393 + b * 668265263 + c * 1274126177 + d * 2147483629) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); h = Math.imul(h ^ (h >>> 16), 2246822519); return ((h ^ (h >>> 14)) >>> 0) / 4294967296; };
const dishes = new Map();
export function dish(p) {                                                // the root of each seed in one dish, in mm; 0 = not sprouted
  const n = DISH[Math.round(p.seeds)], S = Math.round(p.salt * 20), T = Math.round(p.temp), t = Math.round(p.turn) + 1, k = `${n}|${S}|${T}|${t}`; if (dishes.has(k)) return dishes.get(k);
  const m = rootTrue(p), up = 0.92 * (m > 0.5 ? 1 - 0.35 * p.salt : 0), out = Array.from({ length: n }, (_, i) => { const a = dice(i, t, S, T), b = dice(i + 211, t + 5, S, T), c = dice(i + 503, t + 9, S, T); return c < up ? Math.max(1, m * (1 + 0.34 * Math.sqrt(-2 * Math.log(a + 1e-9)) * Math.cos(2 * Math.PI * b))) : 0; });
  dishes.set(k, out); return out;
}
export const sprouted = p => dish(p).filter(Boolean).length;
export const rootMean = p => { const r = dish(p).filter(Boolean); return r.length ? r.reduce((a, b) => a + b, 0) / r.length : 0; };
