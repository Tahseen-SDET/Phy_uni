// Phase 7: board paths. A path is a list of week codes; changing board or order never renames a week.
import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import { termRanges } from '../src/app/engine/path.js';
import { applySaved, moveWeek, moveUnit, takeOut, putIn, orderProblems, codesOf, spareOpen, isOpenCode, PATH_WEEKS } from '../src/app/engine/boardpath.js';
import { nextClass, unitProgress } from '../src/app/engine/path.js';
import { mergeCourse } from '../src/app/engine/syncmerge.js';
import { readPlace, mainPlace, labelText, labelsOf, placesOf } from '../src/app/engine/syllabus.js';

const P = JSON.parse(fs.readFileSync('content/years/g9-paths.json', 'utf8')), O = JSON.parse(fs.readFileSync('content/years/g9-order.json', 'utf8'));
const known = new Set([...O.slots.map(s => s.code).filter(Boolean), ...P.additional.map(a => a.code)]);
const base = P.boards.igcse.units, codes = u => codesOf(u);

describe('board paths', () => {
  it('match the Syllabus plan', () => {
    const has = (b, list) => list.split(' ').flatMap(x => { const m = /^([A-Z])(\d+)-(\d+)$/.exec(x); return m ? Array.from({ length: m[3] - m[2] + 1 }, (_, i) => m[1] + (Number(m[2]) + i)) : [x]; }).sort().join() === codes(P.boards[b].units).filter(c => !isOpenCode(c)).sort().join();
    expect(has('icse', 'T1-6 A1 C1-3 C5-7 C14 A4 X1 X2 X4 X5 X8 X9 X12 X15 X17-22')).toBe(true);
    expect(has('igcse', 'T1-6 A1 A2 C1-11 A4-7 X1 X2 X5-14')).toBe(true);
    for (const b of ['icse', 'igcse']) expect(codes(P.boards[b].units)).toHaveLength(PATH_WEEKS);
  });
  it('has all 24 lessons for ICSE and IGCSE written, each hanging on a week of the main path', () => {
    const main = new Set(O.slots.map(s => s.code).filter(Boolean)), by = Object.fromEntries(P.additional.map(a => [a.code, a]));
    expect(P.additional.map(a => a.code)).toEqual(Array.from({ length: 24 }, (_, i) => `X${i + 1}`));
    for (const a of P.additional) {
      expect(fs.existsSync(`content/weeks/g9/w${a.week}.json`), a.code).toBe(true);
      let c = a.after, n = 0; while (by[c] && n++ < 24) c = by[c].after;
      expect(main.has(c), `${a.code} after ${a.after}`).toBe(true);
    }
  });
  it('a saved order is used, cleaned and always 36 weeks', () => {
    expect(applySaved(base, null, known)).toEqual(base.map(u => ({ key: u.key, weeks: u.weeks })));
    const moved = moveWeek(base, 'A2', -1); expect(codes(moved).slice(0, 7)).toEqual(['T1', 'A1', 'T2', 'C1', 'C2', 'A2', 'C3']);
    expect(applySaved(base, moved, known)).toEqual(moved);
    const broken = [{ key: 'g1', weeks: ['T1', 'T1', 'ZZ', 'O9'] }, { key: 'nope', weeks: ['C1'] }, { key: 'g2', weeks: ['C1'] }], fixed = applySaved(base, broken, known);
    expect(codes(fixed)).toHaveLength(36); expect(new Set(codes(fixed)).size).toBe(36); expect(codes(fixed).slice(0, 3)).toEqual(['T1', 'O9', 'C1']);
    const long = [{ key: 'g1', weeks: [...known, 'O36'] }]; expect(codes(applySaved(base, long, known))).toHaveLength(36);
    expect(applySaved(base, [{ key: 'g1', weeks: ['O1'] }], known)).toEqual(applySaved(base, null, known));   // nothing but open weeks
  });
  it('weeks move across units, units move, and nothing is lost', () => {
    let u = moveWeek(base, 'C1', -1); expect(u[0].weeks).toEqual(['T1', 'A1', 'T2', 'C1']); expect(u[1].weeks[0]).toBe('C2');
    expect(moveWeek(base, 'T1', -1)).toEqual(applySaved(base, null, known));
    u = moveUnit(base, 'g8', -1); expect(u[6].key).toBe('g8'); expect(codes(u).slice().sort()).toEqual(codes(base).slice().sort());
    u = base; for (const c of ['X6', 'X5']) for (let i = 0; i < 2; i++) u = moveWeek(u, c, 1);
    expect(u.some(x => x.key === 'g4')).toBe(false);   // an empty unit goes
  });
  it('taking a week out leaves an open week, and adding one uses it', () => {
    let u = takeOut(base, 'X14', base); expect(codes(u)).toHaveLength(36); expect(codes(u)[22]).toBe('O301');
    u = putIn(u, 'C15', 'C14'); expect(codes(u)[22]).toBe('C15'); expect(codes(putIn(base, 'C12', 'C11'))[35]).toBe('C12');
    expect(putIn(putIn(base, 'C12'), 'C13')).toEqual(putIn(base, 'C12'));   // no open week left
    expect(spareOpen(takeOut(base, 'T1', base), base)).toBe('O302');
  });
  it('warns when a week comes before one it needs, and not about topics the path never teaches', () => {
    const covers = c => ({ C5: ['n1'], C6: ['n2'], X5: ['p'] })[c] || [], needs = c => ({ X5: ['n2', 'levers'], C6: ['n1'] })[c] || [], taughtBy = t => ['C5', 'C6', 'X5'].filter(c => covers(c).includes(t));
    const q = { covers, needs, taughtBy };
    expect(orderProblems([{ key: 'a', weeks: ['C5', 'C6', 'X5'] }], q)).toEqual([]);
    expect(orderProblems([{ key: 'a', weeks: ['X5', 'C6', 'C5'] }], q)).toEqual([{ code: 'X5', needs: ['C6'] }, { code: 'C6', needs: ['C5'] }]);
  });
});

describe('the next class on a path', () => {
  const order = [1, 2, 201, 6, 301, 9];
  it('follows the path, and passes over weeks still being written', () => {
    const done = set => (w, d) => set.has(`${w}:${d}`), days = w => [1, 2, 3, 4, 5].map(d => `${w}:${d}`);
    expect(nextClass({ isDone: done(new Set([...days(1), ...days(2)])), order })).toEqual({ week: 201, day: 1 });
    expect(nextClass({ isDone: done(new Set([...days(1), ...days(2)])), skip: new Set([201]), order })).toEqual({ week: 6, day: 1 });
    expect(nextClass({ isDone: done(new Set()), start: 6, order })).toEqual({ week: 6, day: 1 });
    expect(nextClass({ isDone: done(new Set()), start: 17, order })).toEqual({ week: 1, day: 1 });   // the start is not on this path
  });
  it('a unit is finished without its unwritten weeks', () => {
    const u = { number: 1, weeks: [{ week: 6 }, { week: 201 }] };
    expect(unitProgress(u, { isDone: w => w === 6, waiting: new Set([201]) })).toMatchObject({ done: 5, total: 5, finished: true });
    expect(unitProgress({ number: 1, weeks: [{ week: 201 }] }, { isDone: () => false, waiting: new Set([201]) })).toMatchObject({ total: 0, finished: false, state: 'todo' });
  });
  it('syncing keeps the order saved last, board by board', () => {
    const a = { g9: { orders: { igcse: { at: 5, units: [1] }, icse: { at: 9, units: [2] } } } }, b = { g9: { orders: { igcse: { at: 7, units: [3] } }, start: 9, startAt: 3, knownWeeks: [1, 2] } };
    for (const m of [mergeCourse(a, b), mergeCourse(b, a)]) { expect(m.g9.orders.igcse.units).toEqual([3]); expect(m.g9.orders.icse.units).toEqual([2]); expect(m.g9.knownWeeks).toEqual([1, 2]); }
    expect(mergeCourse({ g9: { start: 2, startAt: 1 } }, {}).g9.orders).toBeUndefined();
  });
});

describe('the labels on a lesson', () => {
  const S = JSON.parse(fs.readFileSync('content/syllabus.json', 'utf8')), L = S.lessons, label = (code, b) => labelText(mainPlace(L[code][b], b));
  it('reads a place', () => {
    expect(readPlace('10 Electricity', 'cbse')).toMatchObject({ short: 'Class 10', less: '', where: 'Electricity' });
    expect(readPlace('11 Kinematics', 'icse').long).toBe('ISC Class 11');
    expect(readPlace('S8~ pressure in gases', 'igcse')).toMatchObject({ short: 'Stage 8', less: 'basics', long: 'Lower Secondary, Stage 8' });
    expect(readPlace('Y2/ 3.3 spectrum', 'igcse')).toMatchObject({ short: 'Year 2', less: 'part' });
    for (const bad of ['', 'Class 10', '10', 'S10 x', 'Y3 x']) expect(readPlace(bad)).toBe(null);
  });
  it('shows the first class that teaches a lesson, and the basics only when no class does', () => {
    expect(labelText(mainPlace(['7~ a', '8~ b', '10 c', '12 d']))).toBe('Class 10');
    expect(labelText(mainPlace(['8~ b', '9/ part', '11 c']))).toBe('Class 9, part');
    expect(labelText(mainPlace(['6~ a', '8~ b']))).toBe('Class 8, basics');
    expect(labelText(mainPlace([]))).toBe('Not covered');
  });
  it('puts the learner\'s own board first', () => {
    expect(labelsOf(L.X18, 'igcse').map(l => [l.board, l.own, l.text])).toEqual([['igcse', true, 'Not covered'], ['cbse', false, 'Class 10'], ['icse', false, 'Class 9']]);
    expect(labelsOf(L.X3, 'icse').map(l => l.text)).toEqual(['Class 8, basics', 'Class 8, basics', 'Stage 8, basics']);
    expect(labelsOf(null, 'cbse')).toEqual([]);
  });
  it('lists every class behind a label', () => {
    expect(placesOf(L.X20, 'cbse').map(p => p.title)).toEqual(['Class 7 (basics)', 'Class 10', 'Class 12']);
    expect(placesOf(L.C12, 'igcse')).toEqual([]);
    expect(placesOf(L.X4, 'igcse').some(p => p.year)).toBe(true);
  });
  it('says what the syllabuses say, for the lessons that move between classes', () => {
    const want = { X1: 'Class 8, basics|Class 9|Year 1', X5: 'Class 11|Class 9, part|Year 1', X10: 'Class 11|Class 10|Year 1', X17: 'Class 8|Class 9|Year 2', X19: 'Class 12|Class 9, part|Year 2', X22: 'Class 10|Class 9|Year 2', X24: 'Class 6, basics|Not covered|Year 2', C12: 'Class 9|Class 10|Not covered', 128: 'Class 11|Class 10|A Level, part', 129: 'Class 10|Class 10|Year 2' };
    for (const [c, t] of Object.entries(want)) expect(['cbse', 'icse', 'igcse'].map(b => label(c, b)).join('|'), c).toBe(t);
  });
});

describe('lessons that newer ones replaced', () => {
  it('are gone, and lead to the newer ones', () => {
    expect(O.retired.map(r => r.week)).toEqual([114, 117, 118, 125, 126, 127, 130, 131]);
    for (const r of O.retired) { expect(fs.existsSync(`content/weeks/g9/w${r.week}.json`)).toBe(false); for (const c of r.to) expect(known.has(c), c).toBe(true); }
    expect(O.extras.map(e => e.week)).toEqual([116, 119, 120, 121, 124, 128, 129, 132]);
    for (const e of O.extras) expect(fs.existsSync(`content/weeks/g9/w${e.week}.json`), String(e.week)).toBe(true);
  });
});

describe('the board paths of biology', () => {
  const J = f => JSON.parse(fs.readFileSync(f, 'utf8')), C = J('content/years/bio-g9-paths.json'), O9 = J('content/years/bio-g9-order.json'), S = J('content/years/bio-g9-syllabus.json').lessons, all = [...O9.slots.map(s => s.code).filter(c => c && !isOpenCode(c)), ...C.additional.map(a => a.code)];
  it('has all 12 lessons for ICSE and IGCSE written', () => { for (const a of C.additional) expect(fs.existsSync(`content/weeks/bio-g9/w${a.week}.json`), a.code).toBe(true); expect(C.additional).toHaveLength(12); });
  it('gives each board what it teaches in this year: all that it teaches fully, and nothing that it doesn’t teach', () => {
    for (const [b, own, n] of [['icse', '9', 31], ['igcse', 'Y1', 34]]) {
      const path = codesOf(C.boards[b].units), here = all.map(c => [c, S[c][b].map(t => readPlace(t, b)).filter(p => p.at === own && !p.basics)]);
      expect(path).toHaveLength(n); expect(new Set(path).size).toBe(n); expect(path.filter(isOpenCode)).toEqual(['O15', 'O28', 'O29', 'O30']); expect(path.slice(0, 2)).toEqual(['C1', 'T1']); expect(path.slice(-3)).toEqual(['T2', 'O29', 'O30']);
      const ends = C.boards[b].terms, units = C.boards[b].units.reduce((l, u) => [...l, (l[l.length - 1] || 0) + u.weeks.length], []); expect(termRanges(n, ends).map(t => t[1])).toEqual(ends); expect(ends[3]).toBe(n); expect([path[ends[1] - 1], path[ends[2] - 1]]).toEqual(['O15', 'O28']); expect(units).toContain(ends[0]);   // the open weeks stand just before the exams
      for (const [c, at] of here) { if (at.some(p => !p.part)) expect(path, `${b} ${c}`).toContain(c); if (path.includes(c)) expect(at.length, `${b} ${c}`).toBeGreaterThan(0); }
    }
  });
});

describe('the board paths of chemistry', () => {
  const J = f => JSON.parse(fs.readFileSync(f, 'utf8')), C = J('content/years/chem-g9-paths.json'), CO = J('content/years/chem-g9-order.json'), S = J('content/years/chem-g9-syllabus.json').lessons, all = [...CO.slots.map(s => s.code).filter(c => c && !isOpenCode(c)), ...C.additional.map(a => a.code)];
  it('has all 17 lessons for ICSE and IGCSE written', () => { for (const a of C.additional) expect(fs.existsSync(`content/weeks/chem-g9/w${a.week}.json`), a.code).toBe(true); expect(C.additional).toHaveLength(17); });
  it('gives each board every lesson that it teaches in this year, and no other', () => {
    // Cambridge asks for the gas laws in words only, which X1 covers; the sums of X14 are optional there.
    for (const [b, own, n] of [['icse', '9', 31], ['igcse', 'Y1', 32]]) {
      const path = codesOf(C.boards[b].units), taught = all.filter(c => (b !== 'igcse' || c !== 'X14') && S[c][b].map(t => readPlace(t, b)).some(p => p.at === own && !p.basics));
      expect(path).toHaveLength(n); expect(new Set(path).size).toBe(n); expect(path.filter(c => !isOpenCode(c)).sort()).toEqual(taught.sort()); expect(path.filter(isOpenCode)).toEqual(['O13', 'O22', 'O23', 'O24']);
      expect(path[0]).toBe('T1'); expect(path.slice(-3)).toEqual(['T2', 'O23', 'O24']);
    }
  });
  it('keeps the length of its own path when a parent changes the order', () => {
    const base = C.boards.icse.units, known = new Set(all), out = applySaved(base, takeOut(base, 'X14', base), known);
    expect(codesOf(out)).toHaveLength(31); expect(codesOf(out)).toContain('O301'); expect(codesOf(putIn(out, 'X1', 'C1'))).toHaveLength(31); expect(codesOf(putIn(out, 'X1', 'C1'))).toContain('X1');
  });
});
