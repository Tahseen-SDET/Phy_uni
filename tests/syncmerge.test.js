import { describe, it, expect } from 'vitest';
import { mergeDocs, mergeEvents, mergeLegacy, mergeTutor, sameContent } from '../src/app/engine/syncmerge.js';

// Documents already in Grade 9's new week order (see tests/reorder.test.js for older ones).
const doc = (updatedAt, legacy, v4) => ({ format: 'pocket-uni-sync', version: 1, profile: { id: 'main', name: 'Ayaan' }, updatedAt, legacy: { g9Order: 3, ...legacy }, v4: { g9Order: 3, ...v4 } });

describe('sync merge', () => {
  it('keeps completed days from both devices', () => {
    const m = mergeLegacy({ done: { 'g9:1:1': true } }, { done: { 'g9:1:2': true, 'g9:1:1': false } }, true);
    expect(m.done).toEqual({ 'g9:1:1': true, 'g9:1:2': true });
  });
  it('takes the current position and edited notes from the newer copy, without wiping notes', () => {
    const local = { year: 'g9', week: 3, day: 2, notes: { a: 'old', b: 'kept' } };
    const remote = { year: 'g9', week: 5, day: 1, notes: { a: 'new', b: '' } };
    const m = mergeLegacy(local, remote, false);
    expect([m.week, m.day]).toEqual([5, 1]);
    expect(m.notes).toEqual({ a: 'new', b: 'kept' });
  });
  it('combines attempts and keeps the more complete record of the same attempt', () => {
    const a = [{ id: 'x', at: 1, correct: false }, { id: 'y', at: 2 }];
    const b = [{ id: 'x', at: 1, correct: false, score: 0.6, resolvedAt: 5 }, { id: 'z', at: 3 }];
    const m = mergeEvents(a, b);
    expect(m.map(e => e.id)).toEqual(['x', 'y', 'z']);
    expect(m[0].score).toBe(0.6);
  });
  it('combines tutor chats and takes the higher daily count', () => {
    const t = mergeTutor({ sessions: [{ id: 's1', startedAt: 1, messages: [1] }], daily: { d: 3 } }, { sessions: [{ id: 's1', startedAt: 1, messages: [1, 2] }, { id: 's2', startedAt: 2, messages: [] }], daily: { d: 2, e: 1 } });
    expect(t.sessions.map(s => [s.id, s.messages.length])).toEqual([['s1', 2], ['s2', 0]]);
    expect(t.daily).toEqual({ d: 3, e: 1 });
  });
  it('merges whole documents in either order to the same result', () => {
    const A = doc(100, { year: 'g9', week: 2, done: { a: true }, notes: {} }, { attempts: [{ id: '1', at: 1 }], predictions: [], exams: { t1: { score: 0.7 } }, settings: { showDrafts: true }, tutor: { sessions: [], daily: {} } });
    const B = doc(200, { year: 'g9', week: 4, done: { b: true }, notes: { n: 'hi' } }, { attempts: [{ id: '2', at: 2 }], predictions: [{ key: 'k', at: 5 }], exams: { t2: { score: 0.9 } }, settings: { showDrafts: false }, tutor: { sessions: [], daily: {} } });
    const ab = mergeDocs(A, B), ba = mergeDocs(B, A);
    expect(sameContent(ab, ba)).toBe(true);
    expect(ab.legacy.week).toBe(4);
    expect(Object.keys(ab.legacy.done).sort()).toEqual(['a', 'b']);
    expect(ab.v4.attempts.map(e => e.id)).toEqual(['1', '2']);
    expect(Object.keys(ab.v4.exams).sort()).toEqual(['t1', 't2']);
    expect(ab.v4.settings.showDrafts).toBe(false);
    expect(ab.updatedAt).toBe(200);
  });
  it('keeps submitted problem sets from both devices', () => {
    const A = doc(1, { done: {} }, { problemSets: { 'ug1-w01': { score: 0.5 } } });
    const B = doc(2, { done: {} }, { problemSets: { 'ug1-w02': { score: 0.9 } } });
    expect(Object.keys(mergeDocs(A, B).v4.problemSets).sort()).toEqual(['ug1-w01', 'ug1-w02']);
  });
  it('treats a missing side as nothing to merge', () => {
    const A = doc(1, { done: {} }, { attempts: [] });
    expect(sameContent(mergeDocs(A, null), A)).toBe(true);
  });
});
