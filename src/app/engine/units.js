// Unit parsing and conversion with SI dimension vectors.
// dims order: [m, kg, s, A, K, mol]
const D = (m = 0, kg = 0, s = 0, A = 0, K = 0, mol = 0) => [m, kg, s, A, K, mol];
const BASE = {
  m: [1, D(1)], g: [1e-3, D(0, 1)], s: [1, D(0, 0, 1)], A: [1, D(0, 0, 0, 1)], K: [1, D(0, 0, 0, 0, 1)], mol: [1, D(0, 0, 0, 0, 0, 1)],
  min: [60, D(0, 0, 1)], h: [3600, D(0, 0, 1)], hr: [3600, D(0, 0, 1)], day: [86400, D(0, 0, 1)], yr: [3.156e7, D(0, 0, 1)], year: [3.156e7, D(0, 0, 1)], years: [3.156e7, D(0, 0, 1)],
  N: [1, D(1, 1, -2)], dyne: [1e-5, D(1, 1, -2)], erg: [1e-7, D(2, 1, -2)], hp: [746, D(2, 1, -3)], dyn: [1e-5, D(1, 1, -2)], kgf: [9.8, D(1, 1, -2)], gf: [9.8e-3, D(1, 1, -2)], J: [1, D(2, 1, -2)], W: [1, D(2, 1, -3)], Pa: [1, D(-1, 1, -2)], Hz: [1, D(0, 0, -1)],
  C: [1, D(0, 0, 1, 1)], V: [1, D(2, 1, -3, -1)], Ω: [1, D(2, 1, -3, -2)], ohm: [1, D(2, 1, -3, -2)], ohms: [1, D(2, 1, -3, -2)],
  L: [1e-3, D(3)], l: [1e-3, D(3)], eV: [1.602176634e-19, D(2, 1, -2)], cal: [4.184, D(2, 1, -2)], Wh: [3600, D(2, 1, -2)],
  t: [1000, D(0, 1)], tonne: [1000, D(0, 1)], u: [1.66054e-27, D(0, 1)], T: [1, D(0, 1, -2, -1)], atm: [101325, D(-1, 1, -2)], bar: [1e5, D(-1, 1, -2)],
  AU: [1.496e11, D(1)], ly: [9.461e15, D(1)], pc: [3.086e16, D(1)], Mpc: [3.086e22, D(1)],
  // fps units (A1): foot, inch, yard, mile, pound and miles per hour.
  ft: [0.3048, D(1)], foot: [0.3048, D(1)], feet: [0.3048, D(1)], inch: [0.0254, D(1)], inches: [0.0254, D(1)], yd: [0.9144, D(1)],
  mile: [1609.344, D(1)], miles: [1609.344, D(1)], lb: [0.45359237, D(0, 1)], lbs: [0.45359237, D(0, 1)], mph: [0.44704, D(1, 0, -1)],
  '°': [Math.PI / 180, D()], deg: [Math.PI / 180, D()], rad: [1, D()], '%': [0.01, D()], ppm: [1e-6, D()],
  '°C': [1, D(0, 0, 0, 0, 1), 273.15], degC: [1, D(0, 0, 0, 0, 1), 273.15],
  '°F': [5 / 9, D(0, 0, 0, 0, 1), 459.67], degF: [5 / 9, D(0, 0, 0, 0, 1), 459.67]   // a kelvin is 9/5 of a Fahrenheit degree (X8)
};
const PREFIX = { f: 1e-15, p: 1e-12, n: 1e-9, µ: 1e-6, u: 1e-6, μ: 1e-6, m: 1e-3, c: 1e-2, d: 1e-1, h: 1e2, k: 1e3, M: 1e6, G: 1e9, T: 1e12 };
const SUP = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-' };

function lookup(sym) {
  if (BASE[sym]) return BASE[sym];
  for (const [pre, f] of Object.entries(PREFIX)) {
    if (sym.startsWith(pre) && sym.length > pre.length) {
      const b = BASE[sym.slice(pre.length)];
      if (b && !b[2] && !['°', '%', 'deg', 'rad', 'min', 'h', 'day', 'yr', 'year', 'years', 'AU', 'ly', 'atm', 't', 'tonne'].includes(sym.slice(pre.length))) return [f * b[0], b[1]];
    }
  }
  return null;
}

// Parse a unit string such as "m/s^2", "kg·m⁻³", "km/h", "N m", "g/cm³". Returns {factor, dims, offset} or null.
export function parseUnit(str) {
  let s = String(str || '').trim().replace(/[()]/g, ' ').replace(/([a-zA-Z])°/g, '$1 °').replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+/g, m => '^' + [...m].map(c => SUP[c]).join(''))
    .replace(/\s*\*\s*|\s*·\s*|\s*⋅\s*/g, ' ').replace(/\s*\/\s*/g, '/').replace(/\bper\b/g, '/');
  s = s.trim();
  if (!s) return { factor: 1, dims: D(), offset: 0 };
  if (s === '°C' || s === 'degC') return { factor: 1, dims: D(0, 0, 0, 0, 1), offset: 273.15 };
  if (s === '°F' || s === 'degF') return { factor: 5 / 9, dims: D(0, 0, 0, 0, 1), offset: 459.67 };
  let factor = 1, dims = D(), sign = 1;
  const parts = s.split(/(\/)/);
  for (const part of parts) {
    if (part === '/') { sign = -1; continue; }
    for (const tok of part.split(/\s+/).filter(Boolean)) {
      const m = tok.match(/^([^\^\d-]+?)(?:\^?(-?\d+))?$/);
      if (!m) return null;
      const u = lookup(m[1]);
      if (!u) return null;
      const exp = (m[2] ? parseInt(m[2], 10) : 1) * sign;
      factor *= Math.pow(u[0], exp);
      dims = dims.map((d, i) => d + u[1][i] * exp);
    }
  }
  return { factor, dims, offset: 0 };
}

// How a unit is shown: m/s^2 as m/s², cm^3 as cm³.
const UP = Object.fromEntries(Object.entries(SUP).map(([a, b]) => [b, a]));
export const showUnit = u => String(u || '').replace(/\^(-?\d+)/g, (m, d) => [...d].map(c => UP[c]).join(''));
// A column of a table is shown with the same number of decimals all the way down (0.1 beside 0.15 becomes 0.10), unless
// its values differ too much in size for that. Words and whole numbers stay as they are.
export function evenDecimals(rows) {
  const places = v => (/^-?\d+\.(\d+)$/.exec(String(v)) || ['', ''])[1].length;
  const cols = (rows[0] || []).map((_, j) => {
    const col = rows.map(r => r[j]).filter(v => typeof v === 'number' && v !== 0).map(Math.abs), n = Math.max(0, ...rows.map(r => typeof r[j] === 'number' ? places(r[j]) : 0));
    return n && n <= 4 && Math.max(...col) <= 10 * Math.min(...col) ? n : 0;
  });
  return rows.map(r => r.map((v, j) => typeof v === 'number' && cols[j] ? v.toFixed(cols[j]) : v));
}
export const sameDims = (a, b) => a.dims.every((d, i) => Math.abs(d - b.dims[i]) < 1e-9);

// Split learner input like "36 m", "3.6e1m", "12.5 m/s²", "-4", "2,500 J" into {value, unit}.
export function splitQuantity(input) {
  const s = String(input || '').trim().replace(/(\d),(\d{3})\b/g, '$1$2').replace(/−/g, '-').replace(/×\s*10\^?/g, 'e').replace(/x\s*10\^/gi, 'e');
  const m = s.match(/^([-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?)\s*(.*)$/i);
  if (!m) return null;
  return { value: parseFloat(m[1]), unit: m[2].trim() };
}

// Convert value from unit a to unit b (strings). Returns number or null if incompatible.
export function convert(value, from, to) {
  const a = parseUnit(from), b = parseUnit(to);
  if (!a || !b || !sameDims(a, b)) return null;
  const si = (value + (a.offset || 0)) * a.factor;
  return si / b.factor - (b.offset || 0);
}
