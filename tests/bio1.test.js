import { describe, it, expect } from 'vitest';
import { whereAt, leftCell, inGolgi, change, bursts, waterWay, finalG, windGrains, onStigma, neededM } from '../src/app/engine/bio1.js';
import { MODELS, OUTPUTS } from '../src/app/engine/predict.js';

describe('the first animations of biology', () => {
  const all = { t: 20, energy: 100, off: 0 };
  it('passes a protein on from the ER to the outside, and loses none', () => {
    for (let t = 0; t <= 120; t += 5) { const w = whereAt(all, t); expect(w.reduce((a, b) => a + b, 0)).toBeCloseTo(100, 6); expect(Math.min(...w)).toBeGreaterThanOrEqual(0); }
    expect(whereAt(all, 0)[0]).toBe(100); expect(whereAt(all, 20).map(Math.round)).toEqual([30, 40, 25, 5]); expect(inGolgi({ ...all, t: 60 })).toBeCloseTo(13.5, 1);
    let last = -1; for (let t = 0; t <= 120; t += 5) { const v = leftCell({ ...all, t }); expect(v).toBeGreaterThanOrEqual(last); last = v; }
    expect(leftCell({ ...all, t: 70 })).toBeCloseTo(49.4, 1);
  });
  it('stops where a part is switched off, and goes at half the speed with half the energy', () => {
    expect(whereAt({ ...all, off: 2, t: 60 })).toEqual([0, 0, 0, 0]); expect(whereAt({ ...all, off: 3, t: 120 })).toEqual([100, 0, 0, 0]); expect(whereAt({ ...all, energy: 0, t: 120 })[0]).toBe(100);
    expect(whereAt({ ...all, off: 1 })).toEqual(whereAt(all)); const a = whereAt({ ...all, energy: 50, t: 80 }), b = whereAt({ ...all, t: 40 }); a.forEach((v, i) => expect(v).toBeCloseTo(b[i], 6));
  });
  const P = (salt, o = {}) => ({ salt, cell: 0, boiled: 0, ...o }), R = salt => P(salt, { cell: 1 });
  it('moves water to the stronger side', () => {
    expect(waterWay(P(0))).toBe(1); expect(waterWay(P(0.9))).toBe(0); expect(waterWay(P(3))).toBe(-1); expect(finalG(P(3))).toBeCloseTo(14.4, 6); expect(finalG(P(5))).toBeCloseTo(13.44, 6); expect(change(P(0))).toBe(9);
    for (let s = 0.1; s <= 5; s += 0.1) expect(change(P(s))).toBeLessThanOrEqual(change(P(s - 0.1)) + 1e-9);
    for (const cell of [0, 1]) expect(change(P(3, { cell, boiled: 1 }))).toBe(0);
  });
  it('bursts a red blood cell in weak water, and never a potato cell', () => {
    expect(bursts(R(0.5))).toBe(false); expect(bursts(R(0.4))).toBe(true); expect(change(R(0.9))).toBeCloseTo(0, 9); expect(change(R(0))).toBeCloseTo(60, 9); expect(change(R(3))).toBeCloseTo(-42, 9); expect(bursts(P(0))).toBe(false);
  });
  it('spreads pollen over four times the ground at twice the distance', () => {
    expect(windGrains(10, 5, 100) / windGrains(10, 10, 100)).toBeCloseTo(4, 9); expect(onStigma({ how: 1, made: 10, d: 10, area: 100 })).toBeCloseTo(3.18, 2); expect(onStigma({ how: 1, made: 10, d: 18, area: 100 })).toBeCloseTo(0.98, 2);
    expect(onStigma({ how: 0, made: 1, d: 1, area: 1 })).toBe(onStigma({ how: 0, made: 9, d: 50, area: 90 })); const n = neededM({ d: 10, area: 100 }); expect(windGrains(n, 10, 100)).toBeCloseTo(1, 9);
  });
  it('gives the predictions their numbers', () => { expect(MODELS.cell.f({ ...all })).toBeCloseTo(4.65, 1); expect(OUTPUTS.cell.golgi.f({ ...all })).toBeCloseTo(40, 0); expect(MODELS.osmosis.f(P(3))).toBeCloseTo(-28, 6); expect(MODELS.pollen.f({ how: 0 })).toBe(40); });
});
