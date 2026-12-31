/* Quick checks, jump navigation, view enhancement, holiday dates. Runs after store.js, before app.js. */
function smartSim(unit,topic,fallback){
 const R=[[/refract/,'refraction'],[/\blens|\bmirror|optical instrument|geometr\w* optics|\boptics\b|fermat/,'lens'],
 [/interfer|diffract|\byoung\b|double.?slit|coheren|polari[sz]/,'interference'],
 [/faraday|\blenz|\binduct|\btransformer|\brlc|\binduced/,'induction'],
 [/\bmaxwell|electromagnetic wave|\bem spectrum|waveguide|antenna/,'wave'],
 [/\bcoulomb|electric (field|charge|potential)|electrostat|\bcharge|capacitor|dielectric|\bgauss|multipole|equipotential/,'charge'],
 [/relativ|spacetime|geodesic|einstein|schwarzschild|differential geometry/,'relativity'],
 [/quantum|wave.?function|\bphoton|blackbody|matter wave|uncertainty|tunnel|\bbohr|photoelectric|hilbert|schr[oö]|semiconductor|nuclear|\bquark|standard model|feynman|boson|atomic spectra|spectra of atoms|density matri|\bnuclei|radioactiv|\batoms?\b|particle famil|gauge/,'quantum'],
 [/\borbit|\bmoon|\blunar|gravit|planet|satellite|kepler|escape (speed|velocity)|solar|\bsky\b|\bearth|stellar|cosmic|day and night|seasons|\btides|astronom|\bstars?\b|galax/,'orbit'],
 [/\bsound|\bpitch|vibrat|loudness|\becho|doppler|\bbeats|decibel|instrument|\bmusic|\bnoise|\bhearing|acoustic/,'sound'],
 [/\bshadow|\bshade|\bshady|reflection|\btorch|\blight\b|sunlight|\bcolou?r|spectrum|dispersion|\brays?\b|\bsee\b|\bvision/,'shadow'],
 [/buoy|\bfloat|\bsink|upthrust|archimedes|\bdensity|\bwater\b/,'buoyancy'],
 [/\bfluid|viscos|pressure|bernoulli|pascal|continuity|navier|\bflow|turbulen/,'fluid'],
 [/thermal|temperature|\bheat|\bwarm|\bcold|calorimet|latent|conduct(ion|or)|insulat|carnot|thermodynamic|\bmelt|\bhot\b/,'heat'],
 [/\bgas|kinetic (model|theory)|particle model|ensemble|statistical|boltzmann|monte carlo/,'gas'],
 [/\bmagnet|compass|lorentz force|\bpoles?\b|ferromagnet/,'magnet'],
 [/\bcircuit|\bcurrent|\bohm|resist|voltage|\bbattery|kirchhoff|electric|\bdiode|transistor|\bfilters?\b|\bamplifier/,'circuit'],
 [/projectile|trajector|kinematic|free fall|\bfalling/,'projectile'],
 [/pendulum|oscillat|harmonic|resonan|\bspring|normal modes|hamilton|lagrang|canonical|torque|angular|rotation|rigid|moment of inertia|\bcentral force/,'pendulum'],
 [/\bwave|superposition|\bstanding|dispersive|fourier/,'wave'],
 [/phase transition|\bphases?\b|superconduct|crystal|lattice|topolog|condensed|solid.?state|\bferro|\bspin\b|critical|renormali|reciprocal/,'phase'],
 [/\bchaos|nonlinear|bifurcat|numerical|comput|python|stochastic|molecular dynamics|finite element|algorithm|stability/,'chaos'],
 [/diffus|transport|random|brownian|\bmixing/,'diffusion'],
 [/\benergy|\bwork[- ]energy|mechanical work|\bpower\b|efficien|conservation|\bmachines?\b|\blevers?\b|\bwheels?\b|momentum|collision|impulse|potential energy/,'energy'],
 [/\bforce|friction|newton|\bmotion|\bspeed|velocity|acceler|distance|displacement|\bvector|\bpush|\bpull|\broll|\bramp|mechanic|dynamics/,'motion']];
 const SIMS=(typeof DEEP_LIBRARY==='object')?DEEP_LIBRARY:null;
 for(const s of [String(topic||'').toLowerCase(),String(unit||'').toLowerCase()])for(const [re,v] of R)if(re.test(s))return v;
 return fallback;
}
function isoDay(d){return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
function skipSet(){const s=new Set();String(XS.skip||'').split(/[,;\n]+/).forEach(t=>{t=t.trim();if(!t)return;const p=t.split(/\.\./).map(x=>x.trim());let a=new Date(p[0]+'T12:00:00'),b=new Date((p[1]||p[0])+'T12:00:00');if(isNaN(a)||isNaN(b))return;for(let i=0;a<=b&&i<400;i++){s.add(isoDay(a));a.setDate(a.getDate()+1)}});return s}
function qHash(s){let h=2166136261;for(const ch of String(s)){h^=ch.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0}
function qRand(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
let QC={};
function quizFor(c){const own=(deepPack(c).terms||[]).slice(),r=qRand(qHash(state.year+':'+state.week)),sh=a=>a.map(x=>[r(),x]).sort((p,q)=>p[0]-q[0]).map(x=>x[1]);
 const glob=[].concat(...Object.values(DEEP_LIBRARY).map(p=>p.terms||[]));
 return sh(own).slice(0,4).map((t,i)=>{const byTerm=i%2===0,seen=new Set([t[0]]),dist=[];
  for(const o of sh(own.filter(x=>x[0]!==t[0])).concat(sh(glob))){if(dist.length>=2)break;if(seen.has(o[0])||o[1]===t[1])continue;seen.add(o[0]);dist.push(o)}
  const opts=sh([t].concat(dist)),ix=byTerm?1:0;
  return {q:byTerm?'Which description best matches “'+t[0]+'”?':'Which term is described here: “'+t[1]+'”?',opts:opts.map(o=>o[ix]),ans:opts.indexOf(t)}})}
function addQuickCheck(v){if(v.querySelector('#quickCheck'))return;if(window.PU&&PU.weekHasPack&&PU.weekHasPack())return;const items=quizFor(currentWeek());if(items.length<2)return;
 const k=state.year+':'+state.week,sv=XS.quiz[k];QC={key:k,items,got:0,done:0};
 const sec=document.createElement('section');sec.id='quickCheck';sec.className='card pad section';
 sec.innerHTML='<div class="eyebrow">QUICK CHECK · KEY TERMS</div><h2>Check your understanding</h2><p class="muted small">Choose the best match and get instant feedback. This checks key vocabulary for this chapter\'s model, not full understanding, so still explain your reasoning in your notebook.</p>'+items.map((it,i)=>'<div class="qc-q"><strong>'+(i+1)+'. '+esc(it.q)+'</strong><div class="qc-opts">'+it.opts.map((o,j)=>'<button type="button" class="qc-opt" data-qc="'+i+':'+j+'">'+esc(o)+'</button>').join('')+'</div><div class="qc-fb" aria-live="polite"></div></div>').join('')+'<div class="qc-total small muted">'+(sv?'Last score: '+sv.score+'/'+sv.total:'')+'</div>';
 const at=v.querySelector('#dayLecture');at?at.insertAdjacentElement('afterend',sec):v.appendChild(sec)}
function addQuizReport(v){if(v.querySelector('#quizReport'))return;const es=Object.entries(XS.quiz).filter(([k])=>k.startsWith(state.year+':')),s=es.reduce((a,e)=>a+e[1].score,0),t=es.reduce((a,e)=>a+e[1].total,0);
 const sec=document.createElement('section');sec.id='quizReport';sec.className='card pad section';
 sec.innerHTML='<div class="eyebrow">QUICK CHECKS</div><h2>Key-term quick-check results</h2><p>'+(t?es.length+' week(s) attempted · '+s+'/'+t+' correct ('+Math.round(s/t*100)+'%)':'No quick checks completed yet. They appear in classes and the textbook of years without full lessons.')+'</p>';v.appendChild(sec)}
function addJumpNav(v){if(v.querySelector('.jumpnav'))return;const hs=[...v.querySelectorAll('h2')].filter(h=>h.textContent.trim().length>3&&!h.closest('.sim-shell,.jumpnav')).slice(0,8);if(hs.length<3)return;
 const nav=document.createElement('nav');nav.className='jumpnav';nav.setAttribute('aria-label','On this page');
 hs.forEach((h,i)=>{h.id=h.id||'sec-'+i;const b=document.createElement('button');b.type='button';b.textContent=h.textContent.trim().slice(0,30);b.onclick=()=>h.scrollIntoView({behavior:LOOK.glide(),block:'start'});nav.appendChild(b)});
 const a=v.querySelector('.days')||v.firstElementChild;a&&a.insertAdjacentElement('afterend',nav)}
function enhanceView(){const v=document.getElementById('view-'+state.view);if(!v)return;
 document.querySelectorAll('#nav [data-nav]').forEach(b=>PU.sectionOf(b.dataset.nav)===PU.sectionOf(state.view)?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));
 if(state.view==='class'||state.view==='book'){if(v.querySelector('.weekly-animation'))v.querySelectorAll('.sim-explanation').forEach(e=>e.style.display='none');addQuickCheck(v);addJumpNav(v)}
 if(state.view==='grades')addQuizReport(v);if(state.view==='settings')addProfilesCard(v);ensureProfileChip();applyDayMode()}

function saveXS(){persist()}

