import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import { ELEMENTS, fillShells, outerOf, valencyOf, symbolOf, nameOf, superscript, checkShells, shellAnswer, shellCount, spots } from '../src/app/engine/shells.js';
import { check } from '../src/app/engine/checkers.js';
import { MODELS, OUTPUTS } from '../src/app/engine/predict.js';
import { raySpeed, byPlates, byCoils, spotAt, jumpNm, jumpE, seenLines, LAMPS, PAIRS, averageMass, BEAMS } from '../src/app/engine/chem3.js';

describe('electron shells', () => {
  it('fills the first twenty elements as the textbooks do', () => {
    expect(ELEMENTS.length).toBe(20); expect([symbolOf(11), nameOf(19)]).toEqual(['Na', 'potassium']);
    expect([1, 2, 3, 10, 11, 18, 19, 20].map(n => fillShells(n).join())).toEqual(['1', '2', '2,1', '2,8', '2,8,1', '2,8,8', '2,8,8,1', '2,8,8,2']);
    for (let n = 1; n <= 20; n++) expect(fillShells(n).reduce((a, b) => a + b, 0)).toBe(n);
    expect(Array.from({ length: 20 }, (_, i) => valencyOf(i + 1))).toEqual([1, 0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2]);
    expect([outerOf(8), outerOf(2)]).toEqual([6, 2]); expect([superscript(1), superscript(-2), superscript(0)]).toEqual(['⁺', '²⁻', '']);
  });
  it('accepts the right diagram, for atoms and ions', () => {
    for (let z = 1; z <= 20; z++) { const p = { type: 'shells', z }; expect(checkShells(p, shellAnswer(p)).correct).toBe(true); expect(check(p, shellAnswer(p)).correct).toBe(true); }
    expect(shellAnswer({ z: 17, charge: -1 })).toEqual([2, 8, 8]); expect(shellAnswer({ z: 11, charge: 1 })).toEqual([2, 8, 0]); expect(shellCount({ z: 19 })).toBe(4);
  });
  it('says what is wrong, without giving the answer', () => {
    const na = { z: 11 }, say = r => checkShells(na, r).feedback;
    expect(checkShells(na, [0, 0, 0]).status).toBe('format'); expect(say([3, 8, 0])).toMatch(/first shell holds 2/); expect(say([2, 9, 0])).toMatch(/second shell holds 8/); expect(say([2, 7, 2])).toMatch(/Fill the second shell/);
    expect(say([2, 8, 2])).toMatch(/12 electrons: too many/); expect(say([2, 8, 0])).toMatch(/as many electrons as protons/); expect(checkShells({ z: 16, charge: -2 }, [2, 8, 6]).feedback).toMatch(/2 electrons more/); expect(checkShells({ z: 19 }, [2, 8, 9, 0]).feedback).toMatch(/third shell takes 8/);
  });
  it('gives every electron a place of its own', () => { for (let n = 1; n <= 8; n++) { const a = spots(n); expect(a.length).toBe(n); expect(new Set(a).size).toBe(n); } expect(spots(2, true)).toEqual([-90, 90]); });
});

describe('the atom unit’s animations', () => {
  it('bends rays as Thomson measured', () => {
    const p = { beam: 0, volts: 2000, plates: 120, field: 0 };
    expect(raySpeed(p) / 1e7).toBeCloseTo(2.65, 2); expect(spotAt(p)).toBeCloseTo(1.6, 6); expect(Math.abs(spotAt({ ...p, field: 0.3 }))).toBeLessThan(0.02);
    expect(120 / 0.015 / 0.3e-3 / raySpeed(p)).toBeCloseTo(1, 1);                       // E ÷ B is the speed
    expect(byPlates({ ...p, beam: 1 })).toBeCloseTo(-1.6, 6); expect(byCoils({ ...p, beam: 1, field: 0.5 })).toBeLessThan(0.1); expect(spotAt({ ...p, beam: 3, field: 0.5 })).toBe(0);
    expect(spotAt({ ...p, volts: 3000 })).toBeLessThan(spotAt(p)); expect(BEAMS.length).toBe(4);
  });
  it('builds atoms: protons decide the element, electrons the charge', () => {
    const na = { protons: 11, neutrons: 12, electrons: 11 }; expect(MODELS.atom.f(na)).toBe(23); expect(MODELS.atom.f({ ...na, electrons: 10 })).toBe(23); expect(OUTPUTS.atom.charge.f({ ...na, electrons: 10 })).toBe(1); expect(OUTPUTS.atom.shells.f(na)).toBe(3);
    expect([7, 9, 10].map(z => MODELS.shells.f({ z }))).toEqual([3, 1, 0]);
  });
  it('gives hydrogen its measured lines', () => {
    [[3, 656.3], [4, 486.1], [5, 434.0], [6, 410.2]].forEach(([high, nm]) => expect(Math.abs(jumpNm({ high, low: 2 }) - nm)).toBeLessThan(0.3));
    expect(jumpNm({ high: 2, low: 1 })).toBeCloseTo(121.5, 0); expect(jumpE({ high: 3, low: 2 })).toBeCloseTo(1.89, 2); expect(jumpNm({ high: 2, low: 5 })).toBeGreaterThan(0);
  });
  it('blurs the lines of a lamp when the slit is wide', () => {
    const lines = (lamp, slit) => seenLines({ lamp, slit }); expect([lines(0, 0.5), lines(1, 0.5), lines(4, 0.1), lines(4, 0.5)]).toEqual([0, 4, 2, 1]);
    LAMPS.forEach(l => l.lines.forEach((q, i) => expect(q[0]).toBeGreaterThan(i ? l.lines[i - 1][0] : 380)));
  });
  it('averages isotopes by their share', () => {
    expect(averageMass({ pair: 0, share: 24 })).toBeCloseTo(35.48, 6); expect(averageMass({ pair: 1, share: 80 })).toBeCloseTo(10.8, 6); PAIRS.forEach(e => expect(e.heavy).toBeGreaterThan(e.light));
    const c = JSON.parse(fs.readFileSync('content/legacy/SIM_CONTROLS.json', 'utf8')); expect(c.isotopes[0][8]).toEqual(PAIRS.map(e => e.name)); expect(c.lamps[0][8].length).toBe(LAMPS.length);
  });
});
