// Small DOM and text helpers, plus maths rendering with KaTeX.
import katex from 'katex';

export const esc = x => String(x ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export function tex(src, display = false) {
  try { return katex.renderToString(String(src), { displayMode: display, throwOnError: false, output: 'html', strict: false }); }
  catch (e) { return '<code>' + esc(src) + '</code>'; }
}

// A key equation that is wider than its card, on a phone, is written a little smaller, down to 11 px.
export function fitFormulas() {
  for (const e of document.querySelectorAll('.pu-eq > div:first-child')) {
    const k = e.querySelector('.katex'), have = e.clientWidth; if (!k || !have) continue;
    k.style.fontSize = '';
    const b = [...k.querySelectorAll('.base')].map(x => x.getBoundingClientRect()); if (!b.length) continue;
    const need = Math.max(...b.map(r => r.right)) - Math.min(...b.map(r => r.left));
    if (need > have) k.style.fontSize = Math.max(0.7, 1.21 * 0.98 * have / need) + 'em';
  }
}

// Rich text for content: escapes HTML, renders $$display$$ and $inline$ TeX, **bold**, *italic*, and paragraph breaks.
export function rich(text) {
  const s = String(text ?? '');
  const out = [];
  const re = /\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g;
  let last = 0, m;
  while ((m = re.exec(s))) {
    out.push(inline(s.slice(last, m.index)));
    out.push(m[1] !== undefined ? `<div class="pu-math">${tex(m[1], true)}</div>` : tex(m[2], false));
    last = re.lastIndex;
  }
  out.push(inline(s.slice(last)));
  return out.join('').replace(/\n\n+/g, '</p><p>');
}
function inline(t) {
  return esc(t).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/(^|[^*])\*([^*\n]+?)\*/g, '$1<em>$2</em>');
}
export const para = text => `<p>${rich(text)}</p>`;

export function toast(msg) {
  if (typeof window.toastUi === 'function') { try { window.toastUi(msg); return; } catch (e) { /* fall through */ } }
  let t = document.getElementById('puToast');
  if (!t) { t = document.createElement('div'); t.id = 'puToast'; t.className = 'pu-toast'; t.setAttribute('role', 'status'); document.body.appendChild(t); }
  t.textContent = msg; t.classList.add('show'); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('show'), 3200);
}

export function section(html, cls = '') { const s = document.createElement('section'); s.className = 'card pad section ' + cls; s.innerHTML = html; return s; }
export const pill = (text, kind = '') => `<span class="pill ${kind}">${esc(text)}</span>`;
export function download(name, text, type = 'text/plain') {
  const b = new Blob([text], { type }), u = URL.createObjectURL(b), a = document.createElement('a');
  a.href = u; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 1500);
}
export const pct = v => (v === null || v === undefined) ? '—' : Math.round(v * 100) + '%';
