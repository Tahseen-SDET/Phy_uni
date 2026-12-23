// Counts study time (J5), and notes when each class was finished. A minute counts while a learning page is open,
// the tab is in front, and the learner has done something in the last three minutes (or a lesson is being read aloud).
import * as store from '../core/store.js';
import { subjectOf } from '../core/subjects.js';
import { addTime } from '../engine/study.js';

const TICK = 10, IDLE = 180000, SAVE_AFTER = 60;
const STUDY_VIEWS = ['class', 'book', 'lab', 'labs', 'exams', 'studio', 'unit', 'capstone', 'atlas'];
let lastAct = Date.now(), pending = 0, reviewing = false;
export const setReviewing = on => { reviewing = on; };

function deviceId() {
  try { let id = localStorage.getItem('pu-device'); if (!id) { id = 'd' + Math.random().toString(36).slice(2, 8); localStorage.setItem('pu-device', id); } return id; }
  catch (e) { return 'device'; }
}
function commit() {
  if (pending < 1 || !store.isReady()) return;
  const seconds = pending; pending = 0;
  store.update(d => { d.study = d.study || { log: {}, finished: {}, badges: {} }; addTime(d.study, { device: deviceId(), subject: subjectOf(state.year), seconds }); });
}
export function tick(seconds = TICK) {
  const talking = 'speechSynthesis' in window && window.speechSynthesis.speaking;
  const studying = STUDY_VIEWS.includes(state.view) || (state.view === 'home' && reviewing);
  if (document.visibilityState === 'visible' && studying && (talking || Date.now() - lastAct < IDLE)) pending += seconds;
  if (pending >= SAVE_AFTER) commit();
}
export function startClock() {
  const act = () => { lastAct = Date.now(); };
  for (const ev of ['pointerdown', 'pointermove', 'keydown', 'wheel', 'touchstart', 'scroll']) window.addEventListener(ev, act, { passive: true, capture: true });
  setInterval(() => tick(), TICK * 1000);
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') commit(); else act(); });
  window.addEventListener('pagehide', commit);
}
export const flushClock = commit;

// The page's own handler has just switched the class to finished or unfinished.
export function noteMark(k) {
  store.update(d => { d.study = d.study || { log: {}, finished: {}, badges: {} }; d.study.finished = d.study.finished || {}; if (state.done[k]) d.study.finished[k] = d.study.finished[k] || Date.now(); else delete d.study.finished[k]; });
}
