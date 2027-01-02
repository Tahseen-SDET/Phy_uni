// Locked-in predictions for the 128 animations. Each model names the control the learner changes,
// the result it affects, and a physics function giving that result from the animation's controls.
// The canvas drawings stay as they are; these functions give the measured value the prediction is checked against.
// They are loaded after start-up, with src/late; predictcore.js holds what the page needs before that.

import { MODELS, OUTPUTS } from './predictcore.js';
import { percent, beam, canHold, dissolved, crystals, turned, closest, beyond, cameBack, charge } from './chem.js';
import { trueOf, reading, misread, farthest, patches, rfs, headT, purity, lastOut, gapOf, apart } from './chem2.js';
import { spotAt, raySpeed, massNumber, netCharge, zValency, zOuter, jumpNm, jumpE, seenLines, averageMass } from './chem3.js';
import { fillShells } from './shells.js';
import { around, balance, carbonShare, cellCurrent, fmassOf, made, meanTime, moved, roundCentre, wireI } from './chem4.js';
import { boilsAt, endT, heatOut, lostMg, meltsAt, newMg, outer, pieces, radius, rise, swapped, wrong } from './chem5.js';
import { apartAt, bondsOf, co2T, flies, foam, freeChlorine, gasCm3, gasMl, germsAt, hardness, hydrogenT, kelvinOf, leftG, pureH2, solidsAt, spreadCm, wasted, waterG } from './chem6.js';
import { across, cellCm, combos, dip, enlarged, field, inView, limitUm, midMm, newCells, perCell, power, seenMm, total } from './bio2.js';
import { babyLong, babyMass, lining, ovulation } from './bio5.js';
import { cells, lifeOut, mouldWide, seeds, tubeLength } from './bio4.js';
import { sweat, passes, sofar, ill, antibodies, daysSick, toughShare, alive } from './bio9.js';
import { dryMass, rootLong, energy, lactic, dropsC, amountOf, ironIn, ironShare, wayDone, rateE, takenUp, area } from './bio8.js';
import { ppm, highest, river, oxygen, algae, germs, sugarLeft, insulin, clonesOf, rootMean, sprouted } from './bio7.js';
import { needed, possible, bacteria, slippers, spreads, innermost, birdFood, lizardFood, lizard } from './bio6.js';
import { grown, leftOver, musclePull, shorter, strength, sugarDown, timesLoad, sapUp, widest } from './bio3.js';
import { change, finalG, inEr, inGolgi, inVesicles, leftCell, neededM, onStigma } from './bio1.js';
import { fitCount, gypsumT, layerMm, lineNm, rainPh, so2Out, uvIndex, yellowShare } from './chem7.js';
import { chain, gridDay, waveOf, lightTime, seen, imagesOf, benchImage, rubbed, electrons, midField, kitOf, wireR, clips, neutralAt, daylight, noonSun, litPart, orbitSpeed, orbitYears, starYears, runsAway, shifted, hubbleAge } from './phys7.js';
const sqrt = Math.sqrt, sin = Math.sin, cos = Math.cos, PI = Math.PI, rad = d => d * PI / 180;
// Two forces A and B at an angle: the size of their resultant.
const resultant = p => sqrt(p.a * p.a + p.b * p.b + 2 * p.a * p.b * cos(rad(p.angle)));
// Pendulum length in metres; the period matches the pill on the canvas.
const periodOf = p => 2 * PI * sqrt(p.length / p.gravity);
// Live motion graphs (Phase 5): a cart with starting velocity u and steady acceleration a, watched for 4 s.
const LIVE = 4;
const vEnd = p => p.u + p.a * LIVE;
const sEnd = p => p.u * LIVE + p.a * LIVE * LIVE / 2;
const turns = p => p.u * vEnd(p) < 0;   // the velocity changes sign, so the cart turns round (at u² ÷ 2a from the start)
const accel = p => Math.max(0, (p.push - Math.min(p.friction, p.push)) / p.mass);

const g = 9.8;
// The two trolleys' velocities after they collide; unchanged if they never meet.
const after = p => { if (p.u1 <= p.u2) return [p.u1, p.u2]; const M = p.m1 + p.m2, P = p.m1 * p.u1 + p.m2 * p.u2, d = p.bounce / 100 * (p.u1 - p.u2); return [(P - p.m2 * d) / M, (P + p.m1 * d) / M]; };
const down = p => p.mass * g * sin(rad(p.angle)), grip = p => p.grip * p.mass * g * cos(rad(p.angle));
// The air pressure (hPa) at a height in km, and the upthrust (N) on the 500 cm³ block; a block that floats stops where it floats.
const air = p => p.sea * Math.pow(1 - 0.0225577 * p.height, 5.25588);
const lift = p => 0.49 * p.fluid * Math.min(10, p.depth, p.rho < p.fluid ? 10 * p.rho / p.fluid : 10);
// Heat (X7, X9 to X12). A gas in a cylinder (kPa); water above its lowest level in a thin tube (mm); a wet cloth's temperature
// (Stull's wet-bulb formula) and the grams of water it loses in a minute; a can of hot water cooling (W, then °C after 20 min).
const gas = p => 100 * p.amount * 60 / p.volume * (p.temp + 273) / 300;
const swell = p => p.flask * 7e-3 * (p.temp - 4) ** 2;
const wet = p => p.temp * Math.atan(0.151977 * sqrt(p.humid + 8.313659)) + Math.atan(p.temp + p.humid) - Math.atan(p.humid - 1.676331) + 0.00391838 * Math.pow(p.humid, 1.5) * Math.atan(0.023101 * p.humid) - 4.686035;
const dries = p => (25 + 19 * p.wind) * p.area * 1006 / 2.45e6 * (p.temp - wet(p)) * 1000 / 60;
const ir = (p, T) => p.emit / 100 * 5.67e-8 * 0.03 * ((T + 273) ** 4 - (p.room + 273) ** 4);
const cooled = p => { let T = p.start; for (let i = 0; i < 120; i++) T -= (ir(p, T) + 0.15 * (T - p.room)) / 1260 * 10; return T; };
const lit = p => 340 * p.sun / 100 * (1 - p.reflect / 100) / (1 - p.trap / 200);   // W from each square metre of ground, in balance
// The top of an orbit that starts 200 km up, moving sideways at v km/s; no limit once it escapes.
const cannonTop = v => { const GM = 398600, R = 6371, r = R + 200, e = v * v / 2 - GM / r; return e >= 0 ? Infinity : Math.max(r, -GM / e - r) - R; };

Object.assign(MODELS, {
  // Chemistry (chem.js): a substance stirred into water, lit by a torch.
  solution: { control: 'solute', output: 'Concentration by mass', unit: '%', f: percent },
  crystals: { control: 'temp', output: 'Mass of the crystals', unit: 'g', f: crystals },
  foil: { control: 'miss', output: 'Angle by which it is turned', unit: '°', f: turned },
  formula: { control: 'nminus', output: 'Total charge', unit: '', f: charge },
  instruments: { control: 'eye', output: 'Reading', unit: '', f: reading },
  paper: { control: 'front', output: 'Distance that the fastest colour has come', unit: 'cm', f: farthest },
  still: { control: 'col', output: 'Purity of the liquid collected', unit: '%', f: purity },
  column: { control: 'acetone', output: 'Solvent needed to wash out all three colours', unit: 'mL', f: lastOut },
  separate: { control: 'time', output: 'Part that is separated', unit: '%', f: apart },
  tube: { control: 'volts', output: 'Height of the spot on the screen', unit: 'cm', f: spotAt },
  atom: { control: 'electrons', output: 'Mass number', unit: '', f: massNumber },
  shells: { control: 'z', output: 'Valency', unit: '', f: zValency },
  jumps: { control: 'high', output: 'Wavelength of the light', unit: 'nm', f: jumpNm },
  lamps: { control: 'slit', output: 'Lines that you can tell apart', unit: '', f: seenLines },
  isotopes: { control: 'share', output: 'Average atomic mass', unit: 'u', f: averageMass },
  vessel: { control: 'done', output: 'Reading of the balance', unit: 'g', f: balance },
  ratio: { control: 'b', output: 'Mass of the compound', unit: 'g', f: made },
  share: { control: 'pairs', output: 'Outer electrons round the atom', unit: '', f: around },
  octet: { control: 'bonds', output: 'Electrons round the middle atom', unit: '', f: roundCentre },
  saltcell: { control: 'state', output: 'Current', unit: 'mA', f: cellCurrent },
  transfer: { control: 'metal', output: 'Electrons that change hands', unit: '', f: moved },
  fmass: { control: 'o', output: 'Mass of the molecule', unit: 'u', f: fmassOf },
  metal: { control: 'temp', output: 'Current in the wire', unit: 'A', f: wireI },
  balancer: { control: 'a', output: 'Atoms too many or too few', unit: '', f: wrong },
  partners: { control: 'done', output: 'Separate pieces in the flask', unit: '', f: pieces },
  cupheat: { control: 'mass', output: 'Temperature at the end', unit: '°C', f: endT },
  ptable: { control: 'z', output: 'Radius of the atom', unit: 'pm', f: radius },
  family: { control: 'member', output: 'Melting point', unit: '°C', f: meltsAt },
  redox: { control: 'time', output: 'New metal on the strip', unit: 'mg', f: newMg },
  spread: { control: 'time', output: 'Distance that the gas has spread', unit: 'cm', f: spreadCm },
  hydrate: { control: 'time', output: 'Mass that is left', unit: 'g', f: leftG },
  soap: { control: 'drops', output: 'Height of the foam', unit: 'cm', f: foam },
  works: { control: 'stage', output: 'Dirt in the water', unit: 'mg/L', f: solidsAt },
  giants: { control: 'solid', output: 'Temperature at which it comes apart', unit: '°C', f: apartAt },
  fizz: { control: 'time', output: 'Hydrogen in the syringe', unit: 'mL', f: gasMl },
  bosch: { control: 'shift', output: 'Hydrogen that is made', unit: 't', f: hydrogenT },
  gaslaw: { control: 'temp', output: 'Volume of the gas', unit: 'cm³', f: gasCm3 },
  cell: { control: 't', output: 'Protein that has left the cell', unit: '%', f: leftCell },
  osmosis: { control: 'salt', output: 'Change in mass (potato) or volume (blood cell)', unit: '%', f: change },
  zoom: { control: 'view', output: 'Times enlarged', unit: '', f: enlarged },
  scope: { control: 'obj', output: 'Cells side by side across the view', unit: '', f: inView },
  lenses: { control: 'obj', output: 'Size that the object seems to have', unit: 'mm', f: seenMm },
  divide: { control: 'kind', output: 'Chromosomes in each new cell', unit: '', f: perCell },
  carbon: { control: 'years', output: 'Carbon dioxide in the air', unit: 'ppm', f: ppm },
  hillrain: { control: 'trees', output: 'Highest level of the river', unit: 'cm', f: highest },
  skin: { control: 'air', output: 'Sweat in an hour', unit: 'g', f: sweat },
  outbreak: { control: 'meet', output: 'Children who have been ill', unit: '', f: p => sofar(p) },
  antibody: { control: 'day', output: 'Antibodies', unit: 'units', f: p => antibodies(p) },
  resist: { control: 'day', output: 'Share of tough bacteria', unit: '%', f: p => toughShare(p) },
  germinate: { control: 'days', output: 'Mass without water', unit: 'mg', f: dryMass },
  breath: { control: 'oxygen', output: 'Energy set free', unit: 'kJ', f: energy },
  foodtest: { control: 'boil', output: 'Drops until the blue goes', unit: '', f: dropsC },
  plate: { control: 'fruit', output: 'Iron that gets into the blood', unit: 'mg', f: ironIn },
  bite: { control: 'hours', output: 'Way that it has come', unit: 'm', f: wayDone },
  enzyme: { control: 'temp', output: 'Speed, of the best', unit: '%', f: p => rateE(p) },
  villi: { control: 'wall', output: 'Sugar taken in', unit: '%', f: takenUp },
  sprout: { control: 'salt', output: 'Mean length of the roots', unit: 'mm', f: rootMean },
  ferment: { control: 'hours', output: 'Bacteria in the tank', unit: 'g/L', f: germs },
  genemove: { control: 'hours', output: 'Insulin made', unit: 'mg/L', f: insulin },
  lake: { control: 'day', output: 'Oxygen in deep water', unit: 'mg/L', f: oxygen },
  sortkey: { control: 'kinds', output: 'Number of questions needed', unit: '', f: needed },
  pond: { control: 'day', output: 'Number of bacteria', unit: 'million in 1 mL', f: bacteria },
  landward: { control: 'rain', output: 'Distance from the pond', unit: 'm', f: spreads },
  thick: { control: 'thick', output: 'Oxygen at the innermost cell', unit: '%', f: innermost },
  warmth: { control: 'air', output: 'Food for the sparrow', unit: 'g a day', f: p => birdFood(p) },
  cycle: { control: 'length', output: 'Day of ovulation', unit: '', f: ovulation },
  baby: { control: 'week', output: 'Mass of the child', unit: 'g', f: babyMass },
  clones: { control: 'sugar', output: 'Size of the colony', unit: '', f: lifeOut },
  tubes: { control: 'grains', output: 'Number of seeds', unit: '', f: seeds },
  roottip: { control: 'hours', output: 'Widest gap between two marks', unit: 'mm', f: widest },
  stem: { control: 'cut', output: 'Sugar that reaches the roots', unit: 'g/h', f: sugarDown },
  muscles: { control: 't', output: 'Strength that is left', unit: '%', f: leftOver },
  arm: { control: 'load', output: 'Pull of the muscle', unit: 'N', f: musclePull },
  twodots: { control: 'gap', output: 'Dip between the two dots', unit: '%', f: dip },
  pollen: { control: 'd', output: 'Pollen grains on one stigma', unit: '', f: onStigma },
  acidrain: { control: 'sulfur', output: 'Sulfur dioxide that leaves the chimney in a day', unit: 't', f: so2Out },
  ozone: { control: 'ozone', output: 'UV index', unit: '', f: uvIndex },
  gastest: { control: 'tests', output: 'Number of gases that still fit', unit: '', f: fitCount },
  flames: { control: 'salt', output: 'Part of the light that is yellow', unit: '%', f: yellowShare },
  tablet: { control: 'temp', output: 'Average time until the tablet has dissolved', unit: 's', f: meanTime },
  motion: { control: 'push', output: 'Acceleration', unit: 'm/s²', f: p => Math.max(0, (p.push - p.friction) / p.mass) },
  graphs: { control: 'a', output: 'Displacement of the cart after 4 s', unit: 'm', f: sEnd },
  shadow: { control: 'distance', output: 'Shadow height on the screen', unit: 'cm', f: p => p.height * 67.5 / p.distance },
  sound: { control: 'freq', output: 'Time for one vibration (period)', unit: 's', f: p => 1 / p.freq },
  buoyancy: { control: 'rho', output: 'Fraction of the object below the surface', unit: '', f: p => Math.min(1, p.rho / p.fluid) },
  heat: { control: 'insulation', output: 'Rate of heat flow through the wall', unit: 'relative', f: p => (p.hot - p.cool) / (1 + p.insulation) },
  // Orbit radius is a multiple of the starting orbit (radius 1), so these results are relative to it.
  orbit: { control: 'radius', output: 'Time for one orbit (period)', unit: 'relative', f: p => Math.pow(p.radius, 1.5) },
  magnet: { control: 'strength', output: 'Force on a test magnet', unit: 'relative', f: p => p.strength },
  energy: { control: 'height', output: 'Speed at the bottom', unit: 'm/s', f: p => sqrt(2 * 9.8 * p.height * (1 - p.friction / 100)) },
  // Machines (stage 4c): the ideal lever, and a pulley system whose friction lowers its efficiency.
  lever: { control: 'effortArm', output: 'Effort needed', unit: 'N', f: p => p.load * p.loadArm / p.effortArm },
  pulley: { control: 'strands', output: 'Effort needed', unit: 'N', f: p => p.load / (Math.round(p.strands) * (1 - p.friction / 100)) },
  // Sound and the Sun (stage 4c): an echo's round trip, and sunlight spread over the ground (100% when the Sun is overhead).
  echo: { control: 'distance', output: 'Echo time', unit: 's', f: p => 2 * p.distance / p.speed },
  sun: { control: 'height', output: 'Sunshine on each square metre of ground', unit: '% of the overhead value', f: p => 100 * sin(rad(p.height)) },
  // Adding vectors (stage 4d): the resultant of A and B as the angle between them opens.
  vectors: { control: 'angle', output: 'Size of the resultant', unit: 'N', f: resultant },
  // Falling through air (stage 4d): the speed at which ½ρAv² (ρ = 1.2 kg/m³) balances the weight.
  fall: { control: 'area', output: 'Terminal velocity', unit: 'm/s', f: p => p.place === 0 ? Infinity : sqrt(2 * p.mass * 9.8 / (1.2 * p.area)) },   // on the Moon there is no air and no limit
  // Springs and moments (stage 4d): Hooke's law, x = F ÷ k, and the clockwise moment of the right-hand weight.
  spring: { control: 'k', output: 'Extension of the spring', unit: 'cm', f: p => 100 * p.load / p.k },
  moments: { control: 'd2', output: 'Clockwise moment on the beam', unit: 'N m', f: p => p.w2 * p.d2 },
  // Phase 5: a slope with friction (the same grip at rest and sliding), a ball on a string, a lift with scales, a 20 kg box
  // pushed along a floor, a motor lifting a load, gravity at a distance in Earth radii, Newton's cannon fired from 200 km up,
  // a sign on two cables, and a ripple tank whose shallow end slows the ripples to 0.6 of their speed.
  slope: { control: 'angle', output: 'Friction on the block', unit: 'N', f: p => Math.min(down(p), grip(p)) },
  string: { control: 'speed', output: 'Pull of the string', unit: 'N', f: p => p.string ? p.mass * p.speed * p.speed / p.radius : 0 },
  lift: { control: 'a', output: 'Reading on the scales as the lift starts', unit: 'N', f: p => p.mass * (g + p.a) },
  pushbox: { control: 'friction', output: 'Kinetic energy the box gains', unit: 'J', f: p => Math.max(0, p.push - p.friction) * p.distance },
  motor: { control: 'power', output: 'Time to lift the load', unit: 's', f: p => p.mass * g * p.height / (p.power * p.eff / 100) },
  gravity: { control: 'r', output: 'Pull of the planet on the satellite', unit: 'N', f: p => p.mass * g * p.planet / (p.r * p.r) },
  cannon: { control: 'speed', output: 'Greatest height the ball reaches above the ground', unit: 'km', f: p => cannonTop(p.speed) },
  sign: { control: 'left', output: 'Pull of the left cable', unit: 'N', f: p => p.weight * cos(rad(p.right)) / sin(rad(p.left + p.right)) },
  ripple: { control: 'freq', output: 'Wavelength of the ripples', unit: 'cm', f: p => p.speed / p.freq },
  // The review of 23 December 2026: a speed in two units, a graph of readings (the screen is 67.5 cm from the lamp), a roller
  // coaster, gears, timing swings of 1.6 s by hand, and heating, melting, expansion and mixing.
  units: { control: 'kmh', output: 'Speed in metres per second', unit: 'm/s', f: p => p.kmh / 3.6 },
  readings: { control: 'distance', output: 'Gradient of the best-fit line', unit: '', f: p => 67.5 / p.distance },
  coaster: { control: 'loss', output: 'Speed at the bottom of the first hill', unit: 'm/s', f: p => sqrt(2 * g * p.first * (1 - p.loss / 100)) },
  gears: { control: 'driven', output: 'Turns the driven gear makes in a minute', unit: 'turns', f: p => p.rpm * p.driver / p.driven },
  timing: { control: 'swings', output: 'Percentage uncertainty in the period', unit: '%', f: p => 100 * p.error / (p.swings * 1.6) },
  heating: { control: 'c', output: 'Temperature rise in 2 minutes', unit: '°C', f: p => p.power * 120 / (p.mass * p.c) },
  melting: { control: 'power', output: 'Time to melt all the ice', unit: 's', f: p => p.mass * 334000 / p.power },
  expansion: { control: 'rise', output: 'Extra length of the rail', unit: 'mm', f: p => p.alpha * p.length * p.rise / 1000 },
  mixing: { control: 'm1', output: 'Final temperature of the mixture', unit: '°C', f: p => (p.m1 * p.t1 + p.m2 * p.t2) / (p.m1 + p.m2) },
  // Momentum (X5, X6): a net that stops a ball with a steady force, two trolleys that collide (bounce 0% they stick, 100% no
  // kinetic energy is lost), and a skater at rest who throws a ball.
  impulse: { control: 'time', output: 'Force of the net on the ball', unit: 'N', f: p => p.mass * p.speed / (p.time / 1000) },
  collide: { control: 'm2', output: 'Velocity of trolley 2 after the collision', unit: 'm/s', f: p => after(p)[1] },
  recoil: { control: 'ball', output: 'Recoil speed of the skater', unit: 'm/s', f: p => p.ball * p.speed / p.skater },
  // Fluids (X2 to X4): the pressure from a liquid (kPa), a hydraulic press (areas in cm²), a mercury barometer in the standard
  // atmosphere, and a 500 cm³ block, 10 cm tall, lowered into a liquid on a balance.
  pressure: { control: 'depth', output: 'Pressure from the liquid', unit: 'kPa', f: p => p.liquid * g * p.depth / 1000 },
  press: { control: 'large', output: 'Force on the load', unit: 'N', f: p => p.push * p.large / p.small },
  barometer: { control: 'height', output: 'Height of the mercury column', unit: 'cm', f: p => air(p) / 13.328 },
  dip: { control: 'depth', output: 'Reading of the balance', unit: 'N', f: p => Math.max(0, 4.9 * p.rho - lift(p)) },
  // Heat (X7, X9 to X12): 60 cm³ of gas at 27 °C and 100 kPa; water near 4 °C in a flask with a thin tube; 200 g of water in a
  // wet cloth; a rod with pins on wax that melts at 50 °C; water heated at the top or bottom; a can of hot water; the Earth.
  piston: { control: 'volume', output: 'Pressure of the gas', unit: 'kPa', f: gas },
  coldwater: { control: 'temp', output: 'Level of the water above its lowest', unit: 'mm', f: p => swell(p) / (PI * p.bore * p.bore / 4) },
  drying: { control: 'wind', output: 'Time for the cloth to dry', unit: 'minutes', f: p => 200 / dries(p) },
  rod: { control: 'k', output: 'Time until the last pin drops', unit: 'minutes', f: p => Math.log(4 / (PI * (1 - 30 / (p.hot - 20)))) * 4 * (p.length / 100) ** 2 / (PI * PI * p.k / 3.5e6) / 60 },
  convection: { control: 'power', output: 'Temperature rise at the bottom in 2 minutes', unit: '°C', f: p => p.bottom ? p.power * 120 / (p.mass * 4200) : 0 },
  greenhouse: { control: 'trap', output: 'Average temperature at the ground', unit: '°C', f: p => Math.pow(lit(p) / 5.67e-8, 0.25) - 273 },
  cans: { control: 'emit', output: 'Temperature of the water after 20 minutes', unit: '°C', f: cooled },
  // The rest of Phase 7 (X13 to X24): the formulas are in phys7.js, which the drawings use as well.
  sankey: { control: 'lamp', output: 'Fuel energy needed for the light', unit: 'J', f: p => chain(p).fuel },
  grid: { control: 'store', output: 'Share of the day’s energy that needs no fuel', unit: '%', f: p => gridDay(p).share },
  slinky: { control: 'freq', output: 'Wavelength', unit: 'm', f: p => p.speed / p.freq },
  spectrum: { control: 'lf', output: 'Time the waves take', unit: 's', f: lightTime },
  mirror: { control: 'dist', output: 'Height of yourself that you can see', unit: 'm', f: seen },
  twomirrors: { control: 'angle', output: 'Number of images', unit: '', f: p => imagesOf(p).length },
  bench: { control: 'object', output: 'Size of the image', unit: 'cm', f: p => benchImage(p).size },
  rubbing: { control: 'rubs', output: 'Charge of the rod and the cloth together', unit: 'nC', f: p => rubbed(p) - rubbed(p) },
  efield: { control: 'gap', output: 'Field half-way between them', unit: 'kN/C', f: p => Math.abs(midField(p)) },
  kit: { control: 'meter', output: 'Reading of the ammeter', unit: 'A', f: p => kitOf(p).meter },
  wire: { control: 'dia', output: 'Resistance of the wire', unit: 'Ω', f: wireR },
  electro: { control: 'turns', output: 'Number of paper clips it holds', unit: 'clips', f: clips },
  bfield: { control: 'strength', output: 'Distance of the neutral points from the magnet', unit: 'cm', f: neutralAt },
  seasons: { control: 'tilt', output: 'Hours of daylight', unit: 'h', f: p => daylight(p) },
  moon: { control: 'day', output: 'Part of the Moon’s face that is lit', unit: '%', f: litPart },
  planets: { control: 'r', output: 'Average speed on the orbit', unit: 'km/s', f: p => orbitSpeed(p.r) },
  starlife: { control: 'mass', output: 'Time it shines steadily', unit: 'billion years', f: p => starYears(p.mass) },
  redshift: { control: 'dist', output: 'Speed at which the galaxy moves away', unit: 'km/s', f: runsAway },
  pendulum: { control: 'length', output: 'Period of one swing', unit: 's', f: p => periodOf(p) },
  circuit: { control: 'resistance', output: 'Current in the circuit', unit: 'A', f: p => p.closed ? p.voltage / p.resistance : 0 },
  wave: { control: 'freq', output: 'Wavelength', unit: 'm', f: p => p.speed / p.freq },
  refraction: { control: 'n2', output: 'Angle of the refracted ray', unit: '°', f: p => Math.asin(Math.min(1, sin(rad(p.angle)) / p.n2)) * 180 / PI },
  gas: { control: 'temp', output: 'Average particle speed', unit: 'relative', f: p => sqrt(p.temp / 300) },
  projectile: { control: 'angle', output: 'Range', unit: 'm', f: p => p.speed * p.speed * sin(rad(2 * p.angle)) / p.gravity },
  lens: { control: 'object', output: 'Image distance from the lens', unit: 'cm', f: p => p.object * p.focal / (p.object - p.focal) },
  // Charges in nC, separation in cm: F = 9 × 10⁹ q₁q₂ / r², in µN.
  charge: { control: 'gap', output: 'Size of the force on each charge', unit: 'µN', f: p => 90 * Math.abs(p.q1 * p.q2) / (p.gap * p.gap) },
  induction: { control: 'speed', output: 'Induced voltage', unit: 'relative', f: p => p.speed * p.field },
  interference: { control: 'slit', output: 'Spacing between bright fringes', unit: 'relative', f: p => p.wavelength / p.slit },
  quantum: { control: 'width', output: 'Chance of tunnelling through', unit: '', f: p => Math.exp(-2 * sqrt(p.barrier) * p.width) },
  relativity: { control: 'beta', output: 'Time-dilation factor γ', unit: '', f: p => 1 / sqrt(1 - p.beta * p.beta) },
  // A round pipe 4.0 cm across; the neck's diameter is in cm, so speed scales with (4/d)².
  fluid: { control: 'narrow', output: 'Speed in the narrow section', unit: 'm/s', f: p => p.speed * Math.pow(4 / p.narrow, 2) },
  chaos: { control: 'delta', output: 'Steps until the two runs visibly separate', unit: 'steps', f: p => { let a = 0.3, b = 0.3 + p.delta; for (let n = 1; n <= 500; n++) { a = p.r * a * (1 - a); b = p.r * b * (1 - b); if (Math.abs(a - b) > 0.1) return n; } return 500; } },
  phase: { control: 'temp', output: 'Magnetisation (alignment of spins)', unit: '', f: p => { let m = 0.5; for (let i = 0; i < 400; i++) m = Math.tanh((m + 0.05 * p.field) / p.temp); return Math.abs(m); } },
  diffusion: { control: 'diff', output: 'Spread of particles after a fixed time', unit: 'relative', f: p => sqrt(p.diff) }
});

// Other quantities a week can ask about with the same animation (pack field prediction.output).
// Names are written to follow "what happens to the …".
const O = (name, unit, f) => ({ name, unit, f });
Object.assign(OUTPUTS, {
  solution: { beam: O('light that the pieces throw to the side', 'relative', beam), total: O('mass of the whole mixture', 'g', p => p.solute + p.water), ratio: O('substance for every 100 g of water', 'g', p => 100 * p.solute / p.water) },
  crystals: { hold: O('most that the water can hold', 'g', canHold), dissolved: O('mass that is dissolved', 'g', dissolved), percent: O('concentration of the solution', '%', p => 100 * dissolved(p) / (100 + dissolved(p))) },
  instruments: { real: O('true amount', '', trueOf), error: O('error of the reading', '', misread) },
  paper: { patches: O('number of separate patches', '', patches), rf: O('share of the solvent’s way that the fastest colour travels', '', p => Math.max(...rfs(p))) },
  still: { temp: O('temperature at the top', '°C', headT) },
  tube: { speed: O('speed of the rays', 'km/s', p => raySpeed(p) / 1000) },
  atom: { charge: O('charge of the atom', '', netCharge), shells: O('number of shells with electrons', '', p => fillShells(Math.round(p.electrons)).length) },
  shells: { outer: O('electrons in the outer shell', '', zOuter) },
  cupheat: { rise: O('change of the temperature', '°C', rise), heat: O('heat that is given out', 'kJ', heatOut) },
  ptable: { outer: O('number of outer electrons', '', p => outer(Math.round(p.z))) },
  family: { boil: O('boiling point', '°C', boilsAt) },
  redox: { lost: O('mass that the strip has lost', 'mg', lostMg), electrons: O('electrons that have changed hands', '× 10²⁰', swapped) },
  spread: { speed: O('mean speed of its particles', 'm/s', flies) },
  hydrate: { water: O('mass of water that has gone', 'g', waterG) },
  soap: { hard: O('hardness of the water', 'mg/L', hardness), waste: O('drops of soap that only make scum', '', wasted) },
  works: { germs: O('germs in 100 mL', '', germsAt), chlorine: O('chlorine that is left', 'mg/L', freeChlorine) },
  giants: { bonds: O('strong bonds of each atom', '', bondsOf) },
  bosch: { co2: O('carbon dioxide that is made', 't', co2T), pure: O('part of the gas that is hydrogen', '%', pureH2) },
  gaslaw: { kelvin: O('temperature in kelvin', 'K', kelvinOf) },
  cell: { er: O('protein in the rough ER', '%', inEr), golgi: O('protein in the Golgi body', '%', inGolgi), vesicles: O('protein in vesicles', '%', inVesicles) },
  osmosis: { mass: O('mass of a strip that weighed 20 g', 'g', finalG) },
  zoom: { across: O('cells side by side across the view', '', across), cell: O('length of one cell in the picture', 'cm', cellCm) },
  scope: { field: O('width of the view', 'mm', field), total: O('times enlarged', '', total) },
  lenses: { power: O('times enlarged', '', power), mid: O('image in the tube', 'mm', midMm) },
  divide: { cells: O('new cells', '', newCells), combos: O('kinds of egg or sperm cells', '', combos) },
  hillrain: { level: O('level of the river at this hour', 'cm', p => river(p)) },
  skin: { vessels: O('watts that the skin lets through for each degree', '', passes) },
  outbreak: { today: O('children ill on this day', '', p => ill(p)) },
  antibody: { sick: O('days of feeling ill', '', daysSick) },
  resist: { left: O('bacteria that are left', '', p => alive(p)) },
  germinate: { root: O('length of the root', 'mm', p => rootLong(p)) },
  breath: { acid: O('lactic acid made', 'g', lactic) },
  foodtest: { amount: O('amount that the test looks for, in 100 g', '', amountOf) },
  plate: { share: O('share of the iron that gets in', '%', ironShare) },
  villi: { area: O('surface of the wall', 'm²', area) },
  sprout: { sprouted: O('number of seeds that have sprouted', '', sprouted) },
  ferment: { sugar: O('sugar left', 'g/L', p => sugarLeft(p)) },
  genemove: { clones: O('number of bacteria', '', p => clonesOf(p.hours)) },
  lake: { algae: O('amount of green algae', 'mg/L', p => algae(p)) },
  sortkey: { left: O('number of kinds still possible', '', p => possible(p)) },
  pond: { slippers: O('number of paramecia', 'in 1 mL', p => Math.round(slippers(p))) },
  warmth: { lizard: O('temperature inside the lizard', '°C', lizard), lizardfood: O('food for the lizard', 'g a day', p => lizardFood(p)) },
  cycle: { lining: O('thickness of the lining', 'mm', p => lining({ ...p, day: Math.min(p.day, p.length) })) },
  baby: { long: O('length of the child', 'cm', babyLong) },
  clones: { yeast: O('number of yeast cells', '', cells), mould: O('width of the mould', 'mm', mouldWide) },
  tubes: { long: O('length of the fastest tube', 'mm', p => Math.min(40, tubeLength(p))) },
  roottip: { grown: O('growth of the whole root', 'mm', grown) },
  stem: { water: O('water that climbs', 'mL/h', sapUp) },
  muscles: { pull: O('pull, of the strongest', '%', strength) },
  arm: { times: O('pull compared with the load', 'times', timesLoad), shorter: O('biceps shorter by', 'cm', shorter) },
  twodots: { limit: O('smallest gap that shows', 'µm', limitUm) },
  pollen: { needed: O('grains a plant must make for one to land, in millions', '', neededM) },
  acidrain: { ph: O('pH of the rain', '', rainPh), gypsum: O('gypsum that is made in a day', 't', gypsumT) },
  ozone: { mm: O('thickness of the ozone, pure and at the ground', 'mm', layerMm) },
  flames: { line: O('wavelength of the salt’s own strongest line', 'nm', lineNm) },
  fmass: { share: O('share of carbon in the mass', '%', carbonShare) },
  jumps: { energy: O('energy of the jump', 'eV', jumpE) },
  column: { gap: O('clear solvent between green and yellow', 'mL', p => Math.max(0, gapOf(p))) },
  foil: { back: O('number that come back, of a million', '', cameBack), aside: O('number turned by more than 10°, of a million', '', p => beyond(p, 10)), near: O('closest distance to the centre', 'fm', closest) },
  motion: {
    net: O('resultant force on the cart', 'N', p => p.push - Math.min(p.friction, p.push)),
    speed4: O("cart's speed 4 s after it starts from rest", 'm/s', p => 4 * accel(p)),
    vtgrad: O("gradient of the cart's velocity–time graph", 'm/s²', accel),
    accelBus: O('acceleration measured from a bus moving at a steady 10 m/s', 'm/s²', accel),
    friction: O('friction force on the cart', 'N', p => Math.min(p.friction, p.push))
  },
  graphs: {
    dist: O('distance the cart travels in the 4 s', 'm', p => { const b = turns(p) ? -p.u * p.u / (2 * p.a) : 0; return Math.abs(b) + Math.abs(sEnd(p) - b); }),
    far: O('farthest point forward that the cart reaches', 'm', p => p.u > 0 && turns(p) ? -p.u * p.u / (2 * p.a) : Math.max(0, sEnd(p))),
    area: O('area under the velocity–time graph, from 0 to 4 s', 'm', sEnd),
    rel: O("cart's velocity relative to the jogger, at the end of the run", 'm/s', p => vEnd(p) - p.obs)
  },
  orbit: {
    speed: O("planet's orbital speed", 'relative', p => sqrt(1 / p.radius)),
    force: O('gravitational pull on the planet', 'relative', p => Math.pow(1 / p.radius, 2))
  },
  energy: {
    ke: O('kinetic energy at the bottom, for each kilogram', 'J/kg', p => 9.8 * p.height * (1 - p.friction / 100)),
    pe: O('potential energy at the start, for each kilogram', 'J/kg', p => 9.8 * p.height),
    eff: O('efficiency of the energy transfer', '%', p => 100 - p.friction)
  },
  lever: {
    ma: O('mechanical advantage of the lever', '', p => p.effortArm / p.loadArm),
    ratio: O('distance the effort end moves for each centimetre the load rises', 'cm', p => p.effortArm / p.loadArm)
  },
  pulley: {
    ma: O('mechanical advantage of the pulley system', '', p => Math.round(p.strands) * (1 - p.friction / 100)),
    dist: O('length of rope pulled for each metre the load rises', 'm', p => Math.round(p.strands)),
    eff: O('efficiency of the pulley system', '%', p => 100 - p.friction)
  },
  echo: {
    trip: O('distance the sound travels, there and back', 'm', p => 2 * p.distance)
  },
  slope: {
    accel: O('acceleration of the block down the slope', 'm/s²', p => Math.max(0, down(p) - grip(p)) / p.mass),
    slip: O('angle at which the block starts to slip', '°', p => Math.atan(p.grip) * 180 / PI),
    pull: O("pull of the block's weight down the slope", 'N', down)
  },
  string: {
    period: O('time for one turn', 's', p => 2 * PI * p.radius / p.speed),
    accel: O("ball's acceleration towards the centre", 'm/s²', p => p.string ? p.speed * p.speed / p.radius : 0)
  },
  lift: {
    slow: O('reading on the scales as the lift comes to a stop', 'N', p => p.mass * (g - p.a)),
    steady: O('reading on the scales while the lift moves steadily', 'N', p => p.mass * g)
  },
  pushbox: {
    work: O('work done by the push', 'J', p => p.push > p.friction ? p.push * p.distance : 0),
    heat: O('energy taken by friction', 'J', p => p.push > p.friction ? p.friction * p.distance : 0),
    speed: O("box's speed at the end of the push", 'm/s', p => sqrt(2 * Math.max(0, p.push - p.friction) * p.distance / 20))
  },
  motor: {
    energy: O('energy given to the load', 'J', p => p.mass * g * p.height),
    useful: O('useful power of the motor', 'W', p => p.power * p.eff / 100)
  },
  gravity: {
    field: O("planet's pull on each kilogram there", 'N/kg', p => g * p.planet / (p.r * p.r)),
    back: O('pull of the satellite on the planet', 'N', p => p.mass * g * p.planet / (p.r * p.r))
  },
  cannon: { left: O('speed left over once the ball has escaped (0 if it comes back)', 'km/s', p => sqrt(Math.max(0, p.speed * p.speed - 2 * 398600 / 6571))) },
  sign: { right: O('pull of the right cable', 'N', p => p.weight * cos(rad(p.left)) / sin(rad(p.left + p.right))) },
  ripple: { shallow: O('wavelength in shallow water', 'cm', p => 0.6 * p.speed / p.freq) },
  spring: { energy: O('energy stored in the spring', 'J', p => p.load * p.load / (2 * p.k)) },
  moments: { net: O('size of the resultant moment on the beam', 'N m', p => Math.abs(p.w1 * p.d1 - p.w2 * p.d2)) },
  fall: {
    drag: O('air resistance at terminal velocity', 'N', p => p.place === 0 ? 0 : p.mass * 9.8),
    accel: O('acceleration at the start of the fall', 'm/s²', p => p.place === 0 ? 1.6 : 9.8)
  },
  vectors: {
    dir: O('angle between the resultant and A', '°', p => Math.atan2(p.b * sin(rad(p.angle)), p.a + p.b * cos(rad(p.angle))) * 180 / PI)
  },
  sun: {
    patch: O('width of ground lit by a beam 1 m wide', 'm', p => 1 / sin(rad(p.height))),
    land: O('temperature rise of the land', '°C', p => 2.5 * p.hours * sin(rad(p.height))),
    sea: O('temperature rise of the sea', '°C', p => 0.5 * p.hours * sin(rad(p.height))),
    diff: O('difference between the land and sea temperature rises', '°C', p => 2 * p.hours * sin(rad(p.height)))
  },
  projectile: { time: O('time the ball spends in the air', 's', p => 2 * p.speed * sin(rad(p.angle)) / p.gravity) },
  buoyancy: { upthrust: O('upthrust on the block (a 1-litre block)', 'N', p => 9.8 * (p.rho <= p.fluid ? p.rho : p.fluid)) },
  shadow: { grad: O('gradient of a graph of shadow height against object height', '', p => 67.5 / p.distance) },
  pendulum: {
    ten: O('time for ten complete swings', 's', p => 10 * periodOf(p)),
    freq: O('natural frequency (complete swings per second)', 'Hz', p => 1 / periodOf(p)),
    perMin: O('number of complete swings in one minute', 'swings', p => 60 / periodOf(p)),
    pctErr: O('percentage uncertainty from a 0.1 s timing error', '%', p => 10 / periodOf(p)),
    t2grad: O('gradient of the T²–L graph', 's²/m', p => 4 * PI * PI / p.gravity)
  },
  heat: { expand: O('expansion of a 1 m steel rail warmed from 20 °C', 'mm', p => 0.012 * (p.hot - 20)) },
  units: { time: O('time the car takes to cover the distance', 's', p => p.dist / (p.kmh / 3.6)) },
  coaster: {
    total: O('total energy of each kilogram, with the heat counted in', 'J', p => g * p.first),
    top: O('speed over the top of the second hill (0 if it never gets there)', 'm/s', p => sqrt(2 * g * Math.max(0, p.first - p.second - p.loss / 100 * (p.first + p.second))))
  },
  gears: { effect: O('turning effect on the driven gear, compared with the driver', 'times', p => p.driven / p.driver) },
  timing: { each: O('uncertainty in the time for one swing', 's', p => p.error / p.swings) },
  heating: { energy: O('energy supplied in 2 minutes', 'J', p => 120 * p.power) },
  melting: { temp: O('temperature of the ice and water while the ice melts', '°C', () => 0), energy: O('energy needed to melt all the ice', 'J', p => 334000 * p.mass) },
  mixing: { lost: O('energy that flows from the hot water to the cold', 'J', p => 4200 * p.m1 * p.m2 * (p.t1 - p.t2) / (p.m1 + p.m2)) },
  impulse: {
    change: O("size of the change in the ball's momentum", 'kg m/s', p => p.mass * p.speed),
    give: O('distance the net gives way', 'cm', p => p.speed * p.time / 20)
  },
  collide: {
    v1: O('velocity of trolley 1 after the collision', 'm/s', p => after(p)[0]),
    total: O('total momentum after the collision', 'kg m/s', p => { const [a, b] = after(p); return p.m1 * a + p.m2 * b; }),
    lost: O('share of the kinetic energy that goes to heat and sound', '%', p => { const [a, b] = after(p), k = (x, y) => p.m1 * x * x + p.m2 * y * y; return k(p.u1, p.u2) ? 100 * (1 - k(a, b) / k(p.u1, p.u2)) : 0; })
  },
  recoil: { total: O('total momentum after the throw', 'kg m/s', () => 0), ball: O('momentum of the ball', 'kg m/s', p => p.ball * p.speed) },
  pressure: { window: O('force of the liquid on a window of 0.50 m² at that depth', 'kN', p => p.liquid * g * p.depth / 2000) },
  press: { pres: O('pressure in the liquid', 'N/cm²', p => p.push / p.small), rise: O('distance the load rises', 'cm', p => 20 * p.small / p.large) },
  barometer: { air: O('air pressure', 'hPa', air) },
  dip: { up: O('upthrust on the block', 'N', lift), aside: O('volume of water pushed aside', 'cm³', p => lift(p) / (0.0098 * p.fluid)) },
  piston: { speed: O('typical speed of the particles (air)', 'm/s', p => 500 * sqrt((p.temp + 273) / 300)), pv: O('pressure × volume', '', p => gas(p) * p.volume) },
  coldwater: { extra: O('extra volume of the water, compared with 4 °C', 'mm³', swell) },
  drying: { cloth: O('temperature of the wet cloth', '°C', wet), rate: O('water lost every minute', 'g', dries) },
  convection: { top: O('temperature rise at the top in 2 minutes', '°C', p => p.power * 120 / (p.mass * 4200) * (p.bottom ? 1 : 5)) },
  greenhouse: { back: O('infrared that the air sends back to each square metre', 'W', p => p.trap / 200 * lit(p)), kept: O('sunlight that each square metre of the Earth takes in', 'W', p => 340 * p.sun / 100 * (1 - p.reflect / 100)) },
  cans: { ir: O('infrared energy the can loses each second at the start', 'J', p => ir(p, p.start)) },
  sankey: { all: O('efficiency from fuel to light', '%', p => chain(p).all), waste: O('energy wasted on the way', 'J', p => chain(p).fuel - p.light), lampwaste: O('energy wasted in the lamp', 'J', p => chain(p).lost[2]) },
  grid: { evening: O('power from fuel at 8 pm', 'GW', p => gridDay(p).evening), spare: O('energy that can be neither used nor stored', 'GWh', p => gridDay(p).spare) },
  slinky: { period: O('time for one wave to pass', 's', p => 1 / p.freq), v: O('speed of the wave', 'm/s', p => p.speed) },
  spectrum: { wave: O('wavelength', 'm', waveOf) },
  mirror: { part: O('part of yourself that you can see', '%', p => 100 * seen(p) / p.tall), apart: O('distance between you and your image', 'm', p => 2 * p.dist) },
  bench: { at: O('distance of the image', 'cm', p => Math.abs(benchImage(p).at)), times: O('magnification', '', p => benchImage(p).size / 4) },
  rubbing: { rod: O('charge on the rod', 'nC', rubbed), cloth: O('charge on the cloth', 'nC', p => -rubbed(p)), many: O('number of electrons moved, in million millions', '', electrons) },
  kit: { volts: O('reading of the voltmeter', 'V', p => kitOf(p).each), power: O('power of each part', 'W', p => kitOf(p).power), ohms: O('resistance of each part, V ÷ I', 'Ω', p => { const k = kitOf(p); return k.I ? k.each / k.I : Infinity; }) },
  wire: { amps: O('current with 3 V across it', 'A', p => 3 / wireR(p)) },
  seasons: { noon: O('height of the Sun at noon', '°', noonSun) },
  planets: { year: O('time for one orbit', 'years', p => orbitYears(p.r)) },
  redshift: { line: O('wavelength of the 656 nm line when it arrives', 'nm', p => shifted(p, 656)), age: O('age of the Universe from 1 ÷ H₀', 'billion years', p => hubbleAge(p.hubble)) },
  circuit: { power: O('power transferred in the resistor', 'W', p => p.closed ? p.voltage * p.voltage / p.resistance : 0) }
});

export * from './predictcore.js';
