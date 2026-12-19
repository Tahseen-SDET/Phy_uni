import { describe, it, expect } from 'vitest';
import { checkFbd, check } from '../src/app/engine/checkers.js';

// A box pushed along a level floor, speeding up.
const P = {
  type: 'fbd',
  forces: [{ id: 'weight', label: 'Weight', dir: 'down', size: 3 }, { id: 'normal', label: 'Normal force', dir: 'up', size: 3 },
           { id: 'push', label: 'Push', dir: 'right', size: 4 }, { id: 'friction', label: 'Friction', dir: 'left', size: 2 }],
  distractors: [{ id: 'motion', label: 'Force of motion', why: 'There is no “force of motion”: a moving object needs no force to keep moving.', misconception: 'force-of-motion' }],
  sizes: [['normal', '=', 'weight'], ['push', '>', 'friction']]
};
const right = { weight: { dir: 'down', size: 3 }, normal: { dir: 'up', size: 3 }, push: { dir: 'right', size: 4 }, friction: { dir: 'left', size: 2 } };

describe('free-body diagrams', () => {
  it('accepts the right forces, directions and sizes', () => {
    expect(checkFbd(P, right).correct).toBe(true);
    expect(check(P, right).correct).toBe(true);
  });
  it('asks for an answer first', () => expect(checkFbd(P, {}).status).toBe('format'));
  it('explains a force that does not act, and records the misconception', () => {
    const r = checkFbd(P, { ...right, motion: { dir: 'right', size: 2 } });
    expect([r.correct, r.misconception]).toEqual([false, 'force-of-motion']);
    expect(r.feedback).toMatch(/no “force of motion”/);
  });
  it('says how many forces are missing without naming them', () => {
    const { friction, ...three } = right;
    expect(checkFbd(P, three).feedback).toMatch(/One force is missing/);
  });
  it('points to a force drawn the wrong way', () => expect(checkFbd(P, { ...right, friction: { dir: 'right', size: 2 } }).feedback).toMatch(/friction points/));
  it('checks how the sizes compare', () => {
    expect(checkFbd(P, { ...right, normal: { dir: 'up', size: 4 } }).correct).toBe(false);
    expect(checkFbd(P, { ...right, push: { dir: 'right', size: 2 } }).correct).toBe(false);
    expect(checkFbd(P, { ...right, push: { dir: 'right', size: 5 }, friction: { dir: 'left', size: 1 } }).correct).toBe(true);
  });
});
