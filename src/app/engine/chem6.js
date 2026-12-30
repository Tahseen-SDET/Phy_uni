// The numbers behind the animations of batch 6, water, gases, hydrogen and giant structures: a gas that spreads (X1), water
// in crystals (X5), soap in hard water (X6), a waterworks (X7), giant structures (X10), metals in water and acid (X11),
// hydrogen from coke and steam (X12), and the gas laws (X14).

const pick = (list, i) => list[Math.max(0, Math.min(list.length - 1, Math.round(i)))], clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));

// ---------- X1: a gas spreads ----------
// Relative molecular mass, and how fast it diffuses through air at 20 °C, in cm²/s (measured values, rounded).
export const SPREADERS = [
  { name: 'hydrogen', f: 'H2', m: 2, d: 0.76, c: '#7487a8' }, { name: 'ammonia', f: 'NH3', m: 17, d: 0.22, c: '#3f6deb' },
  { name: 'carbon dioxide', f: 'CO2', m: 44, d: 0.16, c: '#536b88' }, { name: 'bromine', f: 'Br2', m: 160, d: 0.10, c: '#b5562a' }
];
export const spreaderOf = p => pick(SPREADERS, p.gas);
export const howFar = (s, temp, min) => Math.sqrt(2 * s.d * Math.pow((temp + 273) / 293, 1.75) * min * 60);   // cm; one particle in three has come farther
export const spreadCm = p => howFar(spreaderOf(p), p.temp, p.time);
export const flies = p => Math.sqrt(8 * 8.314 * (p.temp + 273) / (Math.PI * spreaderOf(p).m / 1000));       // mean speed of its particles, m/s

// ---------- X5: water in crystals ----------
// `water`: the part of the crystals' mass that goes on heating (from the relative masses). Gypsum loses three quarters of its water.
export const HYDRATES = [
  { name: 'copper sulfate crystals', f: 'CuSO4', n: 5, water: 90 / 249.5, from: '#2f6fd6', to: '#f1f3f7', after: 'anhydrous copper sulfate', look: ['blue', 'white'] },
  { name: 'cobalt chloride crystals', f: 'CoCl2', n: 6, water: 108 / 238, from: '#e0679a', to: '#3f63c9', after: 'anhydrous cobalt chloride', look: ['pink', 'blue'] },
  { name: 'washing soda crystals', f: 'Na2CO3', n: 10, water: 180 / 286, from: '#cfe0f1', to: '#ffffff', after: 'anhydrous sodium carbonate', look: ['clear', 'white'] },
  { name: 'gypsum', f: 'CaSO4', n: 2, water: 27 / 172, from: '#d9cfbd', to: '#ffffff', after: 'plaster of Paris', look: ['pale', 'white'] }
];
export const hydrateOf = p => pick(HYDRATES, p.salt);
export const driven = p => clamp(p.time / (0.5 * p.mass + 1));          // part of that water that has gone; the flame gives the same heat all the time
export const waterG = p => p.mass * hydrateOf(p).water * driven(p);
export const leftG = p => p.mass - waterG(p);

// ---------- X6: soap in hard water ----------
// Hardness in mg of calcium carbonate per litre, [goes on boiling, stays]. One drop of soap takes 20 mg/L out of the tube.
export const WATERS = [{ name: 'rain water', hard: [0, 0] }, { name: 'water from limestone', hard: [240, 0] }, { name: 'water from gypsum', hard: [0, 240] }, { name: 'water from a borehole', hard: [200, 200] }];
export const TREATS = ['as it is', 'boiled and filtered', 'with washing soda', 'through an ion exchanger'];
export const waterOf = p => pick(WATERS, p.water);
export const hardness = p => { const [a, b] = waterOf(p).hard, k = Math.round(p.treat); return k === 0 ? a + b : k === 1 ? Math.min(a, 20) + b : k === 2 ? Math.min(a + b, 20) : 0; };
export const wasted = p => hardness(p) / 20;                            // drops of soap that only make scum
export const foam = p => clamp(0.5 * (p.drops - wasted(p)), 0, 8);      // cm

// ---------- X7: a waterworks ----------
// What each step leaves, as a part of what came in. Typical values for a town's works, rounded.
export const STAGES = [
  { name: 'river water', solids: 1, smell: 1, germs: 1 }, { name: 'after alum and settling', solids: 0.1, smell: 0.9, germs: 0.3 }, { name: 'after the sand filter', solids: 0.05, smell: 0.9, germs: 0.05 },
  { name: 'after the carbon', solids: 0.5, smell: 0.1, germs: 1 }, { name: 'after the chlorine', solids: 1, smell: 1, germs: 1 }
];
const upTo = (p, what) => STAGES.slice(0, Math.round(p.stage) + 1).reduce((v, s) => v * s[what], 1);
export const solidsAt = p => p.mud * upTo(p, 'solids');                 // mg/L
export const smellAt = p => 100 * upTo(p, 'smell');
export const freeChlorine = p => Math.round(p.stage) < 4 ? 0 : Math.max(0, p.dose - 0.3 - 0.1 * solidsAt(p));      // mg/L left; dirt uses some up
export const germsAt = p => { const g = 50000 * upTo(p, 'germs') * Math.pow(10, -8 * freeChlorine(p)); return g < 1 ? 0 : g; };   // in 100 mL
export const isSafe = p => germsAt(p) === 0 && solidsAt(p) < 5 && freeChlorine(p) >= 0.2;

// ---------- X10: giant structures ----------
// Bonds of each atom, °C at which it comes apart, hardness on Mohs' scale. Diamond and graphite without air.
export const SOLIDS = [
  { name: 'diamond', what: 'carbon', bonds: 4, apart: 1700, hard: 10, lamp: false, end: 'turns to graphite' }, { name: 'graphite', what: 'carbon', bonds: 3, apart: 3600, hard: 1.5, lamp: true, end: 'turns to gas' },
  { name: 'silica', what: 'silicon and oxygen', bonds: 4, apart: 1710, hard: 7, lamp: false, end: 'melts' }, { name: 'iodine', what: 'small molecules', bonds: 1, apart: 114, hard: 1.5, soft: 'soft', lamp: false, end: 'melts' }
];
export const solidOf = p => pick(SOLIDS, p.solid);
export const apartAt = p => solidOf(p).apart;
export const bondsOf = p => solidOf(p).bonds;
export const holds = p => p.temp < apartAt(p);

// ---------- X11: metals in water and acid ----------
// From the most to the least reactive; how fast each one makes hydrogen, per minute, in cold water, steam and dilute acid.
// `null`: nobody may try it, it explodes. The piece could make 100 mL.
export const FIZZ = [
  ['K', 'potassium', [30, null, null]], ['Na', 'sodium', [10, null, null]], ['Ca', 'calcium', [1.5, null, 8]], ['Mg', 'magnesium', [0.005, 3, 3]], ['Al', 'aluminium', [0, 0.35, 0.35]], ['Zn', 'zinc', [0, 0.5, 0.6]], ['Fe', 'iron', [0, 0.2, 0.2]], ['Cu', 'copper', [0, 0, 0]]
];
export const LIQUIDS = ['cold water', 'steam', 'dilute acid'];
export const fizzer = p => pick(FIZZ, p.metal);
export const fizzRate = p => pick(fizzer(p)[2], p.liquid);
export const tooWild = p => fizzRate(p) === null;
export const gasMl = p => 100 * (1 - Math.exp(-(tooWild(p) ? 60 : fizzRate(p)) * p.time));

// ---------- X12: hydrogen from coke and steam ----------
// C + H2O → CO + H2, then CO + H2O → CO2 + H2 for `shift` per cent of the CO. Masses in tonnes for `coke` tonnes of carbon.
export const WASHES = ['not washed', 'washed with water', 'water, then copper solution'];
export const hydrogenT = p => p.coke / 12 * 2 * (1 + p.shift / 100);
export const co2T = p => p.coke / 12 * 44 * p.shift / 100;
export const mixOfGas = p => { const x = p.shift / 100, w = Math.round(p.wash), g = [1 + x, w > 1 ? 0 : 1 - x, w > 0 ? 0 : x], s = g[0] + g[1] + g[2]; return g.map(v => 100 * v / s); };   // % by volume: H2, CO, CO2
export const pureH2 = p => mixOfGas(p)[0];

// ---------- X14: the gas laws ----------
// 300 cm³ at 100 kPa and 27 °C (300 K): P × V ÷ T stays 100.
export const kelvinOf = p => p.temp + 273;
export const gasCm3 = p => 100 * kelvinOf(p) / p.press;
export const litres = p => gasCm3(p) / 1000;
