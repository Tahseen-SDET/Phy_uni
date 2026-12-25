// "Research & Thesis" studio for BSc Year 3, MSc and PhD: literature map, proposal, methods checklist,
// mock viva questions, and a thesis space with milestones, files and a supervisor checklist.
import { pythonLabUrl } from '../core/links.js';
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
// ---------- recorded viva (plan 4.4) ----------
// Each answer can be recorded (audio, kept on this device), replayed, and self-assessed against a viva rubric;
// a supervisor or mentor can mark a recording as reviewed.
const MAX_REC_MS = 3 * 60000;
let rec = null; // { q, recorder, chunks, startedAt, timer, stream }
export const recordings = q => { const m = mine(); m.recordings = m.recordings || {}; return (m.recordings[q] = m.recordings[q] || []); };
const canRecord = () => !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
const mmss = ms => { const s = Math.round(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
function pickMime() { for (const t of ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4', 'audio/ogg']) if (window.MediaRecorder && MediaRecorder.isTypeSupported && MediaRecorder.isTypeSupported(t)) return t; return ''; }
export function recorderHtml(i) {
  const list = recordings(i), rubric = R().vivaRubric || [];
  const live = rec && rec.q === i;
  const controls = !canRecord() ? '<p class="small muted">This browser cannot record audio. Answer aloud to someone instead.</p>'
    : live ? `<button class="btn sm" data-rs-recstop="${i}">■ Stop recording <span data-rs-clock>0:00</span></button> <span class="small muted">Up to ${MAX_REC_MS / 60000} minutes.</span>`
    : `<button class="btn sm outline" data-rs-rec="${i}" ${rec ? 'disabled' : ''}>🎙 Record my answer</button>`;
  return `<div class="pu-viva-rec">${controls}${list.map((r, j) => `<div class="note-box section pu-viva-take"><div class="between"><strong>Take ${j + 1}</strong><span class="small muted">${esc(new Date(r.at).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' }))} · ${mmss(r.dur)}</span></div>
    <audio controls preload="none" data-rs-audio="${esc(r.key)}"></audio>
    <p class="small"><strong>Mark your own answer:</strong></p>${rubric.map(c => `<label class="pu-tick"><input type="checkbox" data-rs-vmark="${i}:${j}:${esc(c.id)}" ${(r.marks || {})[c.id] ? 'checked' : ''}> ${esc(c.label)}</label>`).join('')}
    <p class="small">Self-assessment: <strong>${Object.values(r.marks || {}).filter(Boolean).length} of ${rubric.length}</strong></p>
    <label class="pu-tick"><input type="checkbox" data-rs-vreviewed="${i}:${j}" ${r.reviewed ? 'checked' : ''}> <span>Listened to and discussed with ${state.view === 'capstone' ? 'a parent, teacher or friend' : 'a supervisor or mentor'}</span></label>
    <button class="btn sm outline" data-rs-vdel="${i}:${j}">Delete this take</button></div>`).join('')}</div>`;
}
function vivaHtml() {
  const m = mine(), qs = R().vivaQuestions[vivaSet(state.year)] || [];
  return `<p class="small muted">Answer aloud first, as in a real viva: record your answer, listen back, and mark it against the checklist. Then write the key points. Ask a mentor to put two of these to you without warning. Recordings stay on this device; they are not included in backups or sync.</p>${qs.map((q, i) => `<div class="pu-claim"><p><strong>${i + 1}. ${rich(q)}</strong></p>${recorderHtml(i)}<textarea class="pu-text" data-rs-viva="${i}" placeholder="Key points of your answer">${esc(m.viva[i] || '')}</textarea></div>`).join('')}`;
}
// Audio players are filled in after the page is drawn (the files are read from this device's storage).
const audioUrls = [];
export async function hydrateAudio() {
  while (audioUrls.length) URL.revokeObjectURL(audioUrls.pop());
  for (const el of document.querySelectorAll('[data-rs-audio]')) {
    const blob = await store.getFile(el.dataset.rsAudio);
    if (blob) { const u = URL.createObjectURL(blob); audioUrls.push(u); el.src = u; } else el.replaceWith(Object.assign(document.createElement('span'), { className: 'small muted', textContent: 'Recording not found on this device.' }));
  }
}
async function startRecording(q) {
  if (rec) return;
  let stream;
  try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); }
  catch (e) { toast('Microphone access was not allowed. Allow it in the browser\'s site settings to record.'); return; }
  const mime = pickMime();
  const recorder = new MediaRecorder(stream, mime ? { mimeType: mime } : undefined);
  rec = { q, recorder, chunks: [], startedAt: Date.now(), stream, mime: recorder.mimeType || mime || 'audio/webm' };
  recorder.ondataavailable = e => { if (e.data && e.data.size) rec.chunks.push(e.data); };
  recorder.onstop = () => finishRecording();
  recorder.start(1000);
  rec.timer = setInterval(() => { const el = document.querySelector('[data-rs-clock]'); if (el) el.textContent = mmss(Date.now() - rec.startedAt); if (Date.now() - rec.startedAt >= MAX_REC_MS) stopRecording(); }, 500);
  keep();
}
function stopRecording() { if (rec && rec.recorder.state !== 'inactive') rec.recorder.stop(); }
async function finishRecording() {
  const r = rec; if (!r) return;
  clearInterval(r.timer); r.stream.getTracks().forEach(t => t.stop());
  const blob = new Blob(r.chunks, { type: r.mime });
  const dur = Date.now() - r.startedAt;
  rec = null;
  if (!blob.size) { toast('Nothing was recorded. Check the microphone and try again.'); keep(); return; }
  const key = `viva:${state.year}:${r.q}:${Date.now()}`;
  if (!(await store.putFile(key, blob))) { toast('This browser cannot store recordings. Try another browser.'); keep(); return; }
  recordings(r.q).push({ key, at: Date.now(), dur, mime: r.mime, size: blob.size, marks: {}, reviewed: false });
  store.save(); toast('Recording saved. Listen back and mark it.'); keep();
}
function thesisHtml() {
  const t = thesis(), ms = R().milestones;
  const status = ['Not started', 'In progress', 'Draft done', 'Signed off'];
  return `<p class="small muted">Milestones for the ${esc(YEAR_BY_ID[state.year].name)} project. Attach drafts and data (kept on this device), and ask a supervisor, teacher or mentor to tick their checklist.</p>${ms.map(m => { const s = t.milestones[m.id] || { status: 0, notes: '', files: [] }; return `<div class="card pad pu-mile"><div class="between"><h3>${esc(m.name)}</h3><select data-rs-mstatus="${esc(m.id)}" aria-label="Status">${status.map((x, i) => `<option value="${i}" ${s.status === i ? 'selected' : ''}>${x}</option>`).join('')}</select></div><p class="small">${rich(m.desc)}</p><textarea class="pu-text" data-rs-mnotes="${esc(m.id)}" placeholder="Notes, decisions, open problems">${esc(s.notes || '')}</textarea><div class="row"><label class="btn sm outline" for="rsFile-${esc(m.id)}">📎 Attach file</label><input type="file" id="rsFile-${esc(m.id)}" data-rs-file="${esc(m.id)}" hidden>${(s.files || []).map((f, i) => `<span class="pill">${esc(f.name)} <button class="pf-btn" data-rs-getfile="${esc(m.id)}:${i}">open</button><button class="pf-btn" data-rs-delfile="${esc(m.id)}:${i}" aria-label="Remove">✕</button></span>`).join('')}</div></div>`; }).join('')}<div class="card pad"><h3>Supervisor checklist</h3><label class="pu-field"><span class="small">Supervisor or mentor name</span><input data-rs-supname value="${esc(t.supervisorName || '')}"></label>${R().supervisorChecklist.map(c => `<label class="pu-tick"><input type="checkbox" data-rs-sup="${esc(c.id)}" ${t.supervisor[c.id] ? 'checked' : ''}> ${esc(c.label)}</label>`).join('')}<p class="small muted">This record is for your own planning. It is not an academic award.</p></div>`;
}

export function renderStudio(v) {
  if (!isResearchYear(state.year)) {
    v.innerHTML = `<div class="eyebrow">RESEARCH &amp; THESIS</div><h1>Your research studio opens in BSc Year 3.</h1><p class="muted">From BSc Year 3 onwards, your subject becomes your own questions: reading papers, writing a proposal, designing methods, and defending your thesis in a viva. Choose BSc Year 3, an MSc or a PhD year at the top to open the studio.</p><div class="card pad section"><h3>Start the habits now</h3><ul><li>Keep a lab notebook in the Data &amp; Labs section.</li><li>Do the open puzzle at the end of each week.</li><li>Analyse a historic experiment before reading its conclusion.</li></ul></div>`;
    return;
  }
  const tabs = [['thesis', 'Thesis milestones'], ['lit', 'Literature map'], ['proposal', 'Proposal'], ['methods', 'Methods checklist'], ['viva', 'Mock viva']];
  const body = tab === 'lit' ? literatureHtml() : tab === 'proposal' ? proposalHtml() : tab === 'methods' ? methodsHtml() : tab === 'viva' ? vivaHtml() : thesisHtml();
  v.innerHTML = `<div class="eyebrow">RESEARCH &amp; THESIS · ${esc(YEAR_BY_ID[state.year].name)}</div><h1>Research studio</h1><p class="muted">In research years the weekly chapters set the topic; the real work happens here. For analysis, open the <a href="${pythonLabUrl()}" target="_blank" rel="noopener">Python lab</a>: Python running in your browser, with a starter notebook that fits your data. Export a dataset as CSV from the data notebook and drag it in. It needs the internet the first time; after that it also works offline.</p><div class="row pu-tabs">${tabs.map(([id, l]) => `<button class="btn sm ${tab === id ? '' : 'outline'}" data-rs-tab="${id}">${l}</button>`).join('')}</div><div class="card pad section">${body}</div>`;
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

const keep = () => { const y = window.scrollY; draw(); window.scrollTo(0, y); if (tab === 'viva' || state.view === 'capstone') hydrateAudio(); };
const HERE = ['studio', 'capstone'];   // the capstone's viva uses the same recorder
document.addEventListener('click', async e => {
  const b = e.target.closest && e.target.closest('button,label'); if (!b || !HERE.includes(state.view)) return;
  if (b.dataset.rsTab) { tab = b.dataset.rsTab; draw(); if (tab === 'viva') hydrateAudio(); return; }
  if (b.dataset.rsRec !== undefined) { startRecording(Number(b.dataset.rsRec)); return; }
  if (b.dataset.rsRecstop !== undefined) { stopRecording(); return; }
  if (b.dataset.rsVdel) { const [q, j] = b.dataset.rsVdel.split(':').map(Number); if (!confirm('Delete this recording?')) return; const list = recordings(q); const t = list.splice(j, 1)[0]; if (t) await store.deleteFile(t.key); store.save(); keep(); return; }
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
  const t = e.target; if (!t || !t.dataset || !HERE.includes(state.view)) return;
  if (t.dataset.rsCheck) { mine().checks[t.dataset.rsCheck] = t.checked; store.save(); }
  if (t.dataset.rsSup) { thesis().supervisor[t.dataset.rsSup] = t.checked; store.save(); }
  if (t.dataset.rsVmark) { const [q, j, id] = t.dataset.rsVmark.split(':'); const r = recordings(Number(q))[Number(j)]; if (r) { r.marks = r.marks || {}; r.marks[id] = t.checked; store.save(); keep(); } }
  if (t.dataset.rsVreviewed) { const [q, j] = t.dataset.rsVreviewed.split(':').map(Number); const r = recordings(q)[j]; if (r) { r.reviewed = t.checked; store.save(); } }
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
