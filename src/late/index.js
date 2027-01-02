// The second part of the app: the later animations, and the experiment tools and descriptions every animation has. On
// the hosted site it is its own file, fetched just after start-up or when an animation is first needed (main.js,
// ensureLate), so it doesn't count towards the start-up budget. In the single file it follows the app.
import './dark.js';
import { graphs } from './graphs.js';
import * as five from './scenes5.js';
import * as six from './scenes6.js';
import * as seven from './scenes7.js';
import { impulse, collide, recoil } from './scenes8.js';
import { pressure, press, barometer, dip } from './scenes9.js';
import { piston, coldwater, drying, rod, convection, greenhouse, cans } from './scenes10.js';
import { sankey, grid, slinky, spectrum } from './scenes11.js';
import { mirror, twomirrors, bench } from './scenes12.js';
import { rubbing, efield, kit, wire, electro, bfield } from './scenes13.js';
import { seasons, moon, planets, starlife, redshift } from './scenes14.js';
import { solution } from './scenes15.js';
import { crystals, foil, formula } from './scenes16.js';
import { instruments, paper, still, column, separate } from './scenes17.js';
import { tube, atom, shells, jumps, lamps, isotopes } from './scenes18.js';
import { vessel, ratio, share, octet, saltcell, transfer, fmass, metal, tablet } from './scenes19.js';
import { balancer, partners, cupheat, ptable, family, redox } from './scenes20.js';
import { spread, hydrate, soap, works, giants, fizz, bosch, gaslaw } from './scenes21.js';
import { acidrain, ozone, gastest, flames } from './scenes22.js';
import { cell, osmosis, pollen } from './scenes23.js';
import { zoom, scope, lenses, divide, twodots } from './scenes24.js';
import { roottip, stem, muscles, arm } from './scenes25.js';
import { clones, tubes } from './scenes26.js';
import { carbon, hillrain, lake } from './scenes29.js';
import { ferment, genemove, sprout } from './scenes30.js';
import { germinate, breath, foodtest, plate } from './scenes31.js';
import { bite, enzyme, villi } from './scenes32.js';
import { skin, outbreak, antibody, resist } from './scenes33.js';
import { sortkey, pond, landward, thick, warmth } from './scenes28.js';
import { cycle, baby } from './scenes27.js';
import { mountTools, simFrame } from './tools.js';
import { SAY } from './describe.js';
import { TRACES } from './traces.js';
import { EQUATIONS } from './eqdata.js';
import { MODELS, OUTPUTS } from '../app/engine/predict.js';
import * as sensors from './sensors.js';

const { slope, string, lift, pushbox, motor, gravity, cannon, sign, ripple } = five;
const { shadow, pendulum, vectors, motion, fall, energy, spring, lever, pulley, moments, sound, echo, sun, orbit, projectile, buoyancy, fluid, lens, charge, circuit, heat } = six;
const { units, readings, coaster, gears, timing, heating, melting, expansion, mixing } = seven;
const scenes = { skin, outbreak, antibody, resist, germinate, breath, foodtest, plate, bite, enzyme, villi, ferment, genemove, sprout, carbon, hillrain, lake, sortkey, pond, landward, thick, warmth, cycle, baby, clones, tubes, roottip, stem, muscles, arm, cell, osmosis, pollen, zoom, scope, lenses, divide, twodots, graphs, slope, string, lift, pushbox, motor, gravity, cannon, sign, ripple, shadow, pendulum, vectors, motion, fall, energy, spring, lever, pulley, moments, sound, echo, sun, orbit, projectile, buoyancy, fluid, lens, charge, circuit, heat, units, readings, coaster, gears, timing, heating, melting, expansion, mixing, impulse, collide, recoil, pressure, press, barometer, dip, piston, coldwater, drying, rod, convection, greenhouse, cans, sankey, grid, slinky, spectrum, mirror, twomirrors, bench, rubbing, efield, kit, wire, electro, bfield, seasons, moon, planets, starlife, redshift, solution, crystals, foil, formula, instruments, paper, still, column, separate, tube, atom, shells, jumps, lamps, isotopes, vessel, ratio, share, octet, saltcell, transfer, fmass, metal, tablet, balancer, partners, cupheat, ptable, family, redox, spread, hydrate, soap, works, giants, fizz, bosch, gaslaw, acidrain, ozone, gastest, flames };
window.PU_SCENES = scenes;
if (window.PU) { Object.assign(PU.predict.MODELS, MODELS); Object.assign(PU.predict.OUTPUTS, OUTPUTS); Object.assign(PU, { mountTools, simFrame, simSay: SAY, simTraces: TRACES, equations: EQUATIONS, sensors }); if (PU.lateReady) PU.lateReady(); }
