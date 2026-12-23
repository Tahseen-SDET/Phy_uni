import { describe, it, expect } from 'vitest';
import { figureSvg, figureHtml, frame, niceStep, sig3, fill, paramText } from '../src/app/engine/figure.js';
import { checkVector } from '../src/app/engine/checkers.js';
import { dayProblems, dayChallenges, flat, dayStages } from '../src/app/engine/dayplan.js';

describe('figures', () => {
  const plot = { type: 'plot', x: { min: 0, max: 10, label: 'time t (s)' }, y: { min: 0, max: 20, label: 'v (m/s)' }, items: [{ line: [[0, 0], [10, 20]], label: 'v' }, { area: [[0, 0], [10, 20], [10, 0]], c: 3 }], alt: 'A straight-line velocity–time graph' };
  it('maps data to the drawing box', () => {
    const F = frame(plot);
    expect(F.X(0)).toBe(F.box.l); expect(F.X(10)).toBe(F.box.r);
    expect(F.Y(0)).toBe(F.box.b); expect(F.Y(20)).toBe(F.box.t);
  });
  it('draws an accessible SVG with axes, grid and items', () => {
    const svg = figureSvg(plot);
    expect(svg).toMatch(/role="img"/); expect(svg).toMatch(/<title id="pufig\d+">A straight-line velocity–time graph<\/title>/);
    expect(svg).toMatch(/class="pu-fig-axis"/); expect(svg).toMatch(/pu-fill-soft pu-c3/);
    expect(svg).toMatch(/>time t \(s\)</);
  });
  it('keeps the same scale both ways in diagrams', () => {
    const F = frame({ type: 'diagram', view: [0, 0, 4, 2], items: [], alt: 'x'.repeat(12) });
    expect(Math.abs((F.X(1) - F.X(0)) + (F.Y(1) - F.Y(0)))).toBeLessThan(1e-9);
  });
  it('turns small TeX-like labels into plain text', () => {
    expect(figureSvg({ type: 'diagram', view: [0, 0, 2, 2], items: [{ text: 'v^2 = u^2', at: [1, 1] }, { text: 'F_1', at: [1, 0.5] }], alt: 'labels test' })).toMatch(/v² = u²[\s\S]*F₁/);
  });
  it('evaluates explorable expressions and placeholders', () => {
    expect(fill('R = {sqrt(3^2+4^2)} N', {})).toBe('R = 5 N');
    const svg = figureSvg({ type: 'diagram', view: [-5, -5, 5, 5], items: [{ arrow: [[0, 0], ['=4*cos(a)', '=4*sin(a)']] }], alt: 'an arrow at an angle' }, { a: 90 });
    expect(svg).toMatch(/<line/);
  });
  it('draws an item with a show rule only while the rule is above zero', () => {
    const spec = { type: 'diagram', view: [0, 0, 10, 2], items: [{ line: [[3, 0], [3, 1]], show: '=r-3+0.001' }, { text: '{r-10*floor(r/10)}', at: [5, 1] }], alt: 'a scale mark that appears as the gauge opens' };
    expect(figureSvg(spec, { r: 2.9 })).not.toMatch(/pu-stroke/);
    expect(figureSvg(spec, { r: 3 })).toMatch(/pu-stroke/);
    expect(figureSvg(spec, { r: 23 })).toMatch(/>3</);
  });
  it('draws real objects: icons, gears, coils, ellipses and colour swatches', () => {
    const svg = figureSvg({ type: 'diagram', view: [0, 0, 100, 60], items: [
      { icon: 'car', at: [20, 20], w: 20 }, { gear: [50, 20, 8, 12] }, { coil: [[70, 50], [70, 20]] }, { ellipse: [85, 20, 6, 3] }, { swatch: [2, 2, 6, 6], color: 'red"/>' }], alt: 'a car, a gear, a spring and a coin' });
    expect(svg).not.toMatch(/undefined|NaN/); expect(svg).toContain('<ellipse'); expect(svg).toContain('fill:#888888'); expect((svg.match(/<path/g) || []).length).toBeGreaterThan(3);
  });
  it('gives a slider names for its positions', () => {
    expect(paramText({ names: ['the platform', 'the train'], min: 0 }, 1)).toBe('the train');
  });
  it('picks round tick steps and three significant figures', () => {
    expect(niceStep(10)).toBe(2); expect(niceStep(50)).toBe(10); expect(niceStep(7)).toBe(2);
    expect(sig3(2.34567)).toBe('2.35'); expect(sig3(0)).toBe('0');
  });
  it('wraps a figure with its caption', () => {
    expect(figureHtml({ ...plot, caption: 'The area is the displacement' })).toMatch(/<figcaption>The area is the displacement<\/figcaption>/);
  });
});

describe('vector answers', () => {
  const p = { type: 'vector', answer: { x: 3, y: 4, tol: 0.01 }, wrongs: [{ x: 7, y: 0, feedback: 'You added the lengths.' }] };
  it('accepts the right arrow', () => expect(checkVector(p, [3, 4]).correct).toBe(true));
  it('names a reversed arrow', () => expect(checkVector(p, [-3, -4]).feedback).toMatch(/opposite/));
  it('uses written feedback for expected mistakes', () => expect(checkVector(p, [7, 0]).feedback).toBe('You added the lengths.'));
  it('asks for an arrow first', () => expect(checkVector(p, [0, 0]).status).toBe('format'));
});

describe('version 2 days', () => {
  const pk = {
    id: 'g9-w01', exit: [{ id: 'e1' }], misconceptions: [], workedExamples: [],
    problems: [{ id: 'p1', day: 1 }, { id: 'p2', day: 1, challenge: true }, { id: 'p3', day: 2, type: 'multi', parts: [{ id: 'p3a' }, { id: 'p3b' }] }]
  };
  it('splits problems by day and keeps challenges apart', () => {
    expect(dayProblems(pk, 1).map(p => p.id)).toEqual(['p1']);
    expect(dayChallenges(pk, 1).map(p => p.id)).toEqual(['p2']);
    expect(flat(dayProblems(pk, 2)).map(p => p.id)).toEqual(['p3a', 'p3b']);
  });
  it('needs every part of a multi-part problem tried', () => {
    const one = dayStages(pk, 2, { attempts: [{ pid: 'p3a', mode: 'practice' }] }).find(s => s.id === 'practise');
    const both = dayStages(pk, 2, { attempts: [{ pid: 'p3a', mode: 'practice' }, { pid: 'p3b', mode: 'practice' }] }).find(s => s.id === 'practise');
    expect(one.done).toBe(false); expect(both.done).toBe(true);
  });
});
