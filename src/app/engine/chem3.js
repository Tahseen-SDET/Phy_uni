// The numbers behind the animations of batch 3, the atom unit: a discharge tube (A2), building an atom (C6), the shells of
// the first twenty elements (C7), hydrogen's jumps and the light of lamps (A3), and isotopes (C8).
import { outerOf, valencyOf } from './shells.js';

const pick = (list, i) => list[Math.max(0, Math.min(list.length - 1, Math.round(i)))];
const PROTON = 9.5788e7;   // charge of a proton divided by its mass, C/kg

// "Rays in a tube". Rays that have crossed `volts` go between two plates and two coils, and make a spot on a screen.
// Mass in protons, charge in units of the proton's.
export const BEAMS = [
  { name: 'cathode rays: electrons', short: 'electrons', q: -1, m: 1 / 1836.15 },
  { name: 'canal rays of hydrogen: protons', short: 'protons', q: 1, m: 1 },
  { name: 'canal rays of neon: Ne⁺ ions', short: 'Ne⁺ ions', q: 1, m: 20.2 },
  { name: 'neutrons', short: 'neutrons', q: 0, m: 1.0014 }
];
export const PLATES = { length: 4, gap: 1.5, screen: 20 };   // cm; the screen is measured from the middle of the plates
export const beamOf = p => pick(BEAMS, p.beam);
export const raySpeed = p => { const b = beamOf(p); return b.q ? Math.sqrt(2 * PROTON / b.m * p.volts) : 3e7; };   // m/s
// The spot's height on the screen (cm), from the plates and from the coils. The upper plate is positive.
export const byPlates = p => -beamOf(p).q * p.plates * PLATES.length / (2 * PLATES.gap * p.volts) * PLATES.screen || 0;
export const byCoils = p => { const b = beamOf(p); return b.q * p.field * 1e-3 * PLATES.length / 100 * PROTON / b.m / raySpeed(p) * PLATES.screen || 0; };
export const spotAt = p => byPlates(p) + byCoils(p);

// "Build an atom": protons, neutrons, electrons.
export const massNumber = p => Math.round(p.protons) + Math.round(p.neutrons);
export const netCharge = p => Math.round(p.protons) - Math.round(p.electrons);

// "The first twenty elements".
export const zValency = p => valencyOf(Math.round(p.z));
export const zOuter = p => outerOf(Math.round(p.z));

// "Hydrogen's jumps". Energy levels in electron volts (13.602 gives the wavelengths as measured in air); a jump gives out, or takes in, light of one wavelength (nm).
export const levelE = n => -13.602 / (n * n);
export const jumpOf = p => { const high = Math.round(p.high), low = Math.min(Math.round(p.low), high - 1); return { high, low, energy: levelE(high) - levelE(low) }; };
export const jumpE = p => jumpOf(p).energy;
export const jumpNm = p => 1239.84 / jumpOf(p).energy;

// "Lamps through a spectroscope": the strong visible lines of each lamp (nm, brightness 0 to 1). A wide slit blurs them.
export const LAMPS = [
  { name: 'a hot wire', look: '#ffe2a8', lines: [] },
  { name: 'hydrogen', look: '#f07fae', lines: [[410.2, 0.35], [434, 0.55], [486.1, 0.8], [656.3, 1]] },
  { name: 'helium', look: '#ffd9a0', lines: [[447.1, 0.6], [471.3, 0.35], [492.2, 0.4], [501.6, 0.7], [587.6, 1], [667.8, 0.7], [706.5, 0.4]] },
  { name: 'neon', look: '#ff6a3c', lines: [[540.1, 0.4], [585.2, 1], [594.5, 0.7], [609.6, 0.7], [614.3, 0.9], [621.7, 0.6], [633.4, 0.8], [640.2, 1], [650.7, 0.9], [667.8, 0.5], [692.9, 0.6], [703.2, 0.8]] },
  { name: 'sodium', look: '#ffc02e', lines: [[589, 1], [589.6, 0.9]] },
  { name: 'mercury', look: '#cfe6ff', lines: [[404.7, 0.5], [435.8, 0.9], [546.1, 1], [577, 0.7], [579.1, 0.7]] }
];
export const lampOf = p => pick(LAMPS, p.lamp);
export const blur = p => p.slit * 5;   // how wide a line looks through the slit, in nm
export const seenLines = p => lampOf(p).lines.reduce((n, l, i, all) => n + (i && l[0] - all[i - 1][0] < blur(p) ? 0 : 1), 0);

// "Two kinds of one element": the light and the heavy isotope, and the heavy one's share in nature (%).
export const PAIRS = [
  { name: 'chlorine', sym: 'Cl', z: 17, light: 35, heavy: 37, nature: 24 },
  { name: 'boron', sym: 'B', z: 5, light: 10, heavy: 11, nature: 80 },
  { name: 'copper', sym: 'Cu', z: 29, light: 63, heavy: 65, nature: 31 },
  { name: 'neon', sym: 'Ne', z: 10, light: 20, heavy: 22, nature: 9 },
  { name: 'bromine', sym: 'Br', z: 35, light: 79, heavy: 81, nature: 49 }
];
export const pairOf = p => pick(PAIRS, p.pair);
export const averageMass = p => { const e = pairOf(p); return (e.light * (100 - p.share) + e.heavy * p.share) / 100; };
