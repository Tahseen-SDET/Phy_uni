import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import { MOLS, OUTER, atomsOf, dotsAnswer, dotsTotal, dotsPlaced, roundAtom, checkDots, dotsWords, loneSpots, sub } from '../src/app/engine/lewis.js';
import { check } from '../src/app/engine/checkers.js';
import { MODELS, OUTPUTS } from '../src/app/engine/predict.js';
import { CHANGES, allBefore, balance, used, JOINS, around, rightPairs, SHARERS, roundCentre, CENTRES, cellCurrent, swap, wireI, fmassOf, carbonShare, compound, tablets, meanTime } from '../src/app/engine/chem4.js';
const J = f => JSON.parse(fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8'));
const sum = l => l.reduce((n, x) => n + x[1], 0);

describe('dot structures', () => {
  it('has a right answer for every molecule: all electrons used, full shells', () => {
    for (const m of Object.keys(MOLS)) {
      const a = dotsAnswer(m), at = atomsOf(m); expect([m, dotsPlaced(a)]).toEqual([m, dotsTotal(m)]);
      at.forEach((s, i) => { expect(Number.isInteger(a.lone[i])).toBe(true); expect([m, s, roundAtom(m, a, i)]).toEqual([m, s, s === 'H' ? 2 : s === 'B' ? 6 : 8]); });
      expect(checkDots({ mol: m }, a).correct).toBe(true); expect(check({ type: 'dots', mol: m }, a).correct).toBe(true);
    }
    expect([dotsTotal('CO2'), dotsTotal('H2O2'), dotsTotal('N2H4'), dotsTotal('BF3')]).toEqual([16, 14, 14, 24]); expect(OUTER.Xe).toBe(8);
  });
  it('says what is wrong, without giving the answer', () => {
    const say = (mol, links, lone) => checkDots({ mol }, { links, lone });
    expect(say('N2', [0], [0, 0]).status).toBe('format'); expect(say('N2', [0], [1, 1]).feedback).toMatch(/Nothing holds N and N together/);
    expect(say('N2', [1], [3, 3]).feedback).toMatch(/placed 14 electrons\. The atoms bring only 10/); expect(say('N2', [2], [1, 1]).feedback).toMatch(/only 6 electrons round it/);
    expect(say('H2O', [2, 1], [1, 0, 0]).feedback.length).toBeGreaterThan(20); expect(say('H2O', [1, 1], [1, 2, 0]).feedback).toMatch(/Its only shell holds 2/);
    expect(say('BF3', [2, 1, 1], [0, 2, 3, 3]).feedback).toMatch(/only 3 of its own/); expect(say('CO2', [1, 3], [3, 0, 1]).feedback).toMatch(/don't share as their valencies say/);
  });
  it('puts a structure into words, and gives each lone pair its own place', () => {
    expect(dotsWords('HCN')).toBe('one shared pair between H and C, three shared pairs between C and N, no lone pairs on C, one lone pair on N'); expect(sub('C2H4')).toBe('C₂H₄');
    for (const m of Object.keys(MOLS)) atomsOf(m).forEach((_, i) => { const n = dotsAnswer(m).lone[i], s = loneSpots(m, i, n); expect(new Set(s).size).toBe(n); });
  });
});

describe('the animations of how atoms join', () => {
  it('keeps the mass in every reaction, and shows it on a closed balance', () => {
    CHANGES.forEach((c, react) => {
      expect(sum(c.on) + c.air).toBeCloseTo(sum(c.out), 9);
      const p = { react, lid: 1, done: 0 }; expect(balance({ ...p, done: 100 })).toBe(balance(p)); expect(balance({ react, lid: 0, done: 100 }) - balance({ react, lid: 0, done: 0 })).toBeCloseTo(c.air - c.gas, 9);
    });
    expect(balance({ react: 0, lid: 1, done: 40 })).toBeCloseTo(248.4, 9); expect(allBefore({ react: 2 })).toBeCloseTo(8, 9);
  });
  it('joins elements in one ratio only', () => {
    expect(used({ join: 0, a: 3, b: 40 }).made).toBeCloseTo(18 + 9, 9); expect(used({ join: 0, a: 4, b: 16 }).made).toBeCloseTo(18, 9);
    for (let join = 0; join < JOINS.length; join++) { const u = used({ join, a: 7, b: 11 }); expect(u.a / u.b).toBeCloseTo(JOINS[join].ra / JOINS[join].rb, 9); expect(u.a + u.b).toBeCloseTo(u.made, 9); }
  });
  it('counts the electrons round an atom', () => {
    expect([1, 2, 3].map(pairs => around({ mol: 3, pairs }))).toEqual([6, 7, 8]); expect(SHARERS.map(rightPairs)).toEqual([1, 1, 2, 3, 1, 1, 1, 1, 2]);
    expect([2, 4, 6].map(bonds => roundCentre({ centre: 6, bonds }))).toEqual([8, 10, 12]); expect(roundCentre({ centre: 1, bonds: 6 })).toBe(6);
    expect(CENTRES.flatMap((c, centre) => c.known.filter(n => OUTER[c.s] + n > 8 && roundCentre({ centre, bonds: n }) > 8)).length).toBe(8);
  });
  it('lets ions carry a current only when they are free, and metals less when they are hot', () => {
    expect([0, 1, 2].map(state => cellCurrent({ stuff: 0, state, volts: 6 }))).toEqual([0, 120, 360]); expect([0, 1, 2].map(state => cellCurrent({ stuff: 1, state, volts: 6 }))).toEqual([0, 0, 0]);
    expect(wireI({ temp: 20, volts: 3 })).toBeCloseTo(1.5, 9); expect(wireI({ temp: 300, volts: 3 })).toBeCloseTo(0.72, 2); expect(wireI({ temp: -40, volts: 3 })).toBeCloseTo(1.96, 2);
  });
  it('moves electrons until the charges cancel', () => {
    const f = (metal, taker) => { const s = swap({ metal, taker }); return [s.m[0], s.metals, s.n[0], s.takers, s.moved]; };
    expect(f(1, 1)).toEqual(['Na', 1, 'Cl', 1, 1]); expect(f(2, 4)).toEqual(['Mg', 3, 'N', 2, 6]); expect(f(3, 2)).toEqual(['Al', 2, 'O', 3, 6]); expect(f(2, 3)).toEqual(['Mg', 1, 'S', 1, 2]);
  });
  it('adds up masses and shares, and times tablets', () => {
    expect(fmassOf({ c: 12, h: 22, o: 11 })).toBe(342); expect(compound({ c: 6, h: 12, o: 6 })).toBe('glucose'); expect(carbonShare({ c: 1, h: 0, o: 1 })).toBeCloseTo(42.86, 2); expect(carbonShare({ c: 1, h: 0, o: 2 })).toBeCloseTo(27.27, 2);
    expect(MODELS.fmass.f({ c: 2, h: 6, o: 1 })).toBe(46); expect(OUTPUTS.fmass.share.f({ c: 1, h: 4, o: 0 })).toBeCloseTo(75, 9);
    const t = { temp: 20, pieces: 0, trial: 1 }; expect(meanTime(t)).toBeCloseTo(64.4, 1); expect(meanTime({ ...t, temp: 60 }) / meanTime(t)).toBeCloseTo(0.25, 9); expect(meanTime({ ...t, pieces: 3 }) / meanTime(t)).toBeCloseTo(0.25, 9);
    const l = tablets(t); expect(new Set(l.map(x => x.toFixed(1))).size).toBeGreaterThan(3); expect((Math.max(...l) - Math.min(...l)) / meanTime(t)).toBeGreaterThan(0.1);
  });
  it('gives every animation a slider with a scale, for the graph and the table under it', () => {
    for (const [sim, rows] of Object.entries(J('content/legacy/SIM_CONTROLS.json'))) expect([sim, rows.some(r => !['switch', 'steps'].includes(r[7]))]).toEqual([sim, true]);
  });
  it('has the same lists on its sliders', () => {
    const c = J('content/legacy/SIM_CONTROLS.json'); expect(c.vessel[0][8].length).toBe(CHANGES.length); expect(c.ratio[0][8]).toEqual(JOINS.map(j => j.name)); expect(c.share[0][8].length).toBe(SHARERS.length); expect(c.octet[0][8]).toEqual(CENTRES.map(x => x.name));
  });
});
