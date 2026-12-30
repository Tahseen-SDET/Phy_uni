// A board's path through a year (the board switch): its weeks named by their codes, grouped in units (36 in physics, fewer in chemistry). Every week keeps
// its own number whatever the path, so changing board or order never touches saved progress. Pure functions.
// A path is a list of units [{ key, weeks: ['C5', 'X5', 'O16'] }]; 'O' + number is an open week.
export const PATH_WEEKS = 36;
const FIRST_SPARE = 301;   // open weeks that belong only to a path
export const isOpenCode = c => /^O\d+$/.test(c);
export const codesOf = units => units.flatMap(u => u.weeks);
const copy = units => units.map(u => ({ key: u.key, weeks: [...u.weeks] }));
const tidy = units => units.filter(u => u.weeks.length);

// An open week that is not on the path yet: one the board's own path has, or a spare one.
export function spareOpen(units, base = []) {
  const used = new Set(codesOf(units));
  const own = codesOf(base).find(c => isOpenCode(c) && !used.has(c)); if (own) return own;
  for (let n = FIRST_SPARE; ; n++) if (!used.has('O' + n)) return 'O' + n;
}

// The order a parent saved, checked against today's weeks: unknown and repeated codes go, and the path is brought
// back to its length with open weeks at its end. Nothing usable saved: the board's own order.
export function applySaved(base, saved, known) {
  if (!Array.isArray(saved) || !saved.length) return copy(base);
  const keys = new Set(base.map(u => u.key)), seen = new Set(), out = [];
  for (const u of saved) {
    if (!u || !keys.has(u.key) || out.some(x => x.key === u.key) || !Array.isArray(u.weeks)) continue;
    const weeks = u.weeks.filter(c => typeof c === 'string' && (isOpenCode(c) || known.has(c)) && !seen.has(c) && seen.add(c));
    if (weeks.length) out.push({ key: u.key, weeks });
  }
  if (!out.some(u => u.weeks.some(c => !isOpenCode(c)))) return copy(base);
  const last = out[out.length - 1], size = codesOf(base).length || PATH_WEEKS;   // as long as the board's own path
  while (codesOf(out).length < size) last.weeks.push(spareOpen(out, base));
  for (let extra = codesOf(out).length - size; extra > 0; extra--) {
    const u = [...out].reverse().find(x => x.weeks.some(isOpenCode)) || out[out.length - 1], i = u.weeks.map(isOpenCode).lastIndexOf(true);
    u.weeks.splice(i < 0 ? u.weeks.length - 1 : i, 1);
  }
  return tidy(out);
}

// One week earlier (-1) or later (1). At the edge of a unit it joins the unit next to it.
export function moveWeek(units, code, dir) {
  const out = copy(units), i = out.findIndex(u => u.weeks.includes(code)); if (i < 0) return out;
  const w = out[i].weeks, k = w.indexOf(code), to = k + dir;
  if (to >= 0 && to < w.length) { w.splice(k, 1); w.splice(to, 0, code); return out; }
  const next = out[i + dir]; if (!next) return out;
  w.splice(k, 1); if (dir < 0) next.weeks.push(code); else next.weeks.unshift(code);
  return tidy(out);
}
export function moveUnit(units, key, dir) {
  const out = copy(units), i = out.findIndex(u => u.key === key), j = i + dir;
  if (i < 0 || j < 0 || j >= out.length) return out;
  [out[i], out[j]] = [out[j], out[i]];
  return out;
}
// A week taken off the path leaves an open week in its place; a week put on the path takes an open week's place:
// the first one after the week it builds on, or else the first of all.
export function takeOut(units, code, base) {
  const out = copy(units), u = out.find(x => x.weeks.includes(code)); if (!u || isOpenCode(code)) return out;
  u.weeks[u.weeks.indexOf(code)] = spareOpen(units, base);
  return out;
}
export function putIn(units, code, after) {
  const all = codesOf(units); if (all.includes(code)) return copy(units);
  const from = after ? all.indexOf(after) : -1, slot = all.find((c, i) => isOpenCode(c) && i > from) || all.find(isOpenCode);
  return slot ? units.map(u => ({ key: u.key, weeks: u.weeks.map(c => c === slot ? code : c) })) : copy(units);
}

// Weeks that come before something they need: [{ code, needs: [codes later on the path], missing: [topics no week of the path teaches] }].
// covers and needs are maps from a code to topic ids; taughtBy lists the codes that teach a topic.
export function orderProblems(units, { covers, needs, taughtBy }) {
  const all = codesOf(units), at = Object.fromEntries(all.map((c, i) => [c, i])), out = [];
  for (const c of all) {
    const later = new Set();
    for (const t of needs(c) || []) {
      if ((covers(c) || []).includes(t)) continue;
      const by = (taughtBy(t) || []).filter(x => x in at); if (!by.length || by.some(x => at[x] < at[c])) continue;
      later.add(by.sort((a, b) => at[a] - at[b])[0]);
    }
    if (later.size) out.push({ code: c, needs: [...later] });
  }
  return out;
}
