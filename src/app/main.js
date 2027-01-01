// LampLite's entry point (version 4). Runs after the legacy v3.6 app code and before the first draw().
// It loads embedded content and learner data, adds new views, and enhances legacy views after each render.
import { loadContent, content, pack, ensureYear, ensureYears, yearReady, templatesReady, ensureTemplates, visibleIndexed, unwrittenSlot } from './core/content.js';
import * as store from './core/store.js';
import { tex, toast, rich, fitFormulas } from './core/dom.js';
import { renderPackClass, renderPackBook, currentPack } from './features/weekPack.js';
import { enhanceLab, applyLock, readoutFor, captionFor, presetFor, showsControl, packModel } from './features/predictLab.js';
import { enhanceAtlas } from './features/atlasMap.js';
import { renderLabs, hasEquations } from './features/labsView.js';
import { renderExams } from './features/exams.js';
import { renderStudio, enhanceResearchClass, hydrateAudio } from './features/research.js';
import { renderTranscript, applyElectives } from './features/credits.js';
import { enhancePreview, enhanceCatalog } from './features/preview.js';
import { enhanceGrades } from './features/reportCard.js';
import { renderToday } from './features/today.js';
import { sceneHtml } from './features/scenes.js';
import { subjectIcon } from './core/icons.js';
import { renderCourseMap, renderUnit } from './features/courseMap.js';
import { renderBadges, checkBadges } from './features/badges.js';
import { renderBoard } from './features/board.js';
import * as plan from './core/yearplan.js';
import { classCount } from './features/course.js';
import { renderParents } from './features/parents.js';
import { renderCapstone, hasCapstone } from './features/capstone.js';
import { isResearchYear } from './features/research.js';
import { startClock, noteMark } from './features/studyClock.js';
import { SECTIONS, sectionOf, crumb } from './core/sections.js';
import { subject, subjectOf, subjectsIn, yearIn, gradeOf, yearInfo, yearName, yearOfId, manySubjects, gradeName } from './core/subjects.js';
import { gradeLines, myYears, dayPlan, savedOff } from './features/timetable.js';
import { problemTags, tagsHtml } from './core/boards.js';
import { enhanceSettings, backupHooks } from './features/settingsExtra.js';
import { maybeFirstRun } from './features/placement.js';
import { migrateLegacySave, validateBackup, cleanBackup, reorderLegacy, G9_ORDER } from './core/migrate.js';
import { instance as problemInstance, setTagger } from './engine/problems.js';
import { rayAnswer } from './engine/raydiag.js';
import { shellAnswer } from './engine/shells.js';
import { dotsAnswer } from './engine/lewis.js';
import { labelAnswer } from './engine/labels.js';
import { esc } from './core/dom.js';
import { currentStreak } from './features/badges.js';
import { figureHtml } from './engine/figure.js';
import * as tutor from './features/tutor.js';
import * as family from './core/family.js';
import * as sync from './features/sync.js';
import * as problemSets from './features/problemSets.js';
import { MODELS, OUTPUTS, outputFor, params } from './engine/predictcore.js';
import { modelReading, openDataset, addReading } from './features/notebook.js';
import { sig } from './engine/fit.js';

loadContent();
plan.setEarlyPath(STORED.path);

// Grade 9's new week order (19 December 2026): a save from before it moves its Grade 9 records to the new
// weeks before the first page is drawn. The untouched save is kept as a safety copy once storage is open.
const preReorder = !IS_FIRST_RUN && (Number(STORED.g9Order) || 1) < G9_ORDER ? JSON.parse(JSON.stringify(STORED)) : null;
if (preReorder) {
  const s = reorderLegacy({ g9Order: STORED.g9Order, year: state.year, week: STORED.week, done: state.done, notes: state.notes, ratings: state.ratings, attendance: state.attendance, quiz: XS.quiz, lab: XS.lab });
  Object.assign(state, { done: s.done, notes: s.notes, ratings: s.ratings, attendance: s.attendance });
  XS.quiz = s.quiz; XS.lab = s.lab;
  if (state.year === 'g9' && s.week >= 1) state.week = s.week;
}

const PU = window.PU = {
  version: content().version, content, pack, currentPack, store,
  labsTab: 'notebook',
  scene: style => sceneHtml(style),   // a theme's picture, for the picker
  views: { home: renderToday, year: renderCourseMap, unit: renderUnit, board: renderBoard, badges: renderBadges, parents: renderParents, capstone: renderCapstone, labs: renderLabs, exams: renderExams, studio: renderStudio, transcript: renderTranscript },
  // The menu (U6): the section a page belongs to, and the page's name for the top bar.
  sectionOf: view => sectionOf(view).id,
  crumb: () => crumb(state.view, PU.labsTab),
  renderClass: () => renderPackClass(),
  renderBook: () => renderPackBook(),
  migrateLegacySave, validateBackup, cleanBackup,
  // Subjects, for the older code: this page's subject, the year's full name, a grade's year in the same subject (or its
  // physics), and what has been done in each subject of a grade.
  subject: () => subject(state.year), yearLabel: () => ALL_SUBJECTS.includes(state.view) ? gradeName(state.year) : yearName(state.year), gradeLines,
  // The days done, in the top bar: of this subject, or of all the learner's subjects on a page about all of them.
  headCount: () => ALL_SUBJECTS.includes(state.view) ? myYears().map(classCount).reduce((a, b) => ({ done: a.done + b.done, total: a.total + b.total })) : classCount(state.year),
  gradeAbout: y => manySubjects(y.id) ? subjectsIn(y.id).map(s => s.name + (yearInfo(yearIn(s.id, y.id)).trial ? ' (trial)' : '')).join(' and ') : y.description,
  yearInGrade: grade => { const same = yearIn(subjectOf(state.year), grade); return yearInfo(same) ? same : grade; },
  // The Animation Lab: each subject has its own animations. Chemistry also shows the ones about particles and heat.
  labSims: () => { const own = subjectOf(state.year), of = id => SIM_SUBJECTS[id] || ['physics']; return SIM_IDS.filter(id => of(id).includes(own)).sort((a, b) => (of(b)[0] === own) - (of(a)[0] === own)); },
  reorderBackup: data => reorderLegacy(data),   // a backup made in an earlier week order (its v4 part moves on import)
  // The learner's path (the board switch), for the older code: a week's place, the week at a place, moving by a day,
  // the path's units and classes done. savedPath goes into the quick save, so the first page is right before the records open.
  path: {
    pos: (y, w) => plan.posOf(y, w), at: (y, n) => plan.weekAtPos(y, n), step: (y, w, d, by) => plan.stepClass(y, w, d, by), units: y => plan.unitsOf(y),
    count: y => classCount(y), label: (y, w) => plan.weekLabel({ year: y, week: w }), additional: y => plan.additionalOf(y), length: y => plan.pathLength(y), terms: y => plan.termsOf(y), of: y => plan.pathOf(y)
  },
  savedPath: () => { const b = plan.boardOf(state.year), o = plan.savedOrder(state.year, b); return b === 'cbse' ? undefined : { board: b, order: o || undefined }; },
  savedOff: () => savedOff(),   // the subjects switched off, for the same reason
  g9Order: G9_ORDER,   // the order every save is now written in (legacy persist() and export use it)
  problems: { instance: problemInstance, ray: rayAnswer, shells: shellAnswer, dots: p => dotsAnswer(p.mol), labels: labelAnswer },
  parts: { esc, rich, toast, content, addReading, openDataset, sig },   // for src/late, which must not carry its own copies
  figure: figureHtml,   // figure spec → HTML, for previewing a figure while writing a pack
  tutor, family, sync, problemSets,
  simReadout: readoutFor,
  simCaption: captionFor,
  simPreset: presetFor,
  simShows: showsControl,
  simPrediction: packModel,
  predict: { MODELS, OUTPUTS, outputFor, params },   // used by src/late, which must not carry its own copy
  modelReading, openDataset,
  ensureTemplates, templatesReady,
  // This week has a pack (loaded or still downloading), so the template quick check is not built.
  weekHasPack: () => !!visibleIndexed(state.year, state.week) || unwrittenSlot(state.year, state.week)
};

// The learner's chosen electives change the syllabus of BSc Year 3 and MSc Year 2.
// The pack's own animation replaces the default one for that week.
const legacyCurrentWeek = window.currentWeek;
window.currentWeek = function () {
  const c = legacyCurrentWeek();
  const p = pack(state.year, state.week);
  if (p && p.sim && SIM_NAMES[p.sim]) c.sim = p.sim;
  return c;
};

function renderFormulas(root) {
  const map = content().formulaTex || {};
  root.querySelectorAll('.formula:not([data-tex])').forEach(el => {
    const t = el.textContent.trim();
    if (map[t]) { el.dataset.tex = '1'; el.innerHTML = tex(map[t], true); }
  });
}

// Accessibility (P5): where a view jumps from h1 to h3 (or h2 to h4), add a hidden heading for the missing level.
const SECTION_NAMES = { home: 'Today', year: 'Units', unit: 'The unit', board: 'Your board', badges: 'Badges', parents: 'The week', capstone: 'Capstone', class: "Today's class", book: 'Textbook', lab: 'Model', atlas: 'Topics', resources: 'Resources', exams: 'Practice and exams', labs: 'Your lab work', studio: 'Study studio', grades: 'Progress', settings: 'Settings', transcript: 'Transcript', catalog: 'Years' };
function fixHeadingOrder(root, view) {
  if (!root) return;
  for (let guard = 0; guard < 30; guard++) {
    const hs = [...root.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => h.offsetParent !== null || h.classList.contains('pu-heading-fix'));
    let prev = 0, bad = null;
    for (const h of hs) { const L = Number(h.tagName[1]); if (prev && L > prev + 1) { bad = { h, level: prev + 1 }; break; } prev = L; }
    if (!bad) return;
    const fix = document.createElement('h' + bad.level);
    fix.className = 'sr-only pu-heading-fix';
    fix.textContent = SECTION_NAMES[view] || 'Sections';
    bad.h.parentNode.insertBefore(fix, bad.h);
  }
}

// The day's step bar sticks just under the (sticky) top bar on wide screens.
function setStickyTop() {
  const tb = document.querySelector('.topbar');
  if (tb) document.documentElement.style.setProperty('--pu-top', Math.round(tb.offsetHeight + 6) + 'px');
}
window.addEventListener('resize', () => { if (state.view === 'class') setStickyTop(); });

// The pages that share a section are tabs along its top (U6).
function subnav() {
  const el = document.getElementById('subnav'); if (!el) return;
  const s = sectionOf(state.view), when = { equations: hasEquations(), capstone: hasCapstone(state.year), studio: isResearchYear(state.year) || state.view === 'studio' };
  const tabs = (s.tabs || []).filter(t => !t[2] || !t[2].when || when[t[2].when]);
  el.hidden = !tabs.length;
  el.setAttribute('aria-label', s.name + ' pages');
  const html = tabs.map(([v, name, o]) => { const on = state.view === v && (!o || !o.tab || PU.labsTab === o.tab); return `<button type="button" data-nav="${v}"${o && o.tab ? ` data-labs-go="${o.tab}"` : ''} class="${on ? 'on' : ''}"${on ? ' aria-current="page"' : ''}>${esc(name)}</button>`; }).join('');
  if (el.innerHTML !== html) el.innerHTML = html;
  const cur = el.querySelector('.on'); if (cur && el.scrollWidth > el.clientWidth) el.scrollLeft = cur.offsetLeft - (el.clientWidth - cur.offsetWidth) / 2;
}
// Moving between subjects. A button that belongs to another subject names its year (data-pu-year): the learner is moved
// there first, to where they left off, and then the button does its own work.
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-pu-year]'), id = b && b.dataset.puYear;
  if (id && id !== state.year && yearInfo(id)) setYear(id, true);
}, true);
// The subject bar: on every page about one subject, in a grade that has more than one.
const ALL_SUBJECTS = ['home', 'settings', 'badges', 'parents', 'transcript', 'catalog', 'studio'];
const HERE = { unit: 'year', board: 'year', capstone: 'lab' };   // pages that another subject may not have
function subjectBar() {
  const el = document.getElementById('subjectbar'); if (!el) return;
  const list = subjectsIn(gradeOf(state.year)), show = list.length > 1 && !ALL_SUBJECTS.includes(state.view);
  el.hidden = !show; document.body.dataset.subject = subjectOf(state.year);
  const html = show ? list.map(s => { const on = s.id === subjectOf(state.year); return `<button type="button" class="pu-subj pu-s-${s.prefix || 'phys'} ${on ? 'on' : ''}" data-pu-subject="${s.id}"${on ? ' aria-current="true"' : ''}>${subjectIcon(s.id)}${esc(s.name)}</button>`; }).join('') : '';
  if (el.innerHTML !== html) el.innerHTML = html;
}
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-pu-subject]'); if (!b) return;
  const id = yearIn(b.dataset.puSubject, state.year); if (id === state.year || !yearInfo(id)) return;
  setYear(id, true); navigate(HERE[state.view] || state.view);
});
// The lab's tabs are one page; the tab is chosen before the page opens.
document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-labs-go]'); if (b) PU.labsTab = b.dataset.labsGo; }, true);

// Finishing a class: note the time (streak, badges, parent summary) and say what it did.
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-mark]'); if (!b || !store.isReady()) return;
  const k = b.dataset.mark || key();
  noteMark(k);
  if (state.done[k] && !checkBadges().length) { const s = currentStreak(); if (s.days > 1) setTimeout(() => toast(`🔥 ${s.days} study days in a row`), 900); }
});
document.addEventListener('pu:resolved', () => setTimeout(() => checkBadges(), 50));
// Board tags on every question. Where working out the topic is part of the question (unit sets, review, exams), they wait until it is solved.
setTagger(inst => {
  const hide = inst.mode === 'exam' || (!inst.solved && (inst.mode === 'review' || /-u\d+[a-z]?$/.test(inst.problem.id))), s = subject(inst.problem.id);
  // A review mixes the subjects, so there each question says which one it comes from.
  const from = inst.mode === 'review' && manySubjects(state.year) ? `<span class="pu-boards sm"><span class="pu-board subj"><span aria-hidden="true">${s.icon}</span> ${esc(s.name)}</span></span>` : '';
  return from + (hide ? '' : tagsHtml(problemTags(inst.problem, inst.ctx.packId), 'sm'));
});

function after(view) {
  const v = document.getElementById('view-' + view);
  if (!v) return;
  try {
    if (view === 'class' || view === 'book') {
      enhancePreview(v, view); enhanceResearchClass(v, view);
      if (currentPack()) {
        // Pack days have their own step bar, so the "On this page" links are only kept in the textbook.
        const hadQuick = !!v.querySelector('#quickCheck');
        v.querySelectorAll('#quickCheck').forEach(x => x.remove());
        if (view === 'class' || state.bookTab !== 'read') v.querySelectorAll('.jumpnav').forEach(x => x.remove());
        else if (hadQuick) { v.querySelectorAll('.jumpnav').forEach(x => x.remove()); if (typeof addJumpNav === 'function') addJumpNav(v); }
        setStickyTop();
      }
    }
    if (view === 'class' && currentPack() && state.day === 3) setTimeout(() => applyLock('class'), 0);
    if (view === 'lab') setTimeout(enhanceLab, 0);
    if (v.querySelector('#simCanvas')) { PU.ensureLate(); if (PU.mountTools) PU.mountTools(); }
    if (view === 'atlas') enhanceAtlas();
    if (view === 'grades') enhanceGrades(v);
    if (view === 'studio') hydrateAudio();
    if (view === 'settings') { enhanceSettings(v); tutor.enhanceFamilySettings(v); sync.enhanceSyncSettings(v); const look = v.querySelector('#lookCard'), intro = v.querySelector(':scope > .muted'); if (look && intro) intro.after(look); }
    if (view === 'catalog') enhanceCatalog(v);
    renderFormulas(v);
    fixHeadingOrder(v, view);
    setTimeout(() => fixHeadingOrder(document.getElementById('view-' + view), view), 450);
    setTimeout(() => fixHeadingOrder(document.getElementById('view-' + view), view), 1500);
  } catch (e) { console.error('LampLite enhancement failed on', view, e); }
}

// Pages built from the template tables (hosted site: a separate file, see core/content.js).
function needsTemplates(view) {
  if (view === 'lab' || view === 'atlas') return true;
  // A Grade 9 week that is still being written, or an open week, has its own short page.
  return (view === 'class' || view === 'book') && !visibleIndexed(state.year, state.week) && !unwrittenSlot(state.year, state.week);
}
function waitForTemplates() {
  progressHeader();
  cancelAnimationFrame(raf);
  const view = state.view, v = document.getElementById('view-' + view);
  v.innerHTML = '<div class="card pad section pu-wait" role="status"><p><strong>Opening this page…</strong></p><p class="small muted">Its lessons are still downloading. This only happens once; after that they work offline too.</p></div>';
  ensureTemplates().then(ok => {
    // If the learner has moved to a page that does not need the tables, leave that page alone.
    if (state.view !== view || !needsTemplates(view)) return;
    if (ok) { draw(); return; }
    v.innerHTML = '<div class="card pad section" role="alert"><p><strong>This page could not be downloaded.</strong></p><p class="small muted">Check the internet connection, then try again.</p><button class="btn" data-pu-retry-templates>Try again</button></div>';
  });
}
document.addEventListener('click', e => {
  if (!e.target.closest) return;
  if (e.target.closest('[data-pu-retry-templates]')) draw();
  // "More to try" under a week's model opens another animation in the Animation Lab.
  const lab = e.target.closest('[data-pu-lab]');
  if (lab) { state.selectedLab = lab.dataset.puLab; state.params = {}; state.time = 0; state.step = 0; state.playing = true; navigate('lab'); }
});

// The later animations and the experiment tools (src/late) are their own file on the hosted site, fetched just after
// start-up, or at once when an animation needs them. In the single file they are already on the page.
let lateTag = null;
PU.ensureLate = () => {
  if (window.PU_SCENES || lateTag) return;
  const src = (document.querySelector('meta[name="pu-late"]') || {}).content;
  if (!src) return;
  lateTag = document.createElement('script');
  lateTag.src = src; lateTag.async = true;
  lateTag.addEventListener('error', () => { lateTag.remove(); lateTag = null; });
  document.head.appendChild(lateTag);
};
// Called once src/late has run: a page drawn before it arrived gets its picture and tools.
PU.lateReady = () => { try { if (typeof drawReadingCanvas === 'function') drawReadingCanvas(); if (PU.mountTools) PU.mountTools(); if (state.view === 'labs' && ['equations', 'sensors'].includes(PU.labsTab) || document.querySelector('[data-pu-openpage]')) draw(); } catch (e) { console.error(e); } };

const legacyDraw = window.draw;
for (const e of ['resize', 'pu-formulas']) addEventListener(e, fitFormulas);
document.addEventListener('toggle', fitFormulas, true); document.fonts?.addEventListener?.('loadingdone', fitFormulas);
const WHOLE_YEAR = ['exams', 'grades', 'labs', 'parents', 'transcript'];
window.draw = function () {
  if (WHOLE_YEAR.includes(state.view) && !yearReady(state.year)) ensureYear(state.year).then(ok => { if (ok && WHOLE_YEAR.includes(state.view)) draw(); });
  subjectBar(); subnav();
  if (!templatesReady() && needsTemplates(state.view)) { waitForTemplates(); return; }
  if (PU.views[state.view]) {
    progressHeader();
    cancelAnimationFrame(raf);
    const v = document.getElementById('view-' + state.view);
    try { PU.views[state.view](v); } catch (e) { console.error(e); v.innerHTML = '<div class="alert">This page failed to load. Please export a backup and report the problem.</div>'; }
    enhanceView();
    after(state.view); fitFormulas();
    if (v.querySelector('#simCanvas')) setTimeout(mountSim, 0);
    return;
  }
  legacyDraw();
  after(state.view);
};

applyElectives();
backupHooks();
// The learner's year and the year before (gap-repair bridges reach back one year).
function startupYears() {
  const ids = SCHOOL_YEARS.map(y => y.id), i = ids.indexOf(gradeOf(state.year)), before = i > 0 ? yearIn(subjectOf(state.year), ids[i - 1]) : null;
  return [state.year, before && yearInfo(before) ? before : null];
}
// Start-up waits only for the part of the learner's year that holds this week (a term, in Grade 9).
const [thisYear, yearBefore] = startupYears();
Promise.all([store.initStore(PROFILES.active), ensureYear(thisYear, state.week), ensureYears([yearBefore])]).then(async () => {
  if ((STORED.schemaVersion || 2) < 3 && !IS_FIRST_RUN) {
    // Keep the untouched v3.6 save before stamping it with the new format.
    await store.keepSafetyCopy('v3.6-save', { fromVersion: STORED.schemaVersion || 2, data: JSON.parse(JSON.stringify(STORED)) });
    persist();
  }
  if (preReorder) { const from = Number(preReorder.g9Order) || 1; await store.keepSafetyCopy(from > 1 ? 'pre-reorder-' + from : 'pre-reorder', { fromVersion: 3, data: preReorder }); persist(); }
  applyElectives();
  sync.installSyncHooks();
  startClock();
  // Problems due for spaced review may come from other years: load those years too (hosted site only).
  ensureYears(Object.keys(store.get().reviewQueue || {}).map(yearOfId)).then(r => { if (r.length && state.view === 'class') draw(); });
  // The saved data can be ready before the page has been read to its end (a fast store, a busy computer): then draw as soon as it is.
  if (document.readyState !== 'loading') draw(); else document.addEventListener('DOMContentLoaded', () => draw(), { once: true });
  maybeFirstRun();
  // Fetch the template tables once the start is over, so other years, the Lab and the Atlas open at once
  // and work offline later (hosted site only).
  // The maths library comes a moment earlier: the next page the learner opens probably has equations.
  const later = window.requestIdleCallback || (f => setTimeout(f, 1500));
  if (window.__puLoadKatex) {
    setTimeout(() => later(() => window.__puLoadKatex(), { timeout: 2000 }), 300);
    // Its main fonts too, a little later, so maths looks right offline even before the first lesson with
    // equations has been opened (the service worker keeps them).
    const fonts = ['16px KaTeX_Main', 'bold 16px KaTeX_Main', 'italic 16px KaTeX_Main', 'italic 16px KaTeX_Math', '16px KaTeX_Size1', '16px KaTeX_Size2', '16px KaTeX_AMS'];
    setTimeout(() => later(() => fonts.forEach(f => document.fonts && document.fonts.load(f).catch(() => {})), { timeout: 6000 }), 2500);
  }
  setTimeout(() => later(() => PU.ensureLate(), { timeout: 3000 }), 900);
  if (!templatesReady()) setTimeout(() => later(() => ensureTemplates(), { timeout: 4000 }), 1200);
  // The other subjects' next classes, so that their cards on the Today page are complete.
  const others = dayPlan().filter(p => p.year !== state.year && p.next && !yearReady(p.year, p.next.week));
  if (others.length) Promise.all(others.map(p => ensureYear(p.year, p.next.week))).then(r => { if (r.some(Boolean) && state.view === 'home') draw(); });
  // Then the rest of the year: exams, the report card and review use every week, and offline use needs them.
  if (!yearReady(state.year)) setTimeout(() => later(() => ensureYear(state.year).then(() => { if (WHOLE_YEAR.includes(state.view)) draw(); }), { timeout: 3000 }), 600);
  // And the rest of the learner's other subjects, last. A subject switched off in Settings is not downloaded.
  const more = myYears().filter(y => y !== state.year && !yearReady(y));
  if (more.length) setTimeout(() => later(() => ensureYears(more), { timeout: 6000 }), 4000);
});
