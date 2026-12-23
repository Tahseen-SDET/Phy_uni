// Locked-in predictions for the 33 animations. Each model names the control the learner changes,
// the result it affects, and a physics function giving that result from the animation's controls.
// The canvas drawings stay as they are; these functions give the measured value the prediction is checked against.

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

export const MODELS = {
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
  fall: { control: 'area', output: 'Terminal velocity', unit: 'm/s', f: p => sqrt(2 * p.mass * 9.8 / (1.2 * p.area)) },
  // Springs and moments (stage 4d): Hooke's law, x = F ÷ k, and the clockwise moment of the right-hand weight.
  spring: { control: 'k', output: 'Extension of the spring', unit: 'cm', f: p => 100 * p.load / p.k },
  moments: { control: 'd2', output: 'Clockwise moment on the beam', unit: 'N m', f: p => p.w2 * p.d2 },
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
};

// Other quantities a week can ask about with the same animation (pack field prediction.output).
// Names are written to follow "what happens to the …".
const O = (name, unit, f) => ({ name, unit, f });
export const OUTPUTS = {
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
  spring: { energy: O('energy stored in the spring', 'J', p => p.load * p.load / (2 * p.k)) },
  moments: { net: O('size of the resultant moment on the beam', 'N m', p => Math.abs(p.w1 * p.d1 - p.w2 * p.d2)) },
  fall: { drag: O('air resistance at terminal velocity', 'N', p => p.mass * 9.8) },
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
  circuit: { power: O('power transferred in the resistor', 'W', p => p.closed ? p.voltage * p.voltage / p.resistance : 0) }
};
const lcFirst = s => s.charAt(0).toLowerCase() + s.slice(1);
// The quantity a prediction is about: a named extra output, or the model's main one.
export function outputFor(sim, id) {
  const m = MODELS[sim]; if (!m) return null;
  if (id && OUTPUTS[sim] && OUTPUTS[sim][id]) return { id, ...OUTPUTS[sim][id] };
  return { id: null, name: lcFirst(m.output), unit: m.unit, f: m.f };
}

export const CHOICES = [['up', 'It increases'], ['down', 'It decreases'], ['same', 'It stays the same']];

// Read the animation's current control values through the legacy param() helper and SIM_CONTROLS defaults.
export function params(sim) {
  const rows = (typeof SIM_CONTROLS !== 'undefined' && SIM_CONTROLS[sim]) || [];
  const out = {};
  for (const r of rows) out[r[0]] = typeof param === 'function' ? Number(param(sim, r[0])) : r[4];
  return out;
}
export function controlRow(sim, id) {
  const rows = (typeof SIM_CONTROLS !== 'undefined' && SIM_CONTROLS[sim]) || [];
  return rows.find(r => r[0] === id) || rows[0];
}
export function measure(sim, overrides = {}, outputId = null) {
  const o = outputFor(sim, outputId); if (!o) return null;
  return o.f({ ...params(sim), ...overrides });
}
// The direction the result actually moves when the control goes from a to b (others as they are now).
export function actualDirection(sim, control, a, b, outputId = null) {
  const o = outputFor(sim, outputId); if (!o) return null;
  const base = params(sim);
  const ya = o.f({ ...base, [control]: a }), yb = o.f({ ...base, [control]: b });
  const tol = Math.max(1e-9, Math.abs(ya) * 0.01);
  return { from: ya, to: yb, dir: Math.abs(yb - ya) <= tol ? 'same' : yb > ya ? 'up' : 'down' };
}
