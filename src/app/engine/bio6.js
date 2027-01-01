// The numbers behind the five animations of the unit on the variety of life: a key (C14), a jar of hay and pond water (C15),
// plants on the way from the pond to dry land (C16), how thick a body can be (C17), and warm and cold bodies (C18).
// Simple, rounded models.

// ---------- C14: sorting with a key ----------
const WANTED = 2;                                                        // the kind we look for: number 2 (its answers are no, yes, no, no, …)
export const oneByOne = p => Math.round(p.way) === 1;
export const fits = (i, p, n = Math.round(p.asked)) => oneByOne(p) ? i === WANTED || (i < WANTED ? i : i - 1) >= n : i % 2 ** n === WANTED % 2 ** n;   // is kind i still possible after n answers?
export const possible = (p, n = Math.round(p.asked)) => { let k = 0; for (let i = 0; i < Math.round(p.kinds); i++) if (fits(i, p, n)) k++; return k; };
export const needed = p => oneByOne(p) ? Math.round(p.kinds) - 1 : Math.ceil(Math.log2(Math.round(p.kinds)) - 1e-9);

// ---------- C15: a jar with hay and pond water ----------
const runs = new Map(), DT = 0.01;
function run(hay, boiled) {                                              // food, bacteria (millions in a millilitre), paramecia (in a millilitre), every 0.1 day
  const k = `${hay}|${boiled}`; if (runs.has(k)) return runs.get(k);
  let F = 5 * hay, B = boiled ? 0 : 0.1, P = boiled ? 0 : 1; const out = [[B, P]];
  for (let i = 1; i <= 1400; i++) { const grow = 3 * B * F / (F + 2), eat = 0.05 * P * B / (B + 3); F = Math.max(0, F - grow * DT); B = Math.max(0, B + (grow - eat) * DT); P = Math.max(0, P + (26 * eat - 0.12 * P) * DT); if (i % 10 === 0) out.push([B, P]); }
  runs.set(k, out); return out;
}
const pick = j => (p, d = p.day) => { const r = run(p.hay, Math.round(p.boil) === 1), x = Math.max(0, Math.min(140, d * 10)), i = Math.min(139, Math.floor(x)); return r[i][j] + (r[i + 1][j] - r[i][j]) * (x - i); };
export const bacteria = pick(0), slippers = pick(1);

// ---------- C16: from the pond to dry land ----------
export const GREEN = [{ name: 'algae', need: 29.9 }, { name: 'mosses', need: 12 }, { name: 'ferns', need: 6 }, { name: 'pines', need: 1.5 }, { name: 'plants with flowers', need: 1 }];   // wet days a month that the group needs
export const wetDays = (rain, x) => rain + (30 - rain) * Math.exp(-x / 10);   // near the pond the ground is always wet; farther away only rain wets it
export const reach = (rain, need) => rain >= need ? 100 : Math.max(0, Math.min(100, -10 * Math.log((need - rain) / (30 - rain))));   // metres from the pond; the picture ends at 100 m
export const spreads = p => reach(p.rain, GREEN[Math.round(p.group)].need);

// ---------- C17: how thick can a body be? ----------
export const PLANS = [{ name: 'flat and solid', like: 'a flatworm', max: 1 }, { name: 'round and solid', like: 'a sausage', max: Math.SQRT2 }, { name: 'a bag with thin walls', like: 'a hydra', max: 10 }, { name: 'with blood in pipes', like: 'an earthworm', max: 1000 }];   // thickness in mm at which the innermost cell gets no oxygen any more
export const innermost = p => Math.max(0, 100 * (1 - (p.thick / PLANS[Math.round(p.plan)].max) ** 2));   // oxygen at the innermost cell, per cent of that in the water
export const deepest = p => Math.min(1, PLANS[Math.round(p.plan)].max / p.thick);   // share of the way in that oxygen can go

// ---------- C18: warm and cold bodies ----------
export const WARM = 41;                                                  // °C inside a sparrow
export const lizard = p => p.air + (Math.round(p.sun) ? 8 : 0);          // a lizard is as warm as the air, or 8 °C warmer on a stone in the sun
export const birdFood = (p, air = p.air) => Math.max(3, 2.5 * (WARM - air) / p.coat);   // grams of seeds a day for a sparrow of 25 g; 3 g even when it is warm
export const lizardFood = (p, air = p.air) => { const T = air + (Math.round(p.sun) ? 8 : 0); return T < 5 || T > 45 ? 0 : 0.4 * 2 ** ((T - 30) / 10); };   // grams of insects a day for a lizard of 25 g
