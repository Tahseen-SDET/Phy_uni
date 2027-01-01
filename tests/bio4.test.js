import { describe, it, expect } from 'vitest';
import * as B from '../src/app/engine/bio4.js';

describe('the animations of the unit on reproduction', () => {
  it('doubles yeast while there is sugar, and levels off when it runs out', () => {
    const P = (hours, o = {}) => ({ kind: 0, hours, temp: 30, sugar: 2, ...o });
    expect(B.yeast(P(0))).toBeCloseTo(1, 6); expect(B.yeast(P(6))).toBeGreaterThan(7.8); expect(B.yeast(P(6))).toBeLessThanOrEqual(8); expect(B.yeast(P(6, { sugar: 4 })) / B.yeast(P(6))).toBeLessThan(1.01);   // more sugar changes nothing at first
    expect(B.yeast(P(48, { sugar: 4 })) / B.yeast(P(48))).toBeCloseTo(2, 2); expect(B.yeast(P(48))).toBeCloseTo(1000, 0); expect(B.yeast(P(48, { temp: 2 }))).toBeCloseTo(1, 6); expect(B.yeast(P(20, { sugar: 0 }))).toBe(1);
    for (let h = 1; h <= 72; h++) expect(B.yeast(P(h))).toBeGreaterThanOrEqual(B.yeast(P(h - 1)));
  });
  it('lets a mould spread evenly, slower in the cold, and shed spores only from its old middle', () => {
    const M = (hours, temp = 30) => ({ kind: 1, hours, temp, sugar: 1 });
    expect(B.mouldWide(M(12))).toBe(0); expect(B.mouldWide(M(72)) - B.mouldWide(M(62))).toBeCloseTo(7, 6); expect(B.mouldWide(M(72, 5))).toBeLessThan(0.05 * B.mouldWide(M(72))); expect(B.mouldWide(M(72, 5))).toBeGreaterThan(0);
    expect(B.sporesOf(M(20))).toBe(0); expect(B.sporesOf(M(72))).toBeGreaterThan(1e7); expect(B.lifeOut(M(72))).toBeCloseTo(42, 6);
  });
  it('gives each ovule a tube of its own, and no more seeds than ovules', () => {
    const P = (grains, hours = 24, temp = 26) => ({ grains, hours, temp });
    expect(B.seeds(P(0))).toBe(0); expect([2, 4, 8].map(n => B.seeds(P(n)))).toEqual([2, 4, 8]); expect(B.seeds(P(15))).toBe(10); expect(B.seeds(P(30))).toBe(10); expect(B.arrived(P(15))).toBe(15);
    expect(B.seeds(P(15, 15))).toBe(0); expect(B.seeds(P(15, 18))).toBeGreaterThan(0); expect(B.seeds(P(15, 18))).toBeLessThan(10); expect(B.seeds(P(15, 48, 8))).toBe(0); expect(B.seeds(P(15, 48, 17))).toBe(10);
  });
  it('agrees with the answers that the lessons give', () => {
    const near = (a, b, t = 0.03) => expect(Math.abs(a / b - 1)).toBeLessThan(t), m = (hours, temp) => B.mouldWide({ kind: 1, hours, temp });
    expect(B.cells({ kind: 0, hours: 6, temp: 30, sugar: 2 })).toBe(8); expect(B.cells({ kind: 0, hours: 6, temp: 30, sugar: 4 })).toBe(8); near(m(62, 30) - m(32, 30), 21); near(m(72, 5), 1, 0.5); near(B.yeast({ kind: 0, hours: 60, temp: 17, sugar: 2 }), 815, 0.12);
    near(B.STYLE / B.tubeSpeed({ temp: 26 }), 16); near(B.STYLE / B.tubeSpeed({ temp: 17 }), 32); near(B.STYLE / (0.7 * B.tubeSpeed({ temp: 26 })), 23); expect(B.seeds({ grains: 15, hours: 24, temp: 26 })).toBe(10); expect(B.seeds({ grains: 6, hours: 24, temp: 26 })).toBe(6);
  });
});
