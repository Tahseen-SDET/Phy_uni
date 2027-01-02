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
import { SIZES, SALTS, PLUS, MINUS, kindOf, percent, beam, sinks, canHold, turned, closest, cameBack, beyond, NEAR, fewest, formulaOf, compound, isBuilt } from '../src/app/engine/chem.js';
import { TOOLS, INKS, MIXES, BLENDS, WAYS, DISH, reading, misread, trueOf, rfs, climbed, patches, runOf, headT, purity, speeds, leaves, gapOf, lastOut, apart, works } from '../src/app/engine/chem2.js';
import { parseFormula } from '../src/app/engine/equation.js';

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
    expect(subjectsIn('g9').map(s => s.id)).toEqual(['physics', 'chemistry', 'biology']);
    expect(subjectsIn('chem-g9').map(s => s.id)).toEqual(['physics', 'chemistry', 'biology']);
    expect([manySubjects('g9'), manySubjects('g10')]).toEqual([true, false]);
    expect([yearName('g9'), yearName('chem-g9'), yearName('g10'), gradeName('chem-g9')]).toEqual(['Grade 9 Physics', 'Grade 9 Chemistry', 'Grade 10', 'Grade 9']);
    expect([isTrial('chem-g9'), isTrial('g9'), isTrial('bio-g9')]).toEqual([false, false, false]);
    expect(yearInfo('chem-g9').grade).toBe('g9');
  });
});

describe('a subject with fewer weeks', () => {
  it('splits its path into terms', () => {
    expect(termRanges(36)).toEqual([[1, 9], [10, 18], [19, 27], [28, 36]]);
    expect(termRanges(10)).toEqual([[1, 5], [6, 10]]);
    expect(termRanges(1)).toEqual([]);
    expect(termRanges(31, [7, 16, 24, 31])).toEqual([[1, 7], [8, 16], [17, 24], [25, 31]]); expect(termRanges(30, [7, 16, 24, 31])).toEqual(termRanges(30));   // a path that names its own terms, and one whose length has changed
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
  it('has the NCERT solubilities, and crystals for whatever is above them', () => {
    const p = { salt: 0, mass: 100, temp: 20, slow: 1 };
    for (const s of SALTS) for (const [t, g] of s.at) expect(s.curve(t), s.name + t).toBeCloseTo(g, 9);
    for (const s of SALTS) for (let t = 11; t <= 80; t++) expect(s.curve(t), s.name + t).toBeGreaterThanOrEqual(s.curve(t - 1) - 1e-9);   // none of these falls as it warms
    expect(MODELS.crystals.f(p)).toBeCloseTo(68, 9); expect(MODELS.crystals.f({ ...p, temp: 80 })).toBe(0);
    expect(OUTPUTS.crystals.dissolved.f(p) + MODELS.crystals.f(p)).toBeCloseTo(100, 9);
    expect(canHold({ salt: 3, temp: 20 })).toBeCloseTo(36, 9); expect(OUTPUTS.crystals.percent.f(p)).toBeCloseTo(3200 / 132, 6);
    expect(J('content/legacy/SIM_CONTROLS.json').crystals[0][8]).toEqual(SALTS.map(s => s.name));
  });
  it('turns alpha particles as Rutherford’s formula says', () => {
    const p = { nucleus: 1, miss: 100, thick: 0.4 };
    expect(NEAR).toBeCloseTo(29.5, 1); expect(turned({ ...p, miss: 0 })).toBeCloseTo(180, 9); expect(turned({ ...p, miss: NEAR / 2 })).toBeCloseTo(90, 9);
    expect(MODELS.foil.f(p)).toBeCloseTo(16.8, 1); expect(MODELS.foil.f({ ...p, miss: 10 })).toBeCloseTo(111.8, 1);
    expect(closest({ ...p, miss: 0 })).toBeCloseTo(NEAR, 9);
    expect(cameBack(p)).toBeCloseTo(16.2, 1); expect(cameBack({ ...p, thick: 0.8 })).toBeCloseTo(2 * cameBack(p), 9); expect(beyond(p, 10)).toBeCloseTo(2114, -1);
    expect([turned({ ...p, nucleus: 0, miss: 0 }), cameBack({ ...p, nucleus: 0 })]).toEqual([0, 0]);   // Thomson's atom turns none back
  });
  it('builds the formula of every pair of ions', () => {
    const P = (plus, minus) => ({ plus, minus });
    expect([P(5, 3), P(1, 4), P(3, 5), P(2, 3), P(2, 1), P(4, 5)].map(formulaOf)).toEqual(['Al2O3', '(NH4)2SO4', 'Ca3(PO4)2', 'MgO', 'Mg(OH)2', 'FePO4']);
    expect(compound(P(4, 4))).toBe('iron(III) sulfate');
    PLUS.forEach((a, i) => MINUS.forEach((b, j) => {
      const [nplus, nminus] = fewest(P(i, j)), p = { ...P(i, j), nplus, nminus };
      expect(parseFormula(formulaOf(p)).error, formulaOf(p)).toBeUndefined(); expect(MODELS.formula.f(p)).toBe(0); expect(isBuilt(p)).toBe(true);
    }));
    expect(MODELS.formula.f({ ...P(5, 3), nplus: 2, nminus: 1 })).toBe(4); expect(isBuilt({ ...P(2, 3), nplus: 2, nminus: 2 })).toBe(false);
    const c = J('content/legacy/SIM_CONTROLS.json').formula; expect([c[0][8].length, c[1][8].length]).toEqual([PLUS.length, MINUS.length]);
    c[0][8].forEach((s, i) => expect(s.startsWith(PLUS[i].name + ','))); c[1][8].forEach((s, i) => expect(s.startsWith(MINUS[i].name + ',')).toBe(true));
  });
  it('reads instruments right at eye level, and wrong from above or below', () => {
    for (let tool = 0; tool < TOOLS.length; tool++) for (let amount = 10; amount <= 90; amount += 0.5) expect(misread({ tool, amount, eye: 0, zero: 1 }), TOOLS[tool].name + amount).toBeCloseTo(0, 9);
    const at = (tool, eye) => reading({ tool, amount: 46.5, eye, zero: 1 });
    expect([at(0, 12), at(0, 0), at(0, -12)]).toEqual([49.5, 46.5, 43.5]);
    expect(at(1, 12)).toBeCloseTo(23.05, 9); expect(at(1, -12)).toBeCloseTo(23.45, 9);   // a burette's numbers grow downwards
    expect(reading({ tool: 3, amount: 46.5, eye: 12, zero: 0 })).toBeCloseTo(trueOf({ tool: 3, amount: 46.5 }) + DISH, 9); expect(at(3, 12)).toBeCloseTo(23.25, 9);
  });
  it('lets each dye keep its share of the solvent’s way', () => {
    for (let ink = 0; ink < INKS.length; ink++) for (const alcohol of [0, 40, 100]) {
      const p = { ink, alcohol, front: 5, line: 1 }; rfs(p).forEach(r => { expect(r > 0).toBe(ink < 3 || alcohol > 0); expect(r).toBeLessThan(1); });
      climbed({ ...p, front: 10 }).forEach((d, i) => expect(d).toBeCloseTo(2 * climbed(p)[i], 9)); expect(patches({ ...p, line: 0 })).toBe(0);
    }
    const marker = alcohol => ({ ink: 3, alcohol, front: 9, line: 1 }); expect([2, 9].map(front => MODELS.paper.f({ ...marker(0), front }))).toEqual([0, 0]); expect([50, 60].map(a => patches(marker(a)))).toEqual([1, 3]);
    expect(patches({ ink: 2, alcohol: 0, front: 10, line: 1 })).toBe(1);
  });
  it('distils as the measured vapours say', () => {
    for (const mix of [1, 2]) for (const col of [0, 3, 8]) {
      const r = runOf({ mix, col }), m = MIXES[mix], boils = m.vle[m.vle.length - 1][2];
      r.forEach((q, i) => { if (i) { expect(q[1]).toBeGreaterThanOrEqual(r[i - 1][1] - 1e-6); expect(q[2]).toBeLessThanOrEqual(r[i - 1][2] + 1e-6); } expect(q[1]).toBeLessThanOrEqual(100.0001); expect(q[1]).toBeGreaterThan(boils - 0.3); });
      expect(purity({ mix, col, got: 95 }) * 0.95).toBeCloseTo(m.share, 0);   // nothing is lost: nearly all of it has come over
    }
    const got = (mix, col, v) => purity({ mix, col, got: v }); expect([got(2, 0, 30), got(2, 8, 30)].map(v => Math.round(v * 10) / 10)).toEqual([74.8, 94.8]); expect(got(2, 2, 20)).toBeLessThan(90); expect(got(2, 3, 20)).toBeGreaterThan(90);
    for (let col = 0; col < 8; col++) expect(got(2, col + 1, 20)).toBeGreaterThan(got(2, col, 20)); expect(got(2, 8, 20)).toBeLessThan(96.6);   // alcohol and water stop near 96%
    expect([purity, headT].map(f => f({ mix: 0, col: 0, got: 50 }))).toEqual([100, 100]);
  });
  it('brings out first what clings least to the silica', () => {
    for (const length of [10, 20, 30]) for (let acetone = 10; acetone <= 60; acetone += 5) { const p = { length, acetone }, v = leaves(p); expect(v[0] < v[1] && v[1] < v[2]).toBe(true); expect(speeds(p).every(r => r > 0 && r < 1)).toBe(true); expect(lastOut(p)).toBeGreaterThan(v[2]); }
    expect(leaves({ length: 20, acetone: 30 }).map(Math.round)).toEqual([31, 72, 155]); expect(gapOf({ length: 20, acetone: 30 })).toBeGreaterThan(0); expect(gapOf({ length: 20, acetone: 60 })).toBeLessThan(0);
  });
  it('separates only what differs', () => {
    const ok = BLENDS.map((_, blend) => WAYS.map((_, way) => works({ blend, way }))); expect(ok).toEqual([[true, false, true, true], [false, true, false, false], [false, false, true, true], [false, false, false, false]]);
    for (let time = 0; time <= 10; time++) expect(apart({ blend: 3, way: 2, time })).toBe(0); expect(apart({ blend: 1, way: 1, time: 5 })).toBe(62.5); expect(apart({ blend: 2, way: 2, time: 2 })).toBe(100);
    const c = J('content/legacy/SIM_CONTROLS.json'); expect(c.separate[0][8]).toEqual(BLENDS); expect(c.separate[1][8]).toEqual(WAYS); expect(c.instruments[0][8]).toEqual(TOOLS.map(t => t.name)); expect(c.paper[0][8]).toEqual(INKS.map(k => k.name)); expect(c.still[0][8]).toEqual(MIXES.map(m => m.name));
  });
  it('has the whole path of biology, with four terms, a plan for each open week and a mixed set for each unit but the last', () => {
    const y = yearInfo('bio-g9'), open = J('content/years/bio-g9-units.json').open, all = fs.readdirSync(new URL('../content/weeks/bio-g9', import.meta.url)).sort().map(f => J('content/weeks/bio-g9/' + f)), packs = all.filter(p => p.week < 200), extra = all.filter(p => p.week > 200);
    expect(y.trial).toBeUndefined(); expect(Object.keys(open)).toEqual(['15', '28', '29', '30']); for (const p of Object.values(open)) expect(p.days.length).toBe(5);
    expect(packs.map(p => p.code).join(' ')).toBe('C1 T1 C2 A1 C3 C4 A2 C5 C6 C7 C8 C9 C10 C11 C12 C13 C14 C15 C16 C17 C18 C19 C20 A3 A4 T2'); expect(packs.filter(p => p.unitSet).map(p => p.week)).toEqual([7, 11, 17, 22, 26]);
    const paths = J('content/years/bio-g9-paths.json'), map = J('content/years/bio-g9-syllabus.json'), day = open['28'].days.find(d => d.kind === 'extras');   // lessons beyond the CBSE path keep week 200 + n
    expect(paths.additional.map(a => a.code)).toEqual(Array.from({ length: 12 }, (_, i) => `X${i + 1}`)); expect(extra.map(p => p.code)).toEqual(paths.additional.map(a => a.code)); expect(day.weeks).toEqual(extra.map(p => p.week));
    for (const p of extra) { expect(p.code).toBe(`X${p.week - 200}`); expect(p.id).toBe(`bio-g9-x${p.week - 200}`); expect(p.unitSet).toBeUndefined(); expect(Object.keys(map.lessons[p.code])).toEqual(expect.arrayContaining(['cbse', 'icse', 'igcse'])); }
  });
  it('has its whole path written, with four terms and a plan for each open week', () => {
    const y = yearInfo('chem-g9'), open = J('content/years/chem-g9-units.json').open;
    expect(y.trial).toBeUndefined(); expect(termRanges(24)).toEqual([[1, 6], [7, 12], [13, 18], [19, 24]]); expect(Object.keys(open)).toEqual(['13', '22', '23', '24']);
    for (const p of Object.values(open)) expect(p.days.length).toBe(5);
    const files = fs.readdirSync(new URL('../content/weeks/chem-g9', import.meta.url)).sort(), written = files.filter(f => !/^w2\d\d/.test(f));
    expect(y.units.map(u => u.weeks.length)).toEqual([6, 7, 7, 4]); expect(y.slots.length).toBe(24); expect(y.extras).toEqual([]);
    expect(y.slots.filter(s => s.track === 'open').map(s => s.week)).toEqual([13, 22, 23, 24]);
    expect(written.map(f => { const p = J('content/weeks/chem-g9/' + f); return [p.id, p.week, p.code]; })).toEqual([['chem-g9-w01', 1, 'C1'], ['chem-g9-t1', 2, 'T1'], ['chem-g9-c2', 3, 'C2'], ['chem-g9-c3', 4, 'C3'], ['chem-g9-c4', 5, 'C4'], ['chem-g9-a1', 6, 'A1'], ['chem-g9-c5', 7, 'C5'], ['chem-g9-a2', 8, 'A2'], ['chem-g9-c6', 9, 'C6'], ['chem-g9-c7', 10, 'C7'], ['chem-g9-a3', 11, 'A3'], ['chem-g9-c8', 12, 'C8'], ['chem-g9-c9', 14, 'C9'], ['chem-g9-c10', 15, 'C10'], ['chem-g9-a4', 16, 'A4'], ['chem-g9-c11', 17, 'C11'], ['chem-g9-c12', 18, 'C12'], ['chem-g9-c13', 19, 'C13'], ['chem-g9-a5', 20, 'A5'], ['chem-g9-t2', 21, 'T2']]);
  });
  it('has optional lessons that keep their week number, are off the CBSE path and are labelled for all three boards', () => {
    const paths = J('content/years/chem-g9-paths.json'), map = J('content/years/chem-g9-syllabus.json'), files = fs.readdirSync(new URL('../content/weeks/chem-g9', import.meta.url)).filter(f => /^w2\d\d/.test(f)).sort();
    const packs = files.map(f => J('content/weeks/chem-g9/' + f)), on = new Set(yearInfo('chem-g9').slots.map(s => s.week)), open = J('content/years/chem-g9-units.json').open['22'].days[3];
    expect(paths.additional.map(a => a.code)).toEqual(Array.from({ length: 17 }, (_, i) => `X${i + 1}`)); expect(files.length).toBeGreaterThanOrEqual(14);
    for (const p of packs) { expect(p.code).toBe(`X${p.week - 200}`); expect(p.id).toBe(`chem-g9-x${p.week - 200}`); expect(on.has(p.week)).toBe(false); expect(p.unitSet).toBeUndefined(); expect(Object.keys(map.lessons[p.code])).toEqual(expect.arrayContaining(['cbse', 'icse', 'igcse'])); }
    expect(open.kind).toBe('extras'); for (const w of open.weeks) expect(packs.some(p => p.week === w)).toBe(true);
  });
  it('reads femtometres', () => { expect(parseUnit('fm').factor).toBeCloseTo(1e-15, 25); expect(parseUnit('ft').factor).toBeCloseTo(0.3048, 9); });
  it('reads grams per cubic decimetre', () => {
    expect(parseUnit('g/dm³').factor).toBeCloseTo(1, 9);          // 1 g/dm³ is 1 kg/m³
    expect(parseUnit('g/dm^3').dims).toEqual(parseUnit('kg/m³').dims);
    expect(parseUnit('g/L').factor).toBeCloseTo(1, 9);
  });
});
