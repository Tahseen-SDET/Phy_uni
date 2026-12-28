// Phone-sensor tools: stopwatch, accelerometer, pitch meter, two-click drop timer and light meter.
// Every tool can also take typed-in readings, so each lab still works without the sensor.
// Few pages need them, so they come with the later file; the app's own parts are handed over in PU.parts (main.js).
const { esc, rich, toast, content, addReading, openDataset, sig } = window.PU ? window.PU.parts : {};

export const sensorState = { lab: null };
let running = null; // { stop() }
function stopAll() { if (running) { try { running.stop(); } catch (e) { /* ignore */ } running = null; } }

const support = {
  motion: () => typeof window.DeviceMotionEvent !== 'undefined',
  mic: () => !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && (window.AudioContext || window.webkitAudioContext)),
  camera: () => !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia)
};

export function sensorsHtml() {
  const labs = (content().labs && content().labs.labs) || [];
  const cur = labs.find(l => l.id === sensorState.lab);
  if (!cur) {
    return `<p class="muted">Your phone has a motion sensor, a microphone and a camera. These labs turn them into measuring instruments. Every lab also accepts typed-in measurements, so you can use a stopwatch or ruler instead.</p><div class="grid2">${labs.map(l => `<div class="card pad"><span class="pill">${esc(l.toolName)}</span><h3 style="margin-top:10px">${esc(l.title)}</h3><p class="small">${rich(l.find)}</p><p class="small muted">Ages ${esc(l.ages)} · ${esc(l.time)}</p><button class="btn sm" data-sx-open="${esc(l.id)}">Open lab</button></div>`).join('')}</div>`;
  }
  return `<button class="btn sm outline" data-sx-back>← All sensor labs</button><div class="card pad section"><span class="pill">${esc(cur.toolName)}</span><h2 style="margin-top:10px">${esc(cur.title)}</h2><p>${rich(cur.find)}</p><div class="alert"><strong>Safety:</strong> ${rich(cur.safety)}</div><h3>Steps</h3><ol>${cur.steps.map(s => `<li>${rich(s)}</li>`).join('')}</ol><h3>Then analyse</h3><p>${rich(cur.analysis)}</p></div><div class="card pad section" id="sxTool">${toolHtml(cur)}</div><div class="card pad section"><h3>Typed reading</h3><p class="small muted">No sensor, or measuring by hand? Enter a reading here.</p><div class="row"><label>${esc(cur.columns[0].name)} (${esc(cur.columns[0].unit)}) <input class="pu-num sm" id="sxX" inputmode="decimal"></label><label>${esc(cur.columns[1].name)} (${esc(cur.columns[1].unit)}) <input class="pu-num sm" id="sxY" inputmode="decimal"></label><button class="btn sm" data-sx-typed>Add to notebook</button><button class="btn sm outline" data-sx-notebook>Open this lab's data</button></div></div>`;
}

function xInput(l) { return `<label class="pu-xin">${esc(l.columns[0].name)} for this reading (${esc(l.columns[0].unit)}): <input class="pu-num sm" id="sxToolX" inputmode="decimal"></label>`; }

function toolHtml(l) {
  const t = l.tool;
  if (t === 'stopwatch') return `<h3>Stopwatch</h3><div class="pu-big" id="sxTime">0.00 s</div><div class="row"><button class="btn" data-sx-sw="start">Start</button><button class="btn outline" data-sx-sw="lap">Lap</button><button class="btn outline" data-sx-sw="stop">Stop</button><button class="btn outline" data-sx-sw="reset">Reset</button></div><ol class="small" id="sxLaps"></ol><p class="small muted">${l.divideBy ? `Time ${l.divideBy} complete swings, then stop. The tool divides by ${l.divideBy}.` : 'Use Lap for each mark.'}</p>${xInput(l)}<button class="btn sm" data-sx-addsw>Add result to notebook</button>`;
  if (t === 'accelerometer') return `<h3>Accelerometer</h3>${support.motion() ? '' : '<p class="alert">This device or browser does not report motion. Use typed readings instead.</p>'}<div class="pu-big" id="sxAcc">— m/s²</div><canvas id="sxChart" width="600" height="140" class="pu-chart"></canvas><div class="row"><button class="btn" data-sx-acc="start">Record 5 s</button></div><p class="small muted" id="sxAccNote">Readings exclude gravity where the phone supports it. The result is the average size of the acceleration while recording.</p>${xInput(l)}<button class="btn sm" data-sx-addlast>Add result to notebook</button>`;
  if (t === 'pitch') return `<h3>Pitch meter</h3>${support.mic() ? '' : '<p class="alert">Microphone access is not available here. Use typed readings.</p>'}<div class="pu-big" id="sxPitch">— Hz</div><div class="row"><button class="btn" data-sx-pitch="start">Listen</button><button class="btn outline" data-sx-pitch="stop">Stop</button></div><p class="small muted">Blow steadily across the bottle top. The meter shows the strongest frequency between 80 and 2000 Hz.</p>${xInput(l)}<button class="btn sm" data-sx-addlast>Add result to notebook</button>`;
  if (t === 'clap') return `<h3>Two-click timer</h3>${support.mic() ? '' : '<p class="alert">Microphone access is not available here. Use typed readings.</p>'}<div class="pu-big" id="sxClap">— s</div><div class="row"><button class="btn" data-sx-clap="start">Arm the timer</button></div><p class="small muted">The timer starts at the first sharp sound (tap the object as you release it) and stops at the second (landing).</p>${xInput(l)}<button class="btn sm" data-sx-addlast>Add result to notebook</button>`;
  if (t === 'light') return `<h3>Light meter (camera)</h3>${support.camera() ? '' : '<p class="alert">Camera access is not available here. Use typed readings.</p>'}<video id="sxVideo" playsinline muted class="pu-video"></video><div class="pu-big" id="sxLight">—</div><div class="row"><button class="btn" data-sx-light="start">Start camera</button><button class="btn outline" data-sx-light="stop">Stop</button></div><p class="small muted">Brightness is relative (0–255), not in lux. Turn off automatic exposure if your phone allows it, or compare readings taken quickly one after another.</p>${xInput(l)}<button class="btn sm" data-sx-addlast>Add result to notebook</button>`;
  return '';
}

let last = null;
function setOut(id, text) { const el = document.getElementById(id); if (el) el.textContent = text; }

// ---------- stopwatch ----------
const sw = { t0: 0, acc: 0, on: false, laps: [], h: null };
function swRender() { const t = sw.acc + (sw.on ? (performance.now() - sw.t0) / 1000 : 0); setOut('sxTime', t.toFixed(2) + ' s'); return t; }

// ---------- motion ----------
async function startAccel() {
  if (!support.motion()) { toast('Motion sensor not available.'); return; }
  try { if (typeof DeviceMotionEvent.requestPermission === 'function') { const r = await DeviceMotionEvent.requestPermission(); if (r !== 'granted') { toast('Motion sensors are blocked for this site. Allow them in your browser\'s site settings and tap Record again, or type a reading below.'); return; } } } catch (e) { toast('Motion permission failed.'); return; }
  const samples = [], t0 = performance.now();
  const on = ev => {
    const a = ev.acceleration && ev.acceleration.x !== null ? ev.acceleration : null, g = ev.accelerationIncludingGravity;
    const v = a ? Math.hypot(a.x, a.y, a.z) : g ? Math.abs(Math.hypot(g.x, g.y, g.z) - 9.81) : null;
    if (v === null || !Number.isFinite(v)) return;
    samples.push([performance.now() - t0, v]); setOut('sxAcc', v.toFixed(2) + ' m/s²'); drawChart(samples);
  };
  window.addEventListener('devicemotion', on);
  stopAll();
  const h = setTimeout(() => finish(), 5000);
  function finish() { window.removeEventListener('devicemotion', on); clearTimeout(h); running = null; if (!samples.length) { toast('No motion readings arrived. Try again or type a reading.'); return; } const mean = samples.reduce((s, x) => s + x[1], 0) / samples.length; last = mean; setOut('sxAcc', 'Average ' + sig(mean) + ' m/s²'); }
  running = { stop: finish };
}
function drawChart(samples) {
  const c = document.getElementById('sxChart'); if (!c) return; const g = c.getContext('2d'); g.clearRect(0, 0, c.width, c.height);
  const max = Math.max(1, ...samples.map(s => s[1])); g.strokeStyle = '#3c67ed'; g.lineWidth = 2; g.beginPath();
  samples.forEach(([t, v], i) => { const x = t / 5000 * c.width, y = c.height - v / max * (c.height - 10) - 5; i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.stroke();
}

// ---------- microphone ----------
async function mic() {
  const stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false } });
  const ctx = new (window.AudioContext || window.webkitAudioContext)();
  const src = ctx.createMediaStreamSource(stream), an = ctx.createAnalyser(); an.fftSize = 8192; src.connect(an);
  return { ctx, an, stop: () => { stream.getTracks().forEach(t => t.stop()); ctx.close(); } };
}
async function startPitch() {
  stopAll();
  let m; try { m = await mic(); } catch (e) { toast('Microphone permission was not given.'); return; }
  const buf = new Float32Array(m.an.frequencyBinCount), binHz = m.ctx.sampleRate / m.an.fftSize;
  let h = 0; const recent = [];
  const tick = () => {
    m.an.getFloatFrequencyData(buf);
    let best = -Infinity, bi = 0; for (let i = Math.floor(80 / binHz); i < Math.min(buf.length, 2000 / binHz); i++) if (buf[i] > best) { best = buf[i]; bi = i; }
    if (best > -70) { const f = bi * binHz; recent.push(f); if (recent.length > 15) recent.shift(); const med = [...recent].sort((a, b) => a - b)[Math.floor(recent.length / 2)]; last = med; setOut('sxPitch', Math.round(med) + ' Hz'); }
    h = requestAnimationFrame(tick);
  };
  tick();
  running = { stop: () => { cancelAnimationFrame(h); m.stop(); } };
}
async function startClap() {
  stopAll();
  let m; try { m = await mic(); } catch (e) { toast('Microphone permission was not given.'); return; }
  const buf = new Float32Array(m.an.fftSize); let first = null, h = 0, quietUntil = 0;
  setOut('sxClap', 'Waiting for the first sound…');
  const tick = () => {
    m.an.getFloatTimeDomainData(buf);
    let peak = 0; for (const v of buf) peak = Math.max(peak, Math.abs(v));
    const now = m.ctx.currentTime;
    if (peak > 0.35 && now > quietUntil) {
      if (first === null) { first = now; quietUntil = now + 0.08; setOut('sxClap', 'Timing…'); }
      else { const dt = now - first; last = dt; setOut('sxClap', dt.toFixed(3) + ' s'); running.stop(); return; }
    }
    if (first !== null && now - first > 5) { setOut('sxClap', 'No second sound within 5 s. Arm again.'); running.stop(); return; }
    h = requestAnimationFrame(tick);
  };
  tick();
  running = { stop: () => { cancelAnimationFrame(h); m.stop(); running = null; } };
}
async function startLight() {
  stopAll();
  let stream; try { stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' } }); } catch (e) { toast('Camera permission was not given.'); return; }
  const v = document.getElementById('sxVideo'); v.srcObject = stream; await v.play().catch(() => {});
  const c = document.createElement('canvas'); c.width = 64; c.height = 48; const g = c.getContext('2d', { willReadFrequently: true });
  let h = 0;
  const tick = () => {
    g.drawImage(v, 0, 0, 64, 48); const d = g.getImageData(16, 12, 32, 24).data; let s = 0;
    for (let i = 0; i < d.length; i += 4) s += 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2];
    last = s / (d.length / 4); setOut('sxLight', Math.round(last) + ' / 255'); h = requestAnimationFrame(tick);
  };
  tick();
  running = { stop: () => { cancelAnimationFrame(h); stream.getTracks().forEach(t => t.stop()); } };
}

function addToNotebook(l, x, y) {
  if (!Number.isFinite(x) || !Number.isFinite(y)) { toast(`Enter the ${l.columns[0].name.toLowerCase()} for this reading first.`); return; }
  addReading(l.id, l.title, l.columns.map(c => ({ ...c })), [x, Number(sig(y, 4))]);
  toast(`Added: ${l.columns[0].name} ${x}, ${l.columns[1].name} ${sig(y)}.`);
}

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button'); if (!b) return;
  const labs = (content().labs && content().labs.labs) || [];
  const l = labs.find(x => x.id === sensorState.lab);
  if (b.dataset.sxOpen) { stopAll(); sensorState.lab = b.dataset.sxOpen; window.PU.labsTab = 'sensors'; draw(); window.scrollTo(0, 0); return; }
  if (b.hasAttribute('data-sx-back')) { stopAll(); sensorState.lab = null; draw(); return; }
  if (!l) return;
  if (b.dataset.sxSw) {
    const a = b.dataset.sxSw;
    if (a === 'start' && !sw.on) { sw.on = true; sw.t0 = performance.now(); clearInterval(sw.h); sw.h = setInterval(swRender, 50); }
    if (a === 'lap' && sw.on) { sw.laps.push(swRender()); document.getElementById('sxLaps').innerHTML = sw.laps.map((t, i) => `<li>${t.toFixed(2)} s</li>`).join(''); }
    if (a === 'stop' && sw.on) { sw.acc += (performance.now() - sw.t0) / 1000; sw.on = false; clearInterval(sw.h); swRender(); }
    if (a === 'reset') { sw.on = false; sw.acc = 0; sw.laps = []; clearInterval(sw.h); swRender(); const el = document.getElementById('sxLaps'); if (el) el.innerHTML = ''; }
    return;
  }
  if (b.hasAttribute('data-sx-addsw')) { const t = sw.acc; if (!t) { toast('Time something first.'); return; } addToNotebook(l, parseFloat(document.getElementById('sxToolX').value), t / (l.divideBy || 1)); return; }
  if (b.dataset.sxAcc) { startAccel(); return; }
  if (b.dataset.sxPitch) { if (b.dataset.sxPitch === 'start') startPitch(); else stopAll(); return; }
  if (b.dataset.sxClap) { startClap(); return; }
  if (b.dataset.sxLight) { if (b.dataset.sxLight === 'start') startLight(); else stopAll(); return; }
  if (b.hasAttribute('data-sx-addlast')) { if (last === null) { toast('Take a reading first.'); return; } addToNotebook(l, parseFloat(document.getElementById('sxToolX').value), last); return; }
  if (b.hasAttribute('data-sx-typed')) { addToNotebook(l, parseFloat(document.getElementById('sxX').value), parseFloat(document.getElementById('sxY').value)); return; }
  if (b.hasAttribute('data-sx-notebook')) { stopAll(); openDataset('lab-' + l.id); }
});
document.addEventListener('pu:leave-labs', stopAll);
export { stopAll };
