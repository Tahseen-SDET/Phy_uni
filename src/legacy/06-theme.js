/* The look picker, the menu's behaviour, focus mode and small messages. What a look is made of: look.js. */
const uiPrefs=LOOK.p;
const PICK={
 mode:['Day and night',[['phone','With the phone'],['evening','In the evening'],['day','Always day'],['night','Always night']]],
 letters:['Lettering',[['own','The theme\'s own'],['plain','Plain'],['easy','Easy read']]],
 size:['Text size',[['small','Small'],['normal','Normal'],['large','Large']]],
 move:['Movement',[['full','Full'],['calm','Calm'],['none','None']]]
};
function applyUiPrefs(){
 LOOK.apply();
 document.body.classList.toggle('study-focus',uiPrefs.focus);
 const foc=document.getElementById('focusToggle');if(foc){foc.setAttribute('aria-pressed',String(uiPrefs.focus));foc.title=uiPrefs.focus?'Leave focus mode':'Distraction-free study mode'}
 document.querySelectorAll('.ll-pick').forEach(refreshPick);
}
function saveUiPrefs(){LOOK.save();applyUiPrefs();document.dispatchEvent(new CustomEvent('pu:look'))}
/* A theme drawn small, in its own shapes and colours. */
function themeSample(id,set){return `<span class="tp-page" data-style="${id}" data-look="${set}" aria-hidden="true"><span class="tp-bar"></span><span class="tp-stage"><span class="tp-words"><b>Why?</b><u></u></span>${window.PU&&PU.scene?PU.scene(id):''}</span><span class="tp-card"><i></i><i></i></span><span class="tp-card tp-lamps"><i></i><i></i><i></i></span></span>`}
function themeListHtml(full){const night=LOOK.isNight();return LOOKS.styles.map(([id,name,about])=>`<button type="button" class="tp" data-ll-style="${id}" aria-pressed="false">${themeSample(id,LOOK.setFor(id,night,true))}<span class="tp-name"><strong>${name}</strong>${full?`<small>${about}</small>`:''}</span></button>`).join('')}
function setsHtml(family){const f=family==='night'?'dark':'light';return `<button type="button" class="tc" data-ll-set="own:${family}" aria-pressed="false"><span class="tc-dot own" aria-hidden="true"></span><span>The theme's own</span></button>`+LOOKS.sets.filter(s=>s[2]===f).map(([id,name])=>`<button type="button" class="tc" data-ll-set="${id}:${family}" aria-pressed="false"><span class="tc-dot" data-look="${id}" aria-hidden="true"><i></i></span><span>${name}</span></button>`).join('')}
function choiceHtml(k){const [label,list]=PICK[k];return `<div class="ll-choice"><h3>${label}</h3><div class="ll-seg" role="group" aria-label="${label}">${list.map(([v,n])=>`<button type="button" data-ll-opt="${k}:${v}" aria-pressed="false">${n}</button>`).join('')}</div></div>`}
function pickHtml(full){return `<div class="ll-pick ${full?'full':''}"><h3>Theme</h3><div class="tp-list" role="group" aria-label="Theme">${themeListHtml(full)}</div>
 <h3>Colours by day</h3><div class="tc-list" role="group" aria-label="Colours by day">${setsHtml('day')}</div><h3>Colours by night</h3><div class="tc-list" role="group" aria-label="Colours by night">${setsHtml('night')}</div>
 ${choiceHtml('mode')}<p class="small muted ll-modenote"></p>${full?choiceHtml('letters')+choiceHtml('size')+choiceHtml('move'):'<button type="button" class="btn sm outline" data-ll-more>Lettering, text size and movement</button>'}</div>`}
function refreshPick(el){
 const night=LOOK.isNight(),on=(b,v)=>b.setAttribute('aria-pressed',String(v));
 el.querySelectorAll('[data-ll-style]').forEach(b=>{on(b,b.dataset.llStyle===uiPrefs.style);b.querySelector('.tp-page').dataset.look=LOOK.setFor(b.dataset.llStyle,night,true)});
 el.querySelectorAll('[data-ll-set]').forEach(b=>{const [id,half]=b.dataset.llSet.split(':');on(b,uiPrefs[half]===id);if(id==='own')b.querySelector('.tc-dot').dataset.look=LOOK.setFor(uiPrefs.style,half==='night',true)});
 el.querySelectorAll('[data-ll-opt]').forEach(b=>{const [k,v]=b.dataset.llOpt.split(':');on(b,uiPrefs[k]===v)});
 const n=el.querySelector('.ll-modenote');if(n)n.textContent={phone:'Follows the phone or computer: its dark mode brings the night colours.',evening:'The night colours come on from 6 in the evening to 6 in the morning.',day:'The day colours stay on.',night:'The night colours stay on.'}[uiPrefs.mode];
}
function injectSettingsAppearance(){const el=document.querySelector('#view-settings');if(!el||el.querySelector('.appearance-settings'))return;(el.querySelector(':scope > .muted')||el.firstElementChild).insertAdjacentHTML('afterend',`<section class="card pad appearance-settings" id="lookCard"><h2>Make it yours</h2><p class="muted">A theme changes the shapes, the lettering and the pictures. Its colours are a second choice: any colours go with any theme. Everything is saved on this device, and the lessons stay the same.</p>${pickHtml(true)}<div class="row section"><button type="button" class="btn sm outline" data-ui-action="focus">${uiPrefs.focus?'Leave focus mode':'Try distraction-free study'}</button></div></section>`);applyUiPrefs()}
function closeAppearance(back){const p=document.getElementById('appearancePopover'),b=document.getElementById('themeToggle');if(!p||!p.classList.contains('open'))return;p.classList.remove('open');if(b){b.setAttribute('aria-expanded','false');if(back)b.focus()}}
function toastUi(message){const stack=document.querySelector('.toast-stack');if(!stack)return;const node=document.createElement('div');node.className='ui-toast';node.setAttribute('role','status');node.textContent=message;stack.appendChild(node);setTimeout(()=>{node.style.opacity='0';setTimeout(()=>node.remove(),250)},2900)}
function setupModernUI(){
 const top=document.querySelector('.topbar');
 const paletteIcon=`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 1 0 0 18c1.5 0 2-1 1.5-2.2-.6-1.6.4-2.8 2-2.8H18a3 3 0 0 0 3-3c0-5.5-4-10-9-10z"/><circle cx="8" cy="10" r="1"/><circle cx="12" cy="7.5" r="1"/><circle cx="16" cy="10" r="1"/></svg>`;
 const focusIcon=`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3H5a2 2 0 0 0-2 2v3M16 3h3a2 2 0 0 1 2 2v3M3 16v3a2 2 0 0 0 2 2h3M21 16v3a2 2 0 0 1-2 2h-3"/></svg>`;
 top.insertAdjacentHTML('afterbegin',`<a class="topmark" href="#" data-brand aria-label="LampLite, Today"><svg aria-hidden="true" focusable="false" viewBox="0 0 512 512"><use href="#llIcon"/></svg></a>`);
 top.querySelector('.topbar-right').insertAdjacentHTML('beforeend',`<div class="utility-actions"><button type="button" id="focusToggle" class="utility-btn" title="Distraction-free study mode" aria-label="Toggle distraction-free mode" aria-pressed="false">${focusIcon}</button><button type="button" id="themeToggle" class="utility-btn" title="Themes and colours" aria-label="Choose a theme and colours" aria-expanded="false" aria-controls="appearancePopover">${paletteIcon}</button></div>`);
 document.body.insertAdjacentHTML('beforeend',`<div class="appearance-popover" id="appearancePopover" role="dialog" aria-label="Themes and colours"><div class="appearance-title"><h2>Make it yours</h2><button class="utility-btn" id="closeAppearance" aria-label="Close themes and colours">×</button></div><div class="appearance-body"></div></div><div class="toast-stack" aria-live="polite"></div>`);
 applyUiPrefs();
 document.addEventListener('click',e=>{
  const target=e.target;if(!target.closest)return;
  if(target.closest('[data-brand]')){e.preventDefault();navigate('home');return}
  if(target.closest('#themeToggle')){const p=document.getElementById('appearancePopover'),open=!p.classList.contains('open');
   if(!open){closeAppearance();return}
   const body=p.querySelector('.appearance-body');if(!body.firstChild){body.innerHTML=pickHtml(false);refreshPick(body.querySelector('.ll-pick'))}
   p.classList.add('open');document.getElementById('themeToggle').setAttribute('aria-expanded','true');const on=p.querySelector('[data-ll-style][aria-pressed="true"]');if(on)on.scrollIntoView({block:'nearest',inline:'nearest'});return}
  if(target.closest('#closeAppearance')){closeAppearance(true);return}
  if(target.closest('[data-ll-more]')){closeAppearance();navigate('settings');setTimeout(()=>{const s=document.getElementById('lookCard');s&&s.scrollIntoView({block:'start'})},80);return}
  const st=target.closest('[data-ll-style]');if(st){uiPrefs.style=st.dataset.llStyle;saveUiPrefs();return}
  const set=target.closest('[data-ll-set]');if(set){const [id,half]=set.dataset.llSet.split(':');uiPrefs[half]=id;
   /* Picking a night colour by day shows it at once, unless the phone or the clock decides. */
   if(['day','night'].includes(uiPrefs.mode))uiPrefs.mode=half;saveUiPrefs();
   if((half==='night')!==LOOK.isNight())toastUi(half==='night'?'Saved. You will see it when the night colours come on.':'Saved. You will see it when the day colours come on.');return}
  const opt=target.closest('[data-ll-opt]');if(opt){const [k,v]=opt.dataset.llOpt.split(':');uiPrefs[k]=v;saveUiPrefs();return}
  if(target.closest('#focusToggle,[data-ui-action="focus"]')){uiPrefs.focus=!uiPrefs.focus;saveUiPrefs();closeAppearance();toastUi(uiPrefs.focus?'Focus mode on':'Focus mode off');const b=target.closest('[data-ui-action="focus"]');if(b)b.textContent=uiPrefs.focus?'Leave focus mode':'Try distraction-free study';return}
  if(!target.closest('#appearancePopover'))closeAppearance();
  const mark=target.closest('[data-mark]');if(mark)setTimeout(()=>toastUi(state.done[key()]?'Class marked complete ✓':'Class marked for revision'),30);
  const save=target.closest('[data-save]');if(save&&($('#classNote')?.value||'').trim().length>=15)setTimeout(()=>toastUi('Notebook saved ✓'),30);
 });
 document.addEventListener('keydown',e=>{if(e.key==='Escape')closeAppearance(true)});
}
