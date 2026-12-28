import { describe, it, expect } from 'vitest';
import { EQS, SPLIT, wrong, smallest, countUp, KINDS, pieces, CUPS, endT, rise, heatOut, TABLE, period, groupOf, columnOf, shown, FAMILIES, stateOf, meltsAt, RANK, swaps, lostMg, newMg, swapped, gone, stripOf, saltOf } from '../src/app/engine/chem5.js';
import { MODELS } from '../src/app/engine/predict.js';

describe('the animations of reactions and the periodic table', () => {
  it('has a right set of smallest numbers for every equation, and sees every wrong one', () => {
    EQS.forEach((e, eq) => {
      const [a, b, c, d = 1] = e.right, p = { eq, a, b, c, d }; expect([e.name, wrong(p), smallest(p)]).toEqual([e.name, 0, true]);
      expect(wrong({ eq, a: a * 2, b: b * 2, c: c * 2, d: d * 2 })).toBe(0); expect(smallest({ eq, a: a * 2, b: b * 2, c: c * 2, d: d * 2 })).toBe(false); expect(wrong({ ...p, a: a + 1 })).toBeGreaterThan(0);
      for (const f of [...e.l, ...e.r]) expect(SPLIT[f]).toBeTruthy(); expect(Math.max(...e.right)).toBeLessThanOrEqual(6);
    });
    expect(countUp({ eq: 3, a: 1, b: 1, c: 1, d: 2 })).toEqual({ C: { l: 1, r: 1 }, H: { l: 4, r: 4 }, O: { l: 2, r: 4 } });
  });
  it('counts the separate pieces of each kind of reaction', () => {
    expect(KINDS.map((_, kind) => [0, 100].map(done => pieces({ kind, n: 4, done })))).toEqual([[8, 4], [4, 8], [8, 8], [8, 8]]);
    expect(pieces({ kind: 1, n: 4, done: 50 })).toBe(6);
  });
  it('warms and cools the cup in proportion', () => {
    expect(endT({ cup: 1, mass: 2, water: 100 })).toBeCloseTo(30.43, 2); expect(rise({ cup: 1, mass: 4, water: 100 })).toBeCloseTo(2 * rise({ cup: 1, mass: 2, water: 100 }), 9); expect(rise({ cup: 1, mass: 4, water: 200 })).toBeCloseTo(rise({ cup: 1, mass: 2, water: 100 }), 9);
    CUPS.forEach((c, cup) => { const T = endT({ cup, mass: 5, water: 100 }); expect(T).toBeGreaterThan(0); expect(T).toBeLessThan(80); expect(Math.sign(heatOut({ cup, mass: 1 }))).toBe(c.q > 0 ? 1 : -1); });
  });
  it('puts the first twenty elements in their places', () => {
    TABLE.forEach(([, , , s], i) => expect(s.reduce((a, b) => a + b, 0)).toBe(i + 1));
    expect([1, 2, 3, 10, 11, 17, 18, 20].map(z => [period(z), groupOf(z)])).toEqual([[1, 1], [1, 18], [2, 1], [2, 18], [3, 1], [3, 17], [3, 18], [4, 2]]);
    for (const [a, b] of [[3, 9], [11, 17]]) for (let z = a; z < b; z++) expect(shown({ show: 0 }, z)).toBeGreaterThan(shown({ show: 0 }, z + 1));   // atoms shrink along a period
    expect(columnOf(2)).toBe(8); expect(new Set(TABLE.map((_, i) => `${period(i + 1)}|${columnOf(i + 1)}`)).size).toBe(20);
  });
  it('has families whose members melt and boil in order', () => {
    for (const f of FAMILIES) { expect(f.does.length).toBe(f.list.length); f.list.forEach(m => expect(m[2]).toBeLessThan(m[3])); }
    expect(FAMILIES[1].list.map(m => stateOf(m, 20))).toEqual(['gas', 'gas', 'liquid', 'solid']); expect(meltsAt({ family: 1, member: 5 })).toBe(114);
  });
  it('lets only the metal that gives more readily push out the other, electron for electron', () => {
    for (let strip = 0; strip < 4; strip++) for (let salt = 0; salt < 4; salt++) {
      const p = { strip, salt, time: 6 }; expect(swaps(p)).toBe(RANK.indexOf(stripOf(p)) < RANK.indexOf(saltOf(p)));
      if (!swaps(p)) { expect(newMg(p)).toBe(0); continue; }
      expect(lostMg(p) / stripOf(p)[3] * stripOf(p)[2]).toBeCloseTo(newMg(p) / saltOf(p)[3] * saltOf(p)[2], 9); expect(swapped(p)).toBeCloseTo(gone(p) * 2 * 6.022, 9);
    }
    expect(newMg({ strip: 1, salt: 2, time: 10 })).toBeLessThan(63.5);
  });
  it('has a prediction model for each', () => { for (const s of ['balancer', 'partners', 'cupheat', 'ptable', 'family', 'redox']) expect(typeof MODELS[s].f).toBe('function'); });
});
