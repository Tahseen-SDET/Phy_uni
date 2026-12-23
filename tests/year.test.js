// Phase 6: study time and streaks, the next class, the starting-week check, daily review, badges, board tags and
// the parent summary.
import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import { addTime, weekMinutes, activeDays, streak, mergeStudy, isoDay, shiftDay, hoursText, isWeekend, weekDays } from '../src/app/engine/study.js';
import { nextClass, unitProgress, createFinder, finderNext, finderAnswer, finderResult } from '../src/app/engine/path.js';
import { pickDaily, scheduleReview, DAY } from '../src/app/engine/mastery.js';
import { earned, latestBadge, nextBadge, BADGES } from '../src/app/engine/badges.js';
import { weekSummary } from '../src/app/engine/parent.js';
import { mergeV4 } from '../src/app/engine/syncmerge.js';
import { migrateV4, reorderV4, emptyV4 } from '../src/app/core/migrate.js';
import { SECTIONS, sectionOf, crumb } from '../src/app/core/sections.js';

const at = (y, m, d, h = 18) => new Date(y, m - 1, d, h).getTime();
const WED = at(2026, 12, 23);

describe('study time (J5)', () => {
  it('adds up by day, device and subject, Monday to Sunday', () => {
    const s = {};
    addTime(s, { device: 'a', seconds: 600, at: at(2026, 12, 21) });
    addTime(s, { device: 'b', seconds: 300, at: at(2026, 12, 21) });
    addTime(s, { device: 'a', seconds: 1200, at: WED });
    addTime(s, { device: 'a', seconds: 900, at: at(2026, 12, 20) });   // the Sunday before
    expect(weekDays(WED)[0]).toBe('2026-12-21');
    const w = weekMinutes(s, WED);
    expect(w.total).toBe(35); expect(w.days.map(d => d.min)).toEqual([15, 0, 20, 0, 0, 0, 0]);
    expect(weekMinutes(s, WED, 'chemistry').total).toBe(0);
    expect(hoursText(105)).toBe('1 h 45 min'); expect(hoursText(120)).toBe('2 h'); expect(hoursText(9)).toBe('9 min');
  });
  it('merging two devices keeps both, and never counts the same device twice', () => {
    const a = { log: { '2026-12-23': { a: { physics: 600 } } }, finished: { 'g9:1:1': 50 }, badges: { class: 50 } };
    const b = { log: { '2026-12-23': { a: { physics: 300 }, b: { physics: 120 } } }, finished: { 'g9:1:1': 40, 'g9:1:2': 90 }, badges: { week: 70 } };
    const m = mergeStudy(a, b);
    expect(m.log['2026-12-23']).toEqual({ a: { physics: 600 }, b: { physics: 120 } });
    expect(m.finished).toEqual({ 'g9:1:1': 40, 'g9:1:2': 90 }); expect(m.badges).toEqual({ class: 50, week: 70 });
    expect(mergeStudy(m, b)).toEqual(m);
  });
});

describe('the streak', () => {
  const days = (...d) => new Set(d.map(x => `2026-12-${x}`));
  it('counts study days in a row; weekends never break it, and today may still be to come', () => {
    expect(streak(days(21, 22, 23), WED).days).toBe(3);
    expect(streak(days(21, 22), WED)).toMatchObject({ days: 2, today: false });
    expect(streak(days(17, 18, 21, 22), WED).days).toBe(4);          // over the weekend of 19 and 20
    expect(streak(days(17, 18, 19, 21, 22, 23), WED).days).toBe(6);  // a Saturday that was used counts
    expect(streak(days(17, 21, 22), WED).days).toBe(2);              // Friday 18 was missed
  });
  it('holidays do not break it, and the longest run is remembered', () => {
    const off = iso => isWeekend(iso) || iso === '2026-12-18';
    expect(streak(days(17, 21, 22), WED, off).days).toBe(3);
    expect(streak(new Set(['2026-12-01', '2026-12-02', '2026-12-03', '2026-12-04', '2026-12-22']), WED).best).toBe(4);
    expect(streak(new Set(), WED)).toEqual({ days: 0, best: 0, today: false });
  });
  it('a study day is five minutes, a finished class or three answers', () => {
    const s = { log: { '2026-12-21': { a: { physics: 299 } }, '2026-12-22': { a: { physics: 300 } } }, finished: { 'g9:1:1': at(2026, 12, 18) } };
    const answers = [1, 2, 3].map(i => ({ pid: 'p' + i, at: at(2026, 12, 17, 10 + i) }));
    expect([...activeDays(s, answers)].sort()).toEqual(['2026-12-17', '2026-12-18', '2026-12-22']);
    expect(shiftDay('2026-12-31', 1)).toBe('2027-01-01'); expect(isoDay(WED)).toBe('2026-12-23');
  });
});

describe('the next class (J2, J3)', () => {
  const done = set => (w, d) => set.has(`${w}:${d}`), week = w => [1, 2, 3, 4, 5].map(d => `${w}:${d}`);
  it('is the first unfinished one from the starting week on, passing over weeks tested out of', () => {
    expect(nextClass({ isDone: done(new Set()) })).toEqual({ week: 1, day: 1 });
    expect(nextClass({ isDone: done(new Set([...week(1), '2:1'])) })).toEqual({ week: 2, day: 2 });
    expect(nextClass({ isDone: done(new Set()), start: 9 })).toEqual({ week: 9, day: 1 });
    expect(nextClass({ isDone: done(new Set(week(2))), skip: new Set([1, 3, 4, 5]) })).toEqual({ week: 6, day: 1 });
  });
  it('comes back to earlier weeks once the rest is done, and ends', () => {
    const rest = new Set(Array.from({ length: 28 }, (_, i) => week(i + 9)).flat());
    expect(nextClass({ isDone: done(rest), start: 9 })).toEqual({ week: 1, day: 1 });
    expect(nextClass({ isDone: () => true })).toBe(null);
  });
  it('knows how far a unit is', () => {
    const u = { number: 1, weeks: [{ week: 1 }, { week: 2 }] };
    expect(unitProgress(u, { isDone: done(new Set(week(1))), now: 2 })).toMatchObject({ done: 5, total: 10, finished: false, state: 'now' });
    expect(unitProgress(u, { isDone: done(new Set(week(1))), skip: new Set([2]) })).toMatchObject({ finished: true, state: 'done' });
    expect(unitProgress(u, { isDone: () => false, tested: true }).state).toBe('tested');
  });
});

describe('the starting-week check (J2)', () => {
  const units = [1, 2, 3].map(n => ({ number: n, first: n * 10, items: [0, 1, 2].map(i => ({ week: n * 10 + i, problem: { id: `q${n}${i}`, topic: 't' } })) }));
  const run = f => { const st = createFinder(units); let n = 0; for (let it = finderNext(st); it; it = finderNext(st)) { finderAnswer(st, f(it)); if (++n > 20) throw new Error('does not end'); } return { ...finderResult(st, 40), n }; };
  it('starts a beginner in the first unit after two questions', () => expect(run(() => false)).toMatchObject({ week: 10, passed: [], n: 2, all: false }));
  it('passes units on two right answers and stops at the week of the first miss', () => {
    expect(run(it => it.unit.number < 2 || it.week === 20)).toMatchObject({ week: 21, passed: [1], n: 5 });
    expect(run(it => it.week !== 11)).toMatchObject({ week: 40, passed: [1, 2, 3], all: true, n: 7 });
  });
});

describe('the daily review (J4)', () => {
  const now = WED, dayStart = at(2026, 12, 23, 0);
  const a = (pid, t, score, x = {}) => ({ pid, at: t, score, ...x });
  it('puts "sure but wrong" first, then what is due, up to five', () => {
    const attempts = [a('s1', now - 3 * DAY, 0.6, { sureWrong: true }), a('s2', now - 2 * DAY, 0, { sureWrong: true }), ...[1, 2, 3, 4, 5].map(i => a('d' + i, now - 9 * DAY, 1))];
    const queue = Object.fromEntries([1, 2, 3, 4, 5].map(i => ['d' + i, { box: 1, due: now - i * 1000, last: 0 }]));
    const r = pickDaily({ queue, attempts, dayStart, now });
    expect(r.pids).toEqual(['s2', 's1', 'd5', 'd4', 'd3']); expect(r.sure).toEqual(['s2', 's1']); expect(r.waiting).toBe(7);
  });
  it('drops one that was put right on a later day, and anything answered today', () => {
    const attempts = [a('s1', now - 3 * DAY, 0, { sureWrong: true }), a('s1', now - DAY, 1), a('s2', now - 1000, 0, { sureWrong: true })];
    expect(pickDaily({ attempts, dayStart, now }).pids).toEqual([]);
  });
  it('fills up to three with questions still wrong, and skips ones it cannot show', () => {
    const attempts = [1, 2, 3, 4].map(i => a('w' + i, now - i * DAY, 0));
    expect(pickDaily({ attempts, dayStart, now, known: p => p !== 'w1' }).pids).toEqual(['w2', 'w3', 'w4']);
  });
  it('brings a reviewed "sure but wrong" question into the review queue', () => {
    expect(scheduleReview({}, 'x', { correct: false, review: true }, now).x).toMatchObject({ box: 0, due: now + DAY });
    expect(scheduleReview({}, 'x', { correct: false }, now)).toEqual({});
  });
});

describe('badges (J5)', () => {
  it('come from the work itself', () => {
    expect(earned({})).toEqual({});
    const got = earned({
      attempts: [{ pid: 'e', at: 5, score: 0.8, selfMarked: true, resolvedAt: 6 }, { pid: 'm', at: WED - 3 * DAY, score: 0, sureWrong: true }, { pid: 'm', at: WED, score: 1 }],
      finished: { 'g9:1:1': 10 }, datasets: { a: { source: { kind: 'pack' }, rows: [['1', '2'], ['2', '4'], ['3', '6']] } }, predictions: [{ correct: false, at: 3 }, { correct: true, at: 4 }], best: 5, now: 100
    });
    expect(got).toEqual({ class: 10, explain: 6, investigate: 100, predict: 4, mind: WED, streak5: 100 });
  });
  it('an unfinished table, or an answer put right the same day, earns nothing', () => {
    expect(earned({ datasets: { a: { source: { kind: 'pack' }, rows: [['1', '2'], ['', '4'], ['3', '']] } }, attempts: [{ pid: 'm', at: WED - 5000, score: 0, sureWrong: true }, { pid: 'm', at: WED, score: 1 }] })).toEqual({});
  });
  it('names the latest and the next', () => {
    expect(latestBadge({ class: 5, week: 9 }).name).toBe('Week passed'); expect(latestBadge({})).toBe(null);
    expect(nextBadge({ class: 5 }).id).toBe(BADGES[1].id);
  });
});

describe('the parent summary (J7)', () => {
  it('counts one calendar week and says what was mastered and what was hard', () => {
    const v4 = {
      study: { log: { '2026-12-22': { a: { physics: 1800 } } }, finished: { 'g9:3:1': at(2026, 12, 22), 'g9:2:5': at(2026, 12, 18) } },
      attempts: [
        { pid: 'a', topic: 'good', at: at(2026, 12, 18), score: 1 }, { pid: 'b', topic: 'good', at: at(2026, 12, 22), score: 1 },
        { pid: 'c', topic: 'bad', at: at(2026, 12, 22), score: 0, misconception: 'M' }, { pid: 'd', topic: 'bad', at: at(2026, 12, 22), score: 0.6 },
        { pid: 'e', topic: 'old', at: at(2026, 12, 14), score: 0 }]
    };
    const s = weekSummary(v4, { now: WED });
    expect(s).toMatchObject({ from: '2026-12-21', to: '2026-12-27', finished: ['g9:3:1'], problems: 3, answered: 3, right: 2, mastered: ['good'], studyDays: 1, any: true });
    expect(s.minutes.total).toBe(30); expect(s.struggled.map(x => [x.topic, x.misconception])).toEqual([['bad', 'M']]);
    expect(weekSummary({}, { now: WED }).any).toBe(false);
  });
});

describe('Phase 6 records are kept', () => {
  it('older data gains the new parts, and reordering moves them', () => {
    const d = migrateV4({ schemaVersion: 4, g9Order: 3, attempts: [] });
    expect(d.study).toEqual({ log: {}, finished: {}, badges: {} }); expect(d.course).toEqual({}); expect(d.capstone).toEqual({});
    const old = reorderV4({ g9Order: 2, study: { finished: { 'g9:9:1': 5 } }, course: { g9: { start: 9, skipped: { 16: 7 } } } });
    const w = Number(Object.keys(old.study.finished)[0].split(':')[1]);
    expect(old.course.g9.start).toBe(w); expect(Object.keys(emptyV4())).toContain('daily');
  });
  it('sync keeps unit tests from both devices, the later starting week and the newer capstone', () => {
    const a = { g9Order: 3, course: { g9: { start: 6, startAt: 5, known: [1], tests: { 'g9-a1': { pct: 0.9, passedAt: 3 } }, skipped: { 16: 1 } } }, capstone: { g9: { at: 9, doneAt: 9, plan: { question: 'new' } } } };
    const b = { g9Order: 3, course: { g9: { start: 9, startAt: 8, known: [1, 2], tests: { 'g9-a1': { pct: 0.5, at: 1 }, 'g9-w03': { pct: 0.8, passedAt: 7 } } } }, capstone: { g9: { at: 4, plan: { question: 'old' } } } };
    for (const m of [mergeV4(a, b, true), mergeV4(a, b, false)]) {
      expect(m.course.g9).toMatchObject({ start: 9, known: [1, 2], skipped: { 16: 1 } });
      expect(m.course.g9.tests['g9-a1'].passedAt).toBe(3); expect(m.course.g9.tests['g9-w03'].pct).toBe(0.8);
      expect(m.capstone.g9).toMatchObject({ doneAt: 9, plan: { question: 'new' } });
    }
  });
});

describe('the menu (U6)', () => {
  it('has six sections, and every page belongs to one', () => {
    expect(SECTIONS.map(s => s.name)).toEqual(['Today', 'Course', 'Practice & Exams', 'Lab', 'Progress', 'Settings']);
    const views = [...fs.readFileSync(new URL('../src/legacy/body.html', import.meta.url), 'utf8').matchAll(/id="view-(\w+)"/g)].map(m => m[1]);
    for (const v of views) expect(SECTIONS.some(s => s.home === v || (s.also || []).includes(v) || (s.tabs || []).some(t => t[0] === v)), v).toBe(true);
    expect(sectionOf('book').id).toBe('course'); expect(crumb('labs', 'sensors')).toBe('Lab / Phone sensors'); expect(crumb('home')).toBe('Today'); expect(crumb('unit')).toBe('Course / Unit');
  });
});
