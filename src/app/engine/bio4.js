// The numbers behind two animations of the unit on reproduction: budding yeast and a mould (C9), and pollen tubes on their way (C11).
// Simple, rounded models.

// ---------- C9: one parent is enough ----------
export const LIVES = [{ name: 'yeast in sugar water', short: 'yeast' }, { name: 'mould on bread', short: 'mould' }];
export const isMould = p => Math.round(p.kind) === 1;
export const warm = T => T <= 2 || T >= 42 ? 0 : T <= 30 ? ((T - 2) / 28) ** 1.5 : (42 - T) / 12;     // share of the full speed
export const ROOM = 500;                                                 // cells that one gram of sugar can feed, in this small drop
export const doubling = p => warm(p.temp) ? 2 / warm(p.temp) : Infinity; // hours for one doubling: 2 h at 30 °C
export const limitOf = p => Math.max(1, ROOM * p.sugar);
export const yeast = (p, h = p.hours) => { const K = limitOf(p), q = 2 ** (h / doubling(p)); return K <= 1 ? 1 : K * q / (K - 1 + q); };   // doubles while there is plenty, levels off when the sugar runs out
export const LAG = 12;                                                   // hours before the first threads can be seen
export const mouldWide = (p, h = p.hours) => Math.max(0, h - LAG) * 0.7 * warm(p.temp);   // mm across
export const sporesOf = (p, h = p.hours) => { const w = mouldWide(p, h) - 8; return w > 0 ? Math.PI / 4 * w * w * 20000 : 0; };   // the outer 4 mm are too young to make spores
export const cells = p => Math.round(yeast(p)), lifeOut = p => isMould(p) ? mouldWide(p) : cells(p);

// ---------- C11: pollen tubes on their way ----------
export const OVULES = 10, STYLE = 40;                                    // ovules in the ovary; millimetres from the stigma to the first of them
export const tubeSpeed = p => p.temp <= 8 || p.temp >= 40 ? 0 : 2.5 * (p.temp <= 26 ? (p.temp - 8) / 18 : (40 - p.temp) / 14);   // mm per hour, the fastest tube
export const pace = i => 1 - 0.3 * ((i * 7) % 10) / 9;                   // each grain has its own pace, between 70% and 100% of the fastest
export const tubeLength = (p, i = 0, h = p.hours) => Math.min(STYLE + 8, tubeSpeed(p) * pace(i) * h);
export const arrived = (p, h = p.hours) => { let n = 0; for (let i = 0; i < Math.round(p.grains); i++) if (tubeSpeed(p) * pace(i) * h >= STYLE) n++; return n; };
export const seeds = (p, h = p.hours) => Math.min(OVULES, arrived(p, h)); // one tube for each ovule; those that come later find nothing left
