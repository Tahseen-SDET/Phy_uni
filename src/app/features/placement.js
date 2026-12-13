// First-run welcome and the adaptive placement check.
import { esc, rich } from '../core/dom.js';
import { content } from '../core/content.js';
import * as store from '../core/store.js';
import { createPlacement, nextItem, answerItem, placementResult, LEVELS } from '../engine/placement.js';
import { renderProblem, instance, grade, resetInstances } from '../engine/problems.js';
import { graphName } from './atlasMap.js';

let st = null, overlay = null, current = null, age = 14;
export const AVATARS = [['🦊', 'fox'], ['🐼', 'panda'], ['🦉', 'owl'], ['🐯', 'tiger'], ['🐬', 'dolphin'], ['🦁', 'lion'], ['🐧', 'penguin'], ['🐙', 'octopus'], ['🚀', 'rocket'], ['🔭', 'telescope'], ['⚛️', 'atom'], ['🌟', 'star']];
// The name and avatar fields, used by the first-run welcome and the home page card (U7).
export function whoFieldsHtml(idp) {
  const pr = currentProfile();
  const name = isDefaultLearnerName(pr.name) ? '' : pr.name;
  const cur = pr.avatar || '';
  return `<div class="pu-who"><label class="pu-field"><span class="small">Your first name</span><input id="${idp}Name" maxlength="30" autocomplete="given-name" placeholder="e.g. Aarav" value="${esc(name)}"></label><fieldset class="pu-avatars"><legend class="small">Pick an avatar</legend>${AVATARS.map(([a, n]) => `<label class="pu-av"><input type="radio" name="${idp}Avatar" value="${a}" ${a === cur ? 'checked' : ''}><span aria-hidden="true">${a}</span><span class="sr-only">${n}</span></label>`).join('')}</fieldset></div>`;
}
export function saveWhoFrom(root, idp) {
  if (!root) return;
  const n = root.querySelector('#' + idp + 'Name'), a = root.querySelector(`input[name="${idp}Avatar"]:checked`);
  const name = n ? n.value.trim() : '', avatar = a ? a.value : '';
  if (name || avatar) { setLearnerWho(name, avatar); document.querySelectorAll('.pu-who-card').forEach(c => c.remove()); }
}

function modal(html) {
  if (!overlay) {
    overlay = document.createElement('div');
    overlay.className = 'ob-overlay pu-modal'; overlay.setAttribute('role', 'dialog'); overlay.setAttribute('aria-modal', 'true'); overlay.setAttribute('aria-labelledby', 'puModalTitle');
    document.body.appendChild(overlay);
  }
  overlay.innerHTML = `<div class="ob-card pu-modal-card">${html}</div>`;
  const f = overlay.querySelector('button, select, input'); if (f) f.focus();
}
function close() { if (overlay) { overlay.remove(); overlay = null; } st = null; }

function welcome() {
  modal(`<h2 id="puModalTitle">Welcome to Pocket Uni! Who's learning, and where shall we start?</h2>${whoFieldsHtml('puWho')}<p class="muted">Pocket Uni runs from Nursery to PhD. A short adaptive check (about 10 minutes, 12–18 questions) can suggest a starting year, or you can choose one yourself.</p><div class="pu-welcome-choices"><div class="note-box"><h3>Take the placement check</h3><label class="pu-field"><span class="small">Learner's age</span><select id="puAge">${Array.from({ length: 23 }, (_, i) => i + 3).map(a => `<option value="${a}" ${a === 14 ? 'selected' : ''}>${a}${a === 25 ? '+' : ''}</option>`).join('')}</select></label><p class="small muted">For children under 8, a parent should read the questions aloud.</p><button class="btn" data-pl-begin>Start the check</button></div><div class="note-box"><h3>Choose a year myself</h3><select id="puYearPick" aria-label="Starting year">${SCHOOL_YEARS.map(y => `<option value="${y.id}" ${y.id === state.year ? 'selected' : ''}>${esc(y.name)}</option>`).join('')}</select><button class="btn outline" data-pl-pick>Start learning</button></div></div><button class="btn sm outline" data-pl-close>Not now</button>`);
}

function showItem() {
  current = nextItem(st);
  if (!current) return showResult();
  const n = st.log.length + 1;
  modal(`<div class="between"><span class="pill">Question ${n}</span><span class="small muted">Level: ${esc(YEAR_BY_ID[current.level] ? YEAR_BY_ID[current.level].name : current.level)}</span></div><div class="pu-pl-item">${renderProblem(current, { mode: 'exam', iidPrefix: 'placement' })}</div><div class="row"><button class="btn" data-pl-next>Next</button><button class="btn outline" data-pl-skip>I don't know</button><button class="btn sm outline" data-pl-close>Stop the check</button></div><p class="small muted">No hints here: the check is finding your level, not teaching. "I don't know" is a perfectly good answer.</p>`);
}

function showResult() {
  const r = placementResult(st, age);
  const y = YEAR_BY_ID[r.year];
  store.update(d => { d.placement = { ...r, at: Date.now(), age }; });
  const gaps = r.gaps.map(t => `<li>${esc(graphName(t))}</li>`).join('');
  modal(`<h2 id="puModalTitle">Suggested start: ${esc(y ? y.name : r.year)}</h2><p>${r.masteredLevel ? `You showed secure understanding up to <strong>${esc(YEAR_BY_ID[r.masteredLevel].name)}</strong> level, so the next year is a good place to start.` : 'Starting at the beginning of the pathway will build a solid foundation.'} (${r.asked} questions.)</p>${gaps ? `<div class="callout gold"><strong>Topics to patch first</strong><ul>${gaps}</ul><p class="small">Find them in the Physics Atlas topic map; it links to the weeks that teach them.</p></div>` : ''}<p class="small muted">This is a suggestion from a short check, not a verdict. If the year feels too easy or too hard after two weeks, move.</p><div class="row"><button class="btn" data-pl-start="${esc(r.year)}">Start ${esc(y ? y.name : r.year)}</button><button class="btn outline" data-pl-again>Choose another year</button></div>`);
}

export function startPlacement() {
  const bank = (content().placement && content().placement.items) || [];
  if (!bank.length) { welcome(); return; }
  welcome();
}
export function maybeFirstRun() { if (typeof IS_FIRST_RUN !== 'undefined' && IS_FIRST_RUN && !store.get().placement) welcome(); }

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button'); if (!b) return;
  if (b.hasAttribute('data-pu-placement')) { welcome(); return; }
  if (!overlay || !overlay.contains(b)) return;
  if (b.hasAttribute('data-pl-close')) { saveWhoFrom(overlay, 'puWho'); persist(); close(); return; }
  if (b.hasAttribute('data-pl-pick')) { saveWhoFrom(overlay, 'puWho'); setYear(overlay.querySelector('#puYearPick').value); persist(); close(); navigate('home'); return; }
  if (b.hasAttribute('data-pl-begin')) { saveWhoFrom(overlay, 'puWho'); age = Number(overlay.querySelector('#puAge').value); resetInstances('placement'); st = createPlacement((content().placement && content().placement.items) || [], age); showItem(); return; }
  if (b.hasAttribute('data-pl-next') || b.hasAttribute('data-pl-skip')) {
    let ok = false;
    if (b.hasAttribute('data-pl-next')) {
      const inst = instance('placement:' + current.id);
      const res = inst ? grade(inst) : { status: 'format' };
      if (res.status === 'format' || res.status === 'nounit') { const fb = overlay.querySelector('.pu-feedback'); if (fb) fb.textContent = res.status === 'nounit' ? 'Add a unit to your answer.' : 'Answer the question, or choose "I don\'t know".'; return; }
      ok = !!res.correct;
    }
    answerItem(st, current, ok); showItem(); return;
  }
  if (b.dataset.plStart) { setYear(b.dataset.plStart); persist(); close(); navigate('home'); return; }
  if (b.hasAttribute('data-pl-again')) { welcome(); }
});
export { LEVELS };
