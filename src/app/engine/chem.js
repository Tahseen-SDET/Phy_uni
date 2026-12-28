// The numbers behind the chemistry animations. The predictions, the drawings and the descriptions all use these.

// "Solutions and colloids": a substance stirred into water, in pieces of one of six sizes. The slider's stops:
export const SIZES = [
  { nm: 0.5, say: '0.5 nm', of: 'salt' }, { nm: 5, say: '5 nm', of: 'egg white' }, { nm: 50, say: '50 nm', of: 'ink' },
  { nm: 500, say: '500 nm', of: 'milk fat' }, { nm: 5000, say: '5000 nm', of: 'clay' }, { nm: 50000, say: '50 000 nm', of: 'fine sand' }
];
export const sizeOf = p => SIZES[Math.max(0, Math.min(SIZES.length - 1, Math.round(p.size)))];
// The line between a solution and a colloid is about 1 nm. The one between a colloid and a suspension is about 1000 nm
// here (many school books say 100 nm); nature has no sharp line.
export const kindOf = p => { const nm = sizeOf(p).nm; return nm < 1 ? 'solution' : nm < 1000 ? 'colloid' : 'suspension'; };
export const percent = p => 100 * p.solute / (p.solute + p.water);
// Light thrown sideways by a given mass of pieces. Pieces much smaller than light's wavelength hardly touch it (the light
// grows with the cube of their size); much larger ones hide each other (it falls as their size grows). It is greatest
// near 400 nm. 100 stands for 10 g of 500 nm pieces in 100 g of water.
const scatter = nm => { const x = nm / 300; return x ** 3 / (1 + x ** 4); };
export const beam = p => { const b = 100 * (scatter(sizeOf(p).nm) / scatter(500)) * (p.solute / p.water) / 0.1; return b < 0.01 ? 0 : b; };
export const beamWord = p => { const b = beam(p); return b < 0.05 ? 'no beam to be seen' : b < 5 ? 'a faint beam' : 'a clear beam'; };
// How long the pieces take to sink 10 cm: none for the small ones, which the moving water keeps up.
export const sinks = p => { const nm = sizeOf(p).nm; return nm >= 50000 ? 'in about a minute' : nm >= 5000 ? 'in about an hour' : ''; };

// "Crystals from a solution": a salt stirred into 100 g of water. The most that dissolves (g in 100 g of water) at some
// temperatures; the values for potassium nitrate, potassium chloride and common salt are the NCERT Class 9 table's.
export const SALTS = [
  { name: 'potassium nitrate', at: [[10, 21], [20, 32], [40, 62], [60, 106], [80, 167]] },
  { name: 'copper sulfate', at: [[10, 27], [20, 32], [40, 45], [60, 62], [80, 84]] },
  { name: 'potassium chloride', at: [[10, 35], [20, 35], [40, 40], [60, 46], [80, 54]] },
  { name: 'common salt', at: [[10, 36], [20, 36], [40, 36], [60, 37], [80, 37]] }
];
export const saltOf = p => SALTS[Math.max(0, Math.min(SALTS.length - 1, Math.round(p.salt)))];
// A smooth curve through the values that never turns back between them (Fritsch and Carlson's rule).
export function through(pts) {
  const n = pts.length, d = pts.slice(1).map((q, i) => (q[1] - pts[i][1]) / (q[0] - pts[i][0]));
  const m = pts.map((_, i) => i === 0 ? d[0] : i === n - 1 ? d[n - 2] : d[i - 1] * d[i] <= 0 ? 0 : 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]));
  return x => {
    const i = Math.max(0, Math.min(n - 2, pts.findIndex(q => q[0] >= x) - 1)), h = pts[i + 1][0] - pts[i][0], u = (x - pts[i][0]) / h, v = 1 - u;
    return pts[i][1] * (1 + 2 * u) * v * v + m[i] * h * u * v * v + pts[i + 1][1] * u * u * (3 - 2 * u) - m[i + 1] * h * u * u * v;
  };
}
SALTS.forEach(s => { s.curve = through(s.at); });
export const canHold = p => saltOf(p).curve(p.temp);
export const dissolved = p => Math.min(p.mass, canHold(p));
export const crystals = p => Math.max(0, p.mass - canHold(p));

// "The gold foil": alpha particles of 7.7 MeV, as Geiger and Marsden used, fly past the nucleus of a gold atom. Distances
// in fm (1 fm is a millionth of a nanometre). NEAR is the closest that one aimed straight at the nucleus comes.
export const NEAR = 2 * 79 * 1.44 / 7.7;
// The angle by which one that flies `miss` fm off centre is turned (Rutherford's formula). In Thomson's atom the charge is
// spread over the whole atom, 288 000 fm wide, and turns it by less than a thousandth of a degree: shown as none.
export const turned = p => p.nucleus ? 2 * Math.atan2(NEAR / 2, p.miss) * 180 / Math.PI : 0;
export const closest = p => p.nucleus ? NEAR / 2 + Math.hypot(NEAR / 2, p.miss) : p.miss;
// Of a million sent at a foil `thick` µm thick, how many are turned by more than some angle: each of the 5.9 × 10²⁸ atoms
// in a cubic metre is a target of π(NEAR ÷ 2)² cot²(angle ÷ 2).
export const beyond = (p, angle) => p.nucleus ? 5.9e28 * p.thick * 1e-6 * Math.PI * (NEAR / 2 * 1e-15 / Math.tan(angle * Math.PI / 360)) ** 2 * 1e6 : 0;
export const cameBack = p => beyond(p, 90);

// "Building a formula": ions and their charges. `alone`: the ion is one atom, so it needs no brackets.
export const PLUS = [
  { sym: 'Na', q: 1, name: 'sodium', alone: true }, { sym: 'NH4', q: 1, name: 'ammonium' }, { sym: 'Mg', q: 2, name: 'magnesium', alone: true },
  { sym: 'Ca', q: 2, name: 'calcium', alone: true }, { sym: 'Fe', q: 3, name: 'iron(III)', alone: true }, { sym: 'Al', q: 3, name: 'aluminium', alone: true }
];
export const MINUS = [
  { sym: 'Cl', q: 1, name: 'chloride', alone: true }, { sym: 'OH', q: 1, name: 'hydroxide' }, { sym: 'NO3', q: 1, name: 'nitrate' },
  { sym: 'O', q: 2, name: 'oxide', alone: true }, { sym: 'SO4', q: 2, name: 'sulfate' }, { sym: 'PO4', q: 3, name: 'phosphate' }
];
export const ionsOf = p => [PLUS[Math.round(p.plus)], MINUS[Math.round(p.minus)]];
export const charge = p => { const [a, b] = ionsOf(p); return p.nplus * a.q - p.nminus * b.q; };
const share = (a, b) => b ? share(b, a % b) : a;
// The fewest ions of each kind whose charges cancel, and the formula they give, in plain text such as Al2(SO4)3.
export const fewest = p => { const [a, b] = ionsOf(p), g = share(a.q, b.q); return [b.q / g, a.q / g]; };
const piece = (ion, n) => n === 1 ? ion.sym : ion.alone ? ion.sym + n : `(${ion.sym})${n}`;
export const formulaOf = p => { const [a, b] = ionsOf(p), [m, n] = fewest(p); return piece(a, m) + piece(b, n); };
export const compound = p => { const [a, b] = ionsOf(p); return `${a.name} ${b.name}`; };
export const isBuilt = p => { const [m, n] = fewest(p); return p.nplus === m && p.nminus === n; };
