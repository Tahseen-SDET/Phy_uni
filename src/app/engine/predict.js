// Locked-in predictions for the 24 animations. Each model names the control the learner changes,
// the result it affects, and a physics function giving that result from the animation's controls.
// The canvas drawings stay as they are; these functions give the measured value the prediction is checked against.

const sqrt = Math.sqrt, sin = Math.sin, PI = Math.PI, rad = d => d * PI / 180;

export const MODELS = {
  motion: { control: 'push', output: 'Acceleration', unit: 'm/s²', f: p => Math.max(0, (p.push - p.friction) / p.mass) },
  shadow: { control: 'distance', output: 'Shadow height on the screen', unit: 'px', f: p => p.height * 420 / p.distance },
  sound: { control: 'freq', output: 'Time for one vibration (period)', unit: 's', f: p => 1 / p.freq },
  buoyancy: { control: 'rho', output: 'Fraction of the object below the surface', unit: '', f: p => Math.min(1, p.rho / p.fluid) },
  heat: { control: 'insulation', output: 'Rate of heat flow through the wall', unit: 'relative', f: p => (p.hot - p.cool) / (1 + p.insulation) },
  orbit: { control: 'radius', output: 'Time for one orbit (period)', unit: 'relative', f: p => Math.pow(p.radius / 100, 1.5) },
  magnet: { control: 'strength', output: 'Force on a test magnet', unit: 'relative', f: p => p.strength },
  energy: { control: 'height', output: 'Speed at the bottom', unit: 'm/s', f: p => sqrt(2 * 9.81 * p.height * (1 - p.friction / 100)) },
  pendulum: { control: 'length', output: 'Period of one swing', unit: 's', f: p => 2 * PI * sqrt((p.length / 100) / p.gravity) },
  circuit: { control: 'resistance', output: 'Current in the circuit', unit: 'A', f: p => p.closed ? p.voltage / p.resistance : 0 },
  wave: { control: 'freq', output: 'Wavelength', unit: 'relative', f: p => p.speed / p.freq },
  refraction: { control: 'n2', output: 'Angle of the refracted ray', unit: '°', f: p => Math.asin(Math.min(1, sin(rad(p.angle)) / p.n2)) * 180 / PI },
  gas: { control: 'temp', output: 'Average particle speed', unit: 'relative', f: p => sqrt(p.temp / 300) },
  projectile: { control: 'angle', output: 'Range', unit: 'm', f: p => p.speed * p.speed * sin(rad(2 * p.angle)) / p.gravity },
  lens: { control: 'object', output: 'Image distance from the lens', unit: 'px', f: p => p.object * p.focal / (p.object - p.focal) },
  charge: { control: 'gap', output: 'Size of the force between the charges', unit: 'relative', f: p => Math.abs(p.q1 * p.q2) / Math.pow(p.gap / 100, 2) },
  induction: { control: 'speed', output: 'Induced voltage', unit: 'relative', f: p => p.speed * p.field },
  interference: { control: 'slit', output: 'Spacing between bright fringes', unit: 'relative', f: p => p.wavelength / p.slit },
  quantum: { control: 'width', output: 'Chance of tunnelling through', unit: '', f: p => Math.exp(-2 * sqrt(p.barrier) * p.width / 60) },
  relativity: { control: 'beta', output: 'Time-dilation factor γ', unit: '', f: p => 1 / sqrt(1 - p.beta * p.beta) },
  fluid: { control: 'narrow', output: 'Speed in the narrow section', unit: 'm/s', f: p => p.speed * 150 / p.narrow },
  chaos: { control: 'delta', output: 'Steps until the two runs visibly separate', unit: 'steps', f: p => { let a = 0.3, b = 0.3 + p.delta; for (let n = 1; n <= 500; n++) { a = p.r * a * (1 - a); b = p.r * b * (1 - b); if (Math.abs(a - b) > 0.1) return n; } return 500; } },
  phase: { control: 'temp', output: 'Magnetisation (alignment of spins)', unit: '', f: p => { let m = 0.5; for (let i = 0; i < 400; i++) m = Math.tanh((m + 0.05 * p.field) / p.temp); return Math.abs(m); } },
  diffusion: { control: 'diff', output: 'Spread of particles after a fixed time', unit: 'relative', f: p => sqrt(p.diff) }
};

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
export function measure(sim, overrides = {}) {
  const m = MODELS[sim]; if (!m) return null;
  return m.f({ ...params(sim), ...overrides });
}
// The direction the result actually moves when the control goes from a to b (others as they are now).
export function actualDirection(sim, control, a, b) {
  const m = MODELS[sim]; if (!m) return null;
  const base = params(sim);
  const ya = m.f({ ...base, [control]: a }), yb = m.f({ ...base, [control]: b });
  const tol = Math.max(1e-9, Math.abs(ya) * 0.01);
  return { from: ya, to: yb, dir: Math.abs(yb - ya) <= tol ? 'same' : yb > ya ? 'up' : 'down' };
}
