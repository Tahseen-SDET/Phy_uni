// The numbers behind the animations of batch 4, how atoms join: reactions on a balance and fixed proportions (C9), sharing
// electrons (C10), the octet rule and its exceptions (A4), salt on a battery and electrons that change hands (C11), masses in
// a formula (C13), a metal wire (A5), and a dissolving tablet (T2).
import { MOLS, OUTER, atomsOf, dotsAnswer } from './lewis.js';

const pick = (list, i) => list[Math.max(0, Math.min(list.length - 1, Math.round(i)))];
const gcd = (a, b) => b ? gcd(b, a % b) : a;

// "A reaction on a balance". Masses in grams: what goes in and what comes out. `air` is oxygen that comes from the air around
// (or in the closed jar), `gas` what leaves an open one.
export const FLASK = 120;
export const CHANGES = [
  { name: 'baking soda in vinegar', short: 'soda in vinegar', on: [['vinegar', 120], ['baking soda', 8.4]], air: 0, out: [['liquid', 124], ['carbon dioxide', 4.4]], gas: 4.4 },
  { name: 'two clear solutions that turn milky', short: 'two solutions', on: [['first solution', 55.3], ['second solution', 55.6]], air: 0, out: [['salt water', 105.9], ['chalk', 5]], gas: 0 },
  { name: 'steel wool that glows', short: 'steel wool', on: [['iron', 5.6]], air: 2.4, out: [['iron oxide', 8]], gas: 0 },
  { name: 'a candle that burns', short: 'a candle', on: [['wax', 1.4]], air: 4.8, out: [['carbon dioxide', 4.4], ['water vapour', 1.8]], gas: 6.2 }
];
export const changeOf = p => pick(CHANGES, p.react);
const sum = list => list.reduce((n, x) => n + x[1], 0);
export const onPan = p => sum(changeOf(p).on);
export const balance = p => { const c = changeOf(p), d = p.done / 100; return FLASK + onPan(p) + (p.lid ? c.air : d * (c.air - c.gas)); };
export const allBefore = p => onPan(p) + changeOf(p).air;

// "Fixed proportions": two elements join in one ratio by mass; what is too much is left over.
export const JOINS = [
  { name: 'water', f: 'H₂O', a: 'hydrogen', b: 'oxygen', ra: 1, rb: 8 },
  { name: 'carbon dioxide', f: 'CO₂', a: 'carbon', b: 'oxygen', ra: 3, rb: 8 },
  { name: 'copper oxide', f: 'CuO', a: 'copper', b: 'oxygen', ra: 4, rb: 1 },
  { name: 'magnesium oxide', f: 'MgO', a: 'magnesium', b: 'oxygen', ra: 3, rb: 2 },
  { name: 'iron sulfide', f: 'FeS', a: 'iron', b: 'sulfur', ra: 7, rb: 4 }
];
export const joinOf = p => pick(JOINS, p.join);
export const used = p => { const j = joinOf(p), n = Math.min(p.a / j.ra, p.b / j.rb); return { a: n * j.ra, b: n * j.rb, made: n * (j.ra + j.rb) }; };
export const made = p => used(p).made;

// "Sharing electrons": the same number of shared pairs in every bond of a molecule, and what the marked atom then has round it.
export const SHARERS = ['H2', 'Cl2', 'O2', 'N2', 'HCl', 'H2O', 'NH3', 'CH4', 'CO2'];
export const sharerOf = p => pick(SHARERS, p.mol);
export const markOf = m => { const at = atomsOf(m), i = at.findIndex((s, k) => s !== 'H' && MOLS[m][2].filter(l => l[0] === k || l[1] === k).length === Math.max(...at.map((_, q) => MOLS[m][2].filter(l => l[0] === q || l[1] === q).length))); return Math.max(0, i); };
export const bondsAt = (m, i) => MOLS[m][2].filter(l => l[0] === i || l[1] === i).length;
export const ownOf = s => OUTER[s];
export const aroundAt = (m, i, pairs) => OUTER[atomsOf(m)[i]] + bondsAt(m, i) * Math.round(pairs);
export const around = p => { const m = sharerOf(p); return aroundAt(m, markOf(m), p.pairs); };
export const rightPairs = m => dotsAnswer(m).links[0];

// "Eight, fewer or more": a middle atom with a number of fluorine atoms on it. `known`: the ones that chemists have in bottles.
export const CENTRES = [
  { s: 'Be', name: 'beryllium', known: [2] }, { s: 'B', name: 'boron', known: [3] }, { s: 'C', name: 'carbon', known: [4] }, { s: 'N', name: 'nitrogen', known: [3] }, { s: 'O', name: 'oxygen', known: [2] },
  { s: 'P', name: 'phosphorus', known: [3, 5] }, { s: 'S', name: 'sulfur', known: [4, 6] }, { s: 'Cl', name: 'chlorine', known: [1, 3, 5] }, { s: 'Xe', name: 'xenon', known: [2, 4, 6] }
];
export const centreOf = p => pick(CENTRES, p.centre);
export const fluorines = p => Math.min(Math.round(p.bonds), OUTER[centreOf(p).s]);   // an atom can't share more electrons than it has
export const roundCentre = p => OUTER[centreOf(p).s] + fluorines(p);
export const smallAtom = s => ['Be', 'B', 'C', 'N', 'O'].includes(s);   // second shell outside: room for 8, no more

// "Salt and sugar on a battery": current in milliamperes for each volt.
export const STUFFS = ['salt', 'sugar'], STATES = ['a dry crystal', 'dissolved in water', 'melted'];
const CONDUCTS = [[0, 20, 60], [0, 0, 0]];
export const cellCurrent = p => pick(pick(CONDUCTS, p.stuff), p.state) * p.volts;

// "Electrons that change hands".
export const GIVERS = [['Li', 1, 'lithium'], ['Na', 1, 'sodium'], ['K', 1, 'potassium'], ['Mg', 2, 'magnesium'], ['Ca', 2, 'calcium'], ['Al', 3, 'aluminium']];
export const TAKERS = [['F', 1, 'fluorine', 'fluoride'], ['Cl', 1, 'chlorine', 'chloride'], ['O', 2, 'oxygen', 'oxide'], ['S', 2, 'sulfur', 'sulfide'], ['N', 3, 'nitrogen', 'nitride']];
export const swap = p => { const m = pick(GIVERS, p.metal), n = pick(TAKERS, p.taker), g = gcd(m[1], n[1]); return { m, n, metals: n[1] / g, takers: m[1] / g, moved: m[1] * n[1] / g }; };
export const moved = p => swap(p).moved;

// "Inside a metal wire": copper resists more as it gets hotter (0.39% for each degree).
export const wireR = p => 2 * (1 + 0.0039 * (p.temp - 20));
export const wireI = p => p.volts / wireR(p);

// "Masses in a formula": carbon, hydrogen and oxygen atoms.
const NAMED = { '0,2,0': 'hydrogen', '0,0,2': 'oxygen', '0,0,3': 'ozone', '0,2,1': 'water', '0,2,2': 'hydrogen peroxide', '1,0,1': 'carbon monoxide', '1,0,2': 'carbon dioxide', '1,4,0': 'methane, in biogas', '2,4,0': 'ethene', '3,8,0': 'propane, in cooking gas', '4,10,0': 'butane, in cooking gas', '2,6,1': 'ethanol, or alcohol', '2,4,2': 'acetic acid, in vinegar', '3,6,1': 'acetone', '6,8,7': 'citric acid, in lemons', '6,8,6': 'vitamin C', '6,12,6': 'glucose', '12,22,11': 'cane sugar' };
const whole = p => [p.c, p.h, p.o].map(Math.round);
export const compound = p => NAMED[whole(p).join(',')] || '';
export const fmassOf = p => { const [c, h, o] = whole(p); return 12 * c + h + 16 * o; };
export const carbonShare = p => { const m = fmassOf(p); return m ? 1200 * Math.round(p.c) / m : 0; };

// "How fast does a tablet dissolve?" Seconds. Hotter water and smaller pieces are faster; no two tries are quite the same.
export const PIECES = ['whole', 'in halves', 'in quarters', 'crushed'];
const smooth = p => 64 * Math.pow(2, (20 - p.temp) / 20) * [1, 0.8, 0.63, 0.25][Math.max(0, Math.min(3, Math.round(p.pieces)))];
const SPREAD = [0.05, -0.08, 0.02, 0.09, -0.05];
export const tryTime = (p, i) => smooth(p) * (1 + SPREAD[(i + Math.round(p.temp / 5) + 2 * Math.round(p.pieces)) % 5]);
export const tablets = p => [1, 2, 3, 4, 5].map(i => tryTime(p, i));
export const meanTime = p => tablets(p).reduce((a, b) => a + b, 0) / 5;
