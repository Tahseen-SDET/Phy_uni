/* Event wiring that depends on app.js: holidays, quick check answers, learner profiles, first-run welcome. */
document.addEventListener('change',e=>{const t=e.target;if(!t)return;
 if(t.id==='skipDates'){XS.skip=t.value;saveXS();draw()}
 if(t.name==='pf'&&t.checked)switchProfile(t.value)});
document.addEventListener('click',e=>{
 const b=e.target.closest&&e.target.closest('.qc-opt');
 if(b&&!b.disabled){const [i,j]=b.dataset.qc.split(':').map(Number),it=QC.items[i],q=b.closest('.qc-q');
  q.querySelectorAll('.qc-opt').forEach((x,n)=>{x.disabled=true;if(n===it.ans)x.classList.add('qc-right');else if(x===b)x.classList.add('qc-wrong')});
  const ok=j===it.ans;q.querySelector('.qc-fb').textContent=ok?'✅ Correct.':'Not quite. The right answer is highlighted. Re-read this term in the chapter, then explain it in your own words.';
  QC.got+=ok?1:0;QC.done++;if(QC.done===QC.items.length){XS.quiz[QC.key]={score:QC.got,total:QC.items.length,at:Date.now()};saveXS();const t=document.querySelector('.qc-total');if(t)t.textContent='Score: '+QC.got+'/'+QC.items.length}return}
 const p=e.target.closest&&e.target.closest('[data-pf]');if(!p)return;const act=p.dataset.pf,id=p.dataset.id;
 if(act==='add'){const inp=document.getElementById('pfName');const name=(inp&&inp.value.trim())||'Learner '+(PROFILES.list.length+1);
  const nid='p'+Date.now().toString(36);PROFILES.list.push({id:nid,name:name.slice(0,30)});switchProfile(nid)}
 if(act==='rename'){const pr=PROFILES.list.find(x=>x.id===id);const n=pr&&prompt('Learner name',pr.name);if(n&&n.trim()){pr.name=n.trim().slice(0,30);saveProfiles();draw()}}
 if(act==='delete'){const pr=PROFILES.list.find(x=>x.id===id);if(!pr||PROFILES.list.length<2)return;
  if(!confirm('Delete '+pr.name+' and all of their progress on this device? Export a backup first if unsure.'))return;
  try{localStorage.removeItem(dataKey(id))}catch(_){}if(window.PU)PU.store.deleteProfileData(id);PROFILES.list=PROFILES.list.filter(x=>x.id!==id);
  if(PROFILES.active===id){PROFILES.active=PROFILES.list[0].id;saveProfiles();location.reload()}else{saveProfiles();draw()}}});
function switchProfile(id){if(!PROFILES.list.some(p=>p.id===id)||id===PROFILES.active){saveProfiles();return}persist();PROFILES.active=id;saveProfiles();location.reload()}
function addProfilesCard(v){if(v.querySelector('#profilesCard'))return;const sec=document.createElement('section');sec.id='profilesCard';sec.className='card pad section';
 sec.innerHTML='<div class="eyebrow">LEARNERS ON THIS DEVICE</div><h2>Learner profiles</h2><p class="muted small">Each learner keeps separate progress, notes, ratings, quick-check results and holiday dates. Export and Import apply to the selected learner. Everything stays in this browser.</p><div class="pf-list" role="radiogroup" aria-label="Active learner">'+
 PROFILES.list.map(p=>'<div class="pf-row"><label><input type="radio" name="pf" value="'+esc(p.id)+'"'+(p.id===PROFILES.active?' checked':'')+'> '+esc((p.avatar||'👤')+' '+p.name)+'</label><button type="button" class="pf-btn" data-pf="rename" data-id="'+esc(p.id)+'">Rename</button>'+(PROFILES.list.length>1?'<button type="button" class="pf-btn" data-pf="delete" data-id="'+esc(p.id)+'">Delete</button>':'')+'</div>').join('')+
 '</div><div class="pf-add"><input id="pfName" placeholder="New learner name" maxlength="30" aria-label="New learner name"><button type="button" class="pf-btn" data-pf="add">Add learner</button></div>';
 v.appendChild(sec)}
function ensureProfileChip(){const r=document.querySelector('.topbar-right');if(!r)return;let c=r.querySelector('.profile-chip');
 if(!c){c=document.createElement('button');c.type='button';c.className='profile-chip';c.onclick=()=>{navigate('settings');setTimeout(()=>{const s=document.getElementById('profilesCard');s&&s.scrollIntoView({behavior:LOOK.glide()})},80)};r.insertBefore(c,r.firstChild)}
 const pr=currentProfile();c.textContent=(pr.avatar||'👤')+' '+pr.name;c.title=pr.name;c.setAttribute('aria-label','Learner: '+pr.name+'. Open learner profiles')}
/* U7: save the learner's own name and avatar (first run, or the home page's 'make it yours' card). */
function setLearnerWho(name,avatar){const pr=currentProfile();if(!pr)return;const n=String(name||'').trim().slice(0,30);if(n)pr.name=n;if(avatar)pr.avatar=String(avatar).slice(0,8);pr.noName=true;saveProfiles();ensureProfileChip()}
function isDefaultLearnerName(n){return /^Learner( \d+)?$/.test(String(n||''))}
/* First-run welcome moved to src/app/features/placement.js (placement check or manual choice). */

document.addEventListener('input',e=>{const t=e.target;if(!t||t.id!=='labSlider')return;const s=weekSpec();if(!s.first)return;state.params[s.first[0]]=Number(t.value);
 const o=document.getElementById('labOut');if(o)o.textContent=t.value+s.first[6];const inp=document.querySelector('[data-param="'+s.first[0]+'"]');if(inp){inp.value=t.value;const oo=inp.closest('label')&&inp.closest('label').querySelector('output');if(oo)oo.textContent=t.value+s.first[6]}});
document.addEventListener('click',e=>{const r=e.target.closest&&e.target.closest('[data-labrec]');if(!r)return;const s=weekSpec();if(!s.first)return;const key=state.year+':'+state.week;
 if(r.dataset.labrec==='clear')XS.lab[key]=[];else{const rows=XS.lab[key]=XS.lab[key]||[];rows.push({v:param(s.c.sim,s.first[0]),o:r.dataset.labrec});if(rows.length>10)rows.shift()}
 saveXS();const w=document.getElementById('labTableWrap');if(w)w.innerHTML=labTable(s,XS.lab[key]||[])});

