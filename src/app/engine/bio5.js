// The numbers behind the animations of C12 and C13: the days of the menstrual cycle, and a baby from one cell to birth. Simple, rounded models.

// ---------- C12: the days of the cycle ----------
export const LUTEAL = 14, PERIOD = 5;                                    // from ovulation to the next period it is nearly always about 14 days
export const ovulation = p => Math.round(p.length) - LUTEAL;             // day on which the egg leaves the ovary
export const lining = (p, d = p.day) => { const o = ovulation(p), L = Math.round(p.length); if (Math.round(p.met) === 1 && d > o) return Math.min(13, 9 + 4 * (d - o) / 8); return d <= 1 ? 9 : d <= PERIOD ? 9 - 7 * (d - 1) / (PERIOD - 1) : d <= o ? 2 + 7 * (d - PERIOD) / (o - PERIOD) : d <= o + 8 ? 9 + 3 * (d - o) / 8 : 12 - 3 * (d - o - 8) / (L - o - 8); };   // mm
export const phase = p => { const d = Math.round(p.day), o = ovulation(p); return d <= PERIOD ? 'the lining leaves the body: the period' : d < o ? 'an egg ripens, and the lining grows again' : d === o ? 'ovulation: the egg leaves the ovary' : Math.round(p.met) === 1 ? (d < o + 7 ? 'the fertilised egg divides and travels' : 'the young embryo has settled in the lining') : d <= o + 1 ? 'the egg waits in the tube for about a day' : 'the egg is gone, and the lining waits'; };
export const nextPeriod = p => Math.round(p.met) === 1 ? 0 : Math.round(p.length) + 1;   // counted from day 1; 0: none

// ---------- C13: from one cell to a baby ----------
// Weeks since fertilisation; lengths from crown to heel in cm, masses in grams: rounded from growth tables.
export const GROWTH = [[0, 0.01, 0], [2, 0.02, 0], [4, 0.5, 0.02], [6, 1.6, 1], [8, 4, 5], [10, 7, 20], [12, 11, 50], [14, 15, 110], [16, 19, 200], [18, 23, 300], [20, 27, 430], [22, 31, 620], [24, 34, 850], [26, 37, 1100], [28, 39, 1400], [30, 42, 1750], [32, 45, 2150], [34, 47, 2600], [36, 49, 3000], [38, 51, 3400]];
export const grow = (week, k) => { const i = Math.min(GROWTH.length - 2, Math.max(0, GROWTH.findIndex((g, j) => j + 1 < GROWTH.length && week <= GROWTH[j + 1][0]))), a = GROWTH[i], b = GROWTH[i + 1], u = (week - a[0]) / (b[0] - a[0]); return a[k] + (b[k] - a[k]) * u; };
export const babyLong = p => grow(p.week, 1), babyMass = p => grow(p.week, 2);
export const stageOf = p => p.week < 0.1 ? 'zygote' : p.week < 1 ? 'ball of cells' : p.week < 9 ? 'embryo' : p.week < 38 ? 'foetus' : 'baby, ready to be born';
export const third = p => p.week < 11 ? 1 : p.week < 25 ? 2 : 3;         // trimester
export const NEWS = [[0, 'One cell: the zygote.'], [1, 'A ball of about a hundred cells settles in the lining of the womb.'], [3, 'The heart begins to beat.'], [6, 'Arms and legs are buds; the brain grows fast.'], [9, 'All the organs are there, tiny. From now on it is called a foetus.'], [12, 'It moves, too gently for the mother to feel.'], [16, 'The mother begins to feel its kicks.'], [20, 'It sleeps and wakes, and hears sounds from outside.'], [26, 'Its lungs are getting ready for air.'], [32, 'It puts on fat, which will keep it warm.'], [36, 'Most babies now lie with the head down.']];
export const news = p => NEWS.filter(n => p.week >= n[0]).at(-1)[1];
