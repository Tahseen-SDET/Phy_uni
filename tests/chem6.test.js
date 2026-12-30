import { describe, it, expect } from 'vitest';
import { SPREADERS, howFar, spreadCm, flies, HYDRATES, driven, waterG, leftG, WATERS, hardness, wasted, foam, STAGES, solidsAt, germsAt, freeChlorine, isSafe, SOLIDS, holds, FIZZ, fizzRate, tooWild, gasMl, hydrogenT, co2T, mixOfGas, gasCm3 } from '../src/app/engine/chem6.js';
import { MODELS } from '../src/app/engine/predict.js';

describe('the animations of water, gases, hydrogen and giant structures', () => {
  it('spreads a light gas faster, and any gas with the square root of the time', () => {
    expect(spreadCm({ gas: 1, temp: 20, time: 20 })).toBeCloseTo(2 * spreadCm({ gas: 1, temp: 20, time: 5 }), 9);
    for (let i = 1; i < SPREADERS.length; i++) { expect(SPREADERS[i].m).toBeGreaterThan(SPREADERS[i - 1].m); expect(howFar(SPREADERS[i], 20, 10)).toBeLessThan(howFar(SPREADERS[i - 1], 20, 10)); }
    expect(spreadCm({ gas: 1, temp: 20, time: 5 })).toBeCloseTo(11.5, 1); expect(flies({ gas: 1, temp: 20 })).toBeGreaterThan(590); expect(flies({ gas: 1, temp: 20 })).toBeLessThan(610);
  });
  it('drives out the right part of the water, and then stops', () => {
    expect(HYDRATES.map(h => Math.round(1000 * h.water))).toEqual([361, 454, 629, 157]);
    for (let salt = 0; salt < 4; salt++) for (const mass of [2, 5, 10]) { expect(driven({ salt, mass, time: 10 })).toBe(1); expect(driven({ salt, mass, time: 0 })).toBe(0); expect(leftG({ salt, mass, time: 10 }) + waterG({ salt, mass, time: 10 })).toBeCloseTo(mass, 9); }
    expect(waterG({ salt: 0, mass: 5, time: 10 })).toBeCloseTo(1.8, 1);
  });
  it('softens each water as it should', () => {
    expect(WATERS.map((_, water) => [0, 1, 2, 3].map(treat => hardness({ water, treat })))).toEqual([[0, 0, 0, 0], [240, 20, 20, 0], [240, 240, 20, 0], [400, 220, 20, 0]]);
    expect(wasted({ water: 1, treat: 0 })).toBe(12); expect(foam({ water: 1, treat: 0, drops: 12 })).toBe(0); expect(foam({ water: 1, treat: 0, drops: 16 })).toBe(2); expect(foam({ water: 0, treat: 0, drops: 4 })).toBe(2);
  });
  it('makes river water safe only at the end, and only with enough chlorine', () => {
    for (let stage = 0; stage < 4; stage++) for (const mud of [50, 500]) expect(isSafe({ stage, mud, dose: 3 })).toBe(false);
    expect(solidsAt({ stage: 4, mud: 200 })).toBeCloseTo(0.5, 9); expect(STAGES[0].germs).toBe(1); expect(isSafe({ stage: 4, mud: 200, dose: 1.5 })).toBe(true); expect(isSafe({ stage: 4, mud: 500, dose: 0.5 })).toBe(false); expect(germsAt({ stage: 3, mud: 200, dose: 3 })).toBe(750); expect(freeChlorine({ stage: 4, mud: 200, dose: 0.2 })).toBe(0);
    expect(isSafe({ stage: 4, mud: 500, dose: 1.5 })).toBe(true);
  });
  it('knows the giant structures', () => { expect(SOLIDS.map(s => s.bonds)).toEqual([4, 3, 4, 1]); expect(SOLIDS.filter(s => s.lamp).map(s => s.name)).toEqual(['graphite']); expect(holds({ solid: 2, temp: 1700 })).toBe(true); expect(holds({ solid: 2, temp: 1750 })).toBe(false); });
  it('lets the metals react in the order of the series', () => {
    for (const k of [0, 1, 2]) { const r = FIZZ.map(m => m[2][k] === null ? 1e9 : m[2][k]); for (let i = 1; i < r.length; i++) if (!(k && [4, 5].includes(i))) expect(r[i]).toBeLessThanOrEqual(r[i - 1]); }   // aluminium's skin of oxide makes it slower than zinc
    expect(FIZZ[7][2]).toEqual([0, 0, 0]); expect(tooWild({ metal: 0, liquid: 2 })).toBe(true); expect(tooWild({ metal: 0, liquid: 0 })).toBe(false); expect(fizzRate({ metal: 3, liquid: 1 })).toBe(3); expect(gasMl({ metal: 5, liquid: 2, time: 0 })).toBe(0); expect(gasMl({ metal: 5, liquid: 2, time: 10 })).toBeLessThan(100);
  });
  it('doubles the hydrogen when all the carbon monoxide reacts again', () => {
    expect(hydrogenT({ coke: 6, shift: 0 })).toBeCloseTo(1, 9); expect(hydrogenT({ coke: 6, shift: 100 })).toBeCloseTo(2, 9); expect(co2T({ coke: 6, shift: 100 })).toBeCloseTo(22, 9);
    expect(mixOfGas({ shift: 0, wash: 0 })).toEqual([50, 50, 0]); expect(mixOfGas({ shift: 100, wash: 1 })).toEqual([100, 0, 0]); expect(mixOfGas({ shift: 50, wash: 2 })).toEqual([100, 0, 0]);
    for (const wash of [0, 1, 2]) expect(mixOfGas({ shift: 30, wash }).reduce((a, b) => a + b)).toBeCloseTo(100, 9);
  });
  it('keeps pressure × volume ÷ temperature the same', () => { expect(gasCm3({ press: 100, temp: 27 })).toBeCloseTo(300, 9); expect(gasCm3({ press: 100, temp: 327 })).toBeCloseTo(600, 9); expect(gasCm3({ press: 200, temp: 27 })).toBeCloseTo(150, 9); });
  it('has a prediction model for each', () => { for (const s of ['spread', 'hydrate', 'soap', 'works', 'giants', 'fizz', 'bosch', 'gaslaw']) expect(typeof MODELS[s].f).toBe('function'); });
});
