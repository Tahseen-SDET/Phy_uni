// Predictions: the part the page needs at the start. The models themselves (predict.js, with the numbers behind every
// animation) come with the later file, like the animations, and are put into these two tables when it arrives.
export const MODELS = {}, OUTPUTS = {};
const lcFirst = s => /^[A-Z]{2}/.test(s) ? s : s.charAt(0).toLowerCase() + s.slice(1);   // "UV index" keeps its letters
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
// A slider's value as the learner reads it: "20 g", or the name of its stop ("500 nm: milk fat").
export const sayValue = (row, v, fmt = String) => row && row[7] === 'steps' ? row[8][v] : String(fmt(v)).replace(/^-/, '−') + (row && row[6] || '');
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
  // A prediction is about one slider: a switch flipped since then (the string cut, say) is put back for the comparison.
  const base = params(sim); for (const r of SIM_CONTROLS[sim] || []) if (r[7] === 'switch' && r[0] !== control) base[r[0]] = r[4];
  const ya = o.f({ ...base, [control]: a }), yb = o.f({ ...base, [control]: b });
  const tol = Math.max(1e-9, Math.abs(ya) * 0.01);
  return { from: ya, to: yb, dir: Math.abs(yb - ya) <= tol ? 'same' : yb > ya ? 'up' : 'down' };
}
