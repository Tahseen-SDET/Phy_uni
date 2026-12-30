// Hosted site only (the single-file build bundles KaTeX itself): KaTeX arrives as its own cached file,
// fetched after start-up. Until it is there, maths is written as a placeholder that is rendered as soon
// as KaTeX has loaded, so pages never wait for it.
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const OPTS = { throwOnError: false, output: 'html', strict: false };
let waiting = false;

function renderWaiting() {
  waiting = false;
  if (!window.katex) return;
  document.querySelectorAll('.pu-tex-wait').forEach(el => {
    try { el.outerHTML = window.katex.renderToString(el.dataset.tex, { ...OPTS, displayMode: el.dataset.display === '1' }); }
    catch (e) { el.classList.remove('pu-tex-wait'); }
  });
  dispatchEvent(new Event('pu-formulas'));
}
// The file's address is in <meta name="pu-katex">. It is fetched after start-up (main.js), or at once when
// a page needs maths sooner.
let tag = null;
function load() {
  if (window.katex || tag) return;
  const src = (document.querySelector('meta[name="pu-katex"]') || {}).content;
  if (!src) return;
  tag = document.createElement('script');
  tag.src = src; tag.async = true; tag.id = 'pu-katex';
  tag.addEventListener('load', renderWaiting);
  tag.addEventListener('error', () => { tag.remove(); tag = null; waiting = false; });   // the TeX source stays readable
  document.head.appendChild(tag);
}
window.__puLoadKatex = load;
function whenLoaded() {
  if (waiting) return;
  waiting = true;
  if (window.katex) { setTimeout(renderWaiting, 0); return; }
  load();
}

export default {
  renderToString(src, opts = {}) {
    if (window.katex) return window.katex.renderToString(src, opts);
    whenLoaded();
    return `<span class="pu-tex-wait${opts.displayMode ? ' pu-tex-display' : ''}" data-tex="${esc(src)}" data-display="${opts.displayMode ? 1 : 0}">${esc(src)}</span>`;
  }
};
