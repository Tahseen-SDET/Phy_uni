// The numbers behind the animations of the optional lessons X1, X2 and X4 to X8 of Grade 9 Biology: a seed that sprouts (X1), sugar with and
// without oxygen (X2), tests for food (X4), a plate (X5), a bite on its way (X6), an enzyme (X7), and the wall of the gut (X8).

const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
// ---------- X1: a seed that sprouts ----------
export const SEEDS2 = [{ name: 'bean', store: 360, germ: 40, green: 8 }, { name: 'maize', store: 260, germ: 30, green: 6 }];   // milligrams without water; days at the best warmth until the leaves are green
export const warmGerm = T => T <= 5 || T >= 42 ? 0 : T <= 28 ? (T - 5) / 23 : (42 - T) / 14;
export const growDays = (p, d = p.days) => Math.round(p.water) !== 1 ? 0 : d * warmGerm(p.temp);   // 0: dry, 1: damp, 2: under water (no air)
const seed = p => SEEDS2[Math.round(p.kind)];
export const storeLeft = (p, d) => seed(p).store * Math.exp(-((growDays(p, d) / 5.5) ** 2));
export const plantMass = (p, d) => { const s = seed(p), u = growDays(p, d); return s.germ + 0.6 * (s.store - storeLeft(p, d)) + (u > s.green ? 14 * (u - s.green) ** 1.3 : 0); };   // 0.4 of what is used is breathed out
export const dryMass = (p, d) => storeLeft(p, d) + plantMass(p, d);
export const rootLong = (p, d) => { const u = growDays(p, d); return u < 1 ? 0 : 9 * (u - 1) ** 1.15; };   // mm
export const sproutStage = p => { const u = growDays(p), b = Math.round(p.kind) === 0; return Math.round(p.water) === 0 ? 'dry: it sleeps' : Math.round(p.water) === 2 ? 'no air: it drowns' : !warmGerm(p.temp) ? (p.temp < 20 ? 'too cold: it waits' : 'too hot: it dies') : u < 1 ? 'it drinks and swells' : u < 3 ? 'the root comes out first' : u < (b ? 5 : 4) ? (b ? 'the stem pushes up as a hook' : 'a spear pushes up') : u < seed(p).green ? 'the leaves open' : 'green leaves make food'; };

// ---------- X2: sugar with and without oxygen ----------
// 1 g of glucose needs 0.8 L of oxygen and then gives 16 kJ. Without it muscle makes 1 g of lactic acid (0.83 kJ), yeast 0.51 g of alcohol (1.2 kJ).
export const O2G = 0.8, FULL = 16, POOR = [0.83, 1.2];
export const burnt = p => Math.min(p.sugar, p.oxygen / O2G), unburnt = p => p.sugar - burnt(p);
export const energy = p => FULL * burnt(p) + POOR[Math.round(p.cells)] * unburnt(p);
export const co2 = p => O2G * burnt(p) + (Math.round(p.cells) ? 0.267 * unburnt(p) : 0);
export const lactic = p => Math.round(p.cells) ? 0 : unburnt(p), alcohol = p => Math.round(p.cells) ? 0.511 * unburnt(p) : 0;

// ---------- X4: tests for food ----------
// Grams in 100 g as eaten: starch, sugar that turns Benedict's solution red, other sugar, protein, fat; vitamin C in milligrams. Rounded.
export const FOODS = [
  { name: 'boiled rice', c: [28, 0, 0, 2.7, 0.3, 0], tint: '#f4f1e6' }, { name: 'cooked moong dal', c: [14, 0, 1, 7, 0.4, 0], tint: '#e3c65a' }, { name: 'ripe banana', c: [3, 10, 2, 1, 0.3, 9], tint: '#f3e3a0' }, { name: 'milk', c: [0, 5, 0, 3.4, 4, 0], tint: '#fbfaf5' },
  { name: 'egg white', c: [0, 0, 0, 11, 0.2, 0], tint: '#f3f0dd' }, { name: 'groundnut', c: [5, 0, 4, 26, 49, 0], tint: '#dcb584' }, { name: 'lemon juice', c: [0, 2, 0, 0.4, 0.2, 40], tint: '#f2eda6' }, { name: 'sugar water', c: [0, 0, 10, 0, 0, 0], tint: '#eef5fb' }];
export const TESTS = [{ name: 'iodine', finds: 'starch', i: 0 }, { name: 'Benedict, heated', finds: 'glucose and its like', i: 1 }, { name: 'biuret', finds: 'protein', i: 3 }, { name: 'alcohol, then water', finds: 'fat', i: 4 }, { name: 'DCPIP', finds: 'vitamin C', i: 5 }];
export const vitC = (p, m = p.boil) => FOODS[Math.round(p.food)].c[5] * Math.exp(-m / 30);          // mg in 100 mL after m minutes of boiling
export const dropsC = (p, m = p.boil) => { const v = vitC(p, m); return v ? 500 / v : 0; };          // drops that take the colour out of 1 mL of DCPIP
export const amountOf = p => { const t = TESTS[Math.round(p.test)]; return t.i === 5 ? vitC(p) : FOODS[Math.round(p.food)].c[t.i]; };
export const shows = p => { const t = Math.round(p.test), a = amountOf(p); return t === 0 ? (a >= 1 ? ['blue-black', '#22264f'] : ['stays brown', '#b9772a']) : t === 1 ? (a < 0.2 ? ['stays blue', '#3f8fdc'] : a < 1 ? ['green', '#6fae5a'] : a < 3 ? ['yellow to orange', '#e6a92f'] : ['brick red', '#b8452a']) : t === 2 ? (a < 0.8 ? ['stays blue', '#6fa9e6'] : a < 3 ? ['pale violet', '#b39be0'] : ['violet', '#7a4fc0']) : t === 3 ? (a < 1 ? ['stays clear', '#e6f1f8'] : ['milky', '#ffffff']) : a < 1 ? ['stays blue', '#3552b8'] : ['the blue goes', '#f6f3e4']; };
export const found = p => { const t = Math.round(p.test), a = amountOf(p); return a >= (t === 1 ? 0.2 : t === 2 ? 0.8 : 1); };

// ---------- X5: a plate for one day ----------
// Besides rice and roti: bowls of dal, bowls of greens, glasses of milk, fruits; tea with the meals or not. Shares of what a growing body needs.
const PER = { protein: [26, 7, 2, 8, 1, 45], calcium: [60, 30, 120, 290, 25, 1000], vitA: [20, 10, 420, 80, 90, 900], vitC: [0, 1, 20, 2, 60, 70], fibre: [14, 5, 4, 0, 4, 30] };   // rice and roti, a bowl of dal, of greens, a glass of milk, a fruit; need in a day
export const share = (k, p) => { const a = PER[k]; return clamp((a[0] + a[1] * p.dal + a[2] * p.greens + a[3] * p.milk + a[4] * p.fruit) / a[5], 0, 1); };
export const ironEaten = p => 6 + 1.6 * p.dal + 2 * p.greens + 0.1 * p.milk + 0.3 * p.fruit;         // mg
export const ironShare = p => { const C = 20 * p.greens * 0.3 + 60 * p.fruit; return 5 * (1 + 2 * C / (C + 50)) * (Math.round(p.tea) ? 0.45 : 1); };   // per cent that gets into the blood
export const ironIn = p => ironEaten(p) * ironShare(p) / 100, IRON = 1.5;                             // mg; about what a growing body uses up in a day

// ---------- X6: a bite on its way ----------
export const MEALS = ['porridge and fruit', 'rice and dal', 'something fried'], STOMACH = [2, 3, 5], LARGE = [44, 22];   // hours in the stomach; in the large intestine with little fibre, with much
export const STATIONS = ['mouth', 'food pipe', 'stomach', 'small intestine', 'large intestine', 'out'];
export function station(p, h = p.hours) {                                // [which, how far along it from 0 to 1]
  const S = STOMACH[Math.round(p.meal)], L = LARGE[Math.round(p.fibre)];
  return h < 0.015 ? [0, h / 0.015] : h < 0.018 ? [1, (h - 0.015) / 0.003] : h < S ? [2, h / S] : h < S + 4 ? [3, (h - S) / 4] : h < S + 4 + L ? [4, (h - S - 4) / L] : [5, 1];
}
const START = [0, 0.1, 0.35, 0.6, 6.6, 8.1], LONG = [0.1, 0.25, 0.25, 6, 1.5, 0];
export const wayDone = (p, h) => { const [i, f] = station(p, h); return START[i] + LONG[i] * f; };   // metres

// ---------- X7: an enzyme ----------
export const ENZ = [{ name: 'amylase (saliva)', food: 'starch', best: 7, w: 1.7 }, { name: 'pepsin (stomach)', food: 'protein', best: 2, w: 1.4 }, { name: 'trypsin (small intestine)', food: 'protein', best: 8, w: 1.6 }];
const whole = T => 1 / (1 + Math.exp((T - 43) / 1.8)), TOP = Math.max(...Array.from({ length: 81 }, (_, T) => 2 ** ((T - 37) / 10) * whole(T)));
export const inShape = p => Math.round(p.boiled) ? 0 : whole(p.temp) * (Math.abs(p.ph - ENZ[Math.round(p.kind)].best) > 4 ? 0.1 : 1);   // share of the enzymes that still have their shape
export const rateE = (p, T = p.temp, ph = p.ph) => { if (Math.round(p.boiled)) return 0; const e = ENZ[Math.round(p.kind)]; return 100 * 2 ** ((T - 37) / 10) * whole(T) / TOP * Math.exp(-(((ph - e.best) / e.w) ** 2)); };   // per cent of the best
export const minutesE = p => { const r = rateE(p); return r < 1 ? 0 : 200 / r; };                     // until all the food in the tube is cut; 0: never

// ---------- X8: the wall of the gut ----------
export const WALLS = ['a smooth tube', 'with folds', 'with folds and villi', 'with folds, villi and microvilli'], TIMES = [1, 1.6, 10.4, 135];
export const areaM = p => Math.PI * 0.025 * TIMES[Math.round(p.wall)];                                // m² in each metre
export const area = p => areaM(p) * p.long;
export const leftAt = (p, x = p.long) => 100 * Math.exp(-0.283 * areaM(p) * (Math.round(p.blood) ? 1 : 0.06) * x);   // per cent of the sugar that is still in the gut after x metres
export const takenUp = p => 100 - leftAt(p);
