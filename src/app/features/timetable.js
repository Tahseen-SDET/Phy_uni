// The day's timetable (plan, S2 and S5): one class a day in each of the learner's subjects, in any order. A class that
// isn't taken stays next in its subject, so nothing is lost by leaving one out. The learner can set a subject aside for
// today, or switch one off in Settings; its progress is kept either way.
// store.settings.subjectsOff = [subject ids]; store.aside = { day, subjects: [ids] }
import * as store from '../core/store.js';
import { SUBJECTS, subjectsIn, gradeOf, yearIn, subjectOf, isTrial, yearInfo } from '../core/subjects.js';
import { isoDay, finishedOn } from '../engine/study.js';
import { currentClass, classCount } from './course.js';

// Before the learner's records are open, the copy in the quick save decides, so that the first page is already right.
export const savedOff = () => { const off = store.isReady() ? store.get().settings.subjectsOff : STORED.subjectsOff; return Array.isArray(off) && off.length ? off : undefined; };
export const gradeSubjects = () => subjectsIn(gradeOf(state.year));
const isOff = id => (savedOff() || []).includes(id);
// The subjects this learner takes in this grade: all it has, less any switched off (at least one always stays).
export function mySubjects() { const all = gradeSubjects(), on = all.filter(s => !isOff(s.id)); return on.length ? on : all.slice(0, 1); }
export const myYears = () => mySubjects().map(s => yearIn(s.id, state.year));
export function setSubjectOn(id, on) {
  store.update(d => { const off = new Set(d.settings.subjectsOff || []); if (on) off.delete(id); else off.add(id); d.settings.subjectsOff = [...off]; });
  persist();
}
// The four subjects of Classes 6 and up that this grade doesn't have yet.
export const comingSubjects = () => gradeSubjects().length < 2 ? [] : SUBJECTS.filter(s => s.id !== 'science' && !gradeSubjects().includes(s));

const today = () => isoDay(Date.now());
const asideNow = () => { const a = store.isReady() && store.get().aside; return a && a.day === today() ? a.subjects || [] : []; };
export function setAside(id, on) {
  store.update(d => { const was = d.aside && d.aside.day === today() ? d.aside.subjects || [] : []; d.aside = { day: today(), subjects: on ? [...new Set([...was, id])] : was.filter(x => x !== id) }; });
}
// Today's classes, one per subject: { subject, year, next, done: [the classes finished today], aside }.
export function dayPlan() {
  const fin = store.isReady() ? (store.get().study || {}).finished || {} : {}, aside = asideNow();
  return mySubjects().map(subject => { const year = yearIn(subject.id, state.year); return { subject, year, next: currentClass(year), done: finishedOn(fin, year, today()), aside: aside.includes(subject.id) }; });
}
// Study time to aim for in a week: five classes in every subject the learner takes (a trial lesson adds nothing).
export const weekGoal = () => Number((store.isReady() ? store.get().settings : {}).weekGoal) || myYears().filter(y => !isTrial(y)).reduce((n, y) => n + yearInfo(y).minutes * 5, 0) || currentYear().minutes * 5;
// "Physics: 12 of 180 classes", for each subject of a grade.
export const gradeLines = grade => subjectsIn(grade).map(s => { const y = yearIn(s.id, grade), c = classCount(y); return `${subjectsIn(grade).length > 1 ? s.name + ': ' : ''}${c.done} of ${c.total} classes done`; });
export { subjectOf };
