// The school's subjects. Every year of lessons belongs to one. Physics came first, so its years, packs and questions
// have plain names ("g9", "g9-w05", "g9-w05-p1"); every other subject's carry its prefix ("chem-g9", "chem-g9-w01").
// Everything saved about a class starts with the name of its year, so each subject's progress keeps apart by itself.
// A subject appears in a grade once that grade has a year of it: content/years/<year>-order.json, which
// tools/packs/build_packs.py writes into content/legacy/SUBJECT_YEARS.json.
export const SUBJECTS = [
  { id: 'physics', name: 'Physics', icon: '⚛️', prefix: '', person: 'physicist', study: 'physics' },
  { id: 'chemistry', name: 'Chemistry', icon: '⚗️', prefix: 'chem', person: 'chemist', study: 'chemistry' },
  { id: 'biology', name: 'Biology', icon: '🌿', prefix: 'bio', person: 'biologist', study: 'biology' },
  { id: 'maths', name: 'Maths', icon: '📐', prefix: 'math', person: 'mathematician', study: 'maths' },
  { id: 'science', name: 'Science', icon: '🔎', prefix: 'sci', person: 'scientist', study: 'science' }   // Classes 1 to 5
];
const PRE = /^(chem|bio|math|sci)-(?=(?:nursery|kg|g\d|ug|msc|phd))/;
const BY_ID = Object.fromEntries(SUBJECTS.map(s => [s.id, s]));
const prefixOf = id => (PRE.exec(String(id || '')) || ['', ''])[1];

// The subject of a year, or of anything named after one: a pack, a question, a saved class ("chem-g9:1:2").
export const subjectOf = id => (SUBJECTS.find(s => s.prefix === prefixOf(id)) || SUBJECTS[0]).id;
export const subject = id => BY_ID[id] || BY_ID[subjectOf(id)];
// "chem-g9" → "g9": the grade a year belongs to.
export const gradeOf = year => String(year || '').replace(PRE, '');
export const yearIn = (subjectId, grade) => { const p = (BY_ID[subjectId] || SUBJECTS[0]).prefix; return p ? `${p}-${gradeOf(grade)}` : gradeOf(grade); };
// The year in the name of a pack or a question: "chem-g9-w01-p3" → "chem-g9".
export const yearOfId = id => { const s = String(id || ''), p = prefixOf(s); return (p ? p + '-' : '') + (/^[a-z0-9]*/.exec(s.slice(p ? p.length + 1 : 0)) || [''])[0]; };

// ---------- which subjects a grade has ----------
const table = name => name === 'school' ? (typeof SCHOOL_YEARS !== 'undefined' ? SCHOOL_YEARS : []) : (typeof SUBJECT_YEARS !== 'undefined' ? SUBJECT_YEARS : []);
export const allYears = () => [...table('school'), ...table('subject')];
export const yearInfo = id => allYears().find(y => y.id === id) || null;
export const subjectsIn = grade => SUBJECTS.filter(s => yearInfo(yearIn(s.id, grade)));
export const manySubjects = grade => subjectsIn(grade).length > 1;
export const isTrial = year => !!(yearInfo(year) || {}).trial;
// "Grade 9", or, in a grade with more than one subject, "Grade 9 Physics".
export const yearName = id => { const g = gradeOf(id), y = yearInfo(g) || yearInfo(id); return y ? y.name + (manySubjects(g) ? ' ' + subject(id).name : '') : String(id || ''); };
export const gradeName = id => { const y = yearInfo(gradeOf(id)) || yearInfo(id); return y ? y.name : String(id || ''); };
