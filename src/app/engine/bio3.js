// The models behind the animations of the unit on tissues, bones and muscles (Grade 9 Biology, weeks 8 to 11): a root with ink
// marks (C5), a stem with its two streams (C6), three kinds of muscle (C7), and an arm with its pair of muscles (C8).

// ---------- C5: where a root grows ----------
// Ink marks stood 1 mm apart, the first one 1 mm behind the tip. Cells are made right behind the tip and stretch within the
// first 5 mm. A mark moves away from the tip the faster, the more growing root lies between the two; behind the zone everything
// stands still and only the tip moves on. At 25 °C the tip moves 0.4 mm an hour, about a centimetre a day.
export const ZONE = 5, MARKS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];        // mm
export const warmth = T => T <= 5 || T >= 42 ? 0 : T <= 27 ? (T - 5) / 22 : (42 - T) / 15;
export const tipSpeed = p => Math.round(p.cut) === 1 ? 0 : 0.44 * warmth(p.temp);   // mm per hour
const pull = s => { const u = Math.min(1, s / ZONE); return u * u * (3 - 2 * u); };  // part of the speed that a mark s mm behind the tip has
// How far each mark lies behind the tip after `hours`. Worked out in steps of a quarter of an hour.
export function marksAt(p, hours = p.hours) {
  const v = tipSpeed(p), dt = 0.25, out = [...MARKS]; for (let t = 0; t < hours - 1e-9; t += dt) { const h = Math.min(dt, hours - t); for (let i = 0; i < out.length; i++) out[i] += v * h * pull(out[i]); } return out;
}
export const gaps = p => { const m = marksAt(p); return m.map((s, i) => i ? s - m[i - 1] : s); };   // mm; the first is from the tip to mark 1
export const grown = p => tipSpeed(p) * p.hours;                      // mm that the whole root has become longer
export const widest = p => Math.max(...gaps(p).slice(1));
export const widestAt = p => { const g = gaps(p).slice(1), w = Math.max(...g); return w < 1.05 ? 0 : g.indexOf(w) + 1; };   // between mark n and n + 1; 0: none

// ---------- C6: water up, food down ----------
// A young tree with up to 200 leaves. Each leaf gives off 2 mL of water an hour in full sun and a tenth of that in the dark, and the
// wood replaces it. Each makes 0.05 g of sugar an hour in full sun, and keeps 0.01 g for itself. The bark carries half of the rest down.
export const CUTS = ['nothing', 'a ring of bark', 'the wood inside'];
export const sunOf = p => p.sun / 100;
export const sapUp = p => Math.round(p.cut) === 2 ? 0 : p.leaves * 2 * (0.1 + 0.9 * sunOf(p));     // mL per hour
export const sugarMade = p => Math.round(p.cut) === 2 ? 0 : p.leaves * 0.05 * sunOf(p);             // g per hour: leaves without water shut their pores
export const sugarDown = p => Math.round(p.cut) === 1 ? 0 : Math.max(0, sugarMade(p) - 0.01 * p.leaves) / 2;
export const fate = p => Math.round(p.cut) === 2 ? 'the leaves wilt within hours' : Math.round(p.cut) === 1 ? 'the leaves stay green, and the roots starve' : sugarDown(p) > 0 ? 'both streams flow' : 'water flows, but there is no sugar to spare';

// ---------- C7: three kinds of muscle ----------
// Pull in per cent of the strongest pull. Muscle on bones pulls hard when told to, and tires; heart muscle beats by itself and
// never tires; the muscle of the gut pulls slowly and can hold for hours.
export const KINDS = [{ name: 'muscle on a bone', short: 'skeletal' }, { name: 'heart muscle', short: 'cardiac' }, { name: 'muscle of the gut', short: 'smooth' }];
export const muscleOf = p => KINDS[Math.round(p.kind)];
export const ATP = 45;                                                // s: time after which a full pull has lost most of its strength
export const strength = (p, t = p.t) => Math.round(p.kind) === 0 ? p.effort * (0.25 + 0.75 * Math.exp(-Math.max(0, t - 5) * (p.effort / 100) ** 2 / ATP)) / 1 : Math.round(p.kind) === 1 ? 60 : 25;
export const beat = t => { const u = (t * 72 / 60) % 1; return u < 0.35 ? Math.sin(Math.PI * u / 0.35) : 0; };   // one heartbeat: pulls for a third of it, rests for two thirds
export const wave = t => 0.5 - 0.5 * Math.cos(2 * Math.PI * t / 20);   // three slow waves in a minute
export const pullAt = (p, t) => Math.round(p.kind) === 0 ? strength(p, t) * Math.min(1, t / 0.2) : Math.round(p.kind) === 1 ? 60 * beat(t) : 25 * wave(t);
export const leftOver = p => 100 * strength(p) / strength(p, 0);      // % of the first pull that is left after t seconds

// ---------- C8: an arm and its pair of muscles ----------
// The elbow is a hinge. The hand is 35 cm from it, the forearm (1.5 kg) has its middle at 15 cm, and the biceps is fixed 4 cm from
// it. `bend` is the angle between upper arm and forearm: 180° straight, 90° bent. The upper arm hangs down.
const G = 9.8, HAND = 0.35, MID = 0.15, FORE = 1.5, AT = 0.04, UP = 0.28;   // m, kg
export const rad = d => d * Math.PI / 180;
export const turning = p => (p.load * HAND + FORE * MID) * G * Math.sin(rad(p.bend));    // N m: most when the forearm is level
export const bicepsLength = p => Math.sqrt(UP * UP + AT * AT - 2 * UP * AT * Math.cos(rad(p.bend)));   // m, from the shoulder to where it is fixed
export const leverArm = p => UP * AT * Math.sin(rad(p.bend)) / bicepsLength(p);          // m, from the hinge to the line of the muscle
export const bicepsPull = p => p.bend >= 179.5 ? 0 : turning(p) / leverArm(p);           // N
export const shorter = p => 100 * (bicepsLength({ bend: 180 }) - bicepsLength(p));       // cm shorter than in a straight arm
// The triceps straightens the arm: it pulls at the short end of the elbow, 2.5 cm behind the hinge. Here the hand pushes down on a
// table as hard as `load` kilograms weigh, and the forearm's own weight helps.
export const tricepsPull = p => Math.max(0, p.load * HAND - FORE * MID) * G / 0.025 * (p.bend >= 179.5 ? 0 : 1);
export const isPush = p => Math.round(p.move) === 1;
export const musclePull = p => isPush(p) ? tricepsPull(p) : bicepsPull(p);               // N
export const working = p => isPush(p) ? 'triceps' : 'biceps', resting = p => isPush(p) ? 'biceps' : 'triceps';
export const timesLoad = p => p.load ? musclePull(p) / (p.load * G) : 0;
