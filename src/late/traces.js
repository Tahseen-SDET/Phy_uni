// What the live graph plots against time: one quantity that changes as each moving animation plays, worked out the same
// way as its drawing. f returns [value, run]; a new run (the animation starting again) breaks the line, and a null value
// means there is nothing to plot at that moment.
import { boxAt, boxOf, motorAt, liftAcc, liftTime, slopeOf, slideTime } from './scenes5.js';

const loop = (t, T) => [t % T, Math.floor(t / T)];
const PI = Math.PI;
export const TRACES = {
  motion: { name: 'Speed of the cart', unit: 'm/s', f: (p, t) => { const a = Math.max(0, p.push - p.friction) / p.mass; return [a && t > Math.sqrt(66 / a) ? null : a * t, 0]; } },
  graphs: { name: 'Velocity of the cart', unit: 'm/s', f: (p, t) => { const [u, n] = loop(t, 5.8); return [p.u - p.obs + p.a * Math.min(4, u), n]; } },
  pendulum: { name: 'Distance of the bob from the middle', unit: 'm', f: (p, t) => [p.length * Math.sin(0.56 * Math.cos(t * Math.sqrt(p.gravity / p.length))), 0] },
  energy: { name: 'Height of the ball', unit: 'm', f: (p, t) => [p.height * Math.pow(1 - p.friction / 100, 3.2 * t / PI) * Math.cos(1.6 * t) ** 2, 0] },
  projectile: { name: 'Height of the ball', unit: 'm', f: (p, t) => { const vy = p.speed * Math.sin(p.angle * PI / 180), [u, n] = loop(t * 0.9, 2 * vy / p.gravity); return [vy * u - p.gravity * u * u / 2, n]; } },
  wave: { name: 'Height of the first marked point', unit: 'cm', f: (p, t) => [p.amp * Math.sin(2 * PI * p.freq / (p.speed * 160) * 30 - 0.5 * PI * p.freq * t), 0] },
  sound: { name: 'Air pressure beside the loudspeaker', unit: 'relative', f: (p, t) => [-p.amp * Math.cos(0.6 * PI * p.freq * t), 0] },
  orbit: { name: 'Position of the planet from side to side', unit: 'relative', f: (p, t) => [p.radius * Math.cos(0.7 * p.speed * t * Math.pow(p.radius, -1.5)), 0] },
  induction: { name: 'Induced voltage', unit: 'relative', f: (p, t) => [p.speed * p.field * Math.cos(0.9 * p.speed * t), 0] },
  fall: { name: 'Speed of the skydiver', unit: 'm/s', f: (p, t) => { const [u, n] = loop(t * 2, 24); if (p.place === 0) return [1.6 * Math.min(20, u), n]; const v = Math.sqrt(2 * p.mass * 9.8 / (1.2 * p.area)); return [v * Math.tanh(9.8 * Math.min(20, u) / v), n]; } },
  spring: { name: 'Extension of the spring', unit: 'cm', f: (p, t) => { const [u, n] = loop(t, 6.5), q = Math.max(0, Math.min(1, (u - 0.2) / 1.8)); return [100 * p.load / p.k * q * q * (3 - 2 * q), n]; } },
  slope: { name: 'Speed of the block', unit: 'm/s', f: (p, t) => { const a = slopeOf(p).acc; if (!a) return [0, 0]; const T = slideTime(a), [u, n] = loop(t, T + 1.4); return [u > T ? null : a * u, n]; } },
  string: { name: 'Position of the ball from side to side', unit: 'm', f: (p, t) => [p.string ? p.radius * Math.cos(p.speed / p.radius * t) : null, 0] },
  lift: { name: 'Reading on the scales', unit: 'N', f: (p, t) => [p.mass * (9.8 + liftAcc(p, liftTime(t))), Math.floor(t / 9)] },
  pushbox: { name: 'Kinetic energy of the box', unit: 'J', f: (p, t) => { const b = boxOf(p), q = b.moves ? boxAt(p, t) : 0; return [b.ke * q, 0]; }, jumps: true },
  motor: { name: 'Height of the load', unit: 'm', f: (p, t) => [p.height * motorAt(p, t), 0], jumps: true },
  ripple: { name: 'Height of the water at the dipper', unit: 'relative', f: (p, t) => [Math.cos(0.5 * PI * p.freq * t), 0] }
};
// Pictures that don't change with time: slow motion and single steps would do nothing.
export const STILL = ['shadow', 'magnet', 'refraction', 'lens', 'charge', 'relativity', 'chaos', 'gravity', 'sign'];
