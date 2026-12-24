// What the live graph plots against time: one quantity that changes as each moving animation plays, worked out the same
// way as its drawing. f returns [value, run]; a new run (the animation starting again) breaks the line, and a null value
// means there is nothing to plot at that moment.
import { boxAt, boxOf, motorAt, liftAcc, liftTime, slopeOf, slideTime } from './scenes5.js';
import { unitsPlay, coasterRide, rideAt, heatCurve, meltAt, mixT } from './scenes7.js';

import { netAt, crash, crashAt, kickback, throwAt } from './scenes8.js';
import { liquidP, sinkAt, pumpAt, airAt, column, climbAt, dipped, lowerAt } from './scenes9.js';
import { gasP, squeezeAt, waterUp, coolAt, dryAt, rodT, rodAt, dropTime, boilAt, warmed, canT, canAt, groundT, settleAt } from './scenes10.js';

const loop = (t, T) => [t % T, Math.floor(t / T)];
const PI = Math.PI;
export const TRACES = {
  motion: { name: 'Speed of the cart', unit: 'm/s', f: (p, t) => { const [u, n] = loop(t, 5.5); return [Math.max(0, p.push - p.friction) / p.mass * Math.min(4, u), n]; } },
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
  units: { name: 'Distance the car has gone', unit: 'm', f: (p, t) => { const k = unitsPlay(p), T = p.dist / (p.kmh / 3.6), [u, n] = loop(t * k, T + 1.2 * k); return [Math.min(p.dist, p.kmh / 3.6 * u), n]; } },
  readings: { name: 'Readings taken', unit: '', f: (p, t) => { const [u, n] = loop(t, 14); return [Math.min(6, Math.floor(u / 1.5) + 1), n]; }, jumps: true },
  coaster: { name: 'Height of the car', unit: 'm', f: (p, t) => [rideAt(p, t || 0.001).y, Math.floor(t * 0.9 / (coasterRide(p).T + 1.6))] },
  gears: { name: 'Turns made by the driven gear', unit: '', f: (p, t) => [t / 120 * p.rpm * p.driver / p.driven, 0] },
  timing: { name: 'Swing of the pendulum', unit: 'relative', f: (p, t) => [Math.cos(2 * PI * t / 1.6), 0] },
  heating: { name: 'Temperature', unit: '°C', f: (p, t) => { const [u, n] = loop(t * 15, 150); return [20 + p.power / (p.mass * p.c) * Math.min(120, u), n]; } },
  melting: { name: 'Temperature', unit: '°C', f: (p, t) => [heatCurve(p, meltAt(p, t || 0.001)), Math.floor(t / 16 / 1.12)] },
  expansion: { name: 'Extra length of the rail', unit: 'mm', f: (p, t) => { const [u, n] = loop(t, 7), q = Math.max(0, Math.min(1, u / 3.2)); return [p.alpha * p.length * p.rise / 1000 * q * q * (3 - 2 * q), n]; } },
  mixing: { name: 'Temperature of the hot water', unit: '°C', f: (p, t) => { const [u, n] = loop(t, 9), T = mixT(p); return [T + (p.t1 - T) * Math.exp(-Math.max(0, u - 1.4) / 1.4), n]; } },
  impulse: { name: 'Speed of the ball', unit: 'm/s', f: (p, t) => { const s = netAt(p, t); return [s.v, s.run]; } },
  collide: { name: 'Velocity of trolley 2', unit: 'm/s', f: (p, t) => { const c = crash(p), s = crashAt(p, t); return [s.after ? c.v2 : p.u2, s.run]; }, jumps: true },
  recoil: { name: 'Speed of the skater', unit: 'm/s', f: (p, t) => { const s = throwAt(t); return [s.thrown ? kickback(p) : 0, s.run]; }, jumps: true },
  pressure: { name: 'Pressure at the gauge', unit: 'kPa', f: (p, t) => { const s = sinkAt(t || 0.001); return [liquidP(p) * s.q, s.run]; } },
  press: { name: 'Distance the small piston has moved', unit: 'cm', f: (p, t) => { const s = pumpAt(t || 0.001); return [20 * s.q, s.run]; } },
  barometer: { name: 'Height of the mercury column', unit: 'cm', f: (p, t) => { const s = climbAt(t || 0.001); return [column(airAt(p.sea, p.height * s.q)), s.run]; } },
  dip: { name: 'Reading of the balance', unit: 'N', f: (p, t) => { const s = lowerAt(t || 0.001); return [dipped({ ...p, depth: p.depth * s.q }).read, s.run]; } },
  piston: { name: 'Pressure of the gas', unit: 'kPa', f: (p, t) => { const s = squeezeAt(t || 0.001); return [gasP({ ...p, volume: 60 + (p.volume - 60) * s.q }), s.run]; } },
  coldwater: { name: 'Level of the water above its lowest', unit: 'mm', f: (p, t) => { const s = coolAt(t || 0.001); return [waterUp({ ...p, temp: 12 + (p.temp - 12) * s.q }), s.run]; } },
  drying: { name: 'Water left in the cloth', unit: 'g', f: (p, t) => { const s = dryAt(t || 0.001); return [200 * (1 - s.q), s.run]; } },
  rod: { name: 'Temperature of the far end of the rod', unit: '°C', f: (p, t) => { const s = rodAt(t || 0.001); return [rodT(p, 1, s.q * 1.06 * dropTime(p)), s.run]; } },
  convection: { name: 'Temperature near the bottom', unit: '°C', f: (p, t) => [warmed(p, boilAt(t || 0.001)).low, Math.floor(t / 12)] },
  greenhouse: { name: 'Average temperature at the ground', unit: '°C', f: (p, t) => [groundT(p, t || 0.001), settleAt(t || 0.001).run] },
  cans: { name: 'Temperature of the water', unit: '°C', f: (p, t) => { const s = canAt(t || 0.001); return [canT(p, 20 * s.q), s.run]; } },
  ripple: { name: 'Height of the water at the dipper', unit: 'relative', f: (p, t) => [Math.cos(0.5 * PI * p.freq * t), 0] }
};
// Pictures that don't change with time: slow motion and single steps would do nothing.
export const STILL = ['shadow', 'magnet', 'refraction', 'lens', 'charge', 'relativity', 'chaos', 'gravity', 'sign'];
