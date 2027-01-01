import { describe, it, expect } from 'vitest';
import * as B from '../src/app/engine/bio3.js';

describe('the animations of the unit on tissues, bones and muscles', () => {
  it('lengthens a root only near its tip', () => {
    const P = (hours, o = {}) => ({ hours, temp: 27, cut: 0, ...o });
    expect(B.grown(P(24))).toBeCloseTo(10.56, 2); expect(B.gaps(P(0)).every(g => Math.abs(g - 1) < 1e-9)).toBe(true); expect(B.widestAt(P(0))).toBe(0);
    const g = B.gaps(P(24)); for (let i = 5; i < 10; i++) expect(g[i]).toBeCloseTo(1, 6);            // behind the zone nothing moves apart
    expect(g[1]).toBeGreaterThan(g[3]); expect(B.widest(P(24))).toBeGreaterThan(3); expect(B.widestAt(P(24))).toBeLessThan(4);
    const m = B.marksAt(P(24)); expect(m[9] - 10).toBeCloseTo(B.grown(P(24)), 6); for (let i = 1; i < 10; i++) expect(m[i]).toBeGreaterThan(m[i - 1]);
    expect(B.grown(P(48, { cut: 1 }))).toBe(0); expect(B.grown(P(24, { temp: 5 }))).toBe(0); expect(B.grown(P(24, { temp: 16 }))).toBeCloseTo(5.28, 2); expect(B.grown(P(24, { temp: 42 }))).toBe(0);
  });
  it('sends water up the wood and sugar down the bark', () => {
    const P = (o = {}) => ({ sun: 100, leaves: 100, cut: 0, ...o });
    expect(B.sapUp(P())).toBeCloseTo(200, 6); expect(B.sapUp(P({ sun: 0 }))).toBeCloseTo(20, 6); expect(B.sugarDown(P())).toBeCloseTo(2, 6); expect(B.sugarDown(P({ sun: 20 }))).toBeCloseTo(0, 9); expect(B.sugarDown(P({ sun: 0 }))).toBe(0);
    expect(B.sugarDown(P({ cut: 1 }))).toBe(0); expect(B.sapUp(P({ cut: 1 }))).toBe(B.sapUp(P())); expect(B.sapUp(P({ cut: 2 }))).toBe(0); expect(B.fate(P({ cut: 2 }))).toContain('wilt'); expect(B.sapUp(P({ leaves: 50 })) * 2).toBeCloseTo(B.sapUp(P()), 9);
  });
  it('tires a muscle on a bone, and never the heart', () => {
    const P = (kind, t, effort = 100) => ({ kind, t, effort });
    expect(B.leftOver(P(0, 0))).toBe(100); expect(B.leftOver(P(0, 60))).toBeLessThan(50); expect(B.leftOver(P(0, 60, 40))).toBeGreaterThan(80); expect(B.leftOver(P(1, 120))).toBe(100); expect(B.leftOver(P(2, 120))).toBe(100);
    let beats = 0, on = 0; for (let t = 0, was = 0; t < 60; t += 0.01) { const x = B.beat(t) > 0; if (x && !was) beats++; if (x) on++; was = x; } expect(beats).toBe(72); expect(on / 6000).toBeCloseTo(0.35, 1);
  });
  it('needs a pull many times larger than the load', () => {
    const P = (load, bend) => ({ load, bend, move: 0 });
    expect(B.turning(P(5, 90))).toBeCloseTo((5 * 0.35 + 0.225) * 9.8, 6); expect(B.bicepsPull(P(5, 90))).toBeGreaterThan(450); expect(B.bicepsPull(P(5, 90))).toBeLessThan(520); expect(B.timesLoad(P(5, 90))).toBeGreaterThan(9); expect(B.shorter(P(5, 180))).toBeCloseTo(0, 9); expect(B.shorter(P(5, 90))).toBeCloseTo(3.7, 1); expect(B.bicepsPull(P(0, 90))).toBeGreaterThan(0);
  });
  it('agrees with the answers that the lessons give', () => {
    const near = (a, b, t = 0.03) => expect(Math.abs(a / b - 1)).toBeLessThan(t), arm = (load, bend = 90, move = 0) => ({ load, bend, move });
    near(B.grown({ hours: 24, temp: 25, cut: 0 }), 9.6); near(B.sapUp({ sun: 100, leaves: 200, cut: 0 }) / B.sapUp({ sun: 0, leaves: 200, cut: 0 }), 10);
    near(B.leftOver({ kind: 0, t: 60, effort: 100 }), 47); near(B.leftOver({ kind: 0, t: 60, effort: 40 }), 87);
    near(B.musclePull(arm(5)), 489); near(B.musclePull(arm(2)), 229); near(B.musclePull(arm(8)), 749); near(B.musclePull(arm(5, 150)), 545); near(B.timesLoad(arm(10)), 9.4);
  });
});
