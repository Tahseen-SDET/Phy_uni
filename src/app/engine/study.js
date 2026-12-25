// Minutes studied, study days and the streak (U5, J5). Pure functions.
// study = { log: { '2026-12-23': { <device>: { <subject>: seconds } } }, finished: { 'g9:3:2': ms }, badges: { id: ms } }
// Seconds are kept per device, so two synced devices add up instead of overwriting each other.
const pad = n => String(n).padStart(2, '0');
export const isoDay = t => { const d = new Date(t); return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`; };
export const dayStart = iso => { const [y, m, d] = iso.split('-').map(Number); return new Date(y, m - 1, d).getTime(); };
export const shiftDay = (iso, n) => { const [y, m, d] = iso.split('-').map(Number); return isoDay(new Date(y, m - 1, d + n, 12)); };
export const ACTIVE_MINUTES = 5;    // a study day: this long, or a class finished, or a few answers
export const ACTIVE_ANSWERS = 3;

export function addTime(study, { device, subject = 'physics', seconds, at = Date.now() }) {
  if (!(seconds > 0)) return study;
  const log = study.log = study.log || {}, day = log[isoDay(at)] = log[isoDay(at)] || {}, dev = day[device] = day[device] || {};
  dev[subject] = Math.round((dev[subject] || 0) + seconds);
  return study;
}
export function daySeconds(study, iso, subject) {
  let n = 0;
  for (const dev of Object.values(((study || {}).log || {})[iso] || {})) for (const [s, v] of Object.entries(dev || {})) if (!subject || s === subject) n += v || 0;
  return n;
}
// Monday to Sunday of the week that holds `now`.
export function weekDays(now = Date.now()) {
  const d = new Date(now), mon = new Date(d.getFullYear(), d.getMonth(), d.getDate() - (d.getDay() + 6) % 7, 12);
  return Array.from({ length: 7 }, (_, i) => isoDay(new Date(mon.getFullYear(), mon.getMonth(), mon.getDate() + i, 12)));
}
export function weekMinutes(study, now = Date.now(), subject) {
  const secs = weekDays(now).map(iso => [iso, daySeconds(study, iso, subject)]);
  return { days: secs.map(([iso, s]) => ({ iso, min: Math.round(s / 60) })), total: Math.round(secs.reduce((n, [, s]) => n + s, 0) / 60) };
}
export function hoursText(min) {
  const h = Math.floor(min / 60), m = min % 60;
  return h ? `${h} h${m ? ` ${m} min` : ''}` : `${m} min`;
}

// The classes of one year finished on a day: ['chem-g9:1:2'].
export const finishedOn = (finished, year, iso) => Object.entries(finished || {}).filter(([k, at]) => at && k.startsWith(year + ':') && isoDay(at) === iso).sort((a, b) => a[1] - b[1]).map(([k]) => k);

// The days that count as study days. Answers count too, so work done before minutes were kept is not lost.
export function activeDays(study, attempts = []) {
  const out = new Set(), answers = {};
  for (const iso of Object.keys((study || {}).log || {})) if (daySeconds(study, iso) >= ACTIVE_MINUTES * 60) out.add(iso);
  for (const at of Object.values((study || {}).finished || {})) if (at) out.add(isoDay(at));
  for (const a of attempts) if (a && a.at) { const d = isoDay(a.at); answers[d] = (answers[d] || 0) + 1; }
  for (const [d, n] of Object.entries(answers)) if (n >= ACTIVE_ANSWERS) out.add(d);
  return out;
}
export const isWeekend = iso => { const d = new Date(dayStart(iso)).getDay(); return d === 0 || d === 6; };
// Study days in a row. Weekends and holidays never break a streak, and count if they were used. Today can still be to come.
export function streak(active, now = Date.now(), isBreak = isWeekend) {
  const today = isoDay(now), run = from => {
    let n = 0, day = from;
    for (let i = 0; i < 800; i++) { if (active.has(day)) n++; else if (!isBreak(day) && day !== today) break; day = shiftDay(day, -1); }
    return n;
  };
  const days = run(today);
  let best = days;
  for (const d of active) if (!active.has(shiftDay(d, 1))) best = Math.max(best, run(d));
  return { days, best, today: active.has(today) };
}

// Two devices' logs: each device's own total only grows, so the larger number wins; the earliest time a class or
// a badge was reached is kept.
export function mergeStudy(a, b) {
  const x = a || {}, y = b || {}, log = {}, earliest = (p, q) => { const o = { ...(p || {}) }; for (const [k, v] of Object.entries(q || {})) o[k] = o[k] && v ? Math.min(o[k], v) : o[k] || v; return o; };
  for (const src of [x.log, y.log]) for (const [iso, devs] of Object.entries(src || {})) for (const [dev, subs] of Object.entries(devs || {})) for (const [s, v] of Object.entries(subs || {})) {
    const d = log[iso] = log[iso] || {}, e = d[dev] = d[dev] || {}; e[s] = Math.max(e[s] || 0, v || 0);
  }
  return { log, finished: earliest(x.finished, y.finished), badges: earliest(x.badges, y.badges) };
}
