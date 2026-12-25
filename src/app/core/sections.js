// The menu (U6): six sections. Every page belongs to one of them; pages that share a section are tabs along its top.
// A tab is [view, name, options]: tab (which of the view's own tabs it opens) and when (whether it applies now).
export const SECTIONS = [
  { id: 'today', name: 'Today', icon: '🏠', home: 'home' },
  { id: 'course', name: 'Course', icon: '🗺️', home: 'year', also: ['unit', 'board'], tabs: [['year', 'Course map'], ['class', 'Class'], ['book', 'Textbook'], ['atlas', 'Topics'], ['resources', 'Resources'], ['catalog', 'All years']] },
  { id: 'practice', name: 'Practice & Exams', icon: '📝', home: 'exams' },
  { id: 'lab', name: 'Lab', icon: '🔬', home: 'lab', tabs: [['lab', 'Animations'], ['labs', 'Data notebook', { tab: 'notebook' }], ['labs', 'Phone sensors', { tab: 'sensors' }], ['labs', 'Famous experiments', { tab: 'history' }], ['labs', 'Equations', { tab: 'equations', when: 'equations' }], ['capstone', 'Capstone', { when: 'capstone' }], ['studio', 'Research and thesis', { when: 'studio' }]] },
  { id: 'progress', name: 'Progress', icon: '📊', home: 'grades', tabs: [['grades', 'Report card'], ['badges', 'Badges'], ['parents', 'For parents'], ['transcript', 'Transcript']] },
  { id: 'settings', name: 'Settings', icon: '⚙️', home: 'settings' }
];
export const sectionOf = view => SECTIONS.find(s => s.home === view || (s.also || []).includes(view) || (s.tabs || []).some(t => t[0] === view)) || SECTIONS[0];
const PAGE = { home: 'Today', unit: 'Unit', board: 'Board', exams: 'Practice & Exams', settings: 'Settings' };
// "Course / Textbook"; just the section's name where the page is the section itself.
export function crumb(view, tab) {
  const s = sectionOf(view), t = (s.tabs || []).find(x => x[0] === view && (!x[2] || !x[2].tab || x[2].tab === tab));
  const page = t ? t[1] : PAGE[view] || '';
  return page && page !== s.name ? `${s.name} / ${page}` : s.name;
}
