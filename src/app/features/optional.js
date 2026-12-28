// The lessons that are not on the learner's path: one list of optional lessons, by subject, and the lessons that belong
// to higher classes. Every lesson says which class teaches it on each board, the learner's own board first; a tap on a
// board opens the chapter or unit behind it.
import { esc } from '../core/dom.js';
import { boardInfo, boardList, boardOf, hasBoards, higherOf, learnerBoard, optionalOf, syllabusKey, syllabusOf } from '../core/yearplan.js';
import { labelsOf, placesOf } from '../engine/syllabus.js';
import { firstOpenDay } from '../engine/path.js';
import { isDone } from './course.js';

const lessonOf = (year, week) => (syllabusOf(year).lessons || {})[syllabusKey(year, week)] || null;
const nameOf = (year, id) => (boardList(year).find(b => b.id === id) || {}).name || id.toUpperCase();

// The three labels. Buttons, so they are never put inside another button.
export function chipsHtml(year, week) {
  const list = labelsOf(lessonOf(year, week), hasBoards(year) ? boardOf(year) : learnerBoard()); if (!list.length) return '';
  return `<div class="pu-where" data-pu-lesson="${esc(year)}:${week}"><div class="pu-chips" role="group" aria-label="Where each board teaches this">${list.map(l => `<button type="button" class="pu-chip ${l.own ? 'own' : ''} ${l.covered ? '' : 'none'}" data-pu-chip="${l.board}" aria-expanded="false"><b>${esc(nameOf(year, l.board))}</b> <span aria-hidden="true">·</span> ${esc(l.text)}</button>`).join('')}</div><div class="pu-chipmore" role="status"></div></div>`;
}
function moreHtml(year, week, board) {
  const places = placesOf(lessonOf(year, week), board), name = nameOf(year, board);
  if (!places.length) return `<p>The ${esc(name)} syllabus does not have this lesson in any class we read.</p>`;
  return `<ul>${places.map(p => `<li><strong>${esc(p.title)}:</strong> ${esc(p.where)}</li>`).join('')}</ul>${places.some(p => p.year) ? '<p class="muted">Schools split the two IGCSE years differently, so check with yours.</p>' : ''}`;
}

export function lessonCard(year, x, extra = '') {
  const n = [1, 2, 3, 4, 5].filter(d => isDone(year)(x.week, d)).length;
  return `<div class="pu-opt ${n === 5 ? 'done' : ''}"><button type="button" class="pu-optgo" data-jump="${x.week}:${firstOpenDay(isDone(year), x.week)}"><span class="pu-tile-top"><b>${esc([x.code, x.theme].filter(Boolean).join(' · '))}</b><span class="pu-dots" aria-hidden="true">${[1, 2, 3, 4, 5].map(d => `<i class="${isDone(year)(x.week, d) ? 'on' : ''}"></i>`).join('')}</span></span><strong>${esc(x.title)}</strong>${extra}<span class="sr-only">${n === 5 ? 'finished' : n ? `${n} of 5 days` : ''}</span></button>${chipsHtml(year, x.week)}</div>`;
}

// The two lists at the foot of the course map.
export function optionalHtml(year) {
  const list = optionalOf(year), high = higherOf(year), b = esc(boardInfo(year).name);
  return `${list.length ? `<section class="card pad section pu-optional" id="puOptional"><h2>Optional lessons</h2><p class="small muted">${list.length} lessons that are not on your ${b} path. Each one shows the class that teaches it on every board, yours first. Tap a label to see the chapter. They take five days each: open one whenever you like, or in an open week.</p><div class="pu-opts">${list.map(x => lessonCard(year, x)).join('')}</div></section>` : ''}
  ${high.length ? `<section class="card pad section pu-optional" id="puHigher"><h2>For higher classes</h2><p class="small muted">${high.length} older lessons on topics that come after this year. They stay here until those classes are built. They are harder, and nothing this year needs them.</p><div class="pu-opts">${high.map(x => lessonCard(year, x)).join('')}</div></section>` : ''}`;
}

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-pu-chip]'); if (!b) return;
  const box = b.closest('.pu-where'), more = box.querySelector('.pu-chipmore'), open = b.getAttribute('aria-expanded') !== 'true', [year, week] = box.dataset.puLesson.split(':');
  box.querySelectorAll('[data-pu-chip]').forEach(x => x.setAttribute('aria-expanded', 'false'));
  b.setAttribute('aria-expanded', String(open)); more.innerHTML = open ? moreHtml(year, Number(week), b.dataset.puChip) : '';
});
