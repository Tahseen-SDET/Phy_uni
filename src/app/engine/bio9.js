// The numbers behind the animations of the optional lessons X9 to X12 of Grade 9 Biology: the skin in heat and cold (X9), an illness in a
// class (X10), antibodies that remember (X11), and bacteria under a medicine (X12).

const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
// ---------- X9: the skin keeps the body at 37 °C ----------
// A body of 60 kg in light clothes. Its skin lets 6 watts through for each degree with narrow blood vessels, 14 with wide ones; a gram of sweat
// takes 2400 joules with it, and damp air takes up less of it.
export const WORK = [{ name: 'sitting', made: 75 }, { name: 'walking', made: 250 }, { name: 'running', made: 600 }], NARROW = 6, WIDE = 14;
export const made = p => WORK[Math.round(p.work)].made;                                              // watts
export const passes = p => { const d = 34 - p.air; return d <= 0 ? WIDE : clamp(made(p) / d, NARROW, WIDE); };   // watts for each degree: how wide the vessels are
export const through = p => passes(p) * (34 - p.air);                                               // watts that leave through the skin; below 0 they come in
const steam = T => 0.61 * Math.exp(17.3 * T / (T + 237.3));                                            // kPa, air full of water
export const sweatMost = p => Math.max(0, 130 * (5.6 - p.damp / 100 * steam(p.air)));                // watts, the most that can dry off
export const sweatNeed = p => Math.max(0, made(p) - through(p));
export const cooled = p => Math.min(sweatNeed(p), sweatMost(p));                                     // watts taken away by sweat that dries
export const sweat = p => (sweatNeed(p) > cooled(p) + 1e-9 ? sweatNeed(p) : cooled(p)) * 3600 / 2400;   // g in an hour: what doesn't dry runs off
export const shiver = p => Math.min(250, Math.max(0, through(p) - made(p)));                        // watts more from muscles that tremble
export const drift = p => (made(p) + shiver(p) - through(p) - cooled(p)) * 3600 / 210000;            // °C in an hour

// ---------- X10: an illness goes through a class ----------
// 40 children, one is ill on day 0. Each is catching for 4 days. At each meeting the germ is passed on with a chance of 6%, or 3% with clean hands; whoever
// stays at home when ill is in class for 1½ days only. After the illness a child is safe.
export const CLASS = 40, DAYS = 4;
export const passesOn = p => p.meet * (Math.round(p.hands) ? 0.03 : 0.06) * (Math.round(p.home) ? 1.5 : DAYS);   // how many one ill child infects at the start
const STEP = 0.1, memo = new Map();
export function course(p) {                                              // for each tenth of a day: [never ill so far, ill now]
  const key = passesOn(p).toFixed(4), old = memo.get(key); if (old) return old;
  let s = CLASS - 1, i = 1; const out = [[s, i]], b = passesOn(p) / DAYS;
  for (let d = 0; d < 60; d += STEP) { const n = b * s * i / CLASS * STEP, r = i / DAYS * STEP; s -= n; i += n - r; out.push([s, i]); }
  if (memo.size > 80) memo.clear(); memo.set(key, out); return out;
}
export const ill = (p, d = p.day) => course(p)[Math.round(d / STEP)][1];
export const sofar = (p, d = p.day) => CLASS - course(p)[Math.round(d / STEP)][0];                 // have been ill by day d

// ---------- X11: antibodies ----------
// What stands before the germ comes on day "gap": nothing, a vaccine on day 0, or ready antibodies from another body on day 0. Units of our own.
export const BEFORE = ['nothing', 'a vaccine on day 0', 'ready antibodies on day 0'];
const rise = (t, lag, top, slow, half) => t <= lag ? 0 : top * (1 - Math.exp(-(((t - lag) / slow) ** 2))) * 0.5 ** (Math.max(0, t - lag - 2 * slow) / half);
export function antibodies(p, d = p.day) {
  const b = Math.round(p.before), t = d - p.gap, first = b === 1 ? rise(d, 5, 100, 4, 25) : b === 2 ? 150 * 0.5 ** (d / 8) : 0;
  return first + (t <= 0 ? 0 : b === 1 && p.gap >= 10 ? rise(t, 1, 1000, 3, 40) : rise(t, 5, 100, 4, 25));   // memory cells need ten days to form
}
const germMemo = new Map();
function germRun(p) {
  const key = Math.round(p.before) + ':' + p.gap, old = germMemo.get(key); if (old) return old;
  const out = []; let g = 1; for (let t = 0; t <= 80; t += 0.05) { out.push(g); g *= Math.exp((1.6 - 0.06 * antibodies(p, p.gap + t)) * 0.05); if (g < 0.05) g = 0; }
  if (germMemo.size > 200) germMemo.clear(); germMemo.set(key, out); return out;
}
export const germs = (p, d = p.day) => d < p.gap ? 0 : germRun(p)[Math.round((d - p.gap) / 0.05)] || 0;    // thousands in a drop
export const SICK = 500, isSick = (p, d = p.day) => germs(p, d) >= SICK;
export const daysSick = p => germRun(p).filter(g => g >= SICK).length * 0.05;

// ---------- X12: bacteria under a medicine ----------
// A million bacteria, some of them tough. The medicine takes 98% of the ordinary ones in a day, and 68% of the tough ones. Without it they grow
// threefold in a day until there are a million again. Fewer than one: gone.
export const MILLION = 1e6, TOUGHS = [0, 1000, 100000];                  // tough ones at the start: none, one in a thousand, one in ten
export function colony(p, d = p.day) {
  const b0 = TOUGHS[Math.round(p.tough)], on = Math.min(d, p.course), off = Math.max(0, d - p.course); if (!p.course) return [MILLION - b0, b0];
  let a = (MILLION - b0) * Math.exp(-4 * on), b = b0 * Math.exp(-1.15 * on); if (a < 1) a = 0; if (b < 1) b = 0;
  if (off && a + b) { const e = Math.exp(1.1 * off), k = Math.min(1, MILLION / ((a + b) * e)); a *= e * k; b *= e * k; }
  return [a, b];
}
export const toughShare = (p, d = p.day) => { const [a, b] = colony(p, d); return a + b ? 100 * b / (a + b) : 0; };
export const alive = (p, d = p.day) => { const [a, b] = colony(p, d); return a + b; };
