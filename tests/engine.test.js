import { describe, it, expect } from 'vitest';
import { evaluate, tryEvaluate } from '../src/app/engine/expr.js';
import { parseUnit, convert, splitQuantity, showUnit, evenDecimals } from '../src/app/engine/units.js';
import { checkNumeric, checkEstimate, checkChoice, checkOrder, checkSpot, checkSketch, scoreExplain, sigFigs, roundsTo } from '../src/app/engine/checkers.js';
import { attemptScore, topicMastery, exitResult, scheduleReview, dueReviews, seededShuffle, DAY } from '../src/app/engine/mastery.js';
import { createPlacement, nextItem, answerItem, placementResult, LEVELS } from '../src/app/engine/placement.js';
import { linearFit, proportionalFit, powerFit, describeExponent, toCsv, parseCsv } from '../src/app/engine/fit.js';
import { migrateLegacySave, migrateV4, validateBackup, emptyV4 } from '../src/app/core/migrate.js';

describe('expression evaluator', () => {
  it('handles arithmetic, powers and precedence', () => {
    expect(evaluate('5*4 + 0.5*2*4^2')).toBe(36);
    expect(evaluate('-2^2')).toBe(-4);
    expect(evaluate('(0-30^2)/(2*75)')).toBe(-6);
  });
  it('supports functions in degrees and constants', () => {
    expect(evaluate('sin(30)')).toBeCloseTo(0.5);
    expect(evaluate('sqrt(64)')).toBe(8);
    expect(evaluate('2*pi')).toBeCloseTo(6.2832, 3);
    expect(evaluate('3e8/1.5')).toBe(2e8);
  });
  it('rejects anything that is not arithmetic', () => {
    expect(tryEvaluate('alert(1)')).toBeNull();
    expect(tryEvaluate('constructor')).toBeNull();
    expect(tryEvaluate('2 +')).toBeNull();
  });
});

describe('units', () => {
  it('shows powers raised, and a column of a table with even decimals', () => {
    expect([showUnit('g/cm^3'), showUnit('m/s^2'), showUnit('kg m/s'), showUnit('')]).toEqual(['g/cm³', 'm/s²', 'kg m/s', '']);
    expect(evenDecimals([['A', 0.05, 470], ['B', 0.1, 940]])).toEqual([['A', '0.05', 470], ['B', '0.10', 940]]);
    expect(evenDecimals([[25, 0], [6.25, 0.6], [1.56, 1.25]])).toEqual([[25, '0.00'], [6.25, '0.60'], [1.56, '1.25']]);   // 25 to 1.56 is left alone
  });
  it('parses compound and superscript units', () => {
    expect(parseUnit('m/s²').dims).toEqual([1, 0, -2, 0, 0, 0]);
    expect(parseUnit('kg m/s').dims).toEqual([1, 1, -1, 0, 0, 0]);
    expect(parseUnit('g/cm^3').factor).toBeCloseTo(1000);
    expect(parseUnit('hPa').factor).toBe(100); expect(convert(1013, 'hPa', 'kPa')).toBeCloseTo(101.3, 9); expect(parseUnit('h').dims).toEqual([0, 0, 1, 0, 0, 0]);   // hecto-, not hours
  });
  it('converts between compatible units', () => {
    expect(convert(0.036, 'km', 'm')).toBeCloseTo(36);
    expect(convert(72, 'km/h', 'm/s')).toBeCloseTo(20);
    expect(convert(2, 'kWh', 'J')).toBeCloseTo(7.2e6);
    expect(convert(25, '°C', 'K')).toBeCloseTo(298.15);
    expect(convert(98.6, '°F', '°C')).toBeCloseTo(37, 6); expect(convert(-40, '°C', '°F')).toBeCloseTo(-40, 6); expect(convert(300, 'K', '°F')).toBeCloseTo(80.33, 2); expect(convert(427, 'ppm', '%')).toBeCloseTo(0.0427, 9);
    expect(convert(1, 'kg', 'm')).toBeNull();
  });
  it('knows the older units ICSE uses (force, work, power)', () => {
    expect(convert(1, 'kgf', 'N')).toBeCloseTo(9.8);
    expect(convert(500, 'gf', 'N')).toBeCloseTo(4.9);
    expect(convert(1, 'N', 'dyne')).toBeCloseTo(1e5);
    expect(convert(1, 'J', 'erg')).toBeCloseTo(1e7);
    expect(convert(2, 'hp', 'W')).toBeCloseTo(1492);
    expect(checkNumeric({ answer: { value: 2, unit: 'kgf' } }, '19.6 N').correct).toBe(true);
  });
  it('knows the fps units A1 converts (foot, inch, mile, pound, mph)', () => {
    expect(convert(1, 'ft', 'm')).toBeCloseTo(0.3048);
    expect(convert(12, 'inch', 'ft')).toBeCloseTo(1);
    expect(convert(1, 'mile', 'km')).toBeCloseTo(1.609, 3);
    expect(convert(1, 'lb', 'kg')).toBeCloseTo(0.4536, 4);
    expect(convert(30, 'mph', 'm/s')).toBeCloseTo(13.41, 2);
    expect(checkNumeric({ answer: { value: 20.1, unit: 'm' } }, '66 ft').correct).toBe(true);
  });
  it('splits a number from its unit', () => {
    expect(splitQuantity('3.6e1 m')).toEqual({ value: 36, unit: 'm' });
    expect(splitQuantity('2,500 J')).toEqual({ value: 2500, unit: 'J' });
    expect(splitQuantity('-6 m/s^2')).toEqual({ value: -6, unit: 'm/s^2' });
  });
});

const NUM = { type: 'numeric', answer: { value: 36, unit: 'm', tolerance: 0.02 }, check: '5*4+0.5*2*16' };
describe('checkers', () => {
  it('accepts correct numbers in any compatible unit', () => {
    expect(checkNumeric(NUM, '36 m').correct).toBe(true);
    expect(checkNumeric(NUM, '0.036 km').correct).toBe(true);
    expect(checkNumeric(NUM, '3600 cm').correct).toBe(true);
    expect(checkNumeric(NUM, '35.5 m').correct).toBe(true);
  });
  it('separates missing units, wrong units and slips', () => {
    expect(checkNumeric(NUM, '36').status).toBe('nounit');
    expect(checkNumeric(NUM, '36 s').status).toBe('unit');
    expect(checkNumeric(NUM, '360 m').status).toBe('close');
    expect(checkNumeric(NUM, '18 m').status).toBe('close');
    expect(checkNumeric(NUM, '-36 m').status).toBe('close');
    expect(checkNumeric(NUM, '50 m').status).toBe('wrong');
    expect(checkNumeric(NUM, '').status).toBe('format');
  });
  it('reads a bare number in the expected unit for percentages and angles', () => {
    expect(checkNumeric({ answer: { value: 15, unit: '%' } }, '15').correct).toBe(true);
    expect(checkNumeric({ answer: { value: 15, unit: '%' } }, '15%').correct).toBe(true);
    expect(checkNumeric({ answer: { value: 53.13, unit: 'deg' } }, '53°').correct).toBe(true);
  });
  it('treats °C and K alike for temperature differences', () => {
    const p = { answer: { value: 28.6, unit: '°C', delta: true } };
    expect(checkNumeric(p, '28.6 °C').correct).toBe(true);
    expect(checkNumeric(p, '28.6 K').correct).toBe(true);
    expect(checkNumeric({ answer: { value: 40, unit: '°C' } }, '313.15 K').correct).toBe(true);
    expect(parseUnit('J/(kg K)').dims).toEqual(parseUnit('J/kg°C').dims);
  });
  it('checks unitless answers and small expressions', () => {
    const p = { type: 'numeric', answer: { value: 0.125, unit: '' }, check: '0.5^3' };
    expect(checkNumeric(p, '0.125').correct).toBe(true);
    expect(checkNumeric(p, '1/8').correct).toBe(true);
  });
  it('accepts estimates within a factor', () => {
    const e = { type: 'estimate', answer: { value: 1500, unit: 'kg', factor: 3 } };
    expect(checkEstimate(e, '1000 kg').correct).toBe(true);
    expect(checkEstimate(e, '2 t').correct).toBe(true);
    expect(checkEstimate(e, '100 kg').correct).toBe(false);
  });
  it('checks choice, order, spot, sketch and explanations', () => {
    const c = { options: [{ text: 'a' }, { text: 'b', correct: true }, { text: 'c', misconception: 'm' }] };
    expect(checkChoice(c, 1).correct).toBe(true);
    expect(checkChoice(c, 2).misconception).toBe('m');
    expect(checkOrder({ items: ['a', 'b', 'c'] }, [0, 1, 2]).correct).toBe(true);
    expect(checkOrder({ items: ['a', 'b', 'c'] }, [1, 0, 2]).correct).toBe(false);
    expect(checkSpot({ wrong: 2 }, 2).correct).toBe(true);
    expect(checkSketch({ answer: 'hump' }, 'valley').correct).toBe(false);
    expect(scoreExplain({ rubric: ['a', 'b', 'c', 'd'] }, [0, 1, 2]).score).toBe(0.75);
  });
});

describe('mastery and review', () => {
  it('scores attempts as the plan describes', () => {
    expect(attemptScore({ correct: true, attemptNo: 1, hints: 0 })).toBe(1);
    expect(attemptScore({ correct: true, attemptNo: 2, hints: 0 })).toBe(0.6);
    expect(attemptScore({ correct: true, attemptNo: 1, hints: 1 })).toBe(0.6);
    expect(attemptScore({ correct: false, solutionViewed: true })).toBe(0.2);
    expect(attemptScore({ correct: false })).toBe(0);
  });
  it('needs 80% on two different days to count as mastered', () => {
    const t0 = Date.UTC(2026, 0, 5);
    const sameDay = [1, 1, 1].map((s, i) => ({ topic: 'x', score: s, at: t0 + i * 1000 }));
    expect(topicMastery(sameDay, 'x').mastered).toBe(false);
    const twoDays = [...sameDay, { topic: 'x', score: 1, at: t0 + DAY }];
    expect(topicMastery(twoDays, 'x').mastered).toBe(true);
    expect(topicMastery(twoDays, 'y').value).toBeNull();
  });
  it('weights recent attempts more', () => {
    const t0 = 1e12;
    const improving = [{ topic: 'x', score: 0, at: t0 }, { topic: 'x', score: 0, at: t0 + 1 }, { topic: 'x', score: 1, at: t0 + 2 }];
    expect(topicMastery(improving, 'x').value).toBeGreaterThan(1 / 3);
  });
  it('computes the exit check from the latest attempt per question', () => {
    const at = [
      { mode: 'exit', pid: 'e1', score: 0, at: 1 }, { mode: 'exit', pid: 'e1', score: 1, at: 2 },
      { mode: 'exit', pid: 'e2', score: 1, at: 1 }, { mode: 'exit', pid: 'e3', score: 0.6, at: 1 }, { mode: 'exit', pid: 'e4', score: 1, at: 1 }
    ];
    const r = exitResult(at, 'p', ['e1', 'e2', 'e3', 'e4', 'e5']);
    expect(r.correct).toBe(4); expect(r.passed).toBe(true);
    expect(exitResult(at, 'p', ['e1', 'e2', 'e3', 'e4', 'e5', 'e6']).passed).toBe(false);
  });
  it('schedules reviews at 1, 3, 7, 21, 60 days and resets on a miss', () => {
    const now = 0;
    let q = scheduleReview({}, 'p1', { correct: true, firstTime: true }, now);
    expect(q.p1.due).toBe(DAY);
    q = scheduleReview(q, 'p1', { correct: true }, DAY); expect(q.p1.due).toBe(DAY + 3 * DAY);
    q = scheduleReview(q, 'p1', { correct: true }, 4 * DAY); expect(q.p1.due).toBe(4 * DAY + 7 * DAY);
    q = scheduleReview(q, 'p1', { correct: false }, 11 * DAY); expect(q.p1.box).toBe(0); expect(q.p1.due).toBe(12 * DAY);
    expect(dueReviews(q, 12 * DAY)).toEqual(['p1']);
    expect(dueReviews(q, 11.5 * DAY)).toEqual([]);
  });
  it('shuffles reproducibly', () => {
    expect(seededShuffle([1, 2, 3, 4, 5], 's')).toEqual(seededShuffle([1, 2, 3, 4, 5], 's'));
  });
});

describe('placement walk', () => {
  const bank = LEVELS.flatMap(l => [1, 2, 3].map(i => ({ id: `${l}-${i}`, level: l, topic: 't-' + l })));
  const run = (age, skill) => {
    const st = createPlacement(bank, age);
    let it;
    while ((it = nextItem(st))) answerItem(st, it, LEVELS.indexOf(it.level) <= skill);
    return placementResult(st, age);
  };
  it('places a learner just above the level they have mastered', () => {
    expect(run(14, LEVELS.indexOf('g8')).year).toBe('g9');
    expect(run(14, LEVELS.indexOf('g11')).year).toBe('g12');
    expect(run(17, LEVELS.indexOf('g6')).year).toBe('g7');
  });
  it('starts young children at the beginning', () => {
    expect(run(4, -1).year).toBe('nursery');
    expect(run(7, -1).year).toBe('g1');
  });
  it('asks a bounded number of questions', () => {
    const st = createPlacement(bank, 14); let it, n = 0;
    while ((it = nextItem(st))) { answerItem(st, it, Math.random() > 0.5); n++; }
    expect(n).toBeLessThanOrEqual(18);
  });
});

describe('fits', () => {
  it('fits straight lines with uncertainties', () => {
    const f = linearFit([1, 2, 3, 4], [3, 5, 7, 9]);
    expect(f.m).toBeCloseTo(2); expect(f.c).toBeCloseTo(1); expect(f.r2).toBeCloseTo(1);
  });
  it('fits proportional and power laws', () => {
    expect(proportionalFit([1, 2, 3], [2, 4, 6]).k).toBeCloseTo(2);
    const p = powerFit([1, 2, 3, 4], [0.5, 2, 4.5, 8]);
    expect(p.n).toBeCloseTo(2); expect(p.A).toBeCloseTo(0.5);
    expect(describeExponent(0.51, 0.01).exponent).toBe(0.5);
  });
  it('round-trips CSV', () => {
    const csv = toCsv([{ name: 'Time', unit: 's' }, { name: 'Distance', unit: 'm' }], [['1', '0.5'], ['2', '2']]);
    const back = parseCsv(csv);
    expect(back.columns[1]).toEqual({ name: 'Distance', unit: 'm' });
    expect(back.rows[1]).toEqual(['2', '2']);
  });
});

describe('save migrations and backups', () => {
  it('stamps v3.6 saves as version 3 without losing data', () => {
    const old = { year: 'g9', week: 4, done: { 'g9:1:1': true }, notes: { 'g9:1:1': 'hi' } };
    const m = migrateLegacySave(old);
    expect(m.schemaVersion).toBe(3); expect(m.done).toEqual(old.done); expect(m.notes).toEqual(old.notes); expect(m.quiz).toEqual({});
  });
  it('fills missing v4 fields', () => {
    const m = migrateV4({ attempts: [{ pid: 'x' }], settings: { showDrafts: false } });
    expect(m.attempts.length).toBe(1); expect(m.settings.showDrafts).toBe(false); expect(m.settings.parentOverride).toBe(false); expect(m.reviewQueue).toEqual({});
    const e = migrateV4(null);   // one call: two calls a millisecond apart would get different createdAt times
    expect(e).toEqual({ ...emptyV4(), createdAt: e.createdAt });
  });
  it('accepts v3.6 (version 2) and v4 (version 3) backups only', () => {
    const base = { app: 'Physics Universe Academy', year: 'g9', done: {}, notes: {}, ratings: {} };
    expect(validateBackup({ ...base, version: 2 }, ['g9'])).toBeNull();
    expect(validateBackup({ ...base, version: 3 }, ['g9'])).toBeNull();
    expect(validateBackup({ ...base, version: 9 }, ['g9'])).toMatch(/Unsupported/);
    expect(validateBackup({ ...base, version: 2, year: 'zz' }, ['g9'])).toMatch(/unknown/);
  });
});


describe('precision policy', () => {
  const P = (value, unit) => ({ type: 'numeric', answer: { value, unit } });
  it('counts significant figures', () => {
    expect(sigFigs('3.2 m/s')).toBe(2); expect(sigFigs('0.0450')).toBe(3); expect(sigFigs('1200')).toBe(2); expect(sigFigs('x')).toBe(0);
  });
  it('accepts correct 2- and 3-figure roundings', () => {
    expect(checkNumeric(P(3.17460317, 'm/s'), '3.2 m/s').correct).toBe(true);
    expect(checkNumeric(P(1.3456, 'm'), '1.3 m').correct).toBe(true);
    expect(checkNumeric(P(1.3456, 'm'), '1.35 m').correct).toBe(true);
    expect(checkNumeric(P(0.0245, 'N'), '0.025 N').correct).toBe(true);
  });
  it('needs every digit of a reading from a scale', () => {
    const read = { type: 'numeric', answer: { value: 1.14, unit: 'cm', tolerance: 0.003, exact: true } };
    expect(checkNumeric(read, '1.14 cm').correct).toBe(true);
    expect(checkNumeric(read, '11.4 mm').correct).toBe(true);
    expect(checkNumeric(read, '1.1 cm')).toMatchObject({ correct: false, status: 'close' });
    expect(checkNumeric(read, '1.4 cm').correct).toBe(false);
  });
  it('still rejects wrong roundings and 1-figure guesses', () => {
    expect(checkNumeric(P(1.3456, 'm'), '1.4 m').correct).toBe(false);
    expect(checkNumeric(P(3.4, 'm'), '3 m').correct).toBe(false);
    expect(checkNumeric(P(10.4, 'm'), '11 m').correct).toBe(false);
  });
  it('works across units', () => {
    expect(checkNumeric(P(1350, 'm'), '1.4 km').correct).toBe(true);
    expect(roundsTo(1.4, 1.35, 2)).toBe(true);
  });
});
