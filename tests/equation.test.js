import { describe, expect, it } from 'vitest';
import { balance, checkEquation, countAtoms, equationText, formulaText, parseEquation, parseFormula } from '../src/app/engine/equation.js';
import { check } from '../src/app/engine/checkers.js';
import { EQUATIONS } from '../src/late/eqdata.js';

const all = EQUATIONS.flatMap(s => s.items), bal = (left, right, answer) => ({ type: 'equation', ask: 'balance', left, right, answer });
const water = bal(['H2', 'O2'], ['H2O'], [2, 1, 2]);

describe('reading formulas', () => {
  it('counts atoms through brackets, water of crystallisation, charges and state symbols', () => {
    expect(parseFormula('Al2(SO4)3').atoms).toEqual({ Al: 2, S: 3, O: 12 });
    expect(parseFormula('K4[Fe(CN)6]').atoms).toEqual({ K: 4, Fe: 1, C: 6, N: 6 });
    expect(parseFormula('CuSO4·5H2O').atoms).toEqual({ Cu: 1, S: 1, O: 9, H: 10 });
    expect(parseFormula('CuSO4.5H2O').error).toBeTruthy();
    expect(parseFormula('SO4^2-')).toMatchObject({ atoms: { S: 1, O: 4 }, charge: -2 });
    expect(parseFormula('Na⁺')).toMatchObject({ atoms: { Na: 1 }, charge: 1 });
    expect(parseFormula('SO₄²⁻')).toMatchObject({ atoms: { S: 1, O: 4 }, charge: -2 });
    expect(parseFormula('H2O(l)')).toMatchObject({ atoms: { H: 2, O: 1 }, state: 'l', text: 'H2O' });
    expect(parseFormula('Co').atoms).toEqual({ Co: 1 }); expect(parseFormula('CO').atoms).toEqual({ C: 1, O: 1 });
  });
  it('refuses what isn’t a formula, and says what is wrong', () => {
    expect(parseFormula('h2o').error).toBe('case'); expect(parseFormula('Xx2').error).toBe('element');
    for (const f of ['Ca(OH2', 'CaOH)2', 'Ca()2']) expect(parseFormula(f).error).toBe('bracket');
    for (const f of ['', '2', '+', 'H0']) expect(parseFormula(f).error).toBeTruthy();
  });
  it('writes small and raised numbers', () => {
    expect(formulaText('Ca(OH)2')).toBe('Ca(OH)₂'); expect(formulaText('SO4^2-')).toBe('SO₄²⁻'); expect(formulaText('Ag^+')).toBe('Ag⁺'); expect(formulaText('CuSO4·5H2O')).toBe('CuSO₄·5H₂O');
    expect(equationText(['H2', 'O2'], ['H2O'], [2, 1, 2])).toBe('2H₂ + O₂ → 2H₂O');
  });
});

describe('balancing', () => {
  it('finds the smallest whole numbers', () => {
    expect(balance(['FeS2', 'O2'], ['Fe2O3', 'SO2'])).toEqual([4, 11, 2, 8]);
    expect(balance(['KMnO4', 'HCl'], ['KCl', 'MnCl2', 'H2O', 'Cl2'])).toEqual([2, 16, 2, 2, 8, 5]);
    expect(balance(['Cu', 'Ag^+'], ['Cu^2+', 'Ag'])).toEqual([1, 2, 1, 2]);
    expect(balance(['Fe'], ['Cu'])).toBe(null);          // can't be done
    expect(balance(['C', 'O2'], ['CO', 'CO2'])).toBe(null);   // more than one way
  });
  it('counts both sides, and the charge when there is one', () => {
    expect(countAtoms(['H2', 'O2'], ['H2O'], [1, 1, 1])).toEqual([{ el: 'H', left: 2, right: 2 }, { el: 'O', left: 2, right: 1 }]);
    expect(countAtoms(['Cu', 'Ag^+'], ['Cu^2+', 'Ag'], [1, 1, 1, 1]).pop()).toEqual({ el: 'charge', left: 1, right: 2 });
  });
  it('marks the numbers, and says which atom to look at', () => {
    expect(check(water, [2, 1, 2]).correct).toBe(true);
    expect(checkEquation(water, [1, 1, 1]).feedback).toMatch(/oxygen atoms: 2 on the left and 1 on the right/);
    expect(checkEquation(water, [4, 2, 4])).toMatchObject({ correct: false, status: 'close' }); expect(checkEquation(water, [4, 2, 4]).feedback).toMatch(/by 2/);
    for (const r of [null, [2, 1], [2, 1, 0], [2, 1, 1.5]]) expect(checkEquation(water, r).status).toBe('format');
    expect(checkEquation(bal(['Cu', 'Ag^+'], ['Cu^2+', 'Ag'], [1, 2, 1, 2]), [1, 1, 1, 1]).feedback).toMatch(/charges don’t: the total is 1 on the left and 2 on the right/);
  });
});

describe('typed equations and formulas', () => {
  const lime = { type: 'equation', ask: 'write', left: ['Ca', 'H2O'], right: ['Ca(OH)2', 'H2'], answer: [1, 2, 1, 1], names: { 'Ca(OH)2': 'calcium hydroxide' } };
  it('takes any arrow, any order, small numbers, spaces and state symbols', () => {
    for (const t of ['Ca + 2H2O -> Ca(OH)2 + H2', '2H2O+Ca→H2+Ca(OH)2', 'Ca + 2 H₂O = Ca(OH)₂ + H₂', 'Ca(s) + 2H2O(l) --> Ca(OH)2(aq) + H2(g)', 'Ca + H2O + H2O => Ca(OH)2 + H2']) expect(check(lime, t).correct, t).toBe(true);
    expect(parseEquation('Cu + 2Ag^+ -> Cu^2+ + 2Ag').right[0].f.charge).toBe(2);
  });
  it('says what is wrong without giving a formula away', () => {
    const say = t => checkEquation(lime, t);
    expect(say('Ca + 2H2O').status).toBe('format'); expect(say('Ca + 2H2O').feedback).toMatch(/arrow/);
    expect(say('Ca + 2H2O -> CaOH2 + H2').feedback).toMatch(/isn’t the formula of anything/);
    expect(say('Ca + 2H2O -> H2').feedback).toMatch(/calcium hydroxide is missing from the right side/);
    expect(say('Ca(OH)2 + H2 -> Ca + 2H2O').feedback).toMatch(/backwards/);
    expect(say('Ca + H2O -> Ca(OH)2 + H2').feedback).toMatch(/atoms/); expect(say('Ca + 2OH2 -> Ca(OH)2 + H2').status).toBe('close');
    expect(say('ca + 2H2O -> Ca(OH)2 + H2').feedback).toMatch(/capital/);
    for (const t of ['Ca + + H2O -> H2', 'Ca + 0H2O -> H2', 'a -> b -> c', '', '->']) expect(say(t).status, t).toBe('format');
  });
  it('marks a formula by its atoms and the way it is written', () => {
    const p = { type: 'equation', ask: 'formula', formula: 'Mg(OH)2' };
    expect(check(p, 'Mg(OH)2').correct).toBe(true); expect(check(p, 'Mg(OH)₂').correct).toBe(true);
    expect(check(p, 'MgO2H2')).toMatchObject({ correct: false, status: 'close' });
    expect(check(p, 'MgOH').feedback).toMatch(/right elements/); expect(check(p, 'MgCl2').feedback).toMatch(/which elements/);
    expect(check(p, 'mgoh2').status).toBe('format'); expect(check(p, '2Mg(OH)2').status).toBe('format');
  });
});

describe('the equation practice', () => {
  it('has 28 questions, each with the smallest numbers, four hints and an answer that passes', () => {
    expect(all.length).toBe(28); expect(new Set(all.map(q => q.id)).size).toBe(28);
    for (const q of all) {
      expect(q.hints.length, q.id).toBe(4); expect(q.solution, q.id).toBeTruthy();
      if (q.ask === 'formula') { expect(check(q, q.formula).correct, q.id).toBe(true); continue; }
      expect(q.answer, q.id).toEqual(balance(q.left, q.right));
      const typed = `${q.left.map((f, i) => q.answer[i] + f).join(' + ')} -> ${q.right.map((f, i) => q.answer[q.left.length + i] + f).join(' + ')}`;
      expect(check(q, q.ask === 'write' ? typed : q.answer).correct, q.id).toBe(true);
      expect(q.hints[3], q.id).toBe(equationText(q.left, q.right, q.answer));
      if (q.ask === 'balance') expect(check(q, q.answer.map(() => 1)).correct, q.id).toBe(false);
    }
  });
});
