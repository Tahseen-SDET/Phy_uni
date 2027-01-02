// What the live graph plots against time: one quantity that changes as each moving animation plays, worked out the same
// way as its drawing. f returns [value, run]; a new run (the animation starting again) breaks the line, and a null value
// means there is nothing to plot at that moment.
import { sapUp, strength, beat, wave } from '../app/engine/bio3.js';
import { isMould, sporesOf, warm, yeast, limitOf } from '../app/engine/bio4.js';
import { slippers } from '../app/engine/bio6.js';
import { runOff } from '../app/engine/bio7.js';
import { rateE } from '../app/engine/bio8.js';
import { sweat } from '../app/engine/bio9.js';
import { boxAt, boxOf, motorAt, liftAcc, liftTime, slopeOf, slideTime } from './scenes5.js';
import { unitsPlay, coasterRide, rideAt, heatCurve, meltAt, mixT } from './scenes7.js';

import { netAt, crash, crashAt, kickback, throwAt } from './scenes8.js';
import { liquidP, sinkAt, pumpAt, airAt, column, climbAt, dipped, lowerAt } from './scenes9.js';
import { chain, lightTime, imagesOf, rubbed, kitOf, wireR, declination, litPart } from '../app/engine/phys7.js';
import { hourAt, gridNow } from './scenes11.js';
import { rubAt, compassNow } from './scenes13.js';
import { moonAt, planetAt, lifeAt, flyAt } from './scenes14.js';
import { play } from './scenes9.js';
import { grownAt, flownAt } from './scenes16.js';
import { wickAt, pouredAt, workedAt } from './scenes17.js';
import { jumpAt } from './scenes18.js';
import { jumpOf, levelE } from '../app/engine/chem3.js';
import { cellCurrent, swap, tryTime, wireI } from '../app/engine/chem4.js';
import { gone, swaps, rise, START_T } from '../app/engine/chem5.js';
import { cupAt } from './scenes20.js';
import { fizzRate, tooWild, flies, driven, kelvinOf } from '../app/engine/chem6.js';
import { byBee, change, waterWay } from '../app/engine/bio1.js';
import { so2Out, uvIndex, gasIn } from '../app/engine/chem7.js';
import { farthest, apart } from '../app/engine/chem2.js';
import { crystals as crystalsOf } from '../app/engine/chem.js';
import { gasP, squeezeAt, waterUp, coolAt, dryAt, rodT, rodAt, dropTime, boilAt, warmed, canT, canAt, groundT, settleAt } from './scenes10.js';
import { sunkAt } from './scenes15.js';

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
  sankey: { name: 'Fuel energy used so far', unit: 'J', f: (p, t) => { const [u, n] = loop(t, 6); return [chain(p).fuel * u, n]; } },   // light for the asked-for joules every second
  grid: { name: 'Power from fuel', unit: 'GW', f: (p, t) => { const s = hourAt(t || 0.001); return [gridNow(p, s.h).fuel, s.run]; } },
  slinky: { name: 'Displacement of the red coil', unit: 'cm', f: (p, t) => [p.amp * Math.sin(2 * PI * (2.25 * p.freq / p.speed - p.freq * t * 0.25)), 0] },
  spectrum: { name: 'Distance the waves have gone', unit: 'million km', f: (p, t) => { const s = play(t || 0.001, 5, 2); return [p.dist * s.q, s.run]; } },
  mirror: { name: 'Part of its way that the light has gone', unit: '%', f: (p, t) => [100 * ((t * 0.35) % 1), Math.floor(t * 0.35)] },
  twomirrors: { name: 'Images drawn so far', unit: '', f: (p, t) => { const m = imagesOf(p).length, s = play(t || 0.001, 0.6 * Math.max(4, m), 3); return [Math.floor(s.q * m + 1e-6), s.run]; } },
  bench: { name: 'Part of its way that the light has gone', unit: '%', f: (p, t) => [100 * ((t * 0.3) % 1), Math.floor(t * 0.3)] },
  rubbing: { name: 'Charge on the rod', unit: 'nC', f: (p, t) => { const s = rubAt(p, t || 0.001); return [rubbed({ ...p, rubs: p.rubs * s.q }), s.run]; } },
  efield: { name: 'Part of its way that the small charge has gone', unit: '%', f: (p, t) => [100 * ((t * 0.22) % 1), Math.floor(t * 0.22)] },
  kit: { name: 'Charge that has passed the ammeter', unit: 'C', f: (p, t) => { const [u, n] = loop(t, 10); return [kitOf(p).meter * u, n]; } },
  wire: { name: 'Charge that has passed through the wire', unit: 'C', f: (p, t) => { const [u, n] = loop(t, 10); return [3 / wireR(p) * u, n]; } },
  electro: { name: 'Charge that has passed through the coil', unit: 'C', f: (p, t) => { const [u, n] = loop(t, 10); return [(p.turns ? p.current : 0) * u, n]; } },
  bfield: { name: 'Strength of the field at the compass', unit: 'relative', f: (p, t) => [compassNow(p, t), 0] },
  seasons: { name: 'Height of the Sun in the sky', unit: '°', f: (p, t) => { const d = declination(p) * PI / 180, l = p.lat * PI / 180; return [Math.asin(Math.sin(l) * Math.sin(d) + Math.cos(l) * Math.cos(d) * Math.cos(PI * t * 0.5)) * 180 / PI, 0]; } },
  moon: { name: 'Part of its face that is lit', unit: '%', f: (p, t) => { const m = moonAt(p, t || 0.001); return [litPart({ day: m.day }), m.run]; } },
  planets: { name: 'Distance from the Sun', unit: 'AU', f: (p, t) => [p.r * planetAt(p, t || 0.0001).r, 0] },
  starlife: { name: 'Part of the star’s life that is over', unit: '%', f: (p, t) => { const s = lifeAt(t || 0.001); return [100 * s.q, s.run]; } },
  redshift: { name: 'Distance of the galaxy', unit: 'million ly', f: (p, t) => { const s = flyAt(t || 0.001); return [p.dist * (0.55 + 0.45 * s.q), s.run]; } },
  solution: { name: 'Part of the way down that the pieces have sunk', unit: '%', f: (p, t) => { const s = sunkAt(p, t || 0.001); return [100 * s.q, s.run]; } },
  crystals: { name: 'Crystals grown so far', unit: 'g', f: (p, t) => { const s = grownAt(t || 0.001); return [crystalsOf(p) * s.q, s.run]; } },
  foil: { name: 'Angle turned so far', unit: '°', f: (p, t) => { const s = flownAt(p, t || 0.001); return [Math.abs(s.at[3]), s.run]; } },
  paper: { name: 'Distance of the fastest colour', unit: 'cm', f: (p, t) => { const s = wickAt(t || 0.001); return [farthest(p) * s.q, s.run]; } },
  still: { name: 'Drops that have fallen', unit: 'drops', f: (p, t) => [Math.floor(t * 0.9), 0], jumps: true },
  column: { name: 'Solvent poured so far', unit: 'mL', f: (p, t) => { const s = pouredAt(t || 0.001); return [p.poured * s.q, s.run]; } },
  separate: { name: 'Part separated so far', unit: '%', f: (p, t) => { const s = workedAt(t || 0.001); return [apart({ ...p, time: p.time * s.q }), s.run]; } },
  tube: { name: 'Flights of one particle', unit: 'flights', f: (p, t) => [Math.floor(t * 0.45), 0], jumps: true },
  atom: { name: 'Angle that the first shell has turned', unit: '°', f: (p, t) => [22 * t % 360, Math.floor(22 * t / 360)] },
  shells: { name: 'Angle that the first shell has turned', unit: '°', f: (p, t) => [14 * t % 360, Math.floor(14 * t / 360)] },
  jumps: { name: 'Energy of the electron', unit: 'eV', f: (p, t) => { const s = jumpAt(t || 0.001), j = jumpOf(p), up = s.q >= 0.65; return [levelE(p.take === (up ? 1 : 0) ? j.high : j.low), s.run]; }, jumps: true },
  vessel: { name: 'Bubbles that have risen', unit: 'bubbles', f: (p, t) => [Math.floor(t * 0.5 * 16), 0], jumps: true },
  saltcell: { name: 'Trips of one charge round the circuit', unit: 'trips', f: (p, t) => [t * (cellCurrent(p) ? 0.05 + Math.min(1, cellCurrent(p) / 200) * 0.25 : 0), 0] },
  metal: { name: 'Charge that has passed', unit: 'C', f: (p, t) => [wireI(p) * t, 0] },
  spread: { name: 'Way that one particle has flown, with all its bends', unit: 'km', f: (p, t) => [flies(p) * t / 1000, 0] },
  hydrate: { name: 'Puffs of steam that have risen', unit: '', f: (p, t) => [driven(p) > 0 && driven(p) < 1 ? Math.floor(t * 0.35 * 7) : 0, 0], jumps: true },
  soap: { name: 'Drops of soap that have fallen', unit: '', f: (p, t) => [p.drops ? Math.floor(t * 0.7) : 0, 0], jumps: true },
  works: { name: 'Water that has flowed through', unit: 'L', f: (p, t) => [t, 0] },
  giants: { name: 'Angle turned so far', unit: '°', f: (p, t) => [6 * t % 360, Math.floor(6 * t / 360)] },
  cell: { name: 'How far a vesicle has come on its way to the membrane', unit: '%', f: (p, t) => [100 * ((t * 0.05 * p.energy / 100) % 1), 0], jumps: true },
  osmosis: { name: 'Drawn drops of water that have gone in, less those that have gone out', unit: '', f: (p, t) => [p.boiled ? 0 : Math.round(t * 0.28 * 14 * waterWay(p) * Math.min(0.86, Math.abs(change(p)) / 25)), 0], jumps: true },
  carbon: { name: 'Legs of its journey that the carbon atom has finished', unit: '', f: (p, t) => [Math.floor(t * 0.22), 0], jumps: true },
  hillrain: { name: 'Way that one drop on the slope has gone', unit: 'm', f: (p, t) => [runOff(p) > 2 ? t * 0.3 * 100 : 0, 0] },
  skin: { name: 'Drops of sweat that have dried', unit: '', f: (p, t) => [sweat(p) ? Math.floor(t * 0.25 * Math.min(9, Math.ceil(sweat(p) / 110))) : 0, 0], jumps: true },
  outbreak: { name: 'Coughs of one child', unit: '', f: (p, t) => [Math.floor(t * 0.5), 0], jumps: true },
  antibody: { name: 'Drift of a germ', unit: '', f: (p, t) => [6 * Math.sin(t), 5 * Math.cos(t * 1.3)] },
  resist: { name: 'Trembling of a bacterium', unit: '', f: (p, t) => [1.5 * Math.sin(t * 2), 1.5 * Math.cos(t * 1.7)] },
  breath: { name: 'Bits of sugar that have gone in', unit: '', f: (p, t) => [Math.floor(t * 0.12 * Math.round(p.sugar / 2)), 0], jumps: true },
  enzyme: { name: 'Pieces that one enzyme has cut', unit: '', f: (p, t) => [rateE(p) > 0.5 ? Math.floor(t * (0.06 + 0.0055 * rateE(p))) : 0, 0], jumps: true },
  villi: { name: 'Sway of one villus', unit: '', f: (p, t) => [Math.round(p.wall) > 1 ? 2 * Math.sin(t * 1.3) : 0, 0] },
  bite: { name: 'Squeezing of the gut', unit: '', f: (p, t) => [Math.sin(t * 1.5), 0] },
  foodtest: { name: 'Seconds until the colour shows', unit: 's', f: (p, t) => [Math.max(0, 2.5 - t), 0] },
  germinate: { name: 'Sway of the young plant', unit: '', f: (p, t) => [Math.sin(t * 0.9), 0] },
  sprout: { name: 'Swaying of one root tip', unit: 'mm', f: (p, t) => [3 * Math.sin(t * 1.1), 0] },
  ferment: { name: 'Way that one bubble has risen', unit: 'm', f: (p, t) => [Math.round(p.air) ? t * 0.32 : 0, 0] },
  genemove: { name: 'Turning of one bacterium', unit: '°', f: (p, t) => [20 * Math.sin(3 + t * 0.4), 0] },
  lake: { name: 'Way that one fish has swum', unit: 'm', f: (p, t) => [t * 0.2, 0] },
  pond: { name: 'Distance that one paramecium has swum', unit: 'mm', f: (p, t) => [slippers(p) >= 0.5 ? t : 0, 0] },
  baby: { name: 'Gentle sway in the water', unit: 'mm', f: (p, t) => [p.week > 9 ? 1.5 * Math.sin(t * 0.8) : 0, 0] },
  clones: { name: 'Drawn buds, or drawn spores, that have come loose', unit: '', f: (p, t) => [isMould(p) ? (sporesOf(p) ? Math.floor(t * 0.09 * 12) : 0) : warm(p.temp) && p.sugar && yeast(p) < 0.9 * limitOf(p) ? Math.floor(t * 0.12 * Math.max(1, Math.min(120, yeast(p)))) : 0, 0], jumps: true },
  stem: { name: 'Drops of water that have climbed up', unit: '', f: (p, t) => [sapUp(p) > 0 ? Math.floor(t * (0.05 + 0.25 * sapUp(p) / 400) * 8) : 0, 0], jumps: true },
  muscles: { name: 'Pull of the muscle', unit: '%', f: (p, t) => [Math.round(p.kind) === 0 ? strength(p) * (0.5 - 0.5 * Math.cos(t * 1.6)) : Math.round(p.kind) === 1 ? 60 * beat(t) : 25 * wave(t), 0] },
  lenses: { name: 'Drops of light that have reached the eye', unit: '', f: (p, t) => [Math.floor(t * 0.16 * 8), 0], jumps: true },
  divide: { name: 'Sway of a chromosome', unit: '', f: (p, t) => [1.6 * Math.sin(t * 1.7), 0] },
  pollen: { name: 'Flights of the bee, or puffs of wind', unit: '', f: (p, t) => [Math.floor(t * (byBee(p) ? 0.12 : 0.2)), 0], jumps: true },
  acidrain: { name: 'Drawn molecules of sulfur dioxide that have reached the cloud', unit: '', f: (p, t) => [so2Out(p) > 0 ? Math.floor(t * 0.1 * Math.round(Math.min(20, 2 + so2Out(p) / 55))) : 0, 0], jumps: true },
  ozone: { name: 'Drawn flashes of ultraviolet that have reached the ground', unit: '', f: (p, t) => [Math.floor(t * 0.6 * Math.min(14, Math.round(uvIndex(p)))), 0], jumps: true },
  gastest: { name: 'Bubbles that have gone through the liquid', unit: '', f: (p, t) => [p.tests > 3.5 && gasIn(p)[2][Math.round(p.tests) - 1] ? Math.floor(t * 0.7 * 6) : 0, 0], jumps: true },
  flames: { name: 'Height of the flame', unit: 'cm', f: (p, t) => [12.8 * (1 + 0.05 * Math.sin(t * 9 + 105)), 0] },
  gaslaw: { name: 'Way that one particle has flown, with all its bends', unit: 'km', f: (p, t) => [0.468 * Math.sqrt(kelvinOf(p) / 300) * t, 0] },   // air: 468 m/s at 300 K
  bosch: { name: 'Molecules that have reached the works', unit: '', f: (p, t) => [Math.floor(t * 0.2 * 5), 0], jumps: true },
  fizz: { name: 'Bubbles that have come up', unit: '', f: (p, t) => [tooWild(p) || !fizzRate(p) ? 0 : Math.floor(t * 0.55 * Math.max(2, 4 + 26 * Math.sqrt(fizzRate(p) / 8))), 0], jumps: true },
  redox: { name: 'Electrons that have crossed', unit: '', f: (p, t) => [swaps(p) && gone(p) < 0.97 ? Math.floor(t * 0.45 * 4) : 0, 0], jumps: true },
  tablet: { name: 'Time on the stopwatch', unit: 's', f: (p, t) => { const u = t / 9, r = Math.floor(u); return [Math.min(1, (u - r) * 1.25) * tryTime(p, Math.round(p.trial)), r]; } },
  transfer: { name: 'Electrons that have crossed', unit: '', f: (p, t) => { const r = Math.floor(t / 5); return [Math.max(0, Math.min(1, (t / 5 - r) * 2.2 - 0.3)) * swap(p).moved, r]; } },
  cupheat: { name: 'Temperature in the cup', unit: '°C', f: (p, t) => { const s = cupAt(t); return [START_T + rise(p) * s.q, s.run]; } },
  isotopes: { name: 'Ions that have reached the end', unit: 'ions', f: (p, t) => [Math.floor(t * 0.22 * 14), 0], jumps: true },
  ripple: { name: 'Height of the water at the dipper', unit: 'relative', f: (p, t) => [Math.cos(0.5 * PI * p.freq * t), 0] }
};
// Pictures that don't change with time: slow motion and single steps would do nothing.
export const STILL = ['plate', 'sortkey', 'landward', 'thick', 'warmth', 'cycle', 'tubes', 'roottip', 'arm', 'zoom', 'scope', 'twodots', 'shadow', 'magnet', 'refraction', 'lens', 'charge', 'relativity', 'chaos', 'gravity', 'sign', 'formula', 'instruments', 'lamps', 'ratio', 'share', 'octet', 'fmass', 'balancer', 'partners', 'ptable', 'family'];
