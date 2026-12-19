import { describe, it, expect } from 'vitest';
import { reorderLegacy, reorderV4, reorderKeys, newG9Week, migrateV4, emptyV4 } from '../src/app/core/migrate.js';
import { mergeDocs } from '../src/app/engine/syncmerge.js';
import order from '../content/years/g9-order.json';

describe("Grade 9's new week order", () => {
  it('maps every old week to a distinct slot or Extra week', () => {
    const news = Object.values(order.map);
    expect(Object.keys(order.map)).toHaveLength(36);
    expect(new Set(news).size).toBe(36);
    for (const s of order.slots.filter(s => s.reuses)) expect(order.map[String(s.reuses)]).toBe(s.week);
    for (const e of order.extras) expect(order.map[String(e.old)]).toBe(e.week);
    expect([newG9Week(1), newG9Week(4), newG9Week(33), newG9Week(16)]).toEqual([3, 8, 7, 116]);
  });
  it('moves finished days, notes, quiz and lab records with their week, and leaves other years alone', () => {
    const s = reorderLegacy({ year: 'g9', week: 4, done: { 'g9:1:1': true, 'g9:4:5': true, 'g9:16:2': true, 'g8:1:1': true }, notes: { 'g9:2:3': 'note' }, ratings: {}, quiz: { 'g9:3': { score: 2, total: 3 } }, lab: { 'g9:21': [] } });
    expect(Object.keys(s.done).sort()).toEqual(['g8:1:1', 'g9:116:2', 'g9:3:1', 'g9:8:5']);
    expect(s.notes).toEqual({ 'g9:4:3': 'note' });
    expect(Object.keys(s.quiz)).toEqual(['g9:5']);
    expect(Object.keys(s.lab)).toEqual(['g9:121']);
    expect([s.week, s.g9Order]).toEqual([8, 2]);
  });
  it('does not move a save twice, or the position in another year', () => {
    const s = reorderLegacy(reorderLegacy({ year: 'g9', week: 1, done: { 'g9:1:1': true } }));
    expect(Object.keys(s.done)).toEqual(['g9:3:1']);
    expect(reorderLegacy({ year: 'g8', week: 1 }).week).toBe(1);
  });
  it('moves Day 3 predictions and problem-set records in the v4 data, once', () => {
    const d = reorderV4({ predictions: [{ key: 'g9:2:class', at: 1 }, { key: 'lab:motion', at: 2 }], problemSets: { 'g9-w05': { year: 'g9', week: 5 } } });
    expect(d.predictions.map(p => p.key)).toEqual(['g9:4:class', 'lab:motion']);
    expect(d.problemSets['g9-w05'].week).toBe(10);
    expect(reorderV4(d).problemSets['g9-w05'].week).toBe(10);
  });
  it('reorders old v4 data on load, but not new or empty data', () => {
    expect(migrateV4({ schemaVersion: 4, predictions: [{ key: 'g9:1:class', at: 1 }] }).predictions[0].key).toBe('g9:3:class');
    expect(migrateV4({ schemaVersion: 4, g9Order: 2, predictions: [{ key: 'g9:1:class', at: 1 }] }).predictions[0].key).toBe('g9:1:class');
    expect(emptyV4().g9Order).toBe(2);
  });
  it('keeps keys that are not Grade 9 weeks', () => {
    expect(reorderKeys({ 'g9:research': 1, 'g10:3:1': 2 })).toEqual({ 'g9:research': 1, 'g10:3:1': 2 });
  });
  it('lines up a device still on the old order with one on the new order when syncing', () => {
    const oldDoc = { updatedAt: 100, legacy: { year: 'g9', week: 2, done: { 'g9:2:1': true } }, v4: { predictions: [{ key: 'g9:2:class', at: 3 }] } };
    const newDoc = { updatedAt: 200, legacy: { g9Order: 2, year: 'g9', week: 4, done: { 'g9:4:2': true } }, v4: { g9Order: 2, predictions: [] } };
    const m = mergeDocs(newDoc, oldDoc);
    expect(Object.keys(m.legacy.done).sort()).toEqual(['g9:4:1', 'g9:4:2']);
    expect(m.legacy.g9Order).toBe(2);
    expect(m.v4.predictions.map(p => p.key)).toEqual(['g9:4:class']);
    expect(m.v4.g9Order).toBe(2);
  });
});
