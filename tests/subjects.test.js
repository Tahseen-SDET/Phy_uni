// Phase 8: subjects beside physics, and what a backup restores.
import { describe, it, expect, beforeAll } from 'vitest';
import fs from 'node:fs';
const J = p => JSON.parse(fs.readFileSync(new URL('../' + p, import.meta.url), 'utf8'));
beforeAll(() => { globalThis.SCHOOL_YEARS = J('content/legacy/SCHOOL_YEARS.json'); globalThis.SUBJECT_YEARS = J('content/legacy/SUBJECT_YEARS.json'); });
import { subjectOf, subject, gradeOf, yearIn, yearOfId, subjectsIn, manySubjects, yearInfo, yearName, gradeName, isTrial } from '../src/app/core/subjects.js';
import { cleanBackup, validateBackup, reorderLegacy, G9_ORDER } from '../src/app/core/migrate.js';
import { termRanges } from '../src/app/engine/path.js';
import { finishedOn, isoDay } from '../src/app/engine/study.js';
import { applySaved, codesOf } from '../src/app/engine/boardpath.js';
import { mergeLegacy } from '../src/app/engine/syncmerge.js';
import { parseUnit } from '../src/app/engine/units.js';
import { MODELS, OUTPUTS, sayValue } from '../src/app/engine/predict.js';
import { SIZES, kindOf, percent, beam, sinks } from '../src/app/engine/chem.js';

describe('subjects', () => {
  it('reads the subject, the grade and the year from a name', () => {
    expect(['g9', 'chem-g9', 'bio-g10', 'math-g6', 'sci-g3', 'ug1'].map(subjectOf)).toEqual(['physics', 'chemistry', 'biology', 'maths', 'science', 'physics']);
    expect(['g9', 'chem-g9', 'math-ug2'].map(gradeOf)).toEqual(['g9', 'g9', 'ug2']);
    expect(['g9-w05-p1', 'g9-x5', 'chem-g9-w01-p12b', 'chem-g9:1:2', 'g10:4:5'].map(yearOfId)).toEqual(['g9', 'g9', 'chem-g9', 'chem-g9', 'g10']);
    expect([yearIn('chemistry', 'g9'), yearIn('physics', 'chem-g9'), yearIn('maths', 'chem-g9')]).toEqual(['chem-g9', 'g9', 'math-g9']);
    // Topic ids look a little like years, and are not: maths topics belong to physics' map.
    expect(subjectOf('math.ratio')).toBe('physics');
    expect(subject('chem-g9').person).toBe('chemist');
  });
  it('knows which subjects a grade has', () => {
    expect(subjectsIn('g9').map(s => s.id)).toEqual(['physics', 'chemistry']);
    expect(subjectsIn('chem-g9').map(s => s.id)).toEqual(['physics', 'chemistry']);
    expect([manySubjects('g9'), manySubjects('g10')]).toEqual([true, false]);
    expect([yearName('g9'), yearName('chem-g9'), yearName('g10'), gradeName('chem-g9')]).toEqual(['Grade 9 Physics', 'Grade 9 Chemistry', 'Grade 10', 'Grade 9']);
    expect([isTrial('chem-g9'), isTrial('g9')]).toEqual([true, false]);
    expect(yearInfo('chem-g9').grade).toBe('g9');
  });
});

describe('a subject with fewer weeks', () => {
  it('splits its path into terms', () => {
    expect(termRanges(36)).toEqual([[1, 9], [10, 18], [19, 27], [28, 36]]);
    expect(termRanges(10)).toEqual([[1, 5], [6, 10]]);
    expect(termRanges(1)).toEqual([]);
    for (const n of [8, 17, 24, 30]) { const t = termRanges(n); expect(t[0][0]).toBe(1); expect(t[t.length - 1][1]).toBe(n); t.slice(1).forEach((r, i) => expect(r[0]).toBe(t[i][1] + 1)); }
  });
  it('keeps a saved order as long as the board’s own path', () => {
    const base = [{ key: 'a', weeks: ['C1', 'C2'] }, { key: 'b', weeks: ['C3', 'O301'] }], known = new Set(['C1', 'C2', 'C3']);
    expect(codesOf(applySaved(base, [{ key: 'b', weeks: ['C3'] }, { key: 'a', weeks: ['C2', 'C1'] }], known))).toEqual(['C3', 'C2', 'C1', 'O301']);
  });
  it('finds the classes finished on one day in one subject', () => {
    const now = Date.now(), fin = { 'g9:3:1': now, 'chem-g9:1:2': now, 'chem-g9:1:1': now - 86400000, 'g9:3:2': 0 };
    expect(finishedOn(fin, 'g9', isoDay(now))).toEqual(['g9:3:1']);
    expect(finishedOn(fin, 'chem-g9', isoDay(now))).toEqual(['chem-g9:1:2']);
  });
});

describe('what a backup restores', () => {
  const years = ['g9', 'g10', 'chem-g9'], base = { app: 'Physics Universe Academy', version: 3, g9Order: G9_ORDER, year: 'g9', week: 3, day: 2, start: '2026-12-21', done: {}, notes: {}, ratings: {} };
  it('keeps every finished class, optional lessons and open weeks included', () => {
    // Until 25 December 2026 the days of X1 to X24 (weeks 201 to 224) and of open weeks above 300 were lost here.
    const done = { 'g9:1:1': true, 'g9:36:5': true, 'g9:116:2': true, 'g9:201:1': true, 'g9:224:5': true, 'g9:303:1': true, 'chem-g9:1:1': true };
    expect(cleanBackup({ ...base, done }, years).done).toEqual(done);
    expect(cleanBackup({ ...base, week: 205 }, years).week).toBe(205);
    expect(cleanBackup({ ...base, year: 'chem-g9', week: 1 }, years)).toMatchObject({ year: 'chem-g9', week: 1, day: 2 });
  });
  it('drops what does not belong', () => {
    const c = cleanBackup({ ...base, week: 99, day: 9, start: 'x', done: { 'g9:0:1': true, 'g9:40:1': true, 'g9:1:6': true, 'zz:1:1': true, 'g9:1:1:1': true, 'g9:2:3': 1 }, notes: { a: 5, b: 'ok' }, ratings: { 'g9:1:1': 'great', 'g9:1:2': 'growing' }, quiz: { 'g9:1': { score: 2, total: 3 }, 'chem-g9:1': { score: 1, total: 3 }, bad: { score: 1, total: 1 } }, lab: { 'g9:1': [{ v: 1, o: 'up' }, { v: 'x', o: 'up' }] }, places: { 'chem-g9': { week: 1, day: 3 }, zz: { week: 1, day: 1 } } }, years, '2026-01-05');
    expect(c.done).toEqual({ 'g9:2:3': true });
    expect([c.week, c.day, c.start]).toEqual([36, 5, '2026-01-05']);
    expect([c.notes, c.ratings]).toEqual([{ b: 'ok' }, { 'g9:1:2': 'growing' }]);
    expect(Object.keys(c.quiz)).toEqual(['g9:1', 'chem-g9:1']);
    expect(c.lab).toEqual({ 'g9:1': [{ v: 1, o: 'up' }] });
    expect(c.places).toEqual({ 'chem-g9': { week: 1, day: 3 } });
  });
  it('takes files from every name the app has had', () => {
    for (const app of ['Physics Universe Academy', 'LampLite']) expect(validateBackup({ ...base, app }, years)).toBeNull();
    expect(validateBackup({ ...base, app: 'Other' }, years)).toMatch(/LampLite/);
  });
  it('moves a saved place in physics with an old week order, and leaves chemistry alone', () => {
    const s = reorderLegacy({ year: 'chem-g9', week: 1, done: { 'chem-g9:1:1': true, 'g9:1:1': true }, notes: {}, ratings: {}, attendance: {}, places: { g9: { week: 1, day: 2 }, 'chem-g9': { week: 1, day: 4 } } });
    expect(s.done['chem-g9:1:1']).toBe(true);
    expect(s.done['g9:3:1']).toBe(true);          // the old week 1 is C1, now week 3
    expect(s.places).toEqual({ g9: { week: 3, day: 2 }, 'chem-g9': { week: 1, day: 4 } });
    expect(s.week).toBe(1);
  });
});

it('two devices: the place in each subject comes from the copy changed last', () => {
  const a = { year: 'g9', week: 5, places: { g9: { week: 5, day: 1 }, 'chem-g9': { week: 1, day: 1 } } }, b = { year: 'chem-g9', week: 1, places: { 'chem-g9': { week: 1, day: 4 } } };
  expect(mergeLegacy(a, b, false).places).toEqual({ g9: { week: 5, day: 1 }, 'chem-g9': { week: 1, day: 4 } });
  expect(mergeLegacy({ year: 'g9' }, { year: 'g9' }, true).places).toBeUndefined();
});

describe('chemistry', () => {
  it('has the numbers of the solutions animation', () => {
    const p = { solute: 20, water: 80, size: 3 };
    expect(percent(p)).toBeCloseTo(20, 9);
    expect(MODELS.solution.f(p)).toBeCloseTo(20, 9);
    expect(OUTPUTS.solution.total.f(p)).toBe(100);
    expect(beam({ solute: 10, water: 100, size: 3 })).toBeCloseTo(100, 6);
    expect(SIZES.map((_, size) => kindOf({ size }))).toEqual(['solution', 'colloid', 'colloid', 'colloid', 'suspension', 'suspension']);
    // Salt shows no beam at all; the beam is brightest near the wavelength of light.
    const b = SIZES.map((_, size) => beam({ solute: 10, water: 100, size }));
    expect(b[0]).toBe(0); expect(Math.max(...b)).toBe(b[3]);
    expect(SIZES.map((_, size) => !!sinks({ size }))).toEqual([false, false, false, false, true, true]);
  });
  it('names the stops of the size slider as the model does', () => {
    const row = J('content/legacy/SIM_CONTROLS.json').solution.find(r => r[0] === 'size');
    expect(row[8].length).toBe(SIZES.length); expect(row[3]).toBe(SIZES.length - 1);
    SIZES.forEach((s, i) => expect(sayValue(row, i)).toBe(`${s.say} (${s.of})`));
    expect(sayValue(['a', 'A', 0, 9, 1, 1, ' g'], 4)).toBe('4 g');
  });
  it('reads grams per cubic decimetre', () => {
    expect(parseUnit('g/dm³').factor).toBeCloseTo(1, 9);          // 1 g/dm³ is 1 kg/m³
    expect(parseUnit('g/dm^3').dims).toEqual(parseUnit('kg/m³').dims);
    expect(parseUnit('g/L').factor).toBeCloseTo(1, 9);
  });
});
