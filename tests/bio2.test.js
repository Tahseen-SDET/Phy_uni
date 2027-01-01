import { describe, it, expect } from 'vitest';
import { WIDTHS, long, enlarged, across, cellCm, toolFor, field, inView, total, blurOf, lightOf, viewWords, perCell, newCells, combos, stage, STAGES, GAPS, limit, limitUm, dip, areTwo, like, finest, fits } from '../src/app/engine/bio2.js';
import { MODELS, OUTPUTS } from '../src/app/engine/predict.js';

describe('the animations of the unit on cells', () => {
  it('writes a length with the unit that suits it', () => { expect(['m', 'cm', 'mm', 'µm', 'nm'].every((u, i) => long([2, 0.05, 2e-3, 5e-5, 2e-8][i]).endsWith(' ' + u))).toBe(true); expect(long(2e-4)).toBe('200 µm'); expect(long(1e-6)).toBe('1 µm'); expect(long(0.01)).toBe('1 cm'); });
  it('goes down from a leaf to a ribosome, and keeps size and number in step', () => {
    for (let v = 0; v < WIDTHS.length; v++) for (const what of [0, 1, 2]) { const p = { view: v, what, screen: 10 }; expect(across(p) * cellCm(p)).toBeCloseTo(10, 6); expect(enlarged(p) * WIDTHS[v]).toBeCloseTo(0.1, 9); }
    expect(toolFor({ view: 0 })).toBe(0); expect(toolFor({ view: 8 })).toBe(1); expect(toolFor({ view: 16 })).toBe(2);
  });
  it('shows a narrower, darker view through a stronger objective', () => {
    const P = (obj, sample = 0, o = {}) => ({ obj, sample, focus: 50, light: 45, ...o });
    expect([0, 1, 2].map(o => field(P(o)))).toEqual([5, 2, 0.5]); expect([0, 1, 2].map(o => total(P(o)))).toEqual([40, 100, 400]); expect([0, 1, 2].map(o => inView(P(o)))).toEqual([20, 8, 2]); expect(inView(P(2, 1))).toBeCloseTo(8.33, 2);
    expect(viewWords(P(1))).toBe('sharp and clear'); expect(viewWords(P(2, 0, { light: 25 }))).toBe('too dark'); expect(viewWords(P(0, 0, { light: 90 }))).toBe('too bright'); expect(viewWords(P(2, 0, { focus: 54, light: 80 }))).toBe('blurred'); expect(blurOf(P(0, 0, { focus: 60 }))).toBe(0); expect(lightOf(P(1))).toBe(0);
  });
  it('multiplies the two lenses, and lets only the objective decide the finest gap', () => {
    const P = (obj, eye, size = 50) => ({ obj, eye, size });
    expect(MODELS.lenses.f(P(2, 1))).toBeCloseTo(20, 6); expect(MODELS.lenses.f(P(1, 1))).toBeCloseTo(5, 6); expect(MODELS.lenses.f(P(2, 3)) / MODELS.lenses.f(P(2, 1))).toBeCloseTo(2, 9);
    for (const e of [0, 1, 2, 3]) expect(finest(P(2, e))).toBeCloseTo(0.423, 3); expect(finest(P(0, 1))).toBeCloseTo(2.75, 6); expect(finest(P(3, 1))).toBeCloseTo(0.22, 6);
    expect([0, 1, 2, 3].map(e => fits(P(2, e)))).toEqual([-1, 0, 0, 1]);
  });
  it('keeps the number of chromosomes in mitosis and halves it in meiosis', () => {
    for (let pairs = 1; pairs <= 4; pairs++) { const a = { kind: 0, pairs, t: 100 }, b = { kind: 1, pairs, t: 100 }; expect(perCell(a)).toBe(2 * pairs); expect(perCell(b)).toBe(pairs); expect(newCells(a) * perCell(a)).toBe(4 * pairs); expect(newCells(b) * perCell(b)).toBe(4 * pairs); expect(combos(b)).toBe(2 ** pairs); }
    for (const kind of [0, 1]) for (let t = 0; t <= 100; t++) expect(typeof stage({ kind, t, pairs: 2 })).toBe('string'); expect(STAGES[0].at(-1)[1]).toBe(stage({ kind: 0, t: 100 })); expect(stage({ kind: 1, t: 57 })).toContain('half the number');
  });
  it('sees two dots down to the limit, and one blot below it', () => {
    expect(limitUm({ tool: 0 })).toBeCloseTo(100, 6); expect(limitUm({ tool: 1, wave: 550 })).toBeCloseTo(0.2037, 3); expect(limit({ tool: 2 })).toBe(2e-10);
    for (const tool of [0, 1, 2]) { let last = -1; for (let g = 0; g < GAPS.length; g++) { const p = { gap: g, tool, wave: 550 }, d = dip(p); expect(d).toBeGreaterThanOrEqual(last - 1e-9); last = d; if (GAPS[g] >= limit(p)) expect(areTwo(p)).toBe(true); if (GAPS[g] < 0.9 * limit(p)) expect(areTwo(p)).toBe(false); expect(like(p)).toBeTruthy(); } }
    for (const [gap, wave, two] of [[10, 550, true], [9, 550, false], [10, 700, false], [10, 500, true]]) expect(areTwo({ gap, tool: 1, wave })).toBe(two); expect(areTwo({ gap: 11, tool: 1, wave: 550 })).toBe(true); expect(areTwo({ gap: 1, tool: 2, wave: 550 })).toBe(true); expect(areTwo({ gap: 0, tool: 2, wave: 550 })).toBe(false);
  });
  it('gives the predictions of the lessons their numbers', () => {
    expect(MODELS.scope.f({ obj: 1, sample: 0, focus: 50, light: 45 })).toBe(8); expect(MODELS.divide.f({ kind: 1, pairs: 2, t: 100 })).toBe(2); expect(MODELS.twodots.f({ gap: 12, tool: 1, wave: 550 })).toBeGreaterThan(95); expect(MODELS.twodots.f({ gap: 9, tool: 1, wave: 550 })).toBe(0); expect(OUTPUTS.divide.combos.f({ kind: 1, pairs: 3, t: 0 })).toBe(8);
  });
});
