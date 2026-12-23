// Honest labelling: years and weeks without a written week pack are marked "Syllabus preview",
// and their generic template text is folded away rather than presented as the chapter.
import { esc } from '../core/dom.js';
import { coverage, hasAnyPack, pack, content, packYears, visibleIndexed, unwrittenSlot } from '../core/content.js';

export function enhancePreview(v, view) {
  // Weeks with a pack, and Grade 9 weeks still being written or open (they have their own page), need no banner.
  if (visibleIndexed(state.year, state.week) || unwrittenSlot(state.year, state.week)) return;
  if (v.querySelector('.pu-preview-banner')) return;
  const banner = document.createElement('div');
  banner.className = 'alert pu-preview-banner';
  const cov = coverage(state.year);
  banner.innerHTML = `<strong>Syllabus preview.</strong> This week has a syllabus title, an animation and outside resources, but its own lesson has not been written yet. The study guide below is a general template shared with many chapters, so it may not match “${esc(currentWeek().weekTitle)}” closely. ${cov.written ? `${cov.written} of 36 weeks in ${esc(currentYear().name)} have full week packs.` : `Full week packs exist for ${esc(packYearsText())}.`}`;
  if (view === 'class') {
    const days = v.querySelector('.days');
    (days || v.firstElementChild).insertAdjacentElement('afterend', banner);
    const col = v.querySelector('.cols > div');
    if (col && !col.querySelector('.pu-generic')) {
      const kids = [...col.children];
      const keepFirst = kids[0], keepLast = kids[kids.length - 1];
      const fold = kids.filter(k => k !== keepFirst && k !== keepLast);
      if (fold.length) {
        const det = document.createElement('details');
        det.className = 'card pad section pu-generic';
        det.innerHTML = '<summary><strong>General study guide</strong> <span class="small muted">(template text, not written for this topic)</span></summary>';
        fold.forEach(k => det.appendChild(k));
        keepFirst.insertAdjacentElement('afterend', det);
      }
    }
  } else if (view === 'book') {
    const h1 = v.querySelector('h1'); if (h1) h1.insertAdjacentElement('afterend', banner);
  }
}

function packYearsText() {
  const ys = packYears();
  return ys.length ? ys.map(id => YEAR_BY_ID[id] ? YEAR_BY_ID[id].name : id).join(', ') : 'no years yet';
}

export function enhanceCatalog(v) {
  v.querySelectorAll('[data-selectyear]').forEach(b => {
    const host = b.closest('.card') || b.parentElement;
    if (!host || host.querySelector('.pu-cov')) return;
    const id = b.dataset.selectyear, cov = coverage(id);
    const tag = document.createElement('span');
    tag.className = 'pill pu-cov ' + (cov.written ? 'good' : '');
    tag.textContent = cov.written ? `${cov.written}/36 week packs${cov.published < cov.written ? ' (draft)' : ''}` : 'Syllabus preview';
    host.insertBefore(tag, host.firstChild);
  });
}
export { hasAnyPack };
