// The numbers behind the first animations of Grade 9 Biology: a protein on its way out of a cell (C2), a cell in salt water
// (C3), and pollen on its way to the next flower (C10).

// ---------- C2: a protein's way out of the cell ----------
// A batch of protein is made on the rough ER in one short moment and then followed, as George Palade's group did in the 1960s:
// from the ER to the Golgi body, into vesicles, and out. Each step passes on a fixed share a minute; all of them need energy.
export const OFF = ['nothing', 'the nucleus', 'the ribosomes', 'the Golgi body'];
const K = [0.06, 0.05, 0.022];
const off = p => OFF[Math.round(p.off || 0)];
const rates = p => { const e = (p.energy ?? 100) / 100; return [off(p) === 'the Golgi body' ? 0 : K[0] * e, K[1] * e, K[2] * e]; };
// The percentage in each place after t minutes: [ER, Golgi body, vesicles, outside].
export function whereAt(p, t = p.t) {
  if (off(p) === 'the ribosomes') return [0, 0, 0, 0];
  const [a, b, c] = rates(p); if (!a) return [100, 0, 0, 0];
  const A = Math.exp(-a * t), B = Math.exp(-b * t), C = Math.exp(-c * t), er = A, go = a / (b - a) * (A - B), ve = a * b * (A / ((b - a) * (c - a)) + B / ((a - b) * (c - b)) + C / ((a - c) * (b - c)));
  return [er, go, ve, 1 - er - go - ve].map(v => Math.max(0, 100 * v));
}
export const inEr = p => whereAt(p)[0], inGolgi = p => whereAt(p)[1], inVesicles = p => whereAt(p)[2], leftCell = p => whereAt(p)[3];
export const offName = off;

// ---------- C3: a cell in salt water ----------
// 0.9 g of salt in 100 mL is as strong as the inside of both cells. Outside is weaker: water goes in. Stronger: water goes out.
// A potato strip after an hour (its walls let it grow by about a tenth and no more), a red blood cell after a minute (it has no
// wall, and bursts when it is about 1.6 times as large). Boiling destroys the membrane, and osmosis stops.
export const EVEN = 0.9, BURST = 1.6;
export const isPotato = p => Math.round(p.cell) === 0;
const volume = salt => 0.4 + 0.6 * EVEN / Math.max(salt, 0.01);                                  // of a red blood cell, 1 = as it was
export const bursts = p => !isPotato(p) && !p.boiled && volume(p.salt) > BURST;
export function change(p) {                                                                          // in per cent
  if (Math.round(p.boiled || 0)) return 0;
  if (!isPotato(p)) return 100 * (Math.min(BURST, volume(p.salt)) - 1);
  return p.salt <= EVEN ? 9 * (1 - p.salt / EVEN) : -40 * (1 - EVEN / p.salt);
}
export const waterWay = p => { const c = change(p); return Math.abs(c) < 0.5 ? 0 : Math.sign(c); };   // 1 in, −1 out, 0 both ways alike
export const finalG = p => 20 * (1 + change(p) / 100);                                               // a strip of 20 g

// ---------- C10: pollen on its way ----------
// The wind scatters a plant's pollen; the model spreads it evenly over the circle that reaches the next flower. A bee carries
// pollen straight there, so the distance hardly matters to it.
export const byBee = p => Math.round(p.how) === 0;
export const BEE = 40;
export const windGrains = (made, d, area) => made * 1e6 * area / (Math.PI * Math.pow(d * 1000, 2));  // made in millions, d in m, area in mm²
export const onStigma = p => byBee(p) ? BEE : windGrains(p.made, p.d, p.area);
export const neededM = p => 1 / windGrains(1, p.d, p.area);                                          // millions of grains for one to land
