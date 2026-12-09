/* Six-stage weekly storyboard. Each scene changes the picture itself (value, timing, comparison inset, data strip),
   not just the caption. The drawing template for each week comes from src/data/WEEK_VISUAL.json. */
let STAGE_VAL=null;
function weeklyStage(g,s,t){
 const sc=state.step,f=s.first,mode=dayMode();STAGE_VAL=null;
 if(s.visual==='workflow'){flowStage(g,s,t);return}
 if(!f||s.a==null||s.b==null){weeklyTopicSketch(g,s,t);dayPill(g,s,mode);return}
 if(mode==='lab'){labStage(g,s,t,f);return}
 if(mode==='example'||mode==='investigate'){modeStage(g,s,t,f,mode);return}
 const [id,lab,lo,hi,init,stp,unit]=f,A=s.a,B=s.b,u=String(unit||'').trim(),V=s.visual||'',eff=(VISUAL_META[V]||{}).effect||'what you observe';
 const had=Object.prototype.hasOwnProperty.call(state.params,id),keep=state.params[id];
 const sw=(Math.sin(t*.9-1.2)+1)/2,fmt=v=>String(Number(v.toFixed(1)));
 let val=A,tt=t;
 if(sc===0)tt=1.2;else if(sc===3)val=A+(B-A)*sw;else if(sc===4)val=B;else if(sc===5){val=B;tt=2.6}
 try{
  state.params[id]=val;weeklyTopicSketch(g,s,tt);
  if(sc===4){state.params[id]=A;g.save();g.beginPath();g.rect(392,130,159,74);g.clip();g.translate(392,130);g.scale(.31,.31);g.translate(-39,-125);
   weekRounded(g,39,125,512,238,14,'#fbfdff');weeklyTopicSketch(g,s,t);g.restore();g.strokeStyle=s.accent;g.lineWidth=2;g.strokeRect(392,130,159,74);
   weekText(g,'CASE A · before',396,216,150,'700 11px system-ui',s.accent,14,1)}
 }finally{STAGE_VAL=val;if(had)state.params[id]=keep;else delete state.params[id]}
 // stage tag (free band above the drawing) and data strip (below it)
 dayPill(g,s,mode);
 const tags=['STAGE 1 · NAME IT','STAGE 2 · OBSERVE','STAGE 3 · CAUSE → EFFECT','STAGE 4 · CHANGE ONE VARIABLE','STAGE 5 · COMPARE CASES','STAGE 6 · EVIDENCE'];
 weekText(g,tags[sc],40,119,330,'800 11px system-ui',s.accent,14,1);
 if(sc===4)weekText(g,'CASE B · after',400,119,140,'800 11px system-ui','#20395f',14,1);
 weekRounded(g,36,366,516,24,10,'#eef4fc');const ty=383,ph=t*2.2;
 if(sc===0){weekText(g,'Quantity to watch: '+lab+(u?' ('+u+')':''),48,ty,480,'700 13px system-ui','#233e70',16,1);g.fillStyle=s.accent;g.globalAlpha=.4+.6*((Math.sin(t*3)+1)/2);g.beginPath();g.arc(530,378,5,0,7);g.fill();g.globalAlpha=1}
 else if(sc===1){weekText(g,lab+' = '+fmt(A)+(u?' '+u:''),48,ty,250,'700 13px system-ui','#233e70',16,1);g.strokeStyle=s.accent;g.lineWidth=2;g.beginPath();for(let i=0;i<=200;i+=4){const x=330+i,y=378+Math.sin(i*.07-ph)*7;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}
 else if(sc===2){weekRounded(g,44,369,170,18,8,'#ffffff');weekText(g,'Change '+lab,52,382,156,'700 12px system-ui','#233e70',14,1);weekArrow(g,224,378,58+Math.sin(t*3)*6,0,s.accent);weekRounded(g,296,369,248,18,8,'#ffffff');weekText(g,'Effect: '+eff,304,382,234,'700 12px system-ui','#233e70',14,1)}
 else if(sc===3){weekText(g,'Changing '+lab,48,ty,150,'700 12px system-ui','#233e70',16,1);const x0=210,x1=470,kx=x0+(x1-x0)*(val-lo)/Math.max(1e-6,hi-lo);g.strokeStyle='#b6c6df';g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(x0,378);g.lineTo(x1,378);g.stroke();g.strokeStyle=s.accent;g.beginPath();g.moveTo(x0,378);g.lineTo(kx,378);g.stroke();g.lineCap='butt';g.fillStyle=s.accent;g.beginPath();g.arc(kx,378,8,0,7);g.fill();weekText(g,fmt(val)+(u?' '+u:''),478,ty,70,'700 12px system-ui','#233e70',16,1)}
 else if(sc===4){weekText(g,'Case A: '+fmt(A)+(u?' '+u:'')+'   →   Case B: '+fmt(B)+(u?' '+u:''),48,ty,490,'700 13px system-ui','#233e70',16,1)}
 else{const n=v=>Math.max(.05,(v-lo)/Math.max(1e-6,hi-lo));weekText(g,'A',48,ty,16,'800 12px system-ui','#233e70',16,1);weekRounded(g,64,372,Math.round(90*n(A)),12,5,'#9db3d4');weekText(g,'B',170,ty,16,'800 12px system-ui','#233e70',16,1);weekRounded(g,186,372,Math.round(90*n(B)),12,5,s.accent);weekText(g,'Evidence: changing '+lab+' changes '+eff,290,ty,255,'700 12px system-ui','#233e70',16,1)}
}

const DAY_MODES=['concept','example','lab','investigate','review'];
const DAY_START={concept:0,example:0,lab:0,investigate:0,review:0};
const DAY_TAGS={concept:'DAY 1 · CONCEPT',example:'DAY 2 · WORKED EXAMPLE',lab:'DAY 3 · HANDS-ON LAB',investigate:'DAY 4 · INVESTIGATE & APPLY',review:'DAY 5 · REVIEW REPLAY'};
const LAB_LABELS=['Predict','Set the variable','Observe','Record','Find the pattern','Challenge'];
function dayMode(){return state.view==='class'?(DAY_MODES[(state.day||1)-1]||'concept'):'concept'}
const FLOW_LABELS=['Define the output','List the inputs','Do a small version','Record','Check','Reflect'];
const FLOW_LAB=['Name the output this week should produce.','List the inputs you already have from earlier steps.','Do the smallest useful version of this task.','Write down what you did and what you found.','Check it against the step before and the step after.','Write one thing you would do differently next time.'];
const FLOW_STRIP=['Where this week sits in the research cycle','Follow the cycle: question, plan, collect, analyse, validate, share','What this step needs from the step before it','What this step hands on to the next step','Check: could someone else repeat what you did?','Your output this week: something you can show'];
const EX_LABELS=['Read the situation','Find what is asked','Choose the method','Apply the change','Compare cases','Check the answer'];
const INV_LABELS=['Predict','Test','Observe','Apply','Compare','Explain'];
function stageLabels(){const m=dayMode();return m==='lab'?(WEEK_VISUAL[state.year+':'+state.week]==='workflow'?FLOW_LABELS:LAB_LABELS):m==='example'?EX_LABELS:m==='investigate'?INV_LABELS:WEEK_SCENE_LABELS}
function flowStage(g,s,t){const sc=state.step,mode=dayMode();weeklyTopicSketch(g,s,t);dayPill(g,s,mode);
 const tag={lab:'WORKSHOP STEP '+(sc+1)+' · '+FLOW_LABELS[sc],example:'WORKED EXAMPLE · STEP '+(sc+1),investigate:'SELF-CHECK · '+(sc+1)+' OF 6'}[mode]||('STAGE '+(sc+1)+' · '+WEEK_SCENE_LABELS[sc]);
 weekText(g,tag.toUpperCase(),40,119,330,'800 11px system-ui',s.accent,14,1);
 const strip=mode==='lab'?FLOW_LAB[sc]:mode==='example'?FLOW_EX_STRIP[sc]:mode==='investigate'?FLOW_INV_STRIP[sc]:FLOW_STRIP[sc];
 weekRounded(g,36,366,516,24,10,'#eef4fc');weekText(g,strip,48,383,490,'700 12px system-ui','#233e70',16,1)}
const FLOW_EX_STRIP=['Read the situation: what is this week asking you to produce?','Given: the inputs you already have','Method: plan, do, record, check','Do it: carry out the step on your own project','Check it against the step before and the step after','Review: what would you change?'];
const FLOW_INV_STRIP=['Is the question clear?','Is the method written down?','Are your data and code saved?','Is the result checked?','Is it ready to share?','Write down what is still missing.'];
function dayPill(g,s,mode){if(state.view!=='class')return;weekRounded(g,640,26,280,26,13,'rgba(255,255,255,.16)');weekText(g,(mode==='lab'&&s.visual==='workflow')?'DAY 3 · METHOD WORKSHOP':DAY_TAGS[mode],656,44,252,'800 12px system-ui','#ffffff',14,1)}
function labText(spec,scene){if(spec.visual==='workflow')return FLOW_LAB[scene];const f=spec.first,lab=f?f[1]:'the variable',eff=(VISUAL_META[spec.visual]||{}).effect||'what you see';
 return ['Predict first: if you increase '+lab+', what will happen to '+eff+'? Say your prediction out loud or write it in your notes.',
 'Use the slider under the picture to set '+lab+'. Change only this one variable and keep everything else the same.',
 'Watch the picture while you move the slider. Look at how '+eff+' changes as '+lab+' changes.',
 'Press a Record button to log what you saw at the value you set. Try at least three different values.',
 'Look at your table. As '+lab+' goes up, does '+eff+' get bigger, get smaller or stay the same?',
 'Challenge: choose a value you have not tried, predict the result, then test it. Were you right?'][scene]}
function labStage(g,s,t,f){const [id,lab,lo,hi,init,stp,unit]=f,u=String(unit||'').trim(),v=param(s.c.sim,id);STAGE_VAL=v;
 weeklyTopicSketch(g,s,t);dayPill(g,s,'lab');weekText(g,'LAB BENCH · STEP '+(state.step+1)+' · '+LAB_LABELS[state.step].toUpperCase(),40,119,330,'800 11px system-ui',s.accent,14,1);
 weekRounded(g,36,366,516,24,10,'#eef4fc');weekText(g,'Setting: '+lab,48,383,140,'700 12px system-ui','#233e70',16,1);
 const x0=200,x1=470,kx=x0+(x1-x0)*(v-lo)/Math.max(1e-6,hi-lo);g.strokeStyle='#b6c6df';g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(x0,378);g.lineTo(x1,378);g.stroke();g.strokeStyle=s.accent;g.beginPath();g.moveTo(x0,378);g.lineTo(kx,378);g.stroke();g.lineCap='butt';g.fillStyle=s.accent;g.beginPath();g.arc(kx,378,8,0,7);g.fill();
 weekText(g,String(Number(v.toFixed(1)))+(u?' '+u:''),478,383,70,'700 12px system-ui','#233e70',16,1)}
function labTable(s,rows){if(!rows.length)return '<p class="small muted">No readings yet. Set a value with the slider, then press a Record button.</p>';
 const lab=s.first[1],unit=s.first[6],A=s.a,T={up:'↑ bigger',down:'↓ smaller',same:'＝ same'},hi=rows.filter(r=>r.v>A);
 const pat=hi.length>=2?(hi.every(r=>r.o==='up')?'Pattern: raising '+lab+' above the start makes the effect bigger.':hi.every(r=>r.o==='down')?'Pattern: raising '+lab+' above the start makes the effect smaller.':hi.every(r=>r.o==='same')?'Pattern: raising '+lab+' above the start made no visible change.':'Your readings disagree. Repeat one value and look again.'):'Record at least two values above the starting value ('+A+(unit||'')+') to see a pattern.';
 return '<table class="lab-table"><thead><tr><th>#</th><th>'+esc(lab)+'</th><th>Effect vs start</th></tr></thead><tbody>'+rows.map((r,i)=>'<tr><td>'+(i+1)+'</td><td>'+r.v+esc(unit)+'</td><td>'+T[r.o]+'</td></tr>').join('')+'</tbody></table><p class="small"><strong>'+esc(pat)+'</strong> <button type="button" class="btn sm outline" data-labrec="clear">Clear table</button></p>'}
function labBenchHtml(s){if(dayMode()!=='lab'||!s.first||s.visual==='workflow')return '';const [id,lab,lo,hi,init,stp,unit]=s.first,v=param(s.c.sim,id),key=state.year+':'+state.week;
 return '<div class="lab-bench"><div class="lab-row"><label for="labSlider"><strong>'+esc(lab)+'</strong></label><input id="labSlider" type="range" min="'+lo+'" max="'+hi+'" step="'+(stp||1)+'" value="'+v+'"><output id="labOut">'+v+esc(unit)+'</output></div><div class="lab-row"><span class="small muted">Compared with the starting value ('+s.a+esc(unit)+'), the effect looks:</span><button type="button" class="btn sm outline" data-labrec="up">↑ Bigger</button><button type="button" class="btn sm outline" data-labrec="down">↓ Smaller</button><button type="button" class="btn sm outline" data-labrec="same">＝ No change</button></div><div id="labTableWrap">'+labTable(s,XS.lab[key]||[])+'</div></div>'}
let DAY_KEY='',STAGE_TIMER=null;
function applyDayMode(){clearInterval(STAGE_TIMER);STAGE_TIMER=null;if(state.view!=='class'||!document.getElementById('weeklyCanvas'))return;
 const mode=dayMode(),key=state.year+':'+state.week+':'+state.day;
 if(key!==DAY_KEY){DAY_KEY=key;state.step=DAY_START[mode];updateSimStep()}
 if(mode==='concept'||mode==='review'){const max=mode==='review'?5:2;STAGE_TIMER=setInterval(()=>{if(!document.getElementById('weeklyCanvas')){clearInterval(STAGE_TIMER);return}if(!state.playing)return;state.step=state.step>=max?0:state.step+1;updateSimStep()},6500)}}

function pm(v,m){return((v%m)+m)%m}

function caseC(s){const [id,,lo,hi]=s.first;return Number((s.b>=s.a?s.b+(hi-s.b)*.6:s.b-(s.b-lo)*.6).toFixed(1))}
function stageCaption(spec,scene){const mode=dayMode(),V=spec.visual;
 if(V==='workflow')return flowCaption(spec,scene,mode);
 if(mode==='lab')return labText(spec,scene);
 const T=VISUAL_TEXT[V],f=spec.first;if(!T||!f||spec.a==null||spec.b==null)return '';
 const lab=f[1],u=String(f[6]||'').trim(),A=spec.a,B=spec.b,C=caseC(spec),eff=(VISUAL_META[V]||{}).effect||'the effect',W=spec.c.weekTitle,x=v=>v+(u?' '+u:'');
 if(mode==='example')return ['Worked example: read the situation. '+W+' is shown as '+T.what+'.','Find: how '+eff+' depends on '+lab+'. Start from Case A, where '+lab+' = '+x(A)+'.','Method: '+T.method+'. '+T.cause,'Apply it: change '+lab+' from '+x(A)+' to '+x(B)+' and watch '+eff+'.','Case B: '+lab+' = '+x(B)+'. Compare it with Case A. '+T.hint,'Check: '+T.evidence][scene];
 if(mode==='investigate')return ['Predict: if '+lab+' goes from '+x(A)+' to '+x(B)+', will '+eff+' get bigger, get smaller or stay the same? Decide before you press Next.','Test it: watch '+lab+' change from '+x(A)+' to '+x(B)+' and keep your eyes on '+eff+'.','Observe the result at '+x(B)+'. Was your prediction right? '+T.hint,'Apply it: now try a new case, '+lab+' = '+x(C)+'. What do you expect before you look?','Compare the three cases: A = '+x(A)+', B = '+x(B)+', C = '+x(C)+'. Which pattern fits? '+T.method,'Explain why: '+T.cause][scene];
 const tr=spec.f&&spec.f.exact;
 return ['This week: '+W+'. The picture shows '+T.what+'.'+(tr?' '+spec.f.about:''),'Start with '+lab+' = '+x(A)+'. '+T.hint,T.cause,'Now change '+lab+' from '+x(A)+' to '+x(B)+'. Watch '+eff+' change.','Case A: '+lab+' = '+x(A)+'. Case B: '+lab+' = '+x(B)+'. What changed in '+eff+'?'+(tr?' Task: '+spec.f.task:''),'Evidence: '+T.evidence+' Key relationship: '+T.method+'.'][scene]}
function flowCaption(spec,scene,mode){const W=spec.c.weekTitle;
 const sets={lab:FLOW_LAB,example:['Worked example: read the situation. This week is "'+W+'".','Given: the inputs you already have from earlier steps.','Method: plan it, do it, record it, check it.','Do it: carry out "'+W+'" on your own project.','Check your result against the step before and the step after.','Review: write down what you would change.'],
 investigate:['Self-check: is your question clear? Say it in one sentence.','Is the method written down so that someone else could follow it?','Are your data, code and notes saved and named clearly?','Have you checked the result in at least one independent way?','Is it ready to share? What would a reader still need?','Write down what is still missing and who could help.'],
 concept:['This week\'s task: "'+W+'". The cycle shows where it sits: question, plan, collect, analyse, validate, share.','Research moves in a cycle. Each step makes something the next step needs.','This step needs inputs from the step before it. Say what they are for "'+W+'".','This step hands an output to the next step. Say what yours is.','Check: could someone else repeat what you did from your notes alone?','Your output this week should be something you can show: a note, figure, code or plan.']};
 sets.review=sets.concept;return (sets[mode]||sets.concept)[scene]}
function withParam(id,val,fn){const had=Object.prototype.hasOwnProperty.call(state.params,id),keep=state.params[id];state.params[id]=val;try{fn()}finally{if(had)state.params[id]=keep;else delete state.params[id]}}
function modeStage(g,s,t,f,mode){const sc=state.step,[id,lab,lo,hi,init,stp,unit]=f,u=String(unit||'').trim(),A=s.a,B=s.b,C=caseC(s),eff=(VISUAL_META[s.visual]||{}).effect||'the effect',T=VISUAL_TEXT[s.visual]||{},fmt=v=>String(Number(v.toFixed(1))),x=v=>fmt(v)+(u?' '+u:'');
 const prog=(Math.sin(t*.9-1.2)+1)/2;let val=A,tt=t;
 if(mode==='investigate'){val=[A,A+(B-A)*prog,B,C,B,A][sc];if(sc===0)tt=1.2;if(sc===2)tt=2}else{val=[A,A,A,A+(B-A)*prog,B,B][sc];if(sc<2)tt=1.2;if(sc===5)tt=2.6}
 withParam(id,val,()=>weeklyTopicSketch(g,s,tt));STAGE_VAL=val;dayPill(g,s,mode);
 const tags=mode==='investigate'?['STEP 1 · PREDICT','STEP 2 · TEST','STEP 3 · OBSERVE','STEP 4 · APPLY','STEP 5 · COMPARE','STEP 6 · EXPLAIN']:['WORKED EXAMPLE · 1 READ','WORKED EXAMPLE · 2 FIND','WORKED EXAMPLE · 3 METHOD','WORKED EXAMPLE · 4 CHANGE','WORKED EXAMPLE · 5 CASE B','WORKED EXAMPLE · 6 CHECK'];
 weekText(g,tags[sc],40,119,330,'800 11px system-ui',s.accent,14,1);weekRounded(g,36,366,516,24,10,'#eef4fc');const ty=383,st='700 12px system-ui',ink='#233e70';
 if(mode==='investigate'){
  if(sc===0){['↑ Bigger','↓ Smaller','＝ Same'].forEach((l,i)=>{weekRounded(g,48+i*118,369,108,18,9,'#ffffff');weekText(g,l,60+i*118,382,90,st,ink,14,1)});weekText(g,'Your prediction?',410,ty,138,'700 11px system-ui',s.accent,14,1)}
  else if(sc===1){weekText(g,'Testing '+lab,48,ty,130,st,ink,16,1);weekRounded(g,190,374,300,8,4,'#c9d6ea');weekRounded(g,190,374,Math.max(8,Math.round(300*prog)),8,4,s.accent)}
  else if(sc===2)weekText(g,'At '+x(B)+': look at '+eff+'. Was your prediction right?',48,ty,490,st,ink,16,1);
  else if(sc===3)weekText(g,'New case C: '+lab+' = '+x(C)+'. Predict before you look.',48,ty,490,st,ink,16,1);
  else if(sc===4){const n=v=>Math.max(.05,(v-lo)/Math.max(1e-6,hi-lo));[['A',A,'#9db3d4'],['B',B,s.accent],['C',C,'#e69655']].forEach(([l,v,c],i)=>{weekText(g,l,48+i*160,ty,14,'800 12px system-ui',ink,16,1);weekRounded(g,64+i*160,372,Math.round(110*n(v)),12,5,c)})}
  else weekText(g,'Explain the pattern in your own words. Key idea: '+(T.method||''),48,ty,490,st,ink,16,1)}
 else weekText(g,['Read: '+lab+' = '+x(A)+' (Case A)','Find: how '+eff+' changes','Method: '+(T.method||''),'Change '+lab+': '+x(val),'Case B: '+lab+' = '+x(B),'Check: does the picture agree with the method?'][sc],48,ty,490,st,ink,16,1)}
function dayPanel(g,s,scene){const mode=dayMode(),flow=s.visual==='workflow',f=s.first;let rows=null,head='';
 if(mode==='example'){head='WORKED EXAMPLE';
  if(flow)rows=[['GIVEN','Inputs from earlier steps'],['FIND','The output this week needs'],['METHOD','Plan, do, record, check'],['DO',s.c.weekTitle],['CHECK','Could someone repeat it?']];
  else if(f&&s.a!=null){const u=String(f[6]||'').trim(),T=VISUAL_TEXT[s.visual]||{},eff=(VISUAL_META[s.visual]||{}).effect||'the effect';rows=[['GIVEN',f[1]+' = '+s.a+(u?' '+u:'')+' (Case A)'],['FIND','How '+eff+' changes'],['METHOD',T.method||'see the lesson'],['CHANGE',f[1]+': '+s.a+' → '+s.b+(u?' '+u:'')],['CHECK','Does the picture agree?']]}}
 else if(mode==='investigate'&&flow){head='SELF-CHECK';rows=[['1','Clear question'],['2','Method written down'],['3','Data or code saved'],['4','Result checked'],['5','Ready to share']]}
 if(!rows)return false;
 weekText(g,head,604,134,310,'800 13px system-ui',s.accent,18,1);
 rows.forEach((r,i)=>{const y=146+i*34,done=i<scene,on=i===scene;weekRounded(g,604,y,310,30,10,on?'#e8edff':'#f6f9fd');if(on){g.strokeStyle=s.accent;g.lineWidth=2;g.strokeRect(606,y+1,306,28)}
  weekText(g,(done?'✓ ':'')+r[0],614,y+19,74,'800 11px system-ui',done?'#2f7d4f':s.accent,14,1);weekText(g,r[1],692,y+19,216,'600 12px system-ui','#233e70',14,1)});
 return true}

function rh(i,k){const x=Math.sin(i*127.1+k*311.7)*43758.5453;return x-Math.floor(x)-.5}
function tri(v){return Math.abs(pm(v,2)-1)}

