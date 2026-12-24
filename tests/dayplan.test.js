import { describe, it, expect } from 'vitest';
import { dayStages, finishCheck, words, dayProblems, flat } from '../src/app/engine/dayplan.js';
import { speakable, texToWords } from '../src/app/engine/speech.js';
import { turn } from '../src/late/dark.js';
import * as heat from '../src/late/scenes10.js';
import * as phys from '../src/app/engine/phys7.js';
import { rayImage } from '../src/app/engine/raydiag.js';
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
    expect(speakable('101 000 Pa is 1010 hPa: 10 N/cm² on 1 cm².')).toBe('101000 pascals is 1010 hectopascals: 10 newtons per square centimetre on 1 square centimetre.');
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
  it('the Phase 5 animations: friction, circular motion, lifts, work, power, gravity, orbits, cables and ripples', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p), rad = d => d * Math.PI / 180;
    // Slope: friction matches the pull until the block slips, at tan θ = grip whatever the mass; then g(sin θ − grip cos θ).
    expect(f('slope', null, { angle: 10, mass: 2, grip: 0.5 })).toBeCloseTo(2 * 9.8 * Math.sin(rad(10)), 6);
    expect(f('slope', 'accel', { angle: 26, mass: 2, grip: 0.5 })).toBe(0);
    expect(f('slope', 'accel', { angle: 30, mass: 1, grip: 0.2 })).toBeCloseTo(f('slope', 'accel', { angle: 30, mass: 5, grip: 0.2 }), 9);
    expect(f('slope', 'slip', { angle: 0, mass: 2, grip: 1 })).toBeCloseTo(45, 9);
    // Ball on a string: twice the speed, four times the pull; v = 2πr ÷ T.
    expect(f('string', null, { speed: 4, radius: 1, mass: 0.5, string: 1 }) / f('string', null, { speed: 2, radius: 1, mass: 0.5, string: 1 })).toBeCloseTo(4, 9);
    expect(2 * Math.PI * 1.2 / f('string', 'period', { speed: 3, radius: 1.2, mass: 0.5, string: 1 })).toBeCloseTo(3, 9);
    expect(f('string', null, { speed: 4, radius: 1, mass: 0.5, string: 0 })).toBe(0);
    // Lift: more than the weight speeding up, exactly the weight at a steady speed, less slowing down.
    expect(f('lift', null, { a: 2, mass: 50 })).toBeCloseTo(590, 9); expect(f('lift', 'steady', { a: 2, mass: 50 })).toBeCloseTo(490, 9); expect(f('lift', 'slow', { a: 2, mass: 50 })).toBeCloseTo(390, 9);
    // Pushing a box: the work done is shared between friction and kinetic energy, and ½mv² gives the same speed.
    for (const p of [{ push: 40, friction: 10, distance: 5 }, { push: 60, friction: 35, distance: 8 }]) {
      expect(f('pushbox', 'work', p)).toBeCloseTo(f('pushbox', 'heat', p) + f('pushbox', null, p), 9);
      expect(0.5 * 20 * f('pushbox', 'speed', p) ** 2).toBeCloseTo(f('pushbox', null, p), 9);
    }
    // Motor: useful power × time = mgh; twice the power, half the time.
    const m = { power: 200, eff: 80, mass: 20, height: 8 };
    expect(f('motor', 'useful', m) * f('motor', null, m)).toBeCloseTo(20 * 9.8 * 8, 6);
    expect(f('motor', null, { ...m, power: 400 })).toBeCloseTo(f('motor', null, m) / 2, 9);
    // Gravity: a quarter of the pull at twice the distance, and equal pulls on each other.
    expect(f('gravity', null, { r: 2, planet: 1, mass: 1000 })).toBeCloseTo(2450, 9); expect(f('gravity', 'back', { r: 3, planet: 2, mass: 500 })).toBe(f('gravity', null, { r: 3, planet: 2, mass: 500 }));
    // Sign: the two cables' pulls balance the weight and each other.
    for (const p of [{ left: 30, right: 30, weight: 100 }, { left: 20, right: 60, weight: 150 }]) {
      const L = f('sign', null, p), R = f('sign', 'right', p);
      expect(L * Math.sin(rad(p.left)) + R * Math.sin(rad(p.right))).toBeCloseTo(p.weight, 6); expect(L * Math.cos(rad(p.left))).toBeCloseTo(R * Math.cos(rad(p.right)), 6);
    }
    // Falling: a terminal velocity on Earth; on the Moon no air, so no limit, and 1.6 m/s² whatever the mass.
    expect(f('fall', null, { mass: 80, area: 0.8, place: 1 })).toBeCloseTo(40.4, 1); expect(f('fall', null, { mass: 80, area: 0.8, place: 0 })).toBe(Infinity);
    expect([f('fall', 'accel', { mass: 40, area: 6, place: 0 }), f('fall', 'accel', { mass: 120, area: 0.4, place: 0 })]).toEqual([1.6, 1.6]);
    expect(f('ripple', null, { speed: 20, freq: 4 })).toBe(5); expect(f('ripple', 'shallow', { speed: 20, freq: 4 })).toBeCloseTo(3, 9);
  });
  it('the animations of December 2026: units, readings, a roller coaster, gears, timings and heat', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p);
    expect(f('units', null, { kmh: 72, dist: 100 })).toBeCloseTo(20, 9); expect([f('units', 'time', { kmh: 36, dist: 100 }), f('units', 'time', { kmh: 72, dist: 100 })]).toEqual([10, 5]);
    expect(f('readings', null, { distance: 19 }) / f('readings', null, { distance: 38 })).toBeCloseTo(2, 9);
    // Roller coaster: ½v² is what is left of g × height; the total never depends on the loss; the second hill needs height to spare.
    expect(f('coaster', null, { first: 20, second: 5, loss: 20 }) ** 2 / 2).toBeCloseTo(0.8 * 9.8 * 20, 9); expect(f('coaster', 'total', { first: 30, second: 20, loss: 40 })).toBe(f('coaster', 'total', { first: 30, second: 20, loss: 0 }));
    expect(f('coaster', 'top', { first: 30, second: 25, loss: 20 })).toBe(0); expect(f('coaster', 'top', { first: 30, second: 20, loss: 0 })).toBeCloseTo(Math.sqrt(2 * 9.8 * 10), 9);
    // Gears: the same number of teeth pass on both, so speed × turning effect is unchanged.
    const w = { driver: 20, driven: 40, rpm: 30 }; expect(f('gears', null, w)).toBe(15); expect(f('gears', null, w) * f('gears', 'effect', w)).toBe(30);
    expect(f('timing', null, { swings: 1, error: 0.1 })).toBeCloseTo(6.25, 9); expect(f('timing', null, { swings: 10, error: 0.1 })).toBeCloseTo(0.625, 9);
    // Heat: Q = mcΔT, Q = mL at a steady 0 °C, ΔL = αLΔT, and energy lost by the hot water = energy gained by the cold.
    const h = { c: 4200, mass: 1, power: 500 }; expect(1 * 4200 * f('heating', null, h)).toBeCloseTo(f('heating', 'energy', h), 6); expect(f('heating', null, { ...h, c: 900 })).toBeCloseTo(66.67, 2);
    expect(f('melting', null, { mass: 0.5, power: 500 })).toBeCloseTo(334, 9); expect([500, 1000].map(power => f('melting', 'temp', { mass: 0.5, power }))).toEqual([0, 0]);
    expect(f('expansion', null, { alpha: 12, length: 25, rise: 30 })).toBeCloseTo(9, 9);
    const x = { m1: 3, t1: 80, m2: 1, t2: 20 }, T = f('mixing', null, x); expect(T).toBe(65); expect(4200 * 3 * (80 - T)).toBeCloseTo(f('mixing', 'lost', x), 6); expect(4200 * 1 * (T - 20)).toBeCloseTo(f('mixing', 'lost', x), 6);
  });
  it('momentum: a stopped ball, collisions and recoil (X5, X6)', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p);
    // The force times the time is the momentum taken away, whatever the time; the ball stops over v × t ÷ 2.
    for (const time of [10, 40, 200]) { const p = { mass: 0.15, speed: 20, time }; expect(f('impulse', null, p) * time / 1000).toBeCloseTo(f('impulse', 'change', p), 9); expect(f('impulse', 'give', p)).toBeCloseTo(20 * time / 1000 / 2 * 100, 9); }
    // Total momentum is kept at every bounce; sticking gives one velocity; a full bounce keeps the kinetic energy and swaps equal masses' velocities.
    for (const bounce of [0, 25, 50, 75, 100]) for (const [m1, u1, m2, u2] of [[1, 3, 1, 0], [2, 4, 0.5, -3], [0.5, 1, 3, -2], [3, 2, 1, 1.5]]) {
      const p = { m1, u1, m2, u2, bounce }, v1 = f('collide', 'v1', p), v2 = f('collide', null, p);
      expect(f('collide', 'total', p)).toBeCloseTo(m1 * u1 + m2 * u2, 9); expect(v2 - v1).toBeCloseTo(bounce / 100 * (u1 - u2), 9); expect(f('collide', 'lost', p)).toBeGreaterThanOrEqual(-1e-9);
      if (bounce === 100) expect(f('collide', 'lost', p)).toBeCloseTo(0, 9);
    }
    expect(f('collide', null, { m1: 1, u1: 3, m2: 1, u2: 0, bounce: 0 })).toBe(1.5); expect(f('collide', null, { m1: 1, u1: 3, m2: 3, u2: 0, bounce: 0 })).toBe(0.75);
    expect([f('collide', 'v1', { m1: 1, u1: 1, m2: 1, u2: 2, bounce: 50 }), f('collide', null, { m1: 1, u1: 1, m2: 1, u2: 2, bounce: 50 })]).toEqual([1, 2]);   // they never meet
    const r = { ball: 4, speed: 5, skater: 50 }; expect(f('recoil', null, r)).toBeCloseTo(0.4, 9); expect(f('recoil', 'ball', r)).toBeCloseTo(50 * f('recoil', null, r), 9);
  });
  it('fluids: pressure in a liquid, a press, a barometer and a block on a balance (X2 to X4)', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p);
    expect(f('pressure', null, { depth: 4, liquid: 1000, width: 3 })).toBeCloseTo(39.2, 9);
    for (const width of [1, 6]) expect(f('pressure', null, { depth: 5, liquid: 1200, width })).toBeCloseTo(58.8, 9);   // the width makes no difference
    expect(f('pressure', 'window', { depth: 4, liquid: 1000, width: 3 })).toBeCloseTo(19.6, 9);
    const q = { push: 50, small: 5, large: 100 }; expect(f('press', null, q)).toBe(1000); expect(f('press', null, q) * f('press', 'rise', q)).toBeCloseTo(50 * 20, 9);   // more force, less distance
    const at = (height, sea = 1013) => ({ height, sea, tube: 8 });
    expect(f('barometer', null, at(0))).toBeCloseTo(76, 1); expect(f('barometer', 'air', at(5.5)) / 1013).toBeCloseTo(0.5, 2); expect(f('barometer', 'air', at(8.85))).toBeCloseTo(314, -1);
    expect(f('barometer', null, { ...at(3), tube: 20 })).toBe(f('barometer', null, at(3)));
    // The upthrust is the weight of the liquid pushed aside; it stops growing once the block is under, and a block that floats weighs nothing on the balance.
    const d = (depth, rho = 2.7, fluid = 1) => ({ depth, rho, fluid });
    expect(f('dip', null, d(0))).toBeCloseTo(13.23, 9); expect(f('dip', 'up', d(5))).toBeCloseTo(2.45, 9); expect(f('dip', null, d(10))).toBeCloseTo(8.33, 9); expect(f('dip', null, d(20))).toBe(f('dip', null, d(10)));
    expect(f('dip', 'aside', d(10, 2.7, 1.3))).toBeCloseTo(500, 9); expect(f('dip', null, d(20, 0.6))).toBeCloseTo(0, 9); expect(f('dip', 'up', d(20, 0.6))).toBeCloseTo(4.9 * 0.6, 9);
  });
  it('heat: a gas, water near freezing, drying, conduction, convection, cans and the Earth (X7, X9 to X12)', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p);
    // A gas: pressure × volume stays the same at one temperature; the pressure is proportional to the kelvin temperature.
    const g = { volume: 60, temp: 27, amount: 1 }; expect(f('piston', null, g)).toBeCloseTo(100, 9); expect(f('piston', null, { ...g, volume: 30 })).toBeCloseTo(200, 9);
    for (const volume of [15, 35, 60]) expect(f('piston', 'pv', { ...g, volume })).toBeCloseTo(6000, 9); expect(f('piston', null, { ...g, temp: 327 })).toBeCloseTo(200, 9);
    // Water is smallest at 4 °C, and just as much bigger one degree below as one degree above.
    const c = { temp: 4, flask: 500, bore: 3 }; expect(f('coldwater', null, c)).toBe(0); expect(f('coldwater', null, { ...c, temp: 0 })).toBeCloseTo(f('coldwater', null, { ...c, temp: 8 }), 9); expect(f('coldwater', 'extra', { ...c, temp: 0 })).toBeCloseTo(56, 9);
    // Drying: half the area takes twice as long; wind, warmth and dry air all help; the cloth is colder than the air.
    const d = { wind: 0, temp: 25, humid: 50, area: 1 }, T = p => f('drying', null, { ...d, ...p }); expect(T({ area: 0.5 }) / T({})).toBeCloseTo(2, 9);
    for (const p of [{ wind: 4 }, { temp: 40 }, { humid: 20 }]) expect(T(p)).toBeLessThan(T({})); expect(T({ humid: 90 })).toBeGreaterThan(T({})); expect(f('drying', 'cloth', d)).toBeCloseTo(17.9, 0);
    // A rod: twice the length takes four times as long, eight times the conductivity an eighth of the time.
    const r = { k: 50, length: 20, hot: 100 }; expect(f('rod', null, { ...r, length: 40 }) / f('rod', null, r)).toBeCloseTo(4, 9); expect(f('rod', null, r) / f('rod', null, { ...r, k: 400 })).toBeCloseTo(8, 9);
    expect(f('convection', null, { power: 500, mass: 1, bottom: 0 })).toBe(0); expect(f('convection', null, { power: 500, mass: 1, bottom: 1 })).toBeCloseTo(14.29, 2);
    const can = emit => f('cans', null, { emit, start: 90, room: 20 }); expect(can(95)).toBeLessThan(can(50)); expect(can(50)).toBeLessThan(can(5)); expect(f('cans', null, { emit: 95, start: 20, room: 20 })).toBeCloseTo(20, 9);
    const e = trap => f('greenhouse', null, { trap, reflect: 30, sun: 100 }); expect(e(0)).toBeCloseTo(-18.5, 0); expect(e(78)).toBeCloseTo(15, 0); expect(e(84)).toBeCloseTo(18.7, 0);
  });
  it('the heat pictures and the heat predictions use the same numbers', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p);
    for (const p of [{ volume: 60, temp: 27, amount: 1 }, { volume: 15, temp: 327, amount: 2 }, { volume: 45, temp: -73, amount: 0.5 }]) expect(heat.gasP(p)).toBeCloseTo(f('piston', null, p), 6);
    for (const p of [{ temp: 0, flask: 1000, bore: 2 }, { temp: 12, flask: 250, bore: 5 }]) expect(heat.waterUp(p)).toBeCloseTo(f('coldwater', null, p), 6);
    for (const p of [{ wind: 0, temp: 10, humid: 90, area: 0.25 }, { wind: 6, temp: 40, humid: 20, area: 1 }]) { expect(heat.dryTime(p)).toBeCloseTo(f('drying', null, p), 6); expect(heat.wetTemp(p)).toBeCloseTo(f('drying', 'cloth', p), 6); }
    for (const p of [{ k: 20, length: 40, hot: 60 }, { k: 400, length: 10, hot: 200 }]) expect(heat.dropTime(p)).toBeCloseTo(f('rod', null, p), 6);
    for (const p of [{ power: 100, mass: 2, bottom: 1 }, { power: 500, mass: 1, bottom: 0 }]) { expect(heat.warmed(p, 120).low - 20).toBeCloseTo(f('convection', null, p), 6); }
    for (const p of [{ emit: 95, start: 95, room: 10 }, { emit: 5, start: 50, room: 35 }]) { expect(heat.canT(p, 20)).toBeCloseTo(f('cans', null, p), 4); expect(heat.glow(p)).toBeCloseTo(f('cans', 'ir', p), 6); }
    for (const p of [{ trap: 0, reflect: 60, sun: 80 }, { trap: 100, reflect: 10, sun: 120 }]) { const b = heat.balance(p); expect(b.T).toBeCloseTo(f('greenhouse', null, p), 2); expect(b.back).toBeCloseTo(f('greenhouse', 'back', p), 6); expect(b.pass + b.away).toBeCloseTo(b.inn - b.back, 6); }   // what comes in goes out
  });
  it('energy, grid and waves (X13 to X16)', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p), c = { lamp: 5, plant: 40, light: 10 };
    expect(f('sankey', null, c)).toBeCloseTo(10 / (0.4 * 0.92 * 0.05), 9); expect(f('sankey', null, { ...c, lamp: 40 })).toBeCloseTo(f('sankey', null, c) / 8, 9); expect(f('sankey', 'waste', c) + 10).toBeCloseTo(f('sankey', null, c), 9); expect(f('sankey', 'all', c)).toBeCloseTo(1.84, 9);
    // The grid: storage helps, more panels alone don't help at 8 pm, and every hour what comes in is what is needed.
    const g = { store: 0, solar: 20, wind: 3 }; expect(f('grid', null, { ...g, store: 40 })).toBeGreaterThan(f('grid', null, g) + 10); expect(f('grid', 'evening', { ...g, solar: 40 })).toBe(f('grid', 'evening', g)); expect(f('grid', null, { store: 0, solar: 0, wind: 0 })).toBeCloseTo(0, 9);
    for (const p of [g, { store: 60, solar: 40, wind: 5 }]) for (const r of phys.gridDay(p).rows) { expect(r.sun + r.wind + r.from + r.fuel - r.into - r.spare).toBeCloseTo(r.need, 9); expect(r.level).toBeLessThanOrEqual(p.store + 1e-9); expect(r.level).toBeGreaterThanOrEqual(-1e-9); }
    expect(f('slinky', null, { freq: 1, speed: 2 }) / f('slinky', null, { freq: 2, speed: 2 })).toBe(2);
    expect(f('spectrum', null, { lf: 8, dist: 150 })).toBe(500); expect(f('spectrum', null, { lf: 19, dist: 150 })).toBe(500); expect(f('spectrum', 'wave', { lf: 8 })).toBeCloseTo(3, 9); expect(phys.REGIONS[phys.regionOf(14.75)].name).toBe('visible light');
  });
  it('mirrors, lenses and the optics bench (X17, X18)', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p);
    for (const dist of [0.5, 1, 4]) expect(f('mirror', null, { dist, glass: 0.6, tall: 1.6 })).toBeCloseTo(1.2, 9); expect(f('mirror', null, { dist: 1, glass: 0.9, tall: 1.6 })).toBe(1.6);
    expect([180, 120, 90, 60, 30].map(angle => f('twomirrors', null, { angle, place: 25, parallel: 0 }))).toEqual([1, 2, 3, 5, 11]);
    const b = p => phys.benchImage({ thing: 1, object: 30, focal: 10, ...p }); expect(b({}).at).toBeCloseTo(15, 9); expect(b({}).size).toBeCloseTo(2, 9); expect(b({ object: 20 }).size).toBeCloseTo(4, 9); expect(b({ object: 6 })).toMatchObject({ real: false, size: 10 }); expect(b({ object: 10 }).none).toBe(true);
    expect(b({ thing: 2 }).size).toBeCloseTo(1, 9); expect(b({ thing: 2 }).at).toBeCloseTo(-7.5, 9); expect(b({ thing: 3 })).toMatchObject({ at: 30, size: 4, real: false }); expect(b({ thing: 4, object: 15 }).at).toBeCloseTo(30, 9); expect(b({ thing: 5 }).at).toBeCloseTo(2, 9);
    // The ray-diagram tool and the bench put the image in the same place.
    for (const [mirror, thing, d] of [['concave', 1, 30], ['concave', 1, 6], ['convex', 2, 25], ['plane', 3, 20]]) { const im = rayImage({ mirror, f: 10, object: { d, h: 4 } }), m = b({ thing, object: d }); expect(Math.abs(im.x)).toBeCloseTo(Math.abs(m.at), 9); expect(Math.abs(im.h)).toBeCloseTo(m.size, 9); expect(im.real).toBe(m.real); }
  });
  it('charge, circuits, wires and magnets (X19 to X22)', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p);
    for (const rubs of [0, 5, 20]) for (const plastic of [0, 1]) { expect(f('rubbing', null, { rubs, plastic })).toBe(0); expect(f('rubbing', 'rod', { rubs, plastic })).toBeCloseTo(-f('rubbing', 'cloth', { rubs, plastic }), 9); } expect(f('rubbing', 'rod', { rubs: 5, plastic: 1 })).toBeLessThan(0);
    expect(f('efield', null, { q1: 3, q2: 3, gap: 8, plates: 0 })).toBe(0); expect(f('efield', null, { q1: 3, q2: -3, gap: 12, plates: 0 })).toBeCloseTo(15, 9);
    const k = { cells: 4, part: 2, second: 0, meter: 1 }; expect(f('kit', null, k)).toBeCloseTo(0.5, 9); expect(f('kit', null, { ...k, meter: 2 })).toBe(f('kit', null, k)); expect(f('kit', null, { ...k, second: 2 })).toBeCloseTo(1, 9); expect(f('kit', null, { ...k, second: 1 })).toBeLessThan(0.5); expect(f('kit', 'volts', { ...k, second: 1 })).toBe(3);
    expect(f('kit', null, { ...k, part: 1 })).toBeCloseTo(0.6, 9); expect(f('kit', null, { ...k, part: 3, cells: -4 })).toBe(0); expect(f('kit', 'ohms', { ...k, part: 1, cells: 2 })).toBeCloseTo(10, 9); expect(f('kit', 'ohms', { ...k, cells: 2 })).toBeLessThan(f('kit', 'ohms', k));   // a hot filament resists more
    const w = { dia: 0.2, length: 1, metal: 3 }; expect(f('wire', null, w) / f('wire', null, { ...w, dia: 0.4 })).toBeCloseTo(4, 9); expect(f('wire', null, { ...w, length: 2 }) / f('wire', null, w)).toBeCloseTo(2, 9); expect(f('wire', null, { ...w, dia: 0.4 })).toBeCloseTo(8.75, 2);
    const e = { turns: 60, current: 2, core: 2 }; expect(f('electro', null, e)).toBe(6); expect(f('electro', null, { ...e, turns: 120 })).toBe(12); expect(f('electro', null, { ...e, current: -2 })).toBe(6); expect(f('electro', null, { ...e, current: 0 })).toBe(0); expect(f('electro', null, { ...e, current: 0, core: 3 })).toBe(4);
    expect(f('bfield', null, { strength: 3 }) / f('bfield', null, { strength: 1 })).toBeCloseTo(Math.cbrt(3), 9);
  });
  it('seasons, the Moon, planets, stars and galaxies (X23, X24)', () => {
    const f = (sim, id, p) => outputFor(sim, id).f(p), s = { tilt: 23.5, month: 6, lat: 28 };
    expect(f('seasons', null, s)).toBeCloseTo(13.78, 1); expect(f('seasons', null, { ...s, month: 12 })).toBeCloseTo(24 - f('seasons', null, s), 9); expect(f('seasons', null, { ...s, tilt: 0 })).toBeCloseTo(12, 9); expect(f('seasons', null, { ...s, lat: 68 })).toBe(24); expect(f('seasons', null, { ...s, lat: 0 })).toBeCloseTo(12, 9); expect(f('seasons', 'noon', s)).toBeCloseTo(85.5, 9);
    expect(f('moon', null, { day: 0 })).toBe(0); expect(f('moon', null, { day: 14.75 })).toBeCloseTo(100, 9); expect(phys.phaseOf(7.4)).toBe('first quarter'); expect(phys.phaseOf(29)).toBe('new Moon');
    expect(f('planets', null, { r: 1 })).toBe(29.8); expect(f('planets', 'year', { r: 5.2 })).toBeCloseTo(11.86, 2); for (const [, r] of phys.PLANETS) expect(2 * Math.PI * r * 1.496e8 / (phys.orbitYears(r) * 3.156e7) / phys.orbitSpeed(r)).toBeCloseTo(1, 2);
    expect(f('starlife', null, { mass: 1 })).toBe(10); expect(f('starlife', null, { mass: 10 })).toBeCloseTo(0.0316, 4); expect([1, 10, 30].map(phys.starEnd)).toEqual(['white dwarf', 'neutron star', 'black hole']);
    expect(f('redshift', null, { dist: 2000, hubble: 70 }) / f('redshift', null, { dist: 1000, hubble: 70 })).toBeCloseTo(2, 9); expect(f('redshift', 'line', { dist: 1000, hubble: 70 })).toBeCloseTo(702.9, 1); expect(f('redshift', 'age', { hubble: 70 })).toBeCloseTo(13.97, 2);
  });
  it('dark mode turns surfaces dark and ink light, and leaves strong colours and white words alone', () => {
    const light = c => Number(/,([\d.]+)%,[\d.]+\)$/.exec(c)[1]);
    expect(light(turn('#ffffff', 'area'))).toBeLessThan(15); expect(light(turn('#e6edff', 'area'))).toBeLessThan(25); expect(light(turn('#ffffff', 'text'))).toBeGreaterThan(95);
    expect(light(turn('#263c5f', 'text'))).toBeGreaterThan(80); expect(light(turn('#657d9c', 'text'))).toBeGreaterThan(70); expect(light(turn('#ed9660', 'line'))).toBeGreaterThan(55); expect(turn('!#123456', 'area')).toBe('#123456');
  });
  it('Newton\'s cannon agrees with following the ball step by step', () => {
    const top = v => {
      let x = 0, y = 6571, vx = v, vy = 0, r = 6571, far = 6571; const dt = 0.5, GM = 398600;
      for (let i = 0; i < 400000; i++) {
        const k = -GM / r ** 3; vx += k * x * dt / 2; vy += k * y * dt / 2; x += vx * dt; y += vy * dt; r = Math.hypot(x, y); const q = -GM / r ** 3; vx += q * x * dt / 2; vy += q * y * dt / 2;
        if (r < 6371) break; far = Math.max(far, r); if (x < 0 && y > 0) break;   // hit the ground, or came all the way round
      }
      return far - 6371;
    };
    const f = v => outputFor('cannon', null).f({ speed: v });
    for (const v of [4, 7, 8, 9, 10]) expect(Math.abs(f(v) - top(v)) / top(v), `v=${v}`).toBeLessThan(0.01);
    expect(f(11)).toBeGreaterThan(400000); expect(f(11.1)).toBe(Infinity);   // the escape speed from 200 km up is 11.01 km/s
  });
});
