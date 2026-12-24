import { describe, it, expect } from 'vitest';
import { reorderLegacy, reorderV4, reorderKeys, newG9Week, migrateV4, emptyV4 } from '../src/app/core/migrate.js';
import { mergeDocs } from '../src/app/engine/syncmerge.js';
import order from '../content/years/g9-order.json';

describe("Grade 9's new week order", () => {
  it('maps every old week to a distinct slot, a lesson for higher classes or a deleted lesson', () => {
    const news = Object.values(order.map);
    expect(Object.keys(order.map)).toHaveLength(36);
    expect(new Set(news).size).toBe(36);
    for (const s of order.slots.filter(s => s.reuses)) expect(order.map[String(s.reuses)]).toBe(s.week);
    for (const e of [...order.extras, ...order.retired]) expect(order.map[String(e.old)]).toBe(e.week);
    expect([newG9Week(1), newG9Week(4), newG9Week(33), newG9Week(16)]).toEqual([3, 11, 7, 116]);
    // From order 2 (the CBSE order), only the step that moved A3 after C6 applies.
    expect([newG9Week(8, 2), newG9Week(9, 2), newG9Week(10, 2), newG9Week(11, 2), newG9Week(3, 2), newG9Week(116, 2)]).toEqual([11, 8, 9, 10, 3, 116]);
  });
  it('moves finished days, notes, quiz and lab records with their week, and leaves other years alone', () => {
    const s = reorderLegacy({ year: 'g9', week: 4, done: { 'g9:1:1': true, 'g9:4:5': true, 'g9:16:2': true, 'g8:1:1': true }, notes: { 'g9:2:3': 'note' }, ratings: {}, quiz: { 'g9:3': { score: 2, total: 3 } }, lab: { 'g9:21': [] } });
    expect(Object.keys(s.done).sort()).toEqual(['g8:1:1', 'g9:116:2', 'g9:11:5', 'g9:3:1']);
    expect(s.notes).toEqual({ 'g9:4:3': 'note' });
    expect(Object.keys(s.quiz)).toEqual(['g9:5']);
    expect(Object.keys(s.lab)).toEqual(['g9:121']);
    expect([s.week, s.g9Order]).toEqual([11, 3]);
  });
  it('does not move a save twice, or the position in another year', () => {
    const s = reorderLegacy(reorderLegacy({ year: 'g9', week: 1, done: { 'g9:1:1': true } }));
    expect(Object.keys(s.done)).toEqual(['g9:3:1']);
    expect(reorderLegacy({ year: 'g8', week: 1 }).week).toBe(1);
  });
  it('moves Day 3 predictions and problem-set records in the v4 data, once', () => {
    const d = reorderV4({ predictions: [{ key: 'g9:2:class', at: 1 }, { key: 'lab:motion', at: 2 }], problemSets: { 'g9-w05': { year: 'g9', week: 5 } } });
    expect(d.predictions.map(p => p.key)).toEqual(['g9:4:class', 'lab:motion']);
    expect(d.problemSets['g9-w05'].week).toBe(9);
    expect(reorderV4(d).problemSets['g9-w05'].week).toBe(9);
  });
  it('reorders old v4 data on load, but not new or empty data', () => {
    expect(migrateV4({ schemaVersion: 4, predictions: [{ key: 'g9:1:class', at: 1 }] }).predictions[0].key).toBe('g9:3:class');
    expect(migrateV4({ schemaVersion: 4, g9Order: 3, predictions: [{ key: 'g9:1:class', at: 1 }] }).predictions[0].key).toBe('g9:1:class');
    expect(migrateV4({ schemaVersion: 4, g9Order: 2, predictions: [{ key: 'g9:8:class', at: 1 }] }).predictions[0].key).toBe('g9:11:class');
    expect(emptyV4().g9Order).toBe(3);
  });
  it('moves a save made in the CBSE order (order 2) only by the A3 step', () => {
    const s = reorderLegacy({ g9Order: 2, year: 'g9', week: 8, done: { 'g9:8:1': true, 'g9:9:2': true, 'g9:3:1': true, 'g9:116:1': true }, notes: { 'g9:11:3': 'C6 note' } });
    expect(Object.keys(s.done).sort()).toEqual(['g9:116:1', 'g9:11:1', 'g9:3:1', 'g9:8:2']);
    expect(s.notes).toEqual({ 'g9:10:3': 'C6 note' });
    expect([s.week, s.g9Order]).toEqual([11, 3]);
  });
  it('keeps keys that are not Grade 9 weeks', () => {
    expect(reorderKeys({ 'g9:research': 1, 'g10:3:1': 2 })).toEqual({ 'g9:research': 1, 'g10:3:1': 2 });
  });
  it('lines up a device still on the old order with one on the new order when syncing', () => {
    const oldDoc = { updatedAt: 100, legacy: { year: 'g9', week: 2, done: { 'g9:2:1': true } }, v4: { predictions: [{ key: 'g9:2:class', at: 3 }] } };
    const newDoc = { updatedAt: 200, legacy: { g9Order: 3, year: 'g9', week: 4, done: { 'g9:4:2': true } }, v4: { g9Order: 3, predictions: [] } };
    const m = mergeDocs(newDoc, oldDoc);
    expect(Object.keys(m.legacy.done).sort()).toEqual(['g9:4:1', 'g9:4:2']);
    expect(m.legacy.g9Order).toBe(3);
    expect(m.v4.predictions.map(p => p.key)).toEqual(['g9:4:class']);
    expect(m.v4.g9Order).toBe(3);
  });
});
