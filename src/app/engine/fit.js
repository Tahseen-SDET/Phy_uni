// Least-squares fits for the data notebook. Pure functions.
// linear: y = m x + c with standard errors; proportional: y = k x; power: y = A x^n via log-log.

export function linearFit(xs, ys) {
  const n = xs.length;
  if (n < 2) return null;
  const mx = xs.reduce((a, b) => a + b, 0) / n, my = ys.reduce((a, b) => a + b, 0) / n;
  let sxx = 0, sxy = 0, syy = 0;
  for (let i = 0; i < n; i++) { const dx = xs[i] - mx, dy = ys[i] - my; sxx += dx * dx; sxy += dx * dy; syy += dy * dy; }
  if (sxx === 0) return null;
  const m = sxy / sxx, c = my - m * mx;
  const resid = xs.reduce((a, x, i) => a + Math.pow(ys[i] - (m * x + c), 2), 0);
  const s2 = n > 2 ? resid / (n - 2) : 0;
  const sm = Math.sqrt(s2 / sxx), sc = Math.sqrt(s2 * (1 / n + mx * mx / sxx));
  const r2 = syy === 0 ? 1 : 1 - resid / syy;
  return { kind: 'linear', m, c, sm, sc, r2, n, predict: x => m * x + c };
}

export function proportionalFit(xs, ys) {
  const n = xs.length;
  if (n < 1) return null;
  const sxx = xs.reduce((a, x) => a + x * x, 0), sxy = xs.reduce((a, x, i) => a + x * ys[i], 0);
  if (sxx === 0) return null;
  const k = sxy / sxx;
  const resid = xs.reduce((a, x, i) => a + Math.pow(ys[i] - k * x, 2), 0);
  const sk = n > 1 ? Math.sqrt(resid / (n - 1) / sxx) : 0;
  const my = ys.reduce((a, b) => a + b, 0) / n, syy = ys.reduce((a, y) => a + (y - my) ** 2, 0);
  return { kind: 'proportional', k, sk, r2: syy === 0 ? 1 : 1 - resid / syy, n, predict: x => k * x };
}

export function powerFit(xs, ys) {
  const pts = xs.map((x, i) => [x, ys[i]]).filter(([x, y]) => x > 0 && y > 0);
  if (pts.length < 2) return null;
  const lf = linearFit(pts.map(p => Math.log(p[0])), pts.map(p => Math.log(p[1])));
  if (!lf) return null;
  const A = Math.exp(lf.c), n = lf.m;
  return { kind: 'power', A, n, sn: lf.sm, r2: lf.r2, count: pts.length, predict: x => A * Math.pow(x, n) };
}

// A plain-language reading of a power-law exponent.
export function describeExponent(n, sn = 0) {
  const known = [[1, 'is proportional to'], [2, 'grows with the square of'], [0.5, 'grows with the square root of'], [-1, 'is inversely proportional to'], [-2, 'falls with the inverse square of'], [3, 'grows with the cube of'], [1.5, 'grows as the 3/2 power of'], [-0.5, 'falls with the inverse square root of']];
  const tol = Math.max(0.08, 2 * sn);
  for (const [k, words] of known) if (Math.abs(n - k) <= tol) return { exponent: k, words };
  return { exponent: null, words: `varies as the ${n.toFixed(2)} power of` };
}

export function sig(v, digits = 3) {
  if (!Number.isFinite(v)) return String(v);
  if (v === 0) return '0';
  const a = Math.abs(v);
  if (a >= 1e5 || a < 1e-3) return v.toExponential(digits - 1);
  return String(Number(v.toPrecision(digits)));
}

export function toCsv(columns, rows) {
  const q = s => /[",\n]/.test(String(s)) ? '"' + String(s).replace(/"/g, '""') + '"' : String(s);
  return [columns.map(c => q(c.unit ? `${c.name} (${c.unit})` : c.name)).join(','), ...rows.map(r => r.map(q).join(','))].join('\n');
}

export function parseCsv(text) {
  const lines = String(text).trim().split(/\r?\n/).filter(Boolean);
  if (!lines.length) return null;
  const split = l => { const out = []; let cur = '', q = false; for (let i = 0; i < l.length; i++) { const c = l[i]; if (q) { if (c === '"' && l[i + 1] === '"') { cur += '"'; i++; } else if (c === '"') q = false; else cur += c; } else if (c === '"') q = true; else if (c === ',') { out.push(cur); cur = ''; } else cur += c; } out.push(cur); return out; };
  const head = split(lines[0]).map(h => { const m = h.match(/^(.*?)\s*\(([^)]*)\)\s*$/); return m ? { name: m[1].trim(), unit: m[2].trim() } : { name: h.trim(), unit: '' }; });
  const rows = lines.slice(1).map(split);
  return { columns: head, rows };
}
