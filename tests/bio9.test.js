import { describe, it, expect } from 'vitest';
import * as B from '../src/app/engine/bio9.js';

const steps = (a, b, d) => Array.from({ length: Math.round((b - a) / d) + 1 }, (_, i) => a + i * d);
describe('the animations of the optional lessons on the skin and on health', () => {
  it('keeps the books of heat right, and holds 37 °C as long as sweat can dry', () => {
    for (const work of [0, 1, 2]) for (const damp of [20, 60, 95]) for (const air of steps(0, 45, 1)) {
      const p = { air, work, damp }, left = B.made(p) + B.shiver(p) - B.through(p) - B.cooled(p); expect(left).toBeGreaterThan(-1e-6); expect(B.drift(p)).toBeCloseTo(left * 3600 / 210000, 9); expect(B.passes(p)).toBeGreaterThanOrEqual(B.NARROW); expect(B.passes(p)).toBeLessThanOrEqual(B.WIDE);
      expect(B.shiver(p) > 1e-9 && B.sweat(p) > 1e-9).toBe(false); if (air < 45) expect(B.sweat({ ...p, air: air + 1 })).toBeGreaterThanOrEqual(B.sweat(p) - 1e-9); if (damp < 95) expect(B.drift({ ...p, damp: damp + 5 })).toBeGreaterThanOrEqual(B.drift(p) - 1e-9);
    }
    expect(B.sweat({ air: 20, work: 0, damp: 40 })).toBe(0); expect(Math.round(B.sweat({ air: 40, work: 0, damp: 40 }))).toBe(239); expect(Math.round(B.sweat({ air: 30, work: 2, damp: 40 }))).toBe(816); expect(B.drift({ air: 35, work: 1, damp: 85 })).toBeCloseTo(2.7, 1); expect(B.drift({ air: 28, work: 2, damp: 40 })).toBeLessThan(0.05); expect(B.drift({ air: 30, work: 2, damp: 40 })).toBeGreaterThan(0.5);
  });
  it('lets an illness grow only if each ill child infects more than one other', () => {
    const P = (meet, hands = 0, home = 0, day = 30) => ({ meet, hands, home, day });
    for (const meet of steps(2, 12, 1)) for (const hands of [0, 1]) for (const home of [0, 1]) { const p = P(meet, hands, home), c = B.course(p), top = Math.max(...c.map(x => x[1])); if (B.passesOn(p) < 1) expect(top).toBe(1); for (const [s, i] of c) { expect(s).toBeGreaterThan(0); expect(s + i).toBeLessThanOrEqual(B.CLASS + 1e-6); } expect(B.sofar(P(meet, hands, home, 40))).toBeGreaterThanOrEqual(B.sofar(p)); }
    expect(Math.round(B.sofar(P(10)))).toBe(35); expect(Math.round(B.sofar(P(5)))).toBe(11); expect(Math.round(B.sofar(P(10, 0, 1)))).toBe(5); expect(Math.round(B.sofar(P(8, 1)))).toBe(6); expect(B.passesOn(P(10))).toBeCloseTo(2.4, 9);
  });
  it('remembers a germ after a vaccine, and forgets borrowed antibodies', () => {
    const P = (before, gap, day = 0) => ({ before, gap, day });
    expect(B.daysSick(P(0, 30))).toBeCloseTo(6, 0); for (const gap of steps(10, 60, 5)) { expect(B.daysSick(P(1, gap))).toBe(0); expect(B.antibodies(P(1, gap), gap + 8)).toBeGreaterThan(900); } expect(B.daysSick(P(1, 0))).toBeGreaterThan(3); expect(B.daysSick(P(2, 10))).toBe(0); expect(B.daysSick(P(2, 40))).toBeGreaterThan(3);
    expect(Math.round(B.antibodies(P(1, 30), 14))).toBe(97); expect(Math.round(B.antibodies(P(1, 30), 38))).toBe(1029); expect(Math.round(B.antibodies(P(1, 30), 33))).toBe(416); expect(B.germs(P(0, 30), 33)).toBeGreaterThan(100); expect(B.germs(P(1, 30), 33)).toBe(0);
    for (let d = 0; d <= 80; d++) { expect(B.antibodies(P(0, 30), d)).toBeGreaterThanOrEqual(0); if (d < 30) { expect(B.antibodies(P(0, 30), d)).toBe(0); expect(B.germs(P(0, 30), d)).toBe(0); } }
  });
  it('sorts out the tough bacteria, and is rid of them only after a course that is long enough', () => {
    const P = (course, day, tough = 1) => ({ course, day, tough });
    for (const course of steps(0, 10, 1)) for (const day of steps(0, 20, 0.5)) for (const tough of [0, 1, 2]) { const [a, b] = B.colony(P(course, day, tough)); expect(a + b).toBeLessThanOrEqual(B.MILLION + 1e-3); expect(a).toBeGreaterThanOrEqual(0); if (!tough) expect(b).toBe(0); }
    expect(B.toughShare(P(3, 0))).toBeCloseTo(0.1, 5); expect(B.toughShare(P(3, 3))).toBeCloseTo(83.8, 0); expect(B.alive(P(3, 3))).toBeCloseTo(38, 0); expect(B.alive(P(3, 20))).toBeCloseTo(B.MILLION, 0); expect(B.alive(P(6, 20))).toBeGreaterThan(1000); expect(B.alive(P(7, 20))).toBe(0); expect(B.alive(P(7, 20, 2))).toBeCloseTo(B.MILLION, 0); expect(B.alive(P(4, 20, 0))).toBe(0);
  });
});
