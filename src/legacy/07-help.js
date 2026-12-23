/* Visible page scroll progress, Back to Top, and accessible contextual tooltips.
   The tooltip lookup is delegated, so it automatically covers new lesson content. */
function installScrollAndHelp(){
 const topButton=document.createElement('button');topButton.type='button';topButton.id='backToTop';topButton.className='back-to-top at-top';
 topButton.setAttribute('aria-label','Back to top of the current page');topButton.setAttribute('data-tip','Return to the start of this page. The percentage shows how far you have scrolled.');
 topButton.innerHTML='<span class="back-to-top-icon" aria-hidden="true">↑</span><span>Back to top</span><span class="back-to-top-percent" aria-hidden="true" data-pct="0%"></span>';
 const help=document.createElement('div');help.id='contextHelpTooltip';help.className='context-help-tip';help.setAttribute('role','tooltip');
 document.body.append(topButton,help);
 const utilities=document.querySelector('.utility-actions');
 if(utilities){utilities.insertAdjacentHTML('beforeend','<button type="button" id="helpToggle" class="utility-btn" aria-label="Help with this page" aria-controls="contextHelpTooltip" title="Learn how to use this page"><span aria-hidden="true" style="font-weight:900;font-size:17px">?</span></button>')}
 const percentage=topButton.querySelector('.back-to-top-percent');
 let updateQueued=false;
 function updateScrollIndicator(){updateQueued=false;const root=document.scrollingElement||document.documentElement;
  const max=Math.max(0,root.scrollHeight-window.innerHeight),pos=Math.max(0,Math.min(root.scrollTop,max));
  const pct=Math.round(max?pos/max*100:0);
  percentage.dataset.pct=pct+'%';topButton.classList.toggle('at-top',pos<12);const br=topButton.getBoundingClientRect();let over=false;document.querySelectorAll('canvas').forEach(c=>{if(over)return;const q=c.getBoundingClientRect();if(q.width&&q.height&&br.left<q.right&&br.right>q.left&&br.top<q.bottom&&br.bottom>q.top)over=true});topButton.classList.toggle('over-canvas',over);
 }
 function requestUpdate(){if(!updateQueued){updateQueued=true;requestAnimationFrame(updateScrollIndicator)}}
 const reduceMotion=window.matchMedia('(prefers-reduced-motion: reduce)');
 topButton.addEventListener('click',()=>{hideTooltip();const root=document.scrollingElement||document.documentElement;const farFromTop=root.scrollTop>320;if(reduceMotion.matches||farFromTop){const oldBehavior=document.documentElement.style.scrollBehavior;document.documentElement.style.scrollBehavior='auto';window.scrollTo(0,0);root.scrollTop=0;requestAnimationFrame(()=>{document.documentElement.style.scrollBehavior=oldBehavior;requestUpdate()})}else{root.scrollTo({top:0,behavior:'smooth'})}requestUpdate()});
 window.addEventListener('scroll',()=>{if(current){if(current.isConnected&&(current.matches(':hover')||fromFocus)){requestAnimationFrame(()=>{if(current&&current.isConnected)placeTooltip(current)})}else hideTooltip()}requestUpdate()},{passive:true});
 window.addEventListener('resize',()=>{hideTooltip();requestUpdate()},{passive:true});
 if('ResizeObserver' in window){const ro=new ResizeObserver(requestUpdate);ro.observe(document.querySelector('.main'));ro.observe(document.body)}
 // Explanations are deliberately tied to actions rather than decorative UI.
 const sectionHelp={
 home:'Your next class, this week\'s study time, today\'s review and your latest badge.',year:'Your year as units and weeks. Open a unit to see its weeks, its goals and its milestone.',
 unit:'What a unit is about, what to know first, its weeks, and a test to pass over it.',badges:'Badges mark things that matter, such as a clear explanation or a first investigation.',
 parents:'One week at a glance for a parent, with one question to ask.',capstone:'Your own investigation: plan it, measure, report, mark it and defend it.',
 exams:'Review, each unit\'s mixed problem set, and the term exams.',labs:'Your own measurements, phone sensors and famous experiments.',
 class:'Open the five daily lessons for your selected chapter.',book:'Read detailed chapters, examples, diagrams and narrated explanations.',
 lab:'Experiment with adjustable physics models. Predict first, then change one variable.',
 atlas:'Find related topics across physics and locate their place in the curriculum.',
 grades:'Review self-assessed progress, completion and revision needs.',catalog:'Switch between Nursery, school, university and research learning years.',
 resources:'Explore external videos and learning references; these may require internet access.',
 settings:'Configure your school year and back up or restore your progress.'
 };
 const bookHelp={read:'Read the detailed chapter with definitions and examples.',listen:'Hear the chapter spoken aloud through your browser.',animate:'Watch the six-stage concept demonstration and control variables.',examples:'Explore the worked reasoning and numerical examples.',present:'See a slide-style explanation for revision.'};
 const actionHelp={
  toggle:'Pause or resume the animated physics model.',restart:'Replay the model from the beginning, retaining your chosen values.',
  reset:'Restore the default variable values and restart the model.'
 };
 const speechHelp={lesson:'Listen to the current lesson and explanations.',step:'Listen to the current animation scene explanation.',
  stop:'Stop the spoken lesson or animation explanation.',pause:'Pause or resume the read-aloud voice.'};
 const coachHelp={hint:'Get a clue to help you reason without revealing the full answer.',next:'Move to the next guided reasoning question.',reset:'Start the teacher-guided questioning again.'};
 // Only unfamiliar, consequential or icon-only controls need a tooltip.
 // Routine navigation, chapter links, scene numbers, obvious Play/Next buttons,
 // and progress indicators keep their accessible names without extra popups.
 function tipTarget(node){if(!(node instanceof Element))return null;
  return node.closest('[data-param],[data-weekcase],[data-modelcheck],[data-rating],[data-mark],[data-save],[data-syllabus],[data-export],[data-clear],[data-setstart],[data-coach="hint"],[data-animation="reset"],#menuToggle,#themeToggle,#focusToggle,#helpToggle,#audioRate,#startDate,#importFile');
 }
 function lookupTip(el){if(!el)return '';
  if(el.dataset.param){const label=el.closest('.control')?.querySelector('span')?.textContent?.trim()||'this quantity';return 'Change '+label+' to observe its effect. Change one value at a time for a fair comparison.'}
  if(el.hasAttribute('data-weekcase'))return 'Compare two starting conditions for this chapter; observe how the result changes.';
  if(el.hasAttribute('data-modelcheck'))return 'Write your reasoning before revealing a sample explanation. This is not an automatically marked test.';
  if(el.dataset.rating)return 'A confidence self-rating helps you choose what to revise. It is not a teacher-verified mark.';
  if(el.hasAttribute('data-mark'))return 'Mark this day complete, or mark it unfinished for revision. Your choice is saved locally.';
  if(el.hasAttribute('data-save'))return 'Save your written notes in this browser. Export a backup if you change devices.';
  if(el.hasAttribute('data-syllabus'))return 'Download the full 180-day plan as a spreadsheet-compatible CSV file.';
  if(el.hasAttribute('data-export'))return 'Download a JSON backup of your work and progress to restore later.';
  if(el.hasAttribute('data-clear'))return 'Permanently clear locally stored progress after confirmation. Back up first.';
  if(el.hasAttribute('data-setstart'))return 'Update the timetable using the chosen academic start date.';
  if(el.dataset.coach==='hint')return 'Receive a clue that helps you think without giving away the answer immediately.';
  if(el.dataset.animation==='reset')return 'Restore default physics parameters and restart the model.';
  switch(el.id){
   case 'menuToggle':return 'Open the navigation drawer on a smaller screen.';
   case 'themeToggle':return 'Open appearance settings to choose light, dark, or system theme and an accent color.';
   case 'focusToggle':return 'Show or hide the sidebar for distraction-free studying.';
   case 'helpToggle':return (sectionHelp[state.view]||'Explore learning tools and lessons.')+' This help icon explains the current section.';
   case 'audioRate':return 'Adjust the speed of spoken lessons.';
   case 'startDate':return 'Set the Monday when the academic year begins.';
   case 'importFile':return 'Load a previously exported progress-backup file.';
   default:return '';
  }
 }
 let current=null,fromFocus=false;
 function hideTooltip(){help.classList.remove('show');help.setAttribute('aria-hidden','true');if(current){if(current.getAttribute('aria-describedby')==='contextHelpTooltip')current.removeAttribute('aria-describedby');current=null}}
 function placeTooltip(anchor){const a=anchor.getBoundingClientRect(),w=help.offsetWidth,h=help.offsetHeight;
  const pad=12;let x=Math.max(pad,Math.min(window.innerWidth-w-pad,a.left+a.width/2-w/2));
  let y=a.bottom+11;if(y+h>window.innerHeight-pad)y=a.top-h-11;
  if(y<pad)y=pad;help.style.left=x+'px';help.style.top=y+'px';
 }
 function showTooltip(anchor,keyboard=false){if(!anchor||anchor.disabled)return;const message=lookupTip(anchor);if(!message)return;
  if(current===anchor&&help.classList.contains('show'))return;
  hideTooltip();current=anchor;fromFocus=keyboard;help.textContent=message;
  anchor.setAttribute('aria-describedby','contextHelpTooltip');
  // The custom tooltip replaces the browser's delayed native title for this control.
  if(anchor.hasAttribute('title')){anchor.dataset.legacyTitle=anchor.getAttribute('title');anchor.removeAttribute('title')}
  help.setAttribute('aria-hidden','false');help.classList.add('show');placeTooltip(anchor);
 }
 document.addEventListener('pointerover',e=>{if(e.pointerType==='touch')return;const target=tipTarget(e.target);if(target)showTooltip(target);else if(current&&!fromFocus&&!current.contains(e.target))hideTooltip()},{passive:true});
 document.addEventListener('pointermove',e=>{if(e.pointerType==='touch')return;const target=tipTarget(e.target);if(target&&(current!==target||!help.classList.contains('show')))showTooltip(target)},{passive:true});
 document.addEventListener('pointerout',e=>{if(!current||fromFocus)return;const next=e.relatedTarget;
  if(next instanceof Node&&current.contains(next))return;
  if(e.target===current||current.contains(e.target))hideTooltip();},{passive:true});
 document.addEventListener('focusin',e=>{const target=tipTarget(e.target);if(target)showTooltip(target,true)});
 document.addEventListener('focusout',e=>{if(current&&current===e.target)hideTooltip()});
 document.addEventListener('keydown',e=>{if(e.key==='Escape')hideTooltip()});
 document.addEventListener('click',e=>{const helpButton=e.target.closest('#helpToggle');if(helpButton){showTooltip(helpButton,true)}else if(e.target!==topButton)hideTooltip();requestAnimationFrame(requestUpdate)});
 // Avoid a stale tooltip when a lesson view is replaced while the pointer is still.
 document.querySelectorAll('.nav button').forEach(b=>b.setAttribute('aria-label',b.textContent.trim()));
 requestUpdate();
}

/* Boot calls moved to 99-boot.js so v4 modules can register before the first draw. */



