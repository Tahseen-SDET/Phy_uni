// The year planner ("Plan your year") for a year with its own order (Grade 9): each week's slot code, which
// weeks are still being written or open, and the shelf of Extra weeks that left the main path.
import { esc } from '../core/dom.js';
import { visibleIndexed, indexed } from '../core/content.js';
import { slotOf, extrasOf, slotLine } from '../core/yearplan.js';

export function enhanceYear(v) {
  if (!v) return;
  v.querySelectorAll('.calendar button[data-week]').forEach(b => {
    const w = Number(b.dataset.week), s = slotOf(state.year, w);
    if (!s || b.querySelector('.pu-slot-tag')) return;
    const tag = document.createElement('small');
    tag.className = 'pu-slot-tag';
    tag.textContent = s.track === 'open' ? 'Open week' : s.code + (indexed(state.year, w) ? '' : ' · being written');
    const strong = b.querySelector('strong'); if (strong) strong.after(tag);
  });
  // The selected week: its slot line, and no "earlier/later week" stepping from an Extra week.
  const sel = slotOf(state.year, state.week), card = v.querySelector('.section.card .eyebrow');
  if (sel && card && !card.dataset.puSlot) { card.dataset.puSlot = '1'; card.textContent += ' · ' + slotLine(sel); }
  if (state.week > 100) {
    v.querySelectorAll('[data-shiftweek]').forEach(b => b.remove());
    const x = extrasOf(state.year).find(e => e.week === state.week);
    if (card && x) card.textContent = 'EXTRA WEEK · ' + x.unit;
  }
  const extras = extrasOf(state.year).filter(e => visibleIndexed(state.year, e.week));
  if (!extras.length || v.querySelector('.pu-extras')) return;
  const shelf = document.createElement('div');
  shelf.className = 'card pad section pu-extras';
  shelf.innerHTML = `<div class="eyebrow">EXTRA WEEKS · OFF THE MAIN PATH</div><h2>Extra weeks</h2><p class="small muted">These weeks were in the course before it moved to the CBSE order. No board teaches them in Grade 9's main path, so they are optional: open one in an open week, or whenever you are curious. Your finished days and answers stay with them.</p><div class="pu-extra-list">${extras.map(e => `<button class="${state.week === e.week ? 'active' : ''}" data-jump="${e.week}:1"><strong>${esc(e.title)}</strong><small>${esc(e.unit)}</small></button>`).join('')}</div>`;
  v.appendChild(shelf);
}
