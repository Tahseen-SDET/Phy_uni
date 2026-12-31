// The subjects' line drawings, for the Today page and the subject buttons.
const ICON = {
  physics: '<circle cx="12" cy="12" r="1.5"/><ellipse cx="12" cy="12" rx="9.5" ry="4"/><ellipse cx="12" cy="12" rx="9.5" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="4" transform="rotate(120 12 12)"/>',
  chemistry: '<path d="M9 3h6M10 3v6L4.8 18a2 2 0 0 0 1.7 3h11a2 2 0 0 0 1.7-3L14 9V3M7.5 14h9"/>',
  biology: '<path d="M5 19C4 10 10 4 20 4c0 10-6 16-15 15zM5 19l8-8"/>', maths: '<path d="M4 20V4l16 16zM8 16v-3l3 3z"/>'
};
export const subjectIcon = id => `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">${ICON[id] || ICON.physics}</svg>`;
