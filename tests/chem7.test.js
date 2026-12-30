import { describe, it, expect } from 'vitest';
import { so2Made, so2Held, so2Out, gypsumT, rainPh, uvAt, uvBand, layerMm, GAS_TESTS, GASES, fitCount, stillFit, METALS, yellowShare, ownLight, sodiumLight } from '../src/app/engine/chem7.js';
import { MODELS } from '../src/app/engine/predict.js';

describe('the animations of the air and of chemical tests', () => {
  it('doubles the mass of the sulfur, and holds back what the lime catches', () => {
    const p = { coal: 10, sulfur: 2, scrub: 90 };
    expect(so2Made(p)).toBeCloseTo(400, 9); expect(so2Held(p) + so2Out(p)).toBeCloseTo(400, 9); expect(so2Out(p)).toBeCloseTo(40, 9); expect(gypsumT(p)).toBeCloseTo(967.5, 6);
  });
  it('gives clean rain a pH of 5.6, and more sulfur a lower one', () => {
    expect(rainPh({ coal: 20, sulfur: 0, scrub: 0 })).toBeCloseTo(5.6, 9);
    let last = 6; for (const sulfur of [0, 0.5, 1, 2, 4]) { const v = rainPh({ coal: 10, sulfur, scrub: 0 }); expect(v).toBeLessThan(last); last = v; }
    expect(rainPh({ coal: 10, sulfur: 2, scrub: 0 })).toBeCloseTo(3.9, 1); expect(rainPh({ coal: 20, sulfur: 4, scrub: 0 })).toBeGreaterThan(3.2);
  });
  it('has the UV index of the measured rule', () => {
    expect(uvAt(300, 90)).toBeCloseTo(12.5, 9); expect(uvAt(150, 90) / uvAt(300, 90)).toBeCloseTo(2.35, 2); for (let o = 110; o <= 450; o += 10) expect(uvAt(o, 45)).toBeLessThan(uvAt(o - 10, 45));
    expect([2.4, 2.6, 5.4, 7.4, 10.4, 12].map(v => uvBand(v)[1])).toEqual(['low', 'moderate', 'moderate', 'high', 'very high', 'extreme']); expect(layerMm({ ozone: 300 })).toBe(3);
  });
  it('finds every one of the ten gases, and never loses the right one', () => {
    expect(GASES.length).toBe(10); expect(new Set(GASES.map(g => g[0])).size).toBe(10); for (const g of GASES) expect(g[2].length).toBe(GAS_TESTS.length);
    for (let bottle = 0; bottle < 10; bottle++) { let last = 10; for (let tests = 0; tests <= 5; tests++) { const p = { bottle, tests }, n = fitCount(p); expect(n).toBeLessThanOrEqual(last); expect(stillFit(p)).toContain(GASES[bottle]); if (tests && GASES[bottle][2][tests - 1] === '') expect(last).toBe(1); last = n; } expect(last).toBe(1); }
    expect(fitCount({ bottle: 0, tests: 0 })).toBe(10); expect([1, 2, 3, 4, 5].map(tests => fitCount({ bottle: 0, tests }))).toEqual([8, 4, 3, 2, 1]);
  });
  it('lets a trace of sodium hide the others, and blue glass bring potassium back', () => {
    expect(METALS.map(m => m[0])).toEqual(['Li', 'Na', 'K', 'Ca', 'Ba', 'Cu']); const k = (salt, glass) => ({ metal: 2, salt, glass });
    expect(yellowShare(k(0, 0))).toBe(0); expect(yellowShare(k(1, 0))).toBeGreaterThan(70); expect(yellowShare(k(5, 1))).toBeLessThan(5); expect(yellowShare({ metal: 1, salt: 0, glass: 0 })).toBe(100);
    expect(ownLight(k(1, 1))).toBeGreaterThan(5); expect(sodiumLight(k(1, 1))).toBeLessThan(0.1);
  });
  it('has a prediction model for each', () => { for (const s of ['acidrain', 'ozone', 'gastest', 'flames']) expect(typeof MODELS[s].f).toBe('function'); });
});
