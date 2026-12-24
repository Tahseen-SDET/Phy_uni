// The physics of the last Phase 7 animations (X13 to X24), used both by the predictions (predict.js) and by the drawings
// (src/late/scenes11.js to scenes14.js), so that every number on the page agrees. p holds the slider values.
const PI = Math.PI, RAD = PI / 180;

// X13: fuel → power station → lines (8% lost) → lamp, for the light asked for (J each second).
export const LINES = 0.92;
export const chain = p => { const s = p.plant / 100, l = p.lamp / 100, fuel = p.light / (s * LINES * l), e = fuel * s, d = e * LINES; return { fuel, electric: e, home: d, light: p.light, all: 100 * s * LINES * l, lost: [fuel - e, e - d, d - p.light] }; };

// X14: a day on a small country's grid, in GW and GWh. Storage gives back 80% of what is put in. The day repeats itself.
export const DEMAND = h => 10 + 4 * Math.exp(-(((h - 20) / 2.4) ** 2)) + 2 * Math.exp(-(((h - 12) / 4) ** 2)) - 1.5 * Math.exp(-(((h - 3) / 3) ** 2));
export const SUNNY = h => h <= 6 || h >= 18 ? 0 : Math.sin(PI * (h - 6) / 12);
let dayKey = '', dayMade = null;
export function gridDay(p) {
  const key = [p.solar, p.wind, p.store].join(); if (key === dayKey) return dayMade;
  const dt = 0.25, n = 96; let level = 0, rows = [];
  for (let day = 0; day < 4; day++) {
    rows = [];
    for (let i = 0; i < n; i++) {
      const h = (i + 0.5) * dt, need = DEMAND(h), sun = p.solar * SUNNY(h), wind = p.wind, over = sun + wind - need; let from = 0, into = 0;
      if (over > 0) { into = Math.min(over, (p.store - level) / (0.8 * dt)); level += into * 0.8 * dt; } else { from = Math.min(-over, level / dt); level -= from * dt; }
      rows.push({ h, need, sun, wind, from, into, level, spare: Math.max(0, over - into), fuel: Math.max(0, -over - from) });
    }
  }
  const sum = k => rows.reduce((a, r) => a + r[k] * dt, 0), need = sum('need'), fuel = sum('fuel');
  dayKey = key; dayMade = { rows, need, fuel, share: 100 * (1 - fuel / need), spare: sum('spare'), evening: rows[80].fuel };   // 20:00 to 20:15
  return dayMade;
}

// X16: the electromagnetic spectrum. lf is the power of ten of the frequency; the regions' limits are the usual round ones.
export const C = 3e8;
export const REGIONS = [
  { name: 'radio waves', to: 9, use: ['radio, television', 'Bluetooth, tags'], harm: 'none known at everyday strengths' },
  { name: 'microwaves', to: 11.5, use: ['phones, Wi-Fi, satellites', 'ovens, radar'], harm: 'heat the body from inside' },
  { name: 'infrared', to: 14.6, use: ['remote controls, heaters', 'optical fibres, night cameras'], harm: 'burns the skin' },
  { name: 'visible light', to: 14.88, use: ['seeing, photographs', 'light that plants grow by'], harm: 'very bright light hurts the eyes' },
  { name: 'ultraviolet', to: 16.5, use: ['killing germs in water', 'finding forged notes'], harm: 'sunburn, skin cancer, eye damage' },
  { name: 'X-rays', to: 19, use: ['pictures of bones', 'airport scanners'], harm: 'damage or kill cells' },
  { name: 'gamma rays', to: 99, use: ['killing cancer cells', 'sterilising instruments'], harm: 'damage or kill cells' }];
export const regionOf = lf => REGIONS.findIndex(r => lf < r.to);
export const waveOf = p => C / 10 ** p.lf;
export const lightTime = p => p.dist * 1e9 / C;   // dist in millions of km

// X17: how much of yourself you see in a mirror hung at the right height; the images of an object between two mirrors.
export const seen = p => Math.min(p.tall, 2 * p.glass);
export function imagesOf(p) {
  const out = [];
  if (p.parallel) { const L = 60; for (let k = -4; k <= 4; k++) for (const s of [1, -1]) { const x = 2 * k * L + s * p.place; if (!(k === 0 && s === 1) && Math.abs(x - p.place) <= 300) out.push({ x, y: 0, n: Math.abs(2 * k - (s < 0 ? 1 : 0)) || 1 }); } return out; }
  // The object is half-way between the mirrors, which lie at ±half. Each image is reflected again until it is behind both.
  const half = p.angle / 2, seenAt = new Set([0]), norm = a => { const x = ((a % 360) + 540) % 360 - 180; return Math.abs(x + 180) < 1e-6 ? 180 : x; };
  for (const first of [1, -1]) { let a = 0, m = first; for (let n = 1; n < 20; n++) { if (Math.abs(180 - Math.abs(a)) < half - 1e-6 && n > 1) break; a = norm(2 * m * half - a); const key = Math.round(a * 10); if (!seenAt.has(key)) { seenAt.add(key); out.push({ x: p.place * Math.cos(a * RAD), y: p.place * Math.sin(a * RAD), a, n }); } if (Math.abs(180 - Math.abs(a)) < half + 1e-6) break; m = -m; } }
  return out;
}

// X18: the optics bench. thing: 1 concave mirror, 2 convex mirror, 3 plane mirror, 4 convex lens, 5 glass block. The object is 4 cm tall.
export const TALL = 4, BLOCK = 6, GLASS = 1.5;
export function benchImage(p) {
  const d = p.object, f = p.focal;
  if (p.thing === 3) return { at: d, size: TALL, m: 1, real: false };                       // at: cm behind the mirror
  if (p.thing === 5) return { at: BLOCK * (1 - 1 / GLASS), size: TALL, m: 1, real: false }; // at: cm nearer than the object
  const F = p.thing === 2 ? -f : f; if (Math.abs(d - F) < 1e-9) return { at: Infinity, size: Infinity, m: Infinity, real: false, none: true };
  const m = F / (d - F);                                                                     // m > 0: real and upside down
  return { at: d * m, size: TALL * Math.abs(m), m, real: m > 0 };
}

// X19: rubbing moves electrons. Charges in nC; a polythene rod gains electrons, a glass rod loses them.
export const rubbed = p => (p.plastic ? -1 : 1) * 40 * (1 - Math.exp(-p.rubs / 8));
export const electrons = p => Math.abs(rubbed(p)) / 0.16 / 1000;   // in millions of millions (10^12)
export const midField = p => p.plates ? 4 * (p.q1 - p.q2) : 9 * (p.q1 - p.q2) / (p.gap / 200) ** 2 / 1000;   // kN/C, half-way

// X20, X21: a battery of 1.5 V cells, one part or two alike, meters. part: 1 resistor (10 Ω), 2 filament lamp, 3 diode with 10 Ω.
export const partI = (part, V) => part === 1 ? V / 10 : part === 2 ? Math.sign(V) * 0.5 * Math.pow(Math.abs(V) / 6, 0.55) : Math.max(0, (V - 0.7) / 10);
export function kitOf(p) {
  const V = 1.5 * p.cells, each = p.second === 1 ? V / 2 : V, I = partI(p.part, each), main = p.second === 2 ? 2 * I : I;
  return { V, each, I, main, meter: p.meter === 3 ? I : main, power: Math.abs(each * I) };
}
export const METALS = [['copper', 1.7e-8], ['constantan', 4.9e-7], ['nichrome', 1.1e-6]];
export const wireR = p => METALS[p.metal - 1][1] * p.length / (PI * (p.dia / 2000) ** 2);

// X22: an electromagnet picks up paper clips; a bar magnet against the Earth's field (36 μT along the ground).
export const clips = p => { const at = p.turns * Math.abs(p.current); return p.core === 1 ? Math.floor(at / 400) : p.core === 2 ? Math.floor(at * 0.05) : Math.max(4, Math.floor(at * 0.035)); };
export const neutralAt = p => 100 * Math.cbrt(1e-7 * 0.4 * p.strength / 3.6e-5);   // cm from the middle of the magnet

// X23: hours of daylight on the 21st of a month (the solstices are 6 and 12); the Moon's lit part; an orbit round the Sun (distances in units of the Earth's, AU).
export const declination = p => Math.asin(Math.sin(p.tilt * RAD) * Math.sin(2 * PI * (p.month - 3) / 12)) / RAD;
export const daylight = (p, lat = p.lat) => { const c = -Math.tan(lat * RAD) * Math.tan(declination(p) * RAD); return c <= -1 ? 24 : c >= 1 ? 0 : 24 / PI * Math.acos(c); };
export const noonSun = p => Math.max(0, 90 - Math.abs(p.lat - declination(p)));
export const MONTH = 29.5;
export const litPart = p => 50 * (1 - Math.cos(2 * PI * p.day / MONTH));
export const PHASES = ['new Moon', 'waxing crescent', 'first quarter', 'waxing gibbous', 'full Moon', 'waning gibbous', 'last quarter', 'waning crescent'];
export const phaseOf = day => PHASES[Math.round(((day % MONTH) / MONTH) * 8) % 8];
export const orbitSpeed = r => 29.8 / Math.sqrt(r);   // km/s
export const orbitYears = r => Math.pow(r, 1.5);
export const PLANETS = [['Mercury', 0.39, 0.206], ['Venus', 0.72, 0.007], ['Earth', 1, 0.017], ['Mars', 1.52, 0.093], ['Jupiter', 5.2, 0.048], ['Saturn', 9.58, 0.054], ['Uranus', 19.2, 0.047], ['Neptune', 30.1, 0.009]];

// X24: a star's life on the main sequence in billions of years, and a galaxy's red shift.
export const starYears = m => 10 * Math.pow(m, -2.5);
export const starEnd = m => m < 8 ? 'white dwarf' : m < 25 ? 'neutron star' : 'black hole';
export const MLY = 3.262;   // millions of light-years in a megaparsec
export const runsAway = p => p.hubble * p.dist / MLY;   // km/s
export const shifted = (p, nm) => nm * (1 + runsAway(p) / 3e5);
export const hubbleAge = H => 977.8 / H;   // billions of years
