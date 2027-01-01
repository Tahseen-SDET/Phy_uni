import { describe, it, expect } from 'vitest';
import * as B from '../src/app/engine/bio7.js';

const near = (a, b, t = 0.02) => expect(Math.abs(a / b - 1)).toBeLessThan(t);
describe('the animations of the unit on cycles and biotechnology', () => {
  it('lets the carbon dioxide rise as long as more goes in than comes out', () => {
    const P = (years, burn, woods = 0) => ({ years, burn, woods });
    for (let b = 0; b <= 20; b += 2) { expect(Math.sign(B.perYear(P(0, b)))).toBe(Math.sign(b)); expect(B.ppm(P(50, b))).toBeGreaterThanOrEqual(B.ppm(P(10, b))); }
    expect(B.ppm(P(0, 10, 1))).toBe(B.PPM0); expect(B.perYear(P(0, 1, -2))).toBeLessThan(0);
  });
  it('holds more rain back the more forest there is, and keeps all the water', () => {
    for (const rain of [20, 60, 100]) for (let trees = 0; trees <= 100; trees += 25) { const p = { rain, trees }, q = { rain, trees: Math.min(100, trees + 25) }; expect(B.runOff(q)).toBeLessThanOrEqual(B.runOff(p)); expect(B.highest(q)).toBeLessThanOrEqual(B.highest(p)); expect(B.runOff(p) + B.soaked(p)).toBeLessThanOrEqual(rain + 1e-9); }
  });
  it('chokes a lake only when much fertiliser gets in', () => {
    const low = (feed, belt) => Math.min(...[...Array(81).keys()].map(day => B.oxygen({ feed, belt, day })));
    for (let f = 0; f < 30; f += 2) expect(low(f + 2, 0)).toBeLessThanOrEqual(low(f, 0) + 1e-9);
    expect(low(10, 0)).toBe(0); expect(low(10, 1)).toBeGreaterThan(6); expect(B.fishLeft({ feed: 0, belt: 0, day: 80 })).toBe(10); for (let d = 1; d <= 80; d++) expect(B.fishLeft({ feed: 10, belt: 0, day: d })).toBeLessThanOrEqual(B.fishLeft({ feed: 10, belt: 0, day: d - 1 }));
  });
  it('makes no more bacteria than the sugar allows, and none in the heat', () => {
    const P = (hours, sugar = 20, temp = 37, air = 1) => ({ hours, sugar, temp, air });
    for (const sugar of [0, 10, 20, 40]) for (let h = 0; h <= 36; h++) { expect(B.germs(P(h, sugar))).toBeLessThanOrEqual(0.01 + sugar / 2 + 1e-9); expect(B.sugarLeft(P(h, sugar))).toBeGreaterThanOrEqual(0); }
    expect(B.germs(P(20, 20, 50))).toBeLessThan(0.01); expect(B.germs(P(20, 20, 4))).toBeLessThanOrEqual(0.0101); expect(B.phase(P(20, 20, 50))).toBe('nothing grows'); expect(B.phase(P(1))).toBe('waking up'); expect(B.phase(P(8))).toBe('doubling again and again'); expect(B.phase(P(20))).toBe('dying off');
  });
  it('joins a gene to a ring only when the same scissors cut both, and with glue', () => {
    for (let gene = 0; gene < 3; gene++) for (let ring = 0; ring < 3; ring++) for (const glue of [0, 1]) { const p = { gene, ring, glue, hours: 10 }; expect(B.joined(p)).toBe(gene === ring && glue === 1); expect(B.insulin(p) > 0).toBe(gene === ring && glue === 1); }
    for (const { end } of B.SCISSORS) expect([...end].reverse().map(c => ({ A: 'T', T: 'A', G: 'C', C: 'G' })[c]).join('')).toBe(end);   // an end fits every other end that the same scissors have made
    expect(B.clonesOf(0)).toBeCloseTo(1, 5); near(B.clonesOf(5), 1024, 0.01);
  });
  it('lets the mean of many seeds come closer to the truth than that of a few', () => {
    const off = seeds => [0, 0.25, 0.5, 0.75].flatMap(salt => [0, 1, 2, 3, 4].map(turn => { const p = { salt, temp: 30, seeds, turn }; return Math.abs(B.rootMean(p) / B.rootTrue(p) - 1); })).reduce((a, b) => a + b) / 20;
    expect(off(4)).toBeLessThan(off(2)); expect(off(2)).toBeLessThan(off(0)); expect(off(4)).toBeLessThan(0.06);
    const p = { salt: 0.5, temp: 30, seeds: 4, turn: 0 }; expect(B.dish(p)).toEqual(B.dish({ ...p })); expect(B.sprouted(p)).toBeLessThanOrEqual(100); expect(B.sprouted({ ...p, salt: 1.25 })).toBe(0);
  });
  it('agrees with the answers that the lessons give', () => {
    const L = (day, feed = 10, belt = 0) => ({ day, feed, belt }); near(B.algae(L(20)), 24, 0.03); near(B.oxygen(L(10)), 7.7); expect(B.oxygen(L(30))).toBe(0); expect(B.fishLeft(L(80))).toBe(0); expect(B.fishLeft(L(80, 5))).toBe(10); expect(B.fishLeft(L(80, 6))).toBeLessThan(10); expect(B.fishLeft(L(80, 10, 1))).toBe(10);
    const T = (hours, sugar = 20, temp = 37, air = 1) => ({ hours, sugar, temp, air }), top = p => Math.max(...[...Array(73).keys()].map(i => B.germs({ ...p, hours: i / 2 })));
    near(B.germs(T(8)), 2.4, 0.03); near(B.germs(T(20)), 6.2); expect([20, 30, 37, 45].reduce((a, t) => B.germs(T(8, 20, t)) > B.germs(T(8, 20, a)) ? t : a)).toBe(37); near((B.germs(T(10, 40)) - B.germs(T(10, 20))) / 20, 0.5, 0.03); near(top(T(0, 20, 37, 0)) / top(T(0)), 0.2, 0.03);
    const G = hours => ({ gene: 0, ring: 0, glue: 1, hours }); near(B.insulin(G(6)), 0.2, 0.03); near(B.insulin(G(8)), 3.1); near(B.insulin(G(9)), 10.4); near(B.clonesOf(3), 64, 0.01); near(B.clonesOf(6) / B.clonesOf(3), 64, 0.01);
    const S = (seeds, salt, turn = 0, temp = 30) => ({ seeds, salt, turn, temp }), five = [0, 1, 2, 3, 4].map(t => B.rootMean(S(0, 0.25, t))); near(Math.max(...five) - Math.min(...five), 6.8); near(B.rootMean(S(4, 0)) - B.rootMean(S(4, 1)), 24.9); near(B.rootMean(S(4, 0, 0, 40)), 9, 0.03); near(B.rootMean(S(4, 0, 0, 20)), 14); near(B.rootMean(S(4, 0.5)), 18, 0.03);
    const sep = s => Math.min(...[0, 1, 2, 3, 4].map(t => B.rootMean(S(s, 0, t)))) - Math.max(...[0, 1, 2, 3, 4].map(t => B.rootMean(S(s, 0.25, t)))); expect(sep(0)).toBeLessThan(0); expect(sep(1)).toBeGreaterThan(0); expect(sep(2)).toBeGreaterThan(3);
  });
});
