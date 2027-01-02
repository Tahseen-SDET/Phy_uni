import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import { checkLabels, labelAnswer, labelWords, nameFits, wrongPins, distance } from '../src/app/engine/labels.js';
import { check } from '../src/app/engine/checkers.js';
import { figureSvg } from '../src/app/engine/figure.js';

const pin = (name, hint, also) => ({ name, at: [0, 0], to: [1, 1], where: 'a place', hint, ...(also ? { also } : {}) });
const pins = [pin('nucleus', 'It holds the plans.'), pin('mitochondrion', 'It sets energy free.', ['mitochondria']), pin('Golgi body', 'It packs.', ['Golgi apparatus'])];
const choose = { type: 'label', ask: 'choose', pins, extra: ['cell wall'] }, write = { ...choose, ask: 'write' }, wrong = { type: 'label', ask: 'wrong', pins, shown: ['nucleus', 'chloroplast', 'Golgi body'] };

describe('labelled diagrams', () => {
  it('marks every label by itself and hints at the first one that is wrong', () => {
    expect(check(choose, ['nucleus', 'mitochondrion', 'Golgi body'])).toMatchObject({ correct: true, marks: [true, true, true] });
    const r = checkLabels(choose, ['nucleus', 'Golgi body', 'mitochondrion']);
    expect(r).toMatchObject({ correct: false, status: 'wrong', marks: [true, false, false] });
    expect(r.feedback).toBe('1 of 3 is right. Look again at 2 and 3. It sets energy free.');
  });
  it('asks for the missing names before it marks', () => {
    expect(checkLabels(choose, ['nucleus', '', ''])).toMatchObject({ correct: false, status: 'format', feedback: 'Numbers 2 and 3 have no name yet.' });
    expect(checkLabels(choose, []).status).toBe('format');
  });
  it('reads typed names kindly, but not another part’s name', () => {
    for (const t of ['Mitochondria', 'the mitochondrion', 'mitocondrion', ' MITOCHONDRION ']) expect(nameFits(pins[1], t, [pins[0], pins[2]]), t).not.toBe('');
    expect(nameFits(pins[2], 'golgi-apparatus', [])).toBe('right'); expect(nameFits(pins[0], 'nucleolus', [pin('nucleolus', 'x')])).toBe('');
    expect(nameFits({ name: 'style' }, 'stigma', [{ name: 'stigma' }])).toBe(''); expect(nameFits({ name: 'ovary' }, 'ovule', [{ name: 'ovule' }])).toBe(''); expect(nameFits({ name: 'ovary' }, 'ovule')).toBe('');
    expect(checkLabels(write, ['nucleus', 'mitocondrion', 'golgi']).correct).toBe(false);
    expect(checkLabels(write, ['nucleus', 'mitocondrion', 'golgi body']).feedback).toContain('Mind the spelling: mitochondrion.');
    expect(distance('kitten', 'sitting')).toBe(3);
  });
  it('finds the wrong labels of a picture', () => {
    expect(wrongPins(wrong)).toEqual([false, true, false]); expect(labelWords(wrong)).toBe('2 is the mitochondrion, not the chloroplast');
    expect(checkLabels(wrong, [false, true, false])).toMatchObject({ correct: true });
    expect(checkLabels(wrong, [true, false, false])).toMatchObject({ correct: false, status: 'wrong', marks: [false, null, null] });
    expect(checkLabels(wrong, [true, true, false])).toMatchObject({ status: 'format', feedback: 'Mark one label. You have marked 2.' });
  });
  it('accepts the answer of every labelled picture in the lessons, and no hint gives a name away', () => {
    let n = 0; const dir = new URL('../content/weeks/bio-g9/', import.meta.url);
    for (const f of fs.readdirSync(dir)) { const pk = JSON.parse(fs.readFileSync(new URL(f, dir), 'utf8')); for (const p of [...pk.problems, ...pk.exit].filter(p => p.type === 'label')) { n++; expect(check(p, labelAnswer(p)).correct, p.id).toBe(true); for (const q of p.pins) expect(q.hint.toLowerCase().includes(q.name.toLowerCase()), p.id).toBe(false); } }
    expect(n).toBe(59);
  });
  it('draws pins and rounded shapes', () => {
    const s = figureSvg({ type: 'diagram', view: [0, 0, 100, 60], w: 120, h: 80, alt: 'x', items: [{ blob: [[10, 10], [40, 12], [30, 40]], color: '#cde5f8', edge: '#7fb2dd' }, { blob: [[10, 10], [40, 12]], edge: '#7fb2dd', open: true }, { pin: [80, 50], to: [30, 20], n: 2, state: 'on', live: true }] });
    expect(s).toContain('fill:#cde5f8'); expect(s).toContain('data-pu-pin="1"'); expect(s).toContain('>2</text>'); expect(s).not.toMatch(/NaN|undefined/);
  });
});
