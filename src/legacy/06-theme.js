/* Theme, modern controls and navigation are additive: the curriculum renderer is unchanged. */
const UI_PREF_KEY='physicsUniverseAcademyAppearanceV1';
let uiPrefs={theme:'system',accent:'violet',focus:false};
try{const p=JSON.parse(localStorage.getItem(UI_PREF_KEY)||'{}');if(['system','light','dark'].includes(p.theme))uiPrefs.theme=p.theme;if(['violet','teal','sunset','ocean'].includes(p.accent))uiPrefs.accent=p.accent;uiPrefs.focus=!!p.focus}catch(err){}
const systemDark=window.matchMedia('(prefers-color-scheme: dark)');
function applyUiPrefs(){
 const resolved=uiPrefs.theme==='system'?(systemDark.matches?'dark':'light'):uiPrefs.theme;
 document.documentElement.dataset.theme=resolved;
 document.documentElement.dataset.accent=uiPrefs.accent;
 document.body.classList.toggle('study-focus',uiPrefs.focus);
 const foc=document.getElementById('focusToggle');if(foc){foc.setAttribute('aria-pressed',String(uiPrefs.focus));foc.title=uiPrefs.focus?'Leave focus mode':'Distraction-free study mode'}
 document.querySelectorAll('[data-ui-theme]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.uiTheme===uiPrefs.theme)));
 document.querySelectorAll('[data-ui-accent]').forEach(b=>{const on=b.dataset.uiAccent===uiPrefs.accent;b.setAttribute('aria-pressed',String(on));b.textContent=on?'✓':''});
 const meta=document.querySelector('meta[name="theme-color"]');if(meta)meta.content=resolved==='dark'?'#0e1120':'#f6f7fc';
}
function saveUiPrefs(){try{localStorage.setItem(UI_PREF_KEY,JSON.stringify(uiPrefs))}catch(err){}applyUiPrefs()}
function themeControls(){return `<span class="appearance-label">Color mode</span><div class="theme-choices" role="group" aria-label="Color mode"><button type="button" class="theme-choice" data-ui-theme="light" aria-pressed="false"><span aria-hidden="true">☀️</span>Light</button><button type="button" class="theme-choice" data-ui-theme="dark" aria-pressed="false"><span aria-hidden="true">🌙</span>Dark</button><button type="button" class="theme-choice" data-ui-theme="system" aria-pressed="false"><span aria-hidden="true">💻</span>System</button></div><span class="appearance-label">Accent color</span><div class="accent-choices" role="group" aria-label="Accent color"><button type="button" class="accent-choice" data-ui-accent="violet" style="background:#6755e8" aria-label="Violet accent" aria-pressed="false"></button><button type="button" class="accent-choice" data-ui-accent="teal" style="background:#078a83" aria-label="Teal accent" aria-pressed="false"></button><button type="button" class="accent-choice" data-ui-accent="sunset" style="background:#da6b54" aria-label="Sunset accent" aria-pressed="false"></button><button type="button" class="accent-choice" data-ui-accent="ocean" style="background:#167bbb" aria-label="Ocean accent" aria-pressed="false"></button></div><p class="appearance-hint">Your colors and display preferences are stored on this device. Animations and lessons are unchanged.</p>`}
function injectSettingsAppearance(){const el=document.querySelector('#view-settings');if(!el||el.querySelector('.appearance-settings'))return;el.insertAdjacentHTML('beforeend',`<div class="card pad appearance-settings"><h2>🎨 Personalize your classroom</h2><p class="muted">Choose the theme that makes long reading sessions most comfortable.</p>${themeControls()}<div style="margin-top:17px"><button type="button" class="btn secondary" data-ui-action="focus">${uiPrefs.focus?'Leave focus mode':'Try distraction-free study'}</button></div></div>`);applyUiPrefs()}
function closeMobileNav(){document.body.classList.remove('nav-open');const m=document.getElementById('menuToggle');if(m)m.setAttribute('aria-expanded','false')}
function closeAppearance(){const p=document.getElementById('appearancePopover'),b=document.getElementById('themeToggle');if(p)p.classList.remove('open');if(b)b.setAttribute('aria-expanded','false')}
function toastUi(message){const stack=document.querySelector('.toast-stack');if(!stack)return;const node=document.createElement('div');node.className='ui-toast';node.setAttribute('role','status');node.textContent=message;stack.appendChild(node);setTimeout(()=>{node.style.opacity='0';node.style.transform='translateY(10px)';setTimeout(()=>node.remove(),250)},2900)}
function setupModernUI(){
 const top=document.querySelector('.topbar');
 const menuIcon=`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>`;
 const paletteIcon=`<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="8" cy="9" r="1"/><circle cx="14" cy="7" r="1"/><circle cx="17" cy="12" r="1"/><path d="M11 19c1-2 0-3-1-4s2-3 4-2c3 1 5-1 5-3"/></svg>`;
 const focusIcon=`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3H5a2 2 0 0 0-2 2v3M16 3h3a2 2 0 0 1 2 2v3M3 16v3a2 2 0 0 0 2 2h3M21 16v3a2 2 0 0 1-2 2h-3"/></svg>`;
 top.insertAdjacentHTML('afterbegin',`<button id="menuToggle" class="utility-btn" aria-label="Open navigation" aria-expanded="false" aria-controls="nav">${menuIcon}</button>`);
 top.querySelector('.topbar-right').insertAdjacentHTML('beforeend',`<div class="utility-actions"><button type="button" id="focusToggle" class="utility-btn" title="Distraction-free study mode" aria-label="Toggle distraction-free mode" aria-pressed="false">${focusIcon}</button><button type="button" id="themeToggle" class="utility-btn" title="Themes and colors" aria-label="Choose theme and accent colors" aria-expanded="false" aria-controls="appearancePopover">${paletteIcon}</button></div>`);
 document.body.insertAdjacentHTML('beforeend',`<div class="mobile-scrim" id="mobileScrim" aria-hidden="true"></div><div class="appearance-popover" id="appearancePopover" role="dialog" aria-label="Appearance preferences"><div class="appearance-title"><strong>Make it yours ✨</strong><button class="utility-btn" style="width:30px;height:30px" id="closeAppearance" aria-label="Close appearance options">×</button></div>${themeControls()}</div><div class="toast-stack" aria-live="polite"></div>`);
 applyUiPrefs();
 document.addEventListener('click',e=>{
  const target=e.target;
  if(target.closest('#menuToggle')){const open=!document.body.classList.contains('nav-open');document.body.classList.toggle('nav-open',open);document.getElementById('menuToggle').setAttribute('aria-expanded',String(open));closeAppearance();return}
  if(target.closest('#mobileScrim')){closeMobileNav();return}
  if(target.closest('#themeToggle')){const p=document.getElementById('appearancePopover');const open=!p.classList.contains('open');p.classList.toggle('open',open);document.getElementById('themeToggle').setAttribute('aria-expanded',String(open));closeMobileNav();return}
  if(target.closest('#closeAppearance')){closeAppearance();return}
  const themeButton=target.closest('[data-ui-theme]');if(themeButton){uiPrefs.theme=themeButton.dataset.uiTheme;saveUiPrefs();return}
  const accentButton=target.closest('[data-ui-accent]');if(accentButton){uiPrefs.accent=accentButton.dataset.uiAccent;saveUiPrefs();return}
  if(target.closest('#focusToggle,[data-ui-action="focus"]')){uiPrefs.focus=!uiPrefs.focus;saveUiPrefs();closeMobileNav();closeAppearance();toastUi(uiPrefs.focus?'Focus mode on':'Focus mode off');return}
  if(target.closest('.sidebar [data-nav],#brand'))closeMobileNav();
  if(!target.closest('#appearancePopover'))closeAppearance();
  const mark=target.closest('[data-mark]');if(mark)setTimeout(()=>toastUi(state.done[key()]?'Class marked complete ✓':'Class marked for revision'),30);
  const save=target.closest('[data-save]');if(save&&($('#classNote')?.value||'').trim().length>=15)setTimeout(()=>toastUi('Notebook saved ✓'),30);
  if(target.closest('[data-booktab],[data-nav],[data-jump],[data-chapter]')){const p=document.getElementById('main');p?.classList.remove('recently-updated');void p?.offsetWidth;p?.classList.add('recently-updated')}
 });
 document.addEventListener('keydown',e=>{if(e.key==='Escape'){closeAppearance();closeMobileNav()}});
 document.addEventListener('pointerdown',e=>{if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches){const b=e.target.closest('.btn');if(b&&!b.disabled){const r=b.getBoundingClientRect();const ripple=document.createElement('span');ripple.className='ink-ripple';ripple.style.left=(e.clientX-r.left)+'px';ripple.style.top=(e.clientY-r.top)+'px';b.appendChild(ripple);setTimeout(()=>ripple.remove(),560)}}});
 if(systemDark.addEventListener)systemDark.addEventListener('change',()=>{if(uiPrefs.theme==='system')applyUiPrefs()});
 window.addEventListener('resize',()=>{if(window.innerWidth>900)closeMobileNav()});
}

