import { describe, it, expect } from 'vitest';
import * as B from '../src/app/engine/bio6.js';

describe('the animations of the unit on the variety of life', () => {
  it('halves the kinds with each good question, and rules out only one with a bad one', () => {
    for (let kinds = 4; kinds <= 64; kinds += 4) {
      const n = B.needed({ kinds, way: 0 }); expect(2 ** n).toBeGreaterThanOrEqual(kinds); expect(2 ** (n - 1)).toBeLessThan(kinds);
      expect(B.possible({ kinds, way: 0, asked: n })).toBe(1); expect(B.possible({ kinds, way: 0, asked: n - 1 })).toBeGreaterThan(1); expect(B.possible({ kinds, way: 0, asked: 0 })).toBe(kinds);
      expect(B.needed({ kinds, way: 1 })).toBe(kinds - 1); expect(B.possible({ kinds, way: 1, asked: 3 })).toBe(Math.max(1, kinds - 3));
    }
  });
  it('lets the paramecia follow the bacteria, and nothing grow in a boiled jar', () => {
    const P = (day, hay = 4, boil = 0) => ({ day, hay, boil }), best = f => [...Array(15).keys()].reduce((a, d) => f(P(d)) > f(P(a)) ? d : a, 0);
    expect(best(B.bacteria)).toBe(3); expect(best(B.slippers)).toBe(8); for (let d = 0; d <= 14; d++) { expect(B.bacteria(P(d, 4, 1))).toBe(0); expect(B.slippers(P(d, 4, 1))).toBe(0); expect(B.bacteria(P(d))).toBeGreaterThanOrEqual(0); }
    expect(B.slippers(P(8, 8)) / B.slippers(P(8, 4))).toBeGreaterThan(1.8); expect(B.slippers(P(8, 0))).toBeLessThan(2);
  });
  it('keeps mosses and ferns near the water, and sets plants with pollen free', () => {
    const r = (group, rain) => B.spreads({ group, rain });
    for (let rain = 0; rain <= 15; rain++) { const a = [0, 1, 2, 3, 4].map(g => r(g, rain)); for (let i = 1; i < 5; i++) expect(a[i]).toBeGreaterThanOrEqual(a[i - 1]); }
    expect(r(3, 10)).toBe(100); expect(r(3, 4)).toBe(100); expect(r(1, 12)).toBe(100); expect(r(2, 6)).toBe(100); expect(r(2, 5)).toBeLessThan(40); expect(r(0, 15)).toBeLessThan(1);
  });
  it('agrees with the answers that the lessons give', () => {
    const near = (a, b, t = 0.02) => expect(Math.abs(a / b - 1)).toBeLessThan(t), M = (plan, thick) => B.innermost({ plan, thick });
    expect(B.needed({ kinds: 16, way: 0 })).toBe(4); expect(B.needed({ kinds: 32, way: 0 })).toBe(5); expect(B.possible({ kinds: 40, way: 0, asked: 3 })).toBe(5);
    near(B.bacteria({ day: 3, hay: 4, boil: 0 }), 19.9); near(B.slippers({ day: 8, hay: 4, boil: 0 }), 437); near(B.slippers({ day: 5, hay: 4, boil: 0 }), 42, 0.03); expect(B.bacteria({ day: 8, hay: 4, boil: 0 })).toBeLessThan(0.5);
    near(B.spreads({ group: 1, rain: 5 }), 12.7); near(B.spreads({ group: 2, rain: 2 }), 19.5, 0.05); near(B.spreads({ group: 1, rain: 2 }), 10, 0.1);
    near(M(0, 0.5), 75); near(M(0, 0.8), 36); expect(M(0, 1)).toBe(0); near(M(1, 1), 50); expect(M(2, 3)).toBeGreaterThan(90); expect(M(3, 3)).toBeGreaterThan(99);
    const W = (air, coat = 10, sun = 0) => ({ air, coat, sun }); near(B.birdFood(W(21)), 5); near(B.birdFood(W(1)), 10); near(B.birdFood(W(11)), 7.5); near(B.birdFood(W(1, 15)), 6.67); near(B.birdFood(W(30)), 3); near(B.lizardFood(W(30)), 0.4); near(B.lizardFood(W(21)), 0.21, 0.03); expect(B.lizard(W(1))).toBe(1); near(B.birdFood(W(6)), 8.75);
  });
});
