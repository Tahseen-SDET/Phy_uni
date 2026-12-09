// Adaptive placement walk. Pure state machine: create -> next() -> answer(correct) ... -> result().
export const LEVELS = ['kg', 'g2', 'g4', 'g6', 'g8', 'g9', 'g10', 'g11', 'g12', 'ug1', 'ug2', 'ug3', 'msc1'];
// If a learner has mastered level L, they should start in the year after it.
export const NEXT_YEAR = { kg: 'g1', g2: 'g3', g4: 'g5', g6: 'g7', g8: 'g9', g9: 'g10', g10: 'g11', g11: 'g12', g12: 'ug1', ug1: 'ug2', ug2: 'ug3', ug3: 'msc1', msc1: 'msc2' };

export function startLevelForAge(age) {
  const a = Number(age) || 14;
  if (a <= 6) return 0; if (a <= 8) return 1; if (a <= 10) return 2; if (a <= 12) return 3; if (a <= 13) return 4;
  if (a <= 14) return 5; if (a <= 15) return 6; if (a <= 16) return 7; if (a <= 17) return 8; if (a <= 18) return 9; if (a <= 19) return 10; if (a <= 21) return 11; return 12;
}

export function createPlacement(bank, age, maxItems = 18) {
  return { bank, level: startLevelForAge(age), step: 4, asked: [], log: [], pendingAtLevel: [], maxItems, done: false };
}

export function nextItem(st) {
  if (st.done) return null;
  const byLevel = l => st.bank.filter(it => LEVELS.indexOf(it.level) === l && !st.asked.includes(it.id));
  for (const d of [0, 1, -1, 2, -2, 3, -3]) {
    const l = st.level + d;
    if (l < 0 || l >= LEVELS.length) continue;
    const pool = byLevel(l);
    if (pool.length) { if (d !== 0) st.level = l; return pool[0]; }
  }
  st.done = true; return null;
}

export function answerItem(st, item, correct) {
  st.asked.push(item.id);
  st.log.push({ id: item.id, level: LEVELS.indexOf(item.level), topic: item.topic, correct });
  st.pendingAtLevel.push(correct);
  const p = st.pendingAtLevel;
  let decided = null;
  if (p.length >= 2) {
    const right = p.filter(Boolean).length;
    if (p.length === 2 && right === 2) decided = +1;
    else if (p.length === 2 && right === 0) decided = -1;
    else if (p.length === 3) decided = right >= 2 ? +1 : -1;
  }
  if (decided !== null) {
    const nl = Math.max(0, Math.min(LEVELS.length - 1, st.level + decided * st.step));
    if (st.step === 1 && nl === st.level) st.done = true;
    st.level = nl;
    st.step = Math.max(1, Math.floor(st.step / 2));
    st.pendingAtLevel = [];
  }
  if (st.log.length >= st.maxItems) st.done = true;
  // stop when the walk oscillates between two neighbouring levels at step 1
  const lv = st.log.map(x => x.level);
  if (st.step === 1 && lv.length >= 8 && new Set(lv.slice(-6)).size <= 2) st.done = true;
  return st;
}

export function placementResult(st, age) {
  const byLevel = {};
  for (const e of st.log) (byLevel[e.level] = byLevel[e.level] || []).push(e.correct);
  let mastered = -1;
  for (let l = 0; l < LEVELS.length; l++) {
    const r = byLevel[l];
    if (r && r.length >= 2 && r.filter(Boolean).length / r.length >= 2 / 3) mastered = Math.max(mastered, l);
  }
  // a level counts as mastered only if no lower tested level was clearly failed
  for (let l = 0; l < mastered; l++) {
    const r = byLevel[l];
    if (r && r.length >= 2 && r.filter(Boolean).length / r.length < 0.5) { mastered = l - 1; break; }
  }
  const a = Number(age) || 99;
  const year = mastered < 0 ? (a <= 4 ? 'nursery' : a <= 5 ? 'kg' : 'g1') : NEXT_YEAR[LEVELS[mastered]];
  const gaps = [...new Set(st.log.filter(e => !e.correct && e.level <= Math.max(0, mastered + 1)).map(e => e.topic).filter(Boolean))];
  return { year, masteredLevel: mastered < 0 ? null : LEVELS[mastered], byLevel, gaps, asked: st.log.length };
}
