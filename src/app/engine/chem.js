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
