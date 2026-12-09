// "Research & Thesis" studio for BSc Year 3, MSc and PhD: literature map, proposal, methods checklist,
// mock viva questions, and a thesis space with milestones, files and a supervisor checklist.
import { esc, rich, toast, download } from '../core/dom.js';
import { content } from '../core/content.js';
import * as store from '../core/store.js';

const RESEARCH_YEARS = ['ug3', 'msc1', 'msc2', 'phd1', 'phd2', 'phd3'];
export const isResearchYear = id => RESEARCH_YEARS.includes(id);
let tab = 'thesis';
const R = () => content().research || { proposalFields: [], methodsChecklist: [], vivaQuestions: {}, milestones: [], supervisorChecklist: [] };
const mine = () => { const y = state.year; store.get().research[y] = store.get().research[y] || { papers: [], proposal: {}, checks: {}, viva: {} }; return store.get().research[y]; };
const thesis = () => { const y = state.year; store.get().thesis[y] = store.get().thesis[y] || { milestones: {}, supervisor: {}, supervisorName: '' }; return store.get().thesis[y]; };
const vivaSet = y => y.startsWith('phd') ? 'phd' : y.startsWith('msc') ? 'msc' : 'ug3';

function literatureHtml() {
  const m = mine();
  return `<p class="small muted">Record each paper you read: what it claims, how it knows, and why it matters for your question. A good literature map shows agreements, disagreements and gaps.</p><table class="pu-table"><thead><tr><th>Paper (authors, year)</th><th>Main claim</th><th>Method and evidence</th><th>Relevance or gap</th><th></th></tr></thead><tbody>${m.papers.map((p, i) => `<tr>${['ref', 'claim', 'method', 'gap'].map(k => `<td><textarea class="pu-cell" data-rs-paper="${i}:${k}" aria-label="${k}">${esc(p[k] || '')}</textarea></td>`).join('')}<td><button class="pf-btn" data-rs-delpaper="${i}" aria-label="Delete">✕</button></td></tr>`).join('')}</tbody></table><div class="row"><button class="btn sm secondary" data-rs-addpaper>+ Paper</button><button class="btn sm outline" data-rs-export>⬇ Export studio as text</button></div>`;
}
function proposalHtml() {
  const m = mine();
  return `${R().proposalFields.map(f => `<label class="pu-field"><strong>${esc(f.label)}</strong><span class="small muted">${esc(f.help)}</span><textarea data-rs-prop="${esc(f.id)}">${esc(m.proposal[f.id] || '')}</textarea></label>`).join('')}<p class="small muted">Saved automatically. Share the exported text with your supervisor or mentor.</p>`;
}
function methodsHtml() {
  const m = mine(), list = R().methodsChecklist;
  const done = list.filter(c => m.checks[c.id]).length;
  return `<p><strong>${done} of ${list.length}</strong> done.</p>${list.map(c => `<label class="pu-tick"><input type="checkbox" data-rs-check="${esc(c.id)}" ${m.checks[c.id] ? 'checked' : ''}> <span><strong>${esc(c.label)}</strong><br><span class="small muted">${esc(c.help)}</span></span></label>`).join('')}`;
}
function vivaHtml() {
  const m = mine(), qs = R().vivaQuestions[vivaSet(state.year)] || [];
  return `<p class="small muted">Answer aloud first, as in a real viva, then write the key points. Ask a mentor to put two of these to you without warning.</p>${qs.map((q, i) => `<div class="pu-claim"><p><strong>${i + 1}. ${rich(q)}</strong></p><textarea class="pu-text" data-rs-viva="${i}">${esc(m.viva[i] || '')}</textarea></div>`).join('')}`;
}
function thesisHtml() {
  const t = thesis(), ms = R().milestones;
  const status = ['Not started', 'In progress', 'Draft done', 'Signed off'];
  return `<p class="small muted">Milestones for the ${esc(YEAR_BY_ID[state.year].name)} project. Attach drafts and data (kept on this device), and ask a supervisor, teacher or mentor to tick their checklist.</p>${ms.map(m => { const s = t.milestones[m.id] || { status: 0, notes: '', files: [] }; return `<div class="card pad pu-mile"><div class="between"><h3>${esc(m.name)}</h3><select data-rs-mstatus="${esc(m.id)}" aria-label="Status">${status.map((x, i) => `<option value="${i}" ${s.status === i ? 'selected' : ''}>${x}</option>`).join('')}</select></div><p class="small">${rich(m.desc)}</p><textarea class="pu-text" data-rs-mnotes="${esc(m.id)}" placeholder="Notes, decisions, open problems">${esc(s.notes || '')}</textarea><div class="row"><label class="btn sm outline" for="rsFile-${esc(m.id)}">📎 Attach file</label><input type="file" id="rsFile-${esc(m.id)}" data-rs-file="${esc(m.id)}" hidden>${(s.files || []).map((f, i) => `<span class="pill">${esc(f.name)} <button class="pf-btn" data-rs-getfile="${esc(m.id)}:${i}">open</button><button class="pf-btn" data-rs-delfile="${esc(m.id)}:${i}" aria-label="Remove">✕</button></span>`).join('')}</div></div>`; }).join('')}<div class="card pad"><h3>Supervisor checklist</h3><label class="pu-field"><span class="small">Supervisor or mentor name</span><input data-rs-supname value="${esc(t.supervisorName || '')}"></label>${R().supervisorChecklist.map(c => `<label class="pu-tick"><input type="checkbox" data-rs-sup="${esc(c.id)}" ${t.supervisor[c.id] ? 'checked' : ''}> ${esc(c.label)}</label>`).join('')}<p class="small muted">This record is for your own planning. It is not an academic award.</p></div>`;
}

export function renderStudio(v) {
  if (!isResearchYear(state.year)) {
    v.innerHTML = `<div class="eyebrow">RESEARCH &amp; THESIS</div><h1>Your research studio opens in BSc Year 3.</h1><p class="muted">From BSc Year 3 onwards, physics becomes your own questions: reading papers, writing a proposal, designing methods, and defending your thesis in a viva. Choose BSc Year 3, an MSc or a PhD year at the top to open the studio.</p><div class="card pad section"><h3>Start the habits now</h3><ul><li>Keep a lab notebook in the Data &amp; Labs section.</li><li>Do the open puzzle at the end of each week.</li><li>Analyse a historic experiment before reading its conclusion.</li></ul></div>`;
    return;
  }
  const tabs = [['thesis', 'Thesis milestones'], ['lit', 'Literature map'], ['proposal', 'Proposal'], ['methods', 'Methods checklist'], ['viva', 'Mock viva']];
  const body = tab === 'lit' ? literatureHtml() : tab === 'proposal' ? proposalHtml() : tab === 'methods' ? methodsHtml() : tab === 'viva' ? vivaHtml() : thesisHtml();
  v.innerHTML = `<div class="eyebrow">RESEARCH &amp; THESIS · ${esc(YEAR_BY_ID[state.year].name)}</div><h1>Research studio</h1><p class="muted">In research years the weekly chapters set the topic; the real work happens here. For analysis, run Python in your browser with <a href="https://jupyter.org/try-jupyter/lab/" target="_blank" rel="noopener">JupyterLite</a> (needs an internet connection) and record results in the data notebook.</p><div class="row pu-tabs">${tabs.map(([id, l]) => `<button class="btn sm ${tab === id ? '' : 'outline'}" data-rs-tab="${id}">${l}</button>`).join('')}</div><div class="card pad section">${body}</div>`;
}

export function enhanceResearchClass(v, view) {
  if (view !== 'class' || !isResearchYear(state.year) || v.querySelector('.pu-studio-card')) return;
  const days = v.querySelector('.days');
  const card = document.createElement('div');
  card.className = 'card pad section pu-studio-card';
  card.innerHTML = `<div class="between"><div><div class="eyebrow">RESEARCH YEAR</div><h3>This week's topic feeds your own project</h3><p class="small">Use today's chapter as background reading, then do the real work in the research studio: add papers to your literature map, refine your proposal and update your thesis milestones.</p></div><button class="btn" data-nav="studio">Open the research studio →</button></div>`;
  if (days) days.insertAdjacentElement('afterend', card); else v.prepend(card);
}

function studioText() {
  const m = mine(), t = thesis(), y = YEAR_BY_ID[state.year].name;
  const lines = [`Research studio · ${y} · ${currentProfile().name}`, '', 'PROPOSAL', ...R().proposalFields.map(f => `${f.label}:\n${m.proposal[f.id] || '—'}\n`), 'LITERATURE MAP', ...m.papers.map(p => `- ${p.ref}\n  Claim: ${p.claim}\n  Method: ${p.method}\n  Relevance: ${p.gap}`), '', 'MILESTONES', ...R().milestones.map(x => `- ${x.name}: ${['Not started', 'In progress', 'Draft done', 'Signed off'][(t.milestones[x.id] || {}).status || 0]}`)];
  return lines.join('\n');
}

const keep = () => { const y = window.scrollY; draw(); window.scrollTo(0, y); };
document.addEventListener('click', async e => {
  const b = e.target.closest && e.target.closest('button,label'); if (!b || state.view !== 'studio') return;
  if (b.dataset.rsTab) { tab = b.dataset.rsTab; draw(); return; }
  if (b.hasAttribute('data-rs-addpaper')) { mine().papers.push({ ref: '', claim: '', method: '', gap: '' }); store.save(); keep(); return; }
  if (b.dataset.rsDelpaper) { mine().papers.splice(Number(b.dataset.rsDelpaper), 1); store.save(); keep(); return; }
  if (b.hasAttribute('data-rs-export')) { download('Research_studio.txt', studioText()); return; }
  if (b.dataset.rsGetfile) { const [mid, i] = b.dataset.rsGetfile.split(':'); const f = thesis().milestones[mid].files[i]; const blob = await store.getFile(f.key); if (!blob) { toast('File not found on this device.'); return; } const u = URL.createObjectURL(blob); const a = document.createElement('a'); a.href = u; a.download = f.name; a.click(); setTimeout(() => URL.revokeObjectURL(u), 2000); return; }
  if (b.dataset.rsDelfile) { const [mid, i] = b.dataset.rsDelfile.split(':'); const s = thesis().milestones[mid]; const f = s.files.splice(Number(i), 1)[0]; await store.deleteFile(f.key); store.save(); keep(); }
});
document.addEventListener('input', e => {
  const t = e.target; if (!t || !t.dataset || state.view !== 'studio') return;
  if (t.dataset.rsPaper) { const [i, k] = t.dataset.rsPaper.split(':'); mine().papers[i][k] = t.value; store.save(); }
  if (t.dataset.rsProp) { mine().proposal[t.dataset.rsProp] = t.value; store.save(); }
  if (t.dataset.rsViva) { mine().viva[t.dataset.rsViva] = t.value; store.save(); }
  if (t.dataset.rsMnotes) { const ms = thesis().milestones; ms[t.dataset.rsMnotes] = ms[t.dataset.rsMnotes] || { status: 0, notes: '', files: [] }; ms[t.dataset.rsMnotes].notes = t.value; store.save(); }
  if (t.hasAttribute('data-rs-supname')) { thesis().supervisorName = t.value; store.save(); }
});
document.addEventListener('change', async e => {
  const t = e.target; if (!t || !t.dataset || state.view !== 'studio') return;
  if (t.dataset.rsCheck) { mine().checks[t.dataset.rsCheck] = t.checked; store.save(); }
  if (t.dataset.rsSup) { thesis().supervisor[t.dataset.rsSup] = t.checked; store.save(); }
  if (t.dataset.rsMstatus) { const ms = thesis().milestones; ms[t.dataset.rsMstatus] = ms[t.dataset.rsMstatus] || { status: 0, notes: '', files: [] }; ms[t.dataset.rsMstatus].status = Number(t.value); store.save(); }
  if (t.dataset.rsFile && t.files[0]) {
    const f = t.files[0]; if (f.size > 20 * 1024 * 1024) { toast('Files up to 20 MB, please.'); return; }
    const key = `thesis:${state.year}:${t.dataset.rsFile}:${Date.now()}`;
    const ok = await store.putFile(key, f);
    if (!ok) { toast('This browser cannot store files here. Keep the file elsewhere and note its location.'); return; }
    const ms = thesis().milestones; ms[t.dataset.rsFile] = ms[t.dataset.rsFile] || { status: 0, notes: '', files: [] };
    ms[t.dataset.rsFile].files = [...(ms[t.dataset.rsFile].files || []), { key, name: f.name, size: f.size }]; store.save(); keep();
  }
});
