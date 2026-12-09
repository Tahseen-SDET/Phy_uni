// Honest labelling: years and weeks without a written week pack are marked "Syllabus preview",
// and their generic template text is folded away rather than presented as the chapter.
import { esc } from '../core/dom.js';
import { coverage, hasAnyPack, pack, content } from '../core/content.js';
import * as store from '../core/store.js';
import { dueCount } from './review.js';
import { backupCardHtml } from './settingsExtra.js';

export function enhancePreview(v, view) {
  if (pack(state.year, state.week)) return;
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
  const ys = [...new Set(Object.values(content().weeks).map(p => p.year))];
  return ys.length ? ys.map(id => YEAR_BY_ID[id] ? YEAR_BY_ID[id].name : id).join(', ') : 'no years yet';
}

export function enhanceHome(v) {
  if (v.querySelector('.pu-home')) return;
  const cov = coverage(state.year), due = dueCount(), pl = store.get().placement;
  const card = document.createElement('div');
  card.className = 'pu-home section';
  card.innerHTML = `<div class="grid3 pu-home-grid">
   <div class="card pad"><div class="eyebrow">THIS YEAR'S COURSE</div><h3>${esc(currentYear().name)}</h3>${cov.written ? `<p><strong>${cov.written}/36</strong> weeks have full week packs${cov.published < cov.written ? ` <span class="pill warn">${cov.written - cov.published} drafts awaiting teacher review</span>` : ''}.</p><button class="btn sm" data-today>Go to today's class →</button>` : `<p><span class="pill">Syllabus preview</span></p><p class="small">The syllabus, animations and resources are ready; the week-by-week lessons are still to be written. Full packs: ${esc(packYearsText())}.</p>`}</div>
   <div class="card pad"><div class="eyebrow">SPACED REVIEW</div><h3>${due ? `${due} question${due > 1 ? 's' : ''} due` : 'Nothing due'}</h3><p class="small muted">Questions you solved come back after 1, 3, 7, 21 and 60 days.</p>${due ? '<button class="btn sm" data-nav="exams">Start the warm-up →</button>' : ''}</div>
   <div class="card pad"><div class="eyebrow">PLACEMENT</div>${pl ? `<h3>Suggested start: ${esc(YEAR_BY_ID[pl.year] ? YEAR_BY_ID[pl.year].name : pl.year)}</h3><p class="small muted">${new Date(pl.at).toLocaleDateString()}${pl.gaps && pl.gaps.length ? ` · ${pl.gaps.length} topic${pl.gaps.length > 1 ? 's' : ''} to patch first` : ''}</p>` : '<h3>Not taken yet</h3><p class="small muted">A short adaptive check suggests where to start.</p>'}<button class="btn sm outline" data-pu-placement>${pl ? 'Retake the placement check' : 'Take the placement check'}</button></div>
  </div>${backupCardHtml()}`;
  const hero = v.querySelector('.hero');
  if (hero) hero.insertAdjacentElement('afterend', card); else v.prepend(card);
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
