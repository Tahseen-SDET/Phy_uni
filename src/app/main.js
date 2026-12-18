// Pocket Uni v4 entry point. Runs after the legacy v3.6 app code and before the first draw().
// It loads embedded content and learner data, adds new views, and enhances legacy views after each render.
import { loadContent, content, pack, ensureYears, templatesReady, ensureTemplates, visibleIndexed } from './core/content.js';
import * as store from './core/store.js';
import { tex } from './core/dom.js';
import { renderPackClass, renderPackBook, currentPack } from './features/weekPack.js';
import { enhanceLab, applyLock, readoutFor, captionFor } from './features/predictLab.js';
import { enhanceAtlas } from './features/atlasMap.js';
import { renderLabs } from './features/labsView.js';
import { renderExams } from './features/exams.js';
import { renderStudio, enhanceResearchClass, hydrateAudio } from './features/research.js';
import { renderTranscript, applyElectives } from './features/credits.js';
import { enhancePreview, enhanceHome, enhanceCatalog } from './features/preview.js';
import { enhanceGrades } from './features/reportCard.js';
import { enhanceSettings, backupHooks } from './features/settingsExtra.js';
import { maybeFirstRun } from './features/placement.js';
import { migrateLegacySave, validateBackup } from './core/migrate.js';
import { instance as problemInstance } from './engine/problems.js';
import { figureHtml } from './engine/figure.js';
import * as tutor from './features/tutor.js';
import * as family from './core/family.js';
import * as sync from './features/sync.js';
import * as problemSets from './features/problemSets.js';

loadContent();
const PU = window.PU = {
  version: content().version, content, pack, currentPack, store,
  labsTab: 'notebook',
  views: { labs: renderLabs, exams: renderExams, studio: renderStudio, transcript: renderTranscript },
  renderClass: () => renderPackClass(),
  renderBook: () => renderPackBook(),
  migrateLegacySave, validateBackup,
  problems: { instance: problemInstance },
  figure: figureHtml,   // figure spec → HTML, for previewing a figure while writing a pack
  tutor, family, sync, problemSets,
  simReadout: readoutFor,
  simCaption: captionFor,
  ensureTemplates, templatesReady,
  // This week has a pack (loaded or still downloading), so the template quick check is not built.
  weekHasPack: () => !!visibleIndexed(state.year, state.week)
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
const SECTION_NAMES = { home: 'Your year at a glance', year: 'Plan your year', class: "Today's class", book: 'Textbook', lab: 'Model', atlas: 'Topics', resources: 'Resources', exams: 'Practice and exams', labs: 'Your lab work', studio: 'Study studio', grades: 'Progress', settings: 'Settings', transcript: 'Transcript', catalog: 'Years' };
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
  if (tb) document.documentElement.style.setProperty('--pu-top', Math.round(tb.offsetHeight + 18) + 'px');
}
window.addEventListener('resize', () => { if (state.view === 'class') setStickyTop(); });

function after(view) {
  const v = document.getElementById('view-' + view);
  if (!v) return;
  try {
    if (view === 'home') enhanceHome(v);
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
    if (view === 'atlas') enhanceAtlas();
    if (view === 'grades') enhanceGrades(v);
    if (view === 'studio') hydrateAudio();
    if (view === 'settings') { enhanceSettings(v); tutor.enhanceFamilySettings(v); sync.enhanceSyncSettings(v); }
    if (view === 'catalog') enhanceCatalog(v);
    renderFormulas(v);
    fixHeadingOrder(v, view);
    setTimeout(() => fixHeadingOrder(document.getElementById('view-' + view), view), 450);
    setTimeout(() => fixHeadingOrder(document.getElementById('view-' + view), view), 1500);
  } catch (e) { console.error('Pocket Uni enhancement failed on', view, e); }
}

// Pages built from the template tables (hosted site: a separate file, see core/content.js).
function needsTemplates(view) {
  if (view === 'lab' || view === 'atlas') return true;
  return (view === 'class' || view === 'book') && !visibleIndexed(state.year, state.week);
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
document.addEventListener('click', e => { if (e.target.closest && e.target.closest('[data-pu-retry-templates]')) draw(); });

const legacyDraw = window.draw;
window.draw = function () {
  if (!templatesReady() && needsTemplates(state.view)) { waitForTemplates(); return; }
  if (PU.views[state.view]) {
    progressHeader();
    cancelAnimationFrame(raf);
    const v = document.getElementById('view-' + state.view);
    try { PU.views[state.view](v); } catch (e) { console.error(e); v.innerHTML = '<div class="alert">This page failed to load. Please export a backup and report the problem.</div>'; }
    enhanceView();
    after(state.view);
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
  const ids = SCHOOL_YEARS.map(y => y.id), i = ids.indexOf(state.year);
  return [state.year, i > 0 ? ids[i - 1] : null];
}
Promise.all([store.initStore(PROFILES.active), ensureYears(startupYears())]).then(async () => {
  if ((STORED.schemaVersion || 2) < 3 && !IS_FIRST_RUN) {
    // Keep the untouched v3.6 save before stamping it with the new format.
    await store.keepSafetyCopy('v3.6-save', { fromVersion: STORED.schemaVersion || 2, data: JSON.parse(JSON.stringify(STORED)) });
    persist();
  }
  applyElectives();
  sync.installSyncHooks();
  // Problems due for spaced review may come from other years: load those years too (hosted site only).
  ensureYears(Object.keys(store.get().reviewQueue || {}).map(pid => pid.split('-')[0])).then(r => { if (r.length && state.view === 'class') draw(); });
  if (document.readyState !== 'loading') draw();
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
  if (!templatesReady()) setTimeout(() => later(() => ensureTemplates(), { timeout: 4000 }), 1200);
});
