// The numbers behind the animations of batch 7, the air and chemical tests: from the chimney to the rain (X15), the ozone
// layer (X16), a gas nobody knows, and colours in the flame (X17).

const pick = (list, i) => list[Math.max(0, Math.min(list.length - 1, Math.round(i)))];

// ---------- X15: from the chimney to the rain ----------
// `coal` thousand tonnes a day with `sulfur` per cent of sulfur; `scrub` per cent of the sulfur dioxide is held back by lime.
// S (32) becomes SO2 (64), so its mass doubles. The model lets a day's gas come down with 10 mm of rain on 100 km × 100 km.
export const RAIN_L = 1e11;
export const so2Made = p => p.coal * 1000 * p.sulfur / 100 * 2;                    // tonnes a day
export const so2Held = p => so2Made(p) * p.scrub / 100;
export const so2Out = p => so2Made(p) - so2Held(p);
export const gypsumT = p => so2Held(p) * 172 / 64;                                 // CaSO4·2H2O (172) for each SO2 (64)
export const rainPh = p => -Math.log10(Math.pow(10, -5.6) + 2 * so2Out(p) * 1e6 / 64 / RAIN_L);   // clean rain: 5.6, from carbon dioxide

// ---------- X16: the ozone layer ----------
// The UV index for clear sky, from the height of the Sun and the thickness of the ozone in Dobson units (Madronich, 2007).
export const HOLE = 220;                                                            // thinner than this is called a hole
export const uvAt = (ozone, sun) => 12.5 * Math.pow(Math.sin(sun * Math.PI / 180), 2.42) * Math.pow(ozone / 300, -1.23);
export const uvIndex = p => uvAt(p.ozone, p.sun);
export const layerMm = p => p.ozone / 100;                                          // 100 Dobson units: 1 mm of pure ozone at the ground
export const UV_BANDS = [[3, 'low', '#5aa845'], [6, 'moderate', '#d9a21b'], [8, 'high', '#e07b2a'], [11, 'very high', '#c93c4c'], [Infinity, 'extreme', '#7a4fa8']];
export const uvBand = v => UV_BANDS.find(b => Math.round(v) < b[0]);

// ---------- X17: which gas is it? ----------
// Five tests, always in the same order, and what each gas does in them ('' once the tests before have shown which gas it is).
// The bottles hold the ten gases in a mixed order.
export const GAS_TESTS = ['its colour', 'damp litmus paper', 'a splint', 'limewater', 'purple permanganate'];
export const GASES = [
  ['CO2', 'carbon dioxide', ['none', 'red', 'goes out', 'milky', 'stays purple']], ['NH3', 'ammonia', ['none', 'blue', '', '', '']], ['O2', 'oxygen', ['none', 'no change', 'flares up', '', '']],
  ['SO2', 'sulfur dioxide', ['none', 'red', 'goes out', 'milky', 'loses its colour']], ['Cl2', 'chlorine', ['yellow-green', '', '', '', '']], ['H2', 'hydrogen', ['none', 'no change', 'pops', '', '']],
  ['HCl', 'hydrogen chloride', ['none', 'red', 'goes out', 'clear', '']], ['NO2', 'nitrogen dioxide', ['brown', '', '', '', '']], ['H2S', 'hydrogen sulfide', ['none', 'red', 'burns blue', '', '']], ['H2O', 'water vapour', ['none', 'no change', 'goes out', '', '']]
];
export const gasIn = p => pick(GASES, p.bottle);
// Does gas g behave like the one in the bottle in the first n tests?
export const alike = (g, p, n = Math.round(p.tests)) => g[2].slice(0, n).every((r, i) => r === gasIn(p)[2][i]);
export const stillFit = p => GASES.filter(g => alike(g, p));
export const fitCount = p => stillFit(p).length;

// ---------- X17: colours in the flame ----------
// The strongest line of each metal in nanometres, how bright it is beside sodium's (= 100), and the colour that is seen.
export const METALS = [
  ['Li', 'lithium', 671, 30, 'red', '#e2364a'], ['Na', 'sodium', 589, 100, 'yellow', '#f7b51e'], ['K', 'potassium', 766, 8, 'lilac', '#b48be0'],
  ['Ca', 'calcium', 622, 25, 'orange-red', '#ee6a2c'], ['Ba', 'barium', 524, 15, 'light green', '#9ccf5a'], ['Cu', 'copper', 510, 20, 'blue-green', '#2bb39a']
];
export const metalOf = p => pick(METALS, p.metal);
export const isSodium = p => metalOf(p)[0] === 'Na';
// Blue cobalt glass swallows yellow and orange, and lets the ends of the spectrum through.
export const passes = nm => nm >= 700 ? 0.8 : nm >= 650 ? 0.3 : nm >= 530 ? 0.002 : 0.05;
const seen = (nm, p) => Math.round(p.glass) ? passes(nm) : 1;
export const ownLight = p => isSodium(p) ? 0 : metalOf(p)[3] * (1 - p.salt / 100) * seen(metalOf(p)[2], p);
export const sodiumLight = p => 100 * (isSodium(p) ? 1 : p.salt / 100 * 20) * seen(589, p);     // 1% of common salt already shines a fifth as bright as pure salt
export const yellowShare = p => { const y = sodiumLight(p), o = ownLight(p); return y + o > 0 ? 100 * y / (y + o) : 0; };
export const lineNm = p => metalOf(p)[2];
