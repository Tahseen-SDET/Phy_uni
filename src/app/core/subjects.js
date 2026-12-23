// The subjects a learner studies. There is one today; the Today page, the study log, the daily review and the
// parent summary all go through this list, so chemistry and biology can join without changing saved data
// (More subjects plan).
export const SUBJECTS = [{ id: 'physics', name: 'Physics', icon: '⚛️' }];
// Every year and week pack belongs to one subject. Physics ids carry no prefix ("g9", "g9-w05").
export const subjectOf = () => 'physics';
export const manySubjects = () => SUBJECTS.length > 1;
