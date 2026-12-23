import { describe, it, expect } from 'vitest';
import { dayStages, finishCheck, words, dayProblems, flat } from '../src/app/engine/dayplan.js';
import { speakable, texToWords } from '../src/app/engine/speech.js';
import { MODELS, OUTPUTS, outputFor } from '../src/app/engine/predict.js';
import fs from 'node:fs';

// Week 3 (C1) holds the pack first written as week 1, g9-w01.
const pack = JSON.parse(fs.readFileSync(new URL('../content/weeks/g9/w03.json', import.meta.url), 'utf8'));
const att = (pid, mode = 'practice') => ({ pid, mode, at: 1 });
const sentence = 'I learned that vectors need a direction to be complete.';

describe('class day steps (U3, J1)', () => {
  it('a new day has four steps, none done, and cannot be finished', () => {
    for (const day of [1, 2, 3, 4, 5]) {
      const st = dayStages(pack, day, {});
      expect(st.map(s => s.id)).toEqual(['hook', 'learn', 'practise', 'reflect']);
      expect(st.every(s => !s.done)).toBe(true);
      expect(finishCheck(pack, day, {}).ready).toBe(false);
    }
  });
  it('Day 1 is ready only when the idea, the three votes, the problems and the reflection are done', () => {
    const votes = Object.fromEntries(pack.misconceptions.map(m => [pack.id + ':' + m.id, 'agree']));
    const day1 = flat(dayProblems(pack, 1)).map(p => p.id);
    const rec = { hooks: { [pack.id]: { text: 'x' } }, votes, attempts: day1.slice(0, -1).map(id => att(id)), note: sentence };
    let chk = finishCheck(pack, 1, rec);
    expect(chk.ready).toBe(false);
    expect(chk.missing.map(m => m.stage)).toEqual(['practise']);
    rec.attempts.push(att(day1[day1.length - 1]));
    expect(finishCheck(pack, 1, rec).ready).toBe(true);
    expect(finishCheck(pack, 1, { ...rec, note: 'too short' }).ready).toBe(false);
  });
  it('an attempt in another mode does not count as practice', () => {
    const st = dayStages(pack, 1, { attempts: [att(pack.problems[0].id, 'review'), att(pack.problems[1].id, 'exit')] });
    expect(st[2].done).toBe(false);
  });
  it('Day 2 needs the recall and every worked example opened to its answer', () => {
    const worked = { [pack.id]: Object.fromEntries(pack.workedExamples.map((w, i) => [i, w.steps.length])) };
    const rec = { recalls: { [pack.id + ':2']: { text: 'x' } }, worked, attempts: flat(dayProblems(pack, 2)).map(p => att(p.id)), note: sentence };
    expect(finishCheck(pack, 2, rec).ready).toBe(true);
    worked[pack.id][1] = 1;
    expect(finishCheck(pack, 2, rec).missing[0].stage).toBe('learn');
  });
  it('Day 3 counts a locked prediction as the hook and a tested one as the learning', () => {
    expect(dayStages(pack, 3, { locked: true }).map(s => s.done)).toEqual([true, false, false, false]);
    expect(dayStages(pack, 3, { predicted: true }).map(s => s.done)).toEqual([true, true, false, false]);
  });
  it('Day 5 needs the exit check passed, not just answered', () => {
    const rec = { recalls: { [pack.id + ':5']: { text: 'x' } }, puzzles: { [pack.id]: { text: 'Aim upstream so the current is cancelled.' } }, note: sentence, exit: { answered: 4, total: 4, passed: false } };
    const chk = finishCheck(pack, 5, rec);
    expect(chk.ready).toBe(false);
    expect(chk.missing.map(m => m.text).join(' ')).toMatch(/80%/);
    expect(finishCheck(pack, 5, { ...rec, exit: { answered: 4, total: 4, passed: true } }).ready).toBe(true);
  });
  it('counts words', () => {
    expect(words('  one two\nthree ')).toBe(3);
    expect(words('')).toBe(0);
  });
});

describe('speech text', () => {
  it('reads TeX as words', () => {
    expect(texToWords('\\sqrt{3^2 + 4^2} = 5')).toBe('the square root of 3 squared plus 4 squared equals 5');
    expect(texToWords('a = (F_{\\text{push}} - F_{\\text{friction}})/m')).toBe('a equals (F push minus F friction ) over m');
    expect(texToWords('\\dfrac1v - \\dfrac1u = \\dfrac1f')).toBe('1 over v minus 1 over u equals 1 over f');
  });
  it('spells out units after numbers and drops emphasis marks', () => {
    expect(speakable('It moves at 3 m/s and **then** 9.8 m/s² for 4 s.')).toBe('It moves at 3 metres per second and then 9.8 metres per second squared for 4 seconds.');
    expect(speakable('A 6 Ω resistor at 20 °C.')).toBe('A 6 ohms resistor at 20 degrees Celsius.');
    expect(speakable('the velocity–time graph')).toBe('the velocity–time graph');
    expect(speakable('from 1 N to 7 N, 1.5 m, 1 m/s and 1 kWh')).toBe('from 1 newton to 7 newtons, 1.5 metres, 1 metre per second and 1 kilowatt hour');
  });
});

describe('prediction quantities', () => {
  it('every named output is a function of its animation\'s controls', () => {
    const controls = JSON.parse(fs.readFileSync(new URL('../content/legacy/SIM_CONTROLS.json', import.meta.url), 'utf8'));
    for (const [sim, outs] of Object.entries(OUTPUTS)) {
      expect(MODELS[sim]).toBeTruthy();
      const p = Object.fromEntries(controls[sim].map(r => [r[0], r[4]]));
      for (const [id, o] of Object.entries(outs)) expect(Number.isFinite(o.f(p)), `${sim}.${id}`).toBe(true);
    }
  });
  it('gives the week-specific answers the packs expect', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p);
    expect(f('motion', 'friction', { push: 9, friction: 3, mass: 3 })).toBe(3);
    expect(f('motion', 'net', { push: 7, friction: 3, mass: 5 })).toBe(f('motion', 'net', { push: 7, friction: 3, mass: 2 }));
    expect(f('buoyancy', 'upthrust', { rho: 0.7, fluid: 1.4 })).toBeCloseTo(f('buoyancy', 'upthrust', { rho: 0.7, fluid: 1.0 }));
    expect(f('orbit', 'force', { radius: 1.4 }) / f('orbit', 'force', { radius: 0.7 })).toBeCloseTo(0.25);
    expect(f('pendulum', null, { length: 1, gravity: 9.8 })).toBeCloseTo(2.007, 2);
    expect(f('charge', null, { q1: 2, q2: 2, gap: 4 })).toBeCloseTo(22.5);
    expect(f('fluid', null, { narrow: 2, speed: 2 })).toBeCloseTo(8);
    expect(f('heat', 'expand', { hot: 90 })).toBeCloseTo(0.84);
    expect(outputFor('motion', null).name).toBe('acceleration');
  });
  it('live motion graphs: distance, displacement, turning point, area and relative velocity', () => {
    const f = (id, u, a, obs = 0) => outputFor('graphs', id).f({ u, a, obs });
    expect([f('dist', 3, 0), f('dist', -3, 0)]).toEqual([12, 12]);          // C1: same distance either way…
    expect([f(null, 3, 0), f(null, -3, 0)]).toEqual([12, -12]);             // …opposite displacements
    expect([f('far', 4, -2), f('far', 8, -2)]).toEqual([4, 16]);            // C2: twice the velocity, four times as far
    expect([f('area', 4, 1), f('area', 4, -1)]).toEqual([24, 8]);           // C3: the area under the velocity graph
    expect([f('rel', 4, 0, 1), f('rel', 4, 0, 6)]).toEqual([3, -2]);        // A3: as seen by the jogger
    expect(f('dist', 4, -2)).toBe(8);                                       // out 4 m and back 4 m
    expect(f('dist', -4, 2)).toBe(8);
    expect(f(null, 4, -2)).toBe(0);
    expect(f('far', 5, 1)).toBe(28);                                        // never turns: the end of the run is farthest
    expect(f('far', -4, 0.5)).toBe(0);                                      // never gets in front of the start
    // The closed forms agree with adding up the velocity in small steps, for every slider setting.
    for (let u = -6; u <= 10; u++) for (let a = -3; a <= 3; a += 0.5) {
      let x = 0, d = 0, far = 0; const n = 4000, dt = 4 / n;
      for (let i = 0; i < n; i++) { const v = u + a * (i + 0.5) * dt; x += v * dt; d += Math.abs(v) * dt; far = Math.max(far, x); }
      expect(Math.abs(f(null, u, a) - x) + Math.abs(f('dist', u, a) - d) + Math.abs(f('far', u, a) - far), `u=${u} a=${a}`).toBeLessThan(0.01);
    }
  });
});
