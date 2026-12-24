import { describe, expect, it } from 'vitest';
import { checkRay, rayAnswer, rayImage, rayLines, raySpec } from '../src/app/engine/raydiag.js';
import { check } from '../src/app/engine/checkers.js';

const V = { left: 40, right: 20, up: 12, down: 12, step: 5, vstep: 4 };
const make = (mirror, f, d, h, rays, view = V) => ({ type: 'ray', mirror, f, object: { d, h }, rays, view });
const ok = make('concave', 10, 30, 6, ['parallel', 'pole']);

describe('ray diagrams (X17, X18)', () => {
  it('puts the image where the mirror formula puts it (New Cartesian signs)', () => {
    for (const [mirror, f, d] of [['concave', 10, 30], ['concave', 10, 20], ['concave', 10, 15], ['concave', 10, 6], ['convex', 10, 15], ['convex', 12, 40]]) {
      const im = rayImage(make(mirror, f, d, 4, ['parallel', 'pole'])), F = mirror === 'concave' ? -f : f, v = 1 / (1 / F - 1 / -d);
      expect(im.x).toBeCloseTo(v, 9); expect(im.h).toBeCloseTo(-v / -d * 4, 9); expect(im.real).toBe(v < 0);
    }
    expect(rayImage(make('plane', null, 25, 5, [4, -4]))).toEqual({ x: 25, h: 5, real: false });
  });
  it('sends every ray through the image’s tip, whichever ray it is', () => {
    for (const [mirror, d] of [['concave', 30], ['concave', 15], ['concave', 4], ['convex', 15]]) {
      const p = make(mirror, 10, d, 3, ['parallel', 'focus', 'centre', 'pole']), im = rayImage(p);
      for (const l of rayLines(p)) expect(l.y - l.slope * im.x).toBeCloseTo(im.h, 9);
    }
    const p = make('concave', 10, 30, 6, ['parallel', 'focus', 'centre', 'pole']), [a, b, c, d] = rayLines(p);
    expect(a.y - a.slope * -10).toBeCloseTo(0, 9);          // parallel, then through F
    expect(b.slope).toBeCloseTo(0, 9);                       // through F, then parallel
    expect(c.slope).toBeCloseTo((6 - c.y) / 30, 9);          // through C and back along itself
    expect(d.slope).toBeCloseTo(-6 / 30, 9);                 // at the pole: the same angle on the other side
  });
  it('a plane mirror sends each ray away at the angle it came in with', () => {
    const p = make('plane', null, 20, 5, [3, -4], { left: 30, right: 30, up: 12, down: 12, step: 5 });
    for (const l of rayLines(p)) expect(l.slope).toBeCloseTo((l.y - 5) / 20, 9);
    expect(checkRay(p, { r: rayAnswer(p).r, img: [0, 5] }).feedback).toMatch(/isn’t on the glass/);
  });
  it('accepts the right drawing with a shaky hand, and names the first mistake', () => {
    const a = rayAnswer(ok), near = { r: a.r.map(([x, y]) => [x, y + 0.4]), img: [a.img[0] + 0.8, a.img[1] - 0.3] };
    expect(check(ok, a).correct).toBe(true); expect(check(ok, near).correct).toBe(true);
    expect(check(ok, { r: [null, a.r[1]], img: a.img }).status).toBe('format');
    expect(check(ok, { r: [[-20, 6], a.r[1]], img: a.img }).feedback).toMatch(/ray 1.*through F/);
    expect(check(ok, { r: [a.r[0], [-20, 6]], img: a.img }).feedback).toMatch(/ray 2.*other side of the axis/);
    expect(check(ok, { r: a.r, img: [15, -3] }).feedback).toMatch(/wrong side.*in front/);
    expect(check(ok, { r: a.r, img: [-30, 5] }).feedback).toMatch(/where they cross/);
  });
  it('draws only what is set, inside the view', () => {
    expect(raySpec(ok, {}).items.filter(i => i.dash).length).toBe(0); const n = raySpec(ok, rayAnswer(ok)).items; expect(n.filter(i => i.dash).length).toBe(2);
    for (const it of n) for (const [x, y] of it.line || it.arrow || []) { expect(x).toBeGreaterThan(-40.01); expect(x).toBeLessThan(20.01); expect(Math.abs(y)).toBeLessThan(12.7); }
  });
});
