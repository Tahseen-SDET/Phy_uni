// The numbers behind the animations of batch 5, equations, reactions and the periodic table: balancing an equation (X2),
// four kinds of reaction (X3), heat in a cup (X4), the first twenty elements in their table (X8), families of elements
// (X9), and metals that change places in a solution (X13).

const pick = (list, i) => list[Math.max(0, Math.min(list.length - 1, Math.round(i)))];

// ---------- X2: balance it ----------
// Each formula with its atoms; `right` are the smallest whole numbers that work, left side first.
export const SPLIT = { H2: { H: 2 }, O2: { O: 2 }, N2: { N: 2 }, H2O: { H: 2, O: 1 }, NH3: { N: 1, H: 3 }, CH4: { C: 1, H: 4 }, CO2: { C: 1, O: 2 }, Mg: { Mg: 1 }, MgO: { Mg: 1, O: 1 }, Fe2O3: { Fe: 2, O: 3 }, CO: { C: 1, O: 1 }, Fe: { Fe: 1 }, C3H8: { C: 3, H: 8 } };
export const EQS = [
  { name: 'burning magnesium', l: ['Mg', 'O2'], r: ['MgO'], right: [2, 1, 2] },
  { name: 'making water', l: ['H2', 'O2'], r: ['H2O'], right: [2, 1, 2] },
  { name: 'making ammonia', l: ['N2', 'H2'], r: ['NH3'], right: [1, 3, 2] },
  { name: 'burning biogas', l: ['CH4', 'O2'], r: ['CO2', 'H2O'], right: [1, 2, 1, 2] },
  { name: 'winning iron', l: ['Fe2O3', 'CO'], r: ['Fe', 'CO2'], right: [1, 3, 2, 3] },
  { name: 'burning cooking gas', l: ['C3H8', 'O2'], r: ['CO2', 'H2O'], right: [1, 5, 3, 4] }
];
export const eqOf = p => pick(EQS, p.eq);
// The four sliders, for the formulas that the equation has: [formula, number, side].
export const terms = p => { const e = eqOf(p), n = [p.a, p.b, p.c, p.d].map(Math.round); return [...e.l.map((f, i) => [f, n[i], 'l']), ...e.r.map((f, i) => [f, n[e.l.length + i], 'r'])]; };
export const countUp = p => {
  const out = {}; for (const [f, n, side] of terms(p)) for (const [el, k] of Object.entries(SPLIT[f])) { out[el] = out[el] || { l: 0, r: 0 }; out[el][side] += n * k; }
  return out;
};
export const wrong = p => Object.values(countUp(p)).reduce((s, x) => s + Math.abs(x.l - x.r), 0);
const gcd = (a, b) => b ? gcd(b, a % b) : a;
export const smallest = p => terms(p).map(t => t[1]).reduce(gcd) === 1;

// ---------- X3: four kinds of reaction ----------
// `n` pairs (or compounds) at the start, `done` per cent of them have reacted: how many separate pieces there are.
export const KINDS = [
  { name: 'combination', say: 'A + B → AB', like: 'magnesium + oxygen → magnesium oxide', before: 2, after: 1 },
  { name: 'decomposition', say: 'AB → A + B', like: 'limestone → quicklime + carbon dioxide', before: 1, after: 2 },
  { name: 'displacement', say: 'A + BC → AC + B', like: 'iron + copper sulfate → iron sulfate + copper', before: 2, after: 2 },
  { name: 'double displacement', say: 'AB + CD → AD + CB', like: 'silver nitrate + salt → silver chloride + sodium nitrate', before: 2, after: 2 }
];
export const kindOf = p => pick(KINDS, p.kind);
export const reacted = p => Math.round(p.n * p.done / 100);
export const pieces = p => { const k = kindOf(p), r = reacted(p); return k.before * (p.n - r) + k.after * r; };

// ---------- X4: heat in a cup ----------
// Kilojoules for each gram of solid, given out (+) or taken in (−), from tables of heats of formation; 4.2 J warm 1 g of
// water by 1 °C, and nothing is lost to the cup. `hump`: how high the hill of the energy diagram is drawn.
export const CUPS = [
  { name: 'zinc powder in copper sulfate', short: 'zinc + copper sulfate', from: 'zinc + copper sulfate', to: 'copper + zinc sulfate', q: 3.3, hump: 0.30 },
  { name: 'quicklime in water', short: 'quicklime + water', from: 'quicklime + water', to: 'slaked lime', q: 1.14, hump: 0.22 },
  { name: 'baking soda in lemon juice', short: 'soda + lemon juice', from: 'baking soda + acid', to: 'salt + water + CO₂', q: -0.37, hump: 0.18 },
  { name: 'ammonium nitrate in water', short: 'a cold pack', from: 'crystals + water', to: 'solution', q: -0.32, hump: 0.15 }
];
export const START_T = 25;
export const cupOf = p => pick(CUPS, p.cup);
export const heatOut = p => cupOf(p).q * p.mass;                        // kJ
export const rise = p => heatOut(p) * 1000 / (4.2 * p.water);
export const endT = p => START_T + rise(p);

// ---------- X8: the first twenty elements ----------
// Symbol, name, radius of the atom in picometres (Cordero and others, 2008), electrons in the shells.
export const TABLE = [
  ['H', 'hydrogen', 31, [1]], ['He', 'helium', 28, [2]], ['Li', 'lithium', 128, [2, 1]], ['Be', 'beryllium', 96, [2, 2]], ['B', 'boron', 84, [2, 3]], ['C', 'carbon', 76, [2, 4]], ['N', 'nitrogen', 71, [2, 5]],
  ['O', 'oxygen', 66, [2, 6]], ['F', 'fluorine', 57, [2, 7]], ['Ne', 'neon', 58, [2, 8]], ['Na', 'sodium', 166, [2, 8, 1]], ['Mg', 'magnesium', 141, [2, 8, 2]], ['Al', 'aluminium', 121, [2, 8, 3]], ['Si', 'silicon', 111, [2, 8, 4]],
  ['P', 'phosphorus', 107, [2, 8, 5]], ['S', 'sulfur', 105, [2, 8, 6]], ['Cl', 'chlorine', 102, [2, 8, 7]], ['Ar', 'argon', 106, [2, 8, 8]], ['K', 'potassium', 203, [2, 8, 8, 1]], ['Ca', 'calcium', 176, [2, 8, 8, 2]]
];
export const elOf = p => pick(TABLE, p.z - 1);
export const period = z => pick(TABLE, z - 1)[3].length;
export const outer = z => { const s = pick(TABLE, z - 1)[3]; return s[s.length - 1]; };
// The column of the short table, 1 to 8 (the groups that count on to 13 to 18 in the long one).
export const columnOf = z => z === 2 ? 8 : outer(z);
export const groupOf = z => { const c = columnOf(z); return c < 3 ? c : c + 10; };
export const radius = p => elOf(p)[2];
export const SHOWS = ['size of the atom', 'outer electrons', 'number of shells'];
export const shown = (p, z) => { const k = Math.round(p.show); return k === 0 ? pick(TABLE, z - 1)[2] : k === 1 ? outer(z) : period(z); };

// ---------- X9: families ----------
// Symbol, name, melting point and boiling point in °C. Fluorine to iodine, helium to radon.
export const FAMILIES = [
  { name: 'alkali metals', group: 1, list: [['Li', 'lithium', 181, 1342], ['Na', 'sodium', 98, 883], ['K', 'potassium', 63, 759], ['Rb', 'rubidium', 39, 688], ['Cs', 'caesium', 28, 671]], does: ['fizzes on water', 'melts to a ball and darts about', 'fizzes so hard that it burns', 'explodes on water', 'shatters the bowl'] },
  { name: 'halogens', group: 17, list: [['F', 'fluorine', -220, -188], ['Cl', 'chlorine', -101, -34], ['Br', 'bromine', -7, 59], ['I', 'iodine', 114, 184]], does: ['attacks nearly everything', 'bleaches, and kills germs', 'drives iodine out of its salts', 'the mildest of the four'] },
  { name: 'noble gases', group: 18, list: [['He', 'helium', -272, -269], ['Ne', 'neon', -249, -246], ['Ar', 'argon', -189, -186], ['Kr', 'krypton', -157, -153], ['Xe', 'xenon', -112, -108]], does: ['fills balloons', 'glows red in signs', 'fills light bulbs', 'glows white in lamps', 'lights some car lamps'] }
];
export const familyOf = p => pick(FAMILIES, p.family);
export const memberOf = p => pick(familyOf(p).list, p.member - 1);
export const meltsAt = p => memberOf(p)[2];
export const boilsAt = p => memberOf(p)[3];
export const stateOf = (m, t) => t < m[2] ? 'solid' : t < m[3] ? 'liquid' : 'gas';

// ---------- X13: metals that change places ----------
// From the one that gives electrons most readily to the one that holds them best: symbol, name, electrons, atomic mass.
export const RANK = [['Mg', 'magnesium', 2, 24.3], ['Zn', 'zinc', 2, 65.4], ['Fe', 'iron', 2, 55.8], ['Cu', 'copper', 2, 63.5], ['Ag', 'silver', 1, 107.9]];
export const STRIPS = [0, 1, 2, 3], SALTS = [1, 2, 3, 4];                 // places in RANK
export const stripOf = p => RANK[pick(STRIPS, p.strip)];
export const saltOf = p => RANK[pick(SALTS, p.salt)];
export const swaps = p => pick(STRIPS, p.strip) < pick(SALTS, p.salt);
// Millimoles of the strip's metal that have gone after `time` minutes. The solution holds enough for one.
export const gone = p => swaps(p) ? 1 - Math.exp(-p.time / 3) : 0;
export const lostMg = p => gone(p) * stripOf(p)[3];
export const newMg = p => gone(p) * stripOf(p)[2] / saltOf(p)[2] * saltOf(p)[3];
export const swapped = p => gone(p) * stripOf(p)[2] * 6.022;              // electrons, in units of 10²⁰ (gone is in millimoles, a word for Class 10)
