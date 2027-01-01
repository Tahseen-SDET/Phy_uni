// The numbers behind the second set of biology animations, the unit on cells: from a leaf down to a ribosome (C1), a microscope
// to use (T1), the two lenses inside it (A1), a cell that divides (C4), and two dots that merge (A2).

// ---------- C1: from a leaf down to a ribosome ----------
// The width of the view, in steps of 1, 2, 5. The picture is `screen` cm wide, 10 cm to begin with.
export const WIDTHS = [0.1, 0.05, 0.02, 0.01, 5e-3, 2e-3, 1e-3, 5e-4, 2e-4, 1e-4, 5e-5, 2e-5, 1e-5, 5e-6, 2e-6, 1e-6, 5e-7, 2e-7, 1e-7];   // m
// A length in words, with the unit that suits it: 0.0002 m is "200 µm".
export function long(m) { const n = v => String(Number(v.toPrecision(3))); return m >= 1 ? `${n(m)} m` : m >= 0.00999 ? `${n(m * 100)} cm` : m >= 0.000999 ? `${n(m * 1e3)} mm` : m >= 0.999e-6 ? `${n(m * 1e6)} µm` : `${n(m * 1e9)} nm`; }
export const widthOf = p => WIDTHS[Math.round(p.view)];
export const UNDER = [{ name: 'a leaf', cell: 'a leaf cell', size: 50e-6 }, { name: 'the inside of a cheek', cell: 'a cheek cell', size: 60e-6 }, { name: 'curd', cell: 'a bacterium', size: 2e-6 }];
export const underOf = p => UNDER[Math.round(p.what)];
export const enlarged = p => p.screen / 100 / widthOf(p);
export const across = p => widthOf(p) / underOf(p).size;              // cells side by side across the view
export const cellCm = p => p.screen * underOf(p).size / widthOf(p);         // how long one cell is in the picture, in cm
// The eye parts points that lie 0.1 mm from each other, light 0.2 µm, electrons 0.2 nm. A view needs about fifty points across to
// show anything, and far more to show it well.
export const toolFor = p => widthOf(p) > 4.9e-3 ? 0 : widthOf(p) > 4.9e-5 ? 1 : 2;
export const TOOLS = ['your own eye', 'a light microscope', 'an electron microscope'];

// ---------- T1: a microscope to use ----------
// The eyepiece makes things 10 times as large; its field stop shows 20 mm of the image that the objective makes.
export const OBJ = [4, 10, 40], SAMPLE = [{ name: 'onion skin', size: 0.25 }, { name: 'cheek cells', size: 0.06 }];   // mm
const SHARP = [14, 6, 1.5], LAMP = [25, 45, 80];
export const objOf = p => OBJ[Math.round(p.obj)];
export const sampleOf = p => SAMPLE[Math.round(p.sample)];
export const total = p => 10 * objOf(p);
export const field = p => 20 / objOf(p);                              // mm across
export const inView = p => field(p) / sampleOf(p).size;
export const blurOf = p => Math.max(0, Math.abs(p.focus - 50) - SHARP[Math.round(p.obj)]);   // 0 is sharp
export const lightOf = p => p.light - LAMP[Math.round(p.obj)];         // below −20 too dark, above 20 too bright
export const viewWords = p => blurOf(p) > 0 ? 'blurred' : lightOf(p) < -20 ? 'too dark' : lightOf(p) > 20 ? 'too bright' : 'sharp and clear';

// ---------- A1: two lenses in a row ----------
export const OBJS = [4, 10, 40, 100], EYES = [5, 10, 15, 20], NA = [0.1, 0.25, 0.65, 1.25];
export const mObj = p => OBJS[Math.round(p.obj)], mEye = p => EYES[Math.round(p.eye)];
export const power = p => mObj(p) * mEye(p);
export const midMm = p => p.size * mObj(p) / 1000;                    // the image inside the tube, mm
export const seenMm = p => p.size * power(p) / 1000;                  // as large as it looks, mm
export const finest = p => 0.275 / NA[Math.round(p.obj)];             // µm: half a wavelength of green light ÷ the aperture of the lens
export const gapSeen = p => finest(p) * power(p) / 1000;              // that gap in what you see, mm
export const fits = p => gapSeen(p) < 0.1 ? -1 : gapSeen(p) > 0.26 ? 1 : 0;   // the eye needs 0.1 mm; far more shows nothing new

// ---------- C4: a cell that divides ----------
export const isMeiosis = p => Math.round(p.kind) === 1;
export const perCell = p => isMeiosis(p) ? p.pairs : 2 * p.pairs;     // chromosomes in each new cell
export const newCells = p => isMeiosis(p) ? 4 : 2;
export const combos = p => Math.pow(2, p.pairs);                      // kinds of egg or sperm cells that the pairs allow
export const STAGES = [[[0.16, 'each chromosome is one thread'], [0.36, 'each one has been copied'], [0.53, 'they line up in the middle'], [0.76, 'the two copies part'], [0.95, 'the cell is pinched in two'], [1.01, 'two cells, each with the full number']],
  [[0.1, 'each chromosome is one thread'], [0.24, 'each one has been copied'], [0.36, 'partners line up side by side'], [0.52, 'the partners part'], [0.62, 'two cells with half the number'], [0.72, 'they line up once more'], [0.88, 'the two copies part'], [1.01, 'four cells with half the number']]];
export const stage = p => STAGES[isMeiosis(p) ? 1 : 0].find(([e]) => p.t / 100 < e)[1];

// ---------- A2: two dots or one? ----------
export const GAPS = [1e-10, 2e-10, 5e-10, 1e-9, 2e-9, 5e-9, 1e-8, 2e-8, 5e-8, 1e-7, 2e-7, 5e-7, 1e-6, 2e-6, 5e-6, 1e-5, 2e-5, 5e-5, 1e-4, 2e-4, 5e-4, 1e-3];   // m
export const gapOf = p => GAPS[Math.round(p.gap)];
export const limit = p => [1e-4, p.wave * 1e-9 / 2.7, 2e-10][Math.round(p.tool)];   // m: eye at 25 cm; light with the best lens; electrons
export const limitUm = p => limit(p) * 1e6;
// How dark the dots stay against the space between them: two blurred spots added up, 26% at the limit itself.
export const shadeAt = (x, gap, lim) => { const s = lim / 2.8, f = d => Math.exp(-d * d / (2 * s * s)); return f(x - gap / 2) + f(x + gap / 2); };
export const dip = p => { const g = gapOf(p), l = limit(p); return 100 * Math.max(0, 1 - shadeAt(0, g, l) / shadeAt(g / 2, g, l)); };
export const areTwo = p => gapOf(p) >= 0.999 * limit(p) || dip(p) >= 20;
const LIKE = [[1.5e-10, 'the width of an atom'], [1.5e-9, 'a few atoms'], [3e-9, 'the width of a DNA thread'], [1.2e-8, 'the thickness of a cell membrane'], [3e-8, 'the width of a ribosome'], [1.5e-7, 'the width of a virus'], [2.5e-7, 'the width of a large virus'], [6e-7, 'the width of a thin bacterium'], [3e-6, 'the length of a bacterium'], [1.2e-5, 'the width of a red blood cell'], [2.5e-5, 'the width of a small animal cell'], [1.2e-4, 'the width of a hair'], [1.1e-3, 'a grain of sand']];
export const like = p => LIKE.find(([m]) => gapOf(p) <= m)[1];
