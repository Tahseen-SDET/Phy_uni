import { describe, it, expect } from 'vitest';
import * as B from '../src/app/engine/bio8.js';

const steps = (a, b, d) => Array.from({ length: Math.round((b - a) / d) + 1 }, (_, i) => a + i * d);
describe('the animations of the seven optional lessons on seeds, respiration and food', () => {
  it('lets a seed sprout only with water, air and warmth, and get lighter until its leaves are green', () => {
    const P = (days, water = 1, temp = 28, kind = 0) => ({ days, water, temp, kind });
    for (const kind of [0, 1]) {
      const m = steps(0, 14, 0.5).map(d => B.dryMass(P(d, 1, 28, kind))), low = m.indexOf(Math.min(...m)) / 2;
      expect(low).toBeGreaterThanOrEqual(B.SEEDS2[kind].green); expect(low).toBeLessThanOrEqual(B.SEEDS2[kind].green + 0.5); for (let i = 1; i < m.length; i++) expect(Math.sign(m[i] - m[i - 1])).toBe(i / 2 <= low ? -1 : 1);
      for (const [w, t] of [[0, 28], [2, 28], [1, 4], [1, 44]]) { expect(B.rootLong(P(14, w, t, kind))).toBe(0); expect(B.dryMass(P(14, w, t, kind))).toBeCloseTo(B.dryMass(P(0)) * (kind ? 290 / 400 : 1), 5); }
    }
    expect(Math.round(B.dryMass(P(0)))).toBe(400); expect(Math.round(B.dryMass(P(8)))).toBe(273); expect(Math.round(B.dryMass(P(6)))).toBe(300); expect(Math.round(B.dryMass(P(14)))).toBe(400);
  });
  it('gets little from sugar without oxygen, and keeps the books of sugar right', () => {
    for (const cells of [0, 1]) for (const sugar of [1, 5, 10]) for (const oxygen of steps(0, 10, 1)) {
      const p = { oxygen, sugar, cells }; expect(B.burnt(p) + B.unburnt(p)).toBeCloseTo(sugar, 9); expect(B.burnt(p)).toBeLessThanOrEqual(oxygen / B.O2G + 1e-9); expect(B.energy({ ...p, oxygen: oxygen + 1 })).toBeGreaterThanOrEqual(B.energy(p) - 1e-9);
    }
    expect(B.energy({ oxygen: 8, sugar: 10, cells: 0 })).toBeCloseTo(160, 5); expect(B.energy({ oxygen: 0, sugar: 10, cells: 0 })).toBeCloseTo(8.3, 5); expect(B.energy({ oxygen: 4, sugar: 10, cells: 0 })).toBeCloseTo(84.15, 1);
    expect(B.co2({ oxygen: 0, sugar: 10, cells: 0 })).toBe(0); expect(B.lactic({ oxygen: 0, sugar: 10, cells: 1 })).toBe(0); expect(B.co2({ oxygen: 0, sugar: 10, cells: 1 })).toBeCloseTo(2.67, 2);
  });
  it('finds with each test only what it is for, and less vitamin C after boiling', () => {
    const look = (food, test) => B.shows({ food: B.FOODS.findIndex(f => f.name === food), test, boil: 0 })[0];
    expect(look('boiled rice', 0)).toBe('blue-black'); expect(look('egg white', 0)).toBe('stays brown'); expect(look('sugar water', 1)).toBe('stays blue'); expect(look('milk', 1)).toBe('brick red'); expect(look('egg white', 2)).toBe('violet'); expect(look('groundnut', 3)).toBe('milky'); expect(look('lemon juice', 4)).toMatch(/blue goes/);
    const d = m => B.dropsC({ food: B.FOODS.findIndex(f => f.name === 'lemon juice'), test: 4, boil: m }); expect(d(0)).toBeCloseTo(12.5, 5); expect(d(30)).toBeCloseTo(33.98, 1); expect(d(60)).toBeCloseTo(92.4, 0);
  });
  it('lets more iron in with fruit and less with tea, and never fills a bar beyond the top', () => {
    const P = (fruit, tea = 0, dal = 1, greens = 1, milk = 1) => ({ fruit, tea, dal, greens, milk });
    expect(B.ironIn(P(0))).toBeCloseTo(0.59, 2); expect(B.ironIn(P(1))).toBeCloseTo(1.07, 2); expect(B.ironIn(P(0, 1))).toBeCloseTo(0.27, 2);
    for (const fruit of [0, 1, 2, 3]) for (const tea of [0, 1]) for (const dal of [0, 3]) for (const greens of [0, 3]) for (const milk of [0, 3]) { const p = P(fruit, tea, dal, greens, milk); for (const k of ['protein', 'calcium', 'vitA', 'vitC', 'fibre']) { expect(B.share(k, p)).toBeGreaterThanOrEqual(0); expect(B.share(k, p)).toBeLessThanOrEqual(1); } expect(B.ironIn(P(fruit, 1, dal, greens, milk))).toBeLessThan(B.ironIn(P(fruit, 0, dal, greens, milk))); }
    expect(B.share('calcium', P(2, 0, 2, 3, 0))).toBeLessThan(0.65); for (const k of ['protein', 'vitA', 'vitC', 'fibre']) expect(B.share(k, P(2, 0, 2, 3, 0))).toBe(1);   // the day without milk of X5
  });
  it('takes a bite eight metres, the stations in their order', () => {
    for (const meal of [0, 1, 2]) for (const fibre of [0, 1]) { let w = -1, at = -1; for (const h of steps(0, 60, 0.25)) { const p = { hours: h, meal, fibre }, x = B.wayDone(p); expect(x).toBeGreaterThanOrEqual(w - 1e-9); expect(B.station(p)[0]).toBeGreaterThanOrEqual(at); w = x; at = B.station(p)[0]; } expect(w).toBeCloseTo(8.1, 5); }
    expect(B.wayDone({ hours: 3, meal: 1, fibre: 1 })).toBeCloseTo(0.6, 5); expect(B.wayDone({ hours: 7, meal: 1, fibre: 1 })).toBeCloseTo(6.6, 5); expect(B.station({ hours: 4, meal: 2, fibre: 1 })[0]).toBe(2); expect(B.station({ hours: 48, meal: 1, fibre: 0 })[0]).toBe(4); expect(B.station({ hours: 30, meal: 1, fibre: 1 })[0]).toBe(5);
  });
  it('makes an enzyme faster up to 40 °C, ruins it above, and wants its own acid', () => {
    const P = (temp, ph = 7, kind = 0, boiled = 0) => ({ temp, ph, kind, boiled });
    const best = steps(0, 80, 1).reduce((a, T) => B.rateE(P(T)) > B.rateE(P(a)) ? T : a, 0); expect(best).toBeGreaterThanOrEqual(38); expect(best).toBeLessThanOrEqual(40); for (let T = 1; T <= best; T++) expect(B.rateE(P(T))).toBeGreaterThan(B.rateE(P(T - 1))); for (let T = 41; T <= 80; T++) expect(B.rateE(P(T))).toBeLessThan(B.rateE(P(T - 1)));
    expect(Math.round(B.rateE(P(27)))).toBe(48); expect(Math.round(B.rateE(P(57)))).toBe(0); expect(Math.round(B.rateE(P(37, 2, 1)))).toBe(93); expect(Math.round(B.rateE(P(37, 7, 1)))).toBe(0); expect(Math.round(B.rateE(P(37, 8, 2)))).toBe(93); expect(B.rateE(P(37, 7, 0, 1))).toBe(0);
  });
  it('takes in more sugar the larger the wall is, and little when the blood stands still', () => {
    const P = (wall, long = 3, blood = 1) => ({ wall, long, blood });
    for (const long of steps(1, 6, 0.5)) for (let w = 1; w < 4; w++) { expect(B.area(P(w, long))).toBeGreaterThan(B.area(P(w - 1, long))); expect(B.takenUp(P(w, long))).toBeGreaterThan(B.takenUp(P(w - 1, long))); expect(B.takenUp(P(w, long, 0))).toBeLessThan(B.takenUp(P(w, long))); }
    expect(B.takenUp(P(0))).toBeCloseTo(6.5, 1); expect(B.takenUp(P(2))).toBeCloseTo(50, 0); expect(B.takenUp(P(3))).toBeGreaterThan(99.9); expect(B.area(P(3))).toBeCloseTo(31.8, 1); expect(B.takenUp(P(3, 1))).toBeCloseTo(95, 0); expect(B.takenUp(P(3, 3, 0))).toBeCloseTo(41.7, 1);
  });
});
