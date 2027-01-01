import { describe, it, expect } from 'vitest';
import * as B from '../src/app/engine/bio5.js';

describe('the animations of the unit on reproduction', () => {
  it('moves ovulation with the length of the cycle', () => {
    const P = (day, length = 28, met = 0) => ({ day, length, met });
    expect([21, 28, 35].map(l => B.ovulation(P(1, l)))).toEqual([7, 14, 21]); for (const l of [21, 25, 28, 32, 35]) { expect(B.lining(P(5, l))).toBeCloseTo(2, 6); expect(B.lining(P(l, l))).toBeCloseTo(9, 6); expect(B.lining(P(B.ovulation(P(1, l)) + 8, l))).toBeCloseTo(12, 6); for (let d = 1; d <= l; d++) { expect(B.lining(P(d, l))).toBeGreaterThan(1.9); expect(typeof B.phase(P(d, l))).toBe('string'); } }
    expect(B.lining(P(28, 28, 1))).toBeCloseTo(13, 6); expect(B.nextPeriod(P(1))).toBe(29); expect(B.nextPeriod(P(1, 28, 1))).toBe(0); expect(B.phase(P(14))).toContain('ovulation');
  });
  it('lets a baby gain most of its mass in the last third', () => {
    const P = week => ({ week }); for (let w = 1; w <= 38; w++) { expect(B.babyMass(P(w))).toBeGreaterThanOrEqual(B.babyMass(P(w - 1))); expect(B.babyLong(P(w))).toBeGreaterThan(B.babyLong(P(w - 1))); }
    expect(B.babyMass(P(19)) / B.babyMass(P(38))).toBeLessThan(0.12); expect(B.babyLong(P(19)) / B.babyLong(P(38))).toBeCloseTo(0.49, 2); expect(B.babyMass(P(38)) - B.babyMass(P(25))).toBeGreaterThan(0.7 * B.babyMass(P(38)) * 0.98);
    expect([0, 0.5, 5, 20, 38].map(w => B.stageOf(P(w)))).toEqual(['zygote', 'ball of cells', 'embryo', 'foetus', 'baby, ready to be born']); expect([1, 12, 30].map(w => B.third(P(w)))).toEqual([1, 2, 3]); expect(B.news(P(0))).toContain('zygote');
  });
  it('agrees with the answers that the lessons give', () => {
    const w = week => B.babyMass({ week }); expect(w(30)).toBe(1750); expect(Math.round(w(19))).toBe(365); expect(B.babyLong({ week: 19 })).toBeCloseTo(25, 6); expect((w(38) - w(30)) / 8).toBeCloseTo(206.25, 2); expect((w(34) - w(30)) / 4).toBeCloseTo(212.5, 6); expect((w(32) - w(28)) / 4).toBeCloseTo(187.5, 6);
    const l = d => B.lining({ day: d, length: 28, met: 0 }); expect(l(14) - l(5)).toBeCloseTo(7, 6); expect(B.ovulation({ length: 35 })).toBe(21); expect(B.lining({ day: 27, length: 28, met: 1 })).toBeGreaterThan(l(27));
  });
});
