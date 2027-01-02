/* Main application logic. Data tables live in src/data/*.json and are injected by build.js. */






const SIM_IDS=Object.keys(SIM_NAMES);


/* A pack week can start its model from its own values (PU.simPreset) and show only the sliders it needs (PU.simShows). */
function param(sim,k){const row=(SIM_CONTROLS[sim]||[]).find(a=>a[0]===k);return state.params[k]??(window.PU&&PU.simPreset?PU.simPreset(sim,k):undefined)??row?.[4]??1}
function controlMarkup(sim){return (SIM_CONTROLS[sim]||[]).filter(r=>!(window.PU&&PU.simShows)||PU.simShows(sim,r[0])).map(r=>r[7]==='switch'?`<label class="control control-switch"><div><span>${esc(r[1])}</span><output>${param(sim,r[0])?(r[8]||'Closed'):(r[9]||'Open')}</output></div><input type="checkbox" role="switch" data-param="${r[0]}" ${param(sim,r[0])?'checked':''} data-on="${esc(r[8]||'Closed')}" data-off="${esc(r[9]||'Open')}" aria-label="${esc(r[1])} ${esc((r[8]||'Closed').toLowerCase())}"></label>`:`<label class="control"><div><span>${esc(r[1])}</span><output>${r[7]==='steps'?esc(r[8][param(sim,r[0])]):param(sim,r[0])+esc(r[6])}</output></div><input type="range" data-param="${r[0]}" data-unit="${esc(r[6])}"${r[7]==='steps'?` data-steps="${esc(r[8].join('|'))}" aria-valuetext="${esc(r[8][param(sim,r[0])])}"`:''} min="${r[2]}" max="${r[3]}" step="${r[5]}" value="${param(sim,r[0])}" aria-label="${esc(r[1])}"></label>`).join('')}
function simEmoji(s){const icons={skin:'🖐️',outbreak:'🤧',antibody:'🛡️',resist:'💊',germinate:'🫘',breath:'🫁',foodtest:'🧪',plate:'🍽️',bite:'🦷',enzyme:'✂️',villi:'🩸',sprout:'🌱',ferment:'🧫',genemove:'🧬',carbon:'♻️',hillrain:'🌧️',lake:'🐟',sortkey:'🗝️',pond:'💧',landward:'🌿',thick:'🪱',warmth:'🦎',cycle:'🗓️',baby:'👶',clones:'🍞',tubes:'🌸',roottip:'🌱',stem:'🌳',muscles:'💪',arm:'🦾',zoom:'🔎',scope:'🔬',lenses:'👓',divide:'🧬',twodots:'⚫',cell:'🫧',osmosis:'🥔',pollen:'🐝',motion:'🛹',graphs:'📈',shadow:'🔦',sound:'🔊',buoyancy:'🚢',heat:'🌡️',orbit:'🪐',magnet:'🧲',energy:'🏔️',lever:'⚖️',pulley:'🏗️',echo:'📣',sun:'☀️',vectors:'🧭',fall:'🪂',spring:'🏹',moments:'🔧',slope:'⛰️',string:'🪀',lift:'🛗',pushbox:'📦',motor:'⚙️',gravity:'🌍',cannon:'💥',sign:'🪧',ripple:'🌊',units:'🚗',readings:'📏',coaster:'🎢',gears:'⚙️',timing:'⏱️',heating:'🔥',melting:'🧊',expansion:'🛤️',mixing:'🪣',impulse:'🧤',collide:'🎱',recoil:'🛹',pressure:'🤿',press:'🛠️',barometer:'🌦️',dip:'⚓',piston:'🎈',coldwater:'❄️',drying:'👕',rod:'🥄',convection:'🍲',greenhouse:'🌎',cans:'🥫',sankey:'💡',grid:'🔌',slinky:'〰️',spectrum:'🌈',mirror:'🪞',twomirrors:'🔁',bench:'🔍',rubbing:'🧦',efield:'⚡',kit:'🔋',wire:'🧵',electro:'📎',bfield:'🧲',seasons:'🌍',moon:'🌙',planets:'☄️',starlife:'⭐',redshift:'🌌',solution:'🥛',crystals:'❄️',foil:'🎯',formula:'🧩',instruments:'🧪',paper:'📜',still:'⚗️',column:'🌿',separate:'🧂',tube:'📺',atom:'⚛️',shells:'🎯',jumps:'🪜',lamps:'🎆',isotopes:'👯',vessel:'🧫',ratio:'⚖️',share:'🤝',octet:'🎱',saltcell:'🧂',transfer:'🎁',fmass:'🧮',metal:'🔩',tablet:'💊',balancer:'🟰',partners:'💃',cupheat:'☕',ptable:'🗂️',family:'👪',redox:'🔋',spread:'💨',hydrate:'💠',soap:'🧼',works:'🚰',giants:'💎',fizz:'🫧',bosch:'🏭',gaslaw:'🎈',acidrain:'🌧️',ozone:'🛡️',gastest:'🧪',flames:'🎆',pendulum:'🕰️',circuit:'💡',wave:'🌊',refraction:'💎',gas:'💨',projectile:'🏀',lens:'🔍',charge:'⚡',induction:'🌀',interference:'🌈',quantum:'⚛️',relativity:'🌌',fluid:'🚰',chaos:'🦋',phase:'🧊',diffusion:'🧬'};return icons[s]||'🔬'}
const ink='#263c5f',muted='#657d9c',blue='#3f6deb',teal='#0da4a6',orange='#ed9660',purple='#8055c4';
function ctxSetup(c){const ctx=c.getContext('2d');if(!ctx)return null;if(window.PU_INK)PU_INK(ctx);ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,c.width,c.height);ctx.scale(c.width/960,c.height/480);ctx.lineJoin='round';ctx.lineCap='round';return ctx;}
function line(g,x1,y1,x2,y2,color=blue,w=3,dash=[]){g.beginPath();g.setLineDash(dash);g.strokeStyle=color;g.lineWidth=w;g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke();g.setLineDash([])}
function arrow(g,x1,y1,x2,y2,color=blue,w=4){line(g,x1,y1,x2,y2,color,w);let a=Math.atan2(y2-y1,x2-x1),sz=10;g.beginPath();g.moveTo(x2,y2);g.lineTo(x2-sz*Math.cos(a-.48),y2-sz*Math.sin(a-.48));g.lineTo(x2-sz*Math.cos(a+.48),y2-sz*Math.sin(a+.48));g.closePath();g.fillStyle=color;g.fill()}
function circ(g,x,y,r,c,stroke){g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fillStyle=c;g.fill();if(stroke){g.strokeStyle=stroke;g.lineWidth=2;g.stroke()}}
function rect(g,x,y,w,h,c,r=0){g.fillStyle=c;if(g.roundRect){g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}else g.fillRect(x,y,w,h)}
function text(g,t,x,y,size=16,color=ink,weight='600',align='left',max){g.fillStyle=color;g.font=`${weight} ${size}px system-ui, sans-serif`;g.textAlign=align;g.textBaseline='middle';max?g.fillText(String(t),x,y,max):g.fillText(String(t),x,y)}
function pill(g,t,x,y,c='#e6edff',tc=ink){let w=Math.max(60,t.length*7+26);rect(g,x,y-16,w,30,c,10);text(g,t,x+13,y,12,tc,'750');return w}
function path(g,coords,color=blue,w=3,dash=[]){if(!coords.length)return;g.beginPath();g.moveTo(coords[0][0],coords[0][1]);for(let i=1;i<coords.length;i++)g.lineTo(coords[i][0],coords[i][1]);g.strokeStyle=color;g.lineWidth=w;g.setLineDash(dash);g.stroke();g.setLineDash([])}
function graph(g,x,y,w,h,values,color=blue,min=-1,max=1){rect(g,x,y,w,h,'#f7faff',12);for(let i=1;i<4;i++){line(g,x,y+h*i/4,x+w,y+h*i/4,'#dce8f8',1)};let pts=values.map((v,i)=>[x+w*i/Math.max(values.length-1,1),y+h-(v-min)/(max-min)*h]);path(g,pts,color,3);return pts}
function background(g,sim){rect(g,0,0,960,480,'#f7faff');for(let i=0;i<=960;i+=40)line(g,i,0,i,480,'#eaf0f8',1);for(let j=0;j<=480;j+=40)line(g,0,j,960,j,'#eaf0f8',1);rect(g,20,16,920,52,'#fff',16);text(g,simEmoji(sim)+'  '+SIM_NAMES[sim],39,42,19,ink,'850');text(g,'Interactive science • model not to scale',922,44,12,muted,'650','right');}
function bottom(g,msg,keep){let c='';if(!keep){try{c=window.PU&&PU.simCaption?PU.simCaption():''}catch(e){}}rect(g,22,433,916,33,'#e7effc',10);text(g,c||msg,36,450,14,'#34598e','700','left',888)}
/* Drawings that load just after start-up (src/late): every animation Grade 9 uses. */
const LATE_SIMS=['skin','outbreak','antibody','resist','germinate','breath','foodtest','plate','bite','enzyme','villi','sprout','ferment','genemove','carbon','hillrain','lake','sortkey','pond','landward','thick','warmth','cycle','baby','clones','tubes','motion','shadow','sound','buoyancy','heat','orbit','energy','pendulum','circuit','projectile','lens','charge','fluid','units','readings','coaster','gears','timing','heating','melting','expansion','mixing','impulse','collide','recoil','pressure','press','barometer','dip','piston','coldwater','drying','rod','convection','greenhouse','cans','sankey','grid','slinky','spectrum','mirror','twomirrors','bench','rubbing','efield','kit','wire','electro','bfield','seasons','moon','planets','starlife','redshift','solution','crystals','foil','formula','instruments','paper','still','column','separate','tube','atom','shells','jumps','lamps','isotopes','vessel','ratio','share','octet','saltcell','transfer','fmass','metal','tablet','balancer','partners','cupheat','ptable','family','redox','spread','hydrate','soap','works','giants','fizz','bosch','gaslaw','roottip','stem','muscles','arm','zoom','scope','lenses','divide','twodots','cell','osmosis','pollen','graphs','lever','pulley','echo','sun','vectors','fall','spring','moments','slope','string','lift','pushbox','motor','gravity','cannon','sign','ripple','acidrain','ozone','gastest','flames'];
function drawScene(canvas,sim,t=0){const late=window.PU_SCENES&&PU_SCENES[sim];if(late){late(canvas,t);return}const g=ctxSetup(canvas);if(!g)return;const wait=LATE_SIMS.includes(sim);if(!wait)background(g,sim);if(wait){text(g,'Loading the animation…',480,255,18,muted,'700','center');if(window.PU&&PU.ensureLate)PU.ensureLate();return}let x,y,a,v,z;
switch(sim){
case 'magnet':{let str=param(sim,'strength');rect(g,390,230,95,80,'#ef827a',6);rect(g,485,230,95,80,'#6d9ae5',6);text(g,'N',440,272,27,'#fff','900','center');text(g,'S',534,272,27,'#fff','900','center');for(let i=1;i<=5;i++){let h=i*26;g.beginPath();g.moveTo(440,228);g.bezierCurveTo(370-i*34,100+i*7,630+i*34,100+i*7,534,228);g.strokeStyle=`rgba(60,109,215,${.15+str*.12})`;g.lineWidth=2+i*.2;g.stroke();g.beginPath();g.moveTo(440,310);g.bezierCurveTo(375-i*32,400-i*7,632+i*32,400-i*7,534,310);g.stroke()}circ(g,702,283,22,'#fff','#537aa9');arrow(g,686,282,714,282,orange,3);text(g,'Compass',702,325,14,ink,'800','center');pill(g,`Field strength ×${str}`,42,103);pill(g,'Field lines are not strings',340,103,'#e5f7f2');bottom(g,'Outside a bar magnet, field direction conventionally goes from the north to the south pole.');break}
case 'wave':{let f=param(sim,'freq'),ac=param(sim,'amp'),v=param(sim,'speed'),amp=ac*10,lam=v/f,k=2*Math.PI/(lam*160),w=2*Math.PI*f*.25;line(g,85,272,880,272,'#a9bed8',2);let pts=[];for(let px=85;px<=880;px+=3)pts.push([px,272-amp*Math.sin(k*(px-85)-w*t)]);path(g,pts,blue,4);for(let ix=0;ix<10;ix++){let xx=115+ix*75;circ(g,xx,272-amp*Math.sin(k*(xx-85)-w*t),7,'#14a6a7')};arrow(g,350,382,575,382,teal,4);text(g,'Wave travels right',462,405,14,teal,'800','center');pill(g,`Frequency ${f} Hz`,43,103);pill(g,`Wavelength λ = v ÷ f = ${lam.toFixed(2)} m`,310,103,'#e7faf6');bottom(g,'Same wave speed: a higher frequency gives a shorter wavelength (λ = v ÷ f). Shown 4× slower.');break}
case 'refraction':{let ang=param(sim,'angle')*Math.PI/180,n2=param(sim,'n2');rect(g,60,253,840,169,'#c9e9fa',4);line(g,60,253,900,253,'#5bb9e5',3);line(g,480,105,480,419,'#859ac0',2,[7,6]);let tx=480-Math.tan(ang)*130;arrow(g,tx,123,480,253,orange,4);let theta=Math.asin(Math.sin(ang)/n2),ex=480+Math.tan(theta)*150;arrow(g,480,253,ex,403,blue,5);text(g,'AIR  n = 1.0',82,222,16,ink,'800');text(g,`MATERIAL  n = ${n2.toFixed(1)}`,83,291,16,'#316a9a','800');circ(g,480,253,8,'#fff','#436de8');text(g,'Normal',498,115,13,muted);pill(g,`Incident angle ${param(sim,'angle')}°`,43,103);pill(g,`Refracted angle ${(theta*180/Math.PI).toFixed(1)}°`,330,103,'#e7faf6');bottom(g,'Light bends toward the normal when it enters a medium with higher refractive index.');break}
case 'gas':{const T=param(sim,'temp'),count=param(sim,'count');rect(g,186,151,588,246,'#d8e9fb',14);rect(g,204,167,552,215,'#fff',8);for(let i=0;i<count;i++){const seed=i*10.731,speed=Math.sqrt(T/300),xx=217+Math.abs((Math.sin(seed)*257+t*(20+(i%7)*9)*speed)%520),yy=177+Math.abs((Math.cos(seed)*96+t*(13+(i%5)*7)*speed)%190);circ(g,xx,yy,6.4,i%3===0?orange:blue)}pill(g,`Absolute temperature ${T} K`,44,102);pill(g,`Pressure ∝ ${(T/300*count/34).toFixed(2)} (relative)`,367,102,'#e5faf2');bottom(g,'Particles move and collide randomly. At fixed volume and particle count, p ∝ absolute T.');break}
case 'induction':{let speed=param(sim,'speed'),B=param(sim,'field'),mx=195+Math.sin(t*speed*.9)*110;for(let j=0;j<5;j++){g.beginPath();g.ellipse(505+j*40,260,22,92,0,0,2*Math.PI);g.strokeStyle='#5193d0';g.lineWidth=5;g.stroke()}rect(g,mx,227,140,70,'#e88d83',8);rect(g,mx+70,227,70,70,'#729ae6',8);text(g,'N',mx+35,263,22,'#fff','900','center');text(g,'S',mx+106,263,22,'#fff','900','center');for(let i=0;i<8;i++){let p=(t*speed*2+i*35)%250;arrow(g,380+p,347,391+p,347,orange,3)}pill(g,`Motion speed ${speed}×`,42,102);pill(g,`Flux-change indicator ${(B*speed).toFixed(1)}`,322,102,'#e7faf6');text(g,'Coil',590,377,16,blue,'800');text(g,'Moving magnet',240,357,16,orange,'800');bottom(g,'Only changing magnetic flux generates the modeled induced electromotive force.');break}
case 'interference':{let wl=param(sim,'wavelength'),gap=param(sim,'slit');rect(g,175,154,20,252,'#7b94af',5);rect(g,450,151,17,258,'#526e93',3);let sy1=260-gap*2,sy2=260+gap*2;rect(g,448,sy1-10,21,20,'#fff');rect(g,448,sy2-10,21,20,'#fff');rect(g,810,143,20,271,'#8da2bd',4);for(let i=0;i<9;i++){g.beginPath();g.arc(462,sy1,30+i*30+(t*18)%30,-Math.PI/2,Math.PI/2);g.strokeStyle='#82b9e8a8';g.lineWidth=2;g.stroke();g.beginPath();g.arc(462,sy2,30+i*30+(t*18)%30,-Math.PI/2,Math.PI/2);g.stroke()}for(let j=-100;j<=100;j+=2){let intensity=Math.cos(j*gap/(wl*9))**2;rect(g,814,260+j,13,2,`rgba(53,105,237,${.1+.9*intensity})`)}text(g,'Two slits',443,425,15,ink,'800');text(g,'Detection screen',810,426,14,ink,'800','center');pill(g,`Relative fringe spacing ${(wl/gap).toFixed(2)}`,40,102);bottom(g,'Alternating intensity bands arise from phase differences between coherent paths.');break}
case 'quantum':{let b=param(sim,'barrier'),wn=param(sim,'width'),w=wn*100,kap=Math.sqrt(b),T=Math.exp(-2*kap*wn);const bx=460,by=160;rect(g,bx,by,w,225,'#f9cbb6',6);line(g,55,368,915,368,'#95abc5',2);let pts=[];for(let px=55;px<=900;px+=3){let env=px<bx?1:px<=bx+w?Math.exp(-kap*(px-bx)/100):Math.sqrt(T);pts.push([px,270-env*64*Math.sin(px*.043-t*4)])}path(g,pts,blue,3);text(g,'Finite potential barrier',bx+w/2,147,14,'#ac5e49','800','center');text(g,'Incoming',220,398,15,blue,'800','center');text(g,'Transmitted amplitude',770,398,14,blue,'800','center');text(g,'w = '+wn+' nm',bx+w/2,398,14,'#ac5e49','800','center');pill(g,`Barrier height ×${b}`,42,103);pill(g,`Chance of tunnelling through ≈ ${T<0.001?T.toExponential(1):T.toFixed(3)}`,322,103,'#e8faf4');bottom(g,'Wave amplitude diminishes in a forbidden region; a wider or higher barrier lets much less through.');break}
case 'relativity':{let beta=param(sim,'beta'),gamma=1/Math.sqrt(1-beta*beta);line(g,220,390,720,390,'#5679a6',3);line(g,220,390,220,140,'#5679a6',3);text(g,'space x →',730,389,15,ink,'800');text(g,'ct ↑',192,129,15,ink,'800');line(g,220,390,490,130,'#d9a24f',3,[6,5]);line(g,220,390,220+beta*250,140,blue,5);text(g,'light',506,137,14,'#b87e33','800');text(g,'moving clock',220+beta*250+20,146,14,blue,'800');rect(g,600,180,40,185,'#dfe8fa',7);rect(g,600,365-Math.min(165,gamma*50),40,Math.min(165,gamma*50),'#8a79e3',7);text(g,'γ',620,160,18,purple,'850','center');pill(g,`β = v/c = ${beta.toFixed(2)}`,42,102);pill(g,`γ = ${gamma.toFixed(2)}`,310,102,'#e8faf4');bottom(g,'Light-like directions bound the diagram; gamma rises as speed approaches the speed of light.');break}
case 'chaos':{let r=param(sim,'r'),d=param(sim,'delta'),x1=.2134,x2=x1+d,ys1=[],ys2=[];for(let i=0;i<42;i++){x1=r*x1*(1-x1);x2=r*x2*(1-x2);ys1.push(x1);ys2.push(x2)}graph(g,92,145,760,238,ys1,blue,0,1);graph(g,92,145,760,238,ys2,orange,0,1);pill(g,`r = ${r.toFixed(2)}`,42,103);pill(g,`Initial separation = ${d.toFixed(4)}`,270,103,'#e8faf4');text(g,'Blue and orange: nearby starting states',100,407,14,ink,'750');bottom(g,'Sensitivity depends on the parameter regime; not every logistic-map setting is chaotic.');break}
case 'phase':{let T=param(sim,'temp'),field=param(sim,'field');for(let row=0;row<9;row++)for(let col=0;col<17;col++){let xx=120+col*42,yy=148+row*30;let rnd=Math.sin(row*27.11+col*41.73+t*T*1.7),aligned=field/(field+T*2.1);let up=rnd<aligned*2-1;arrow(g,xx,yy+8,xx+(up?0:Math.sin(rnd*8)*8),yy+(up?-8:8),up?blue:orange,2.5)}pill(g,`Temperature (relative) ${T.toFixed(1)}`,42,103);pill(g,`Aligning field ${field.toFixed(1)}`,365,103,'#e8faf3');bottom(g,'A cartoon of collective alignment: actual critical behavior requires well-defined models and analysis.');break}
case 'diffusion':{let rate=param(sim,'diff'),count=param(sim,'count');rect(g,75,143,810,252,'#fff',12);line(g,480,143,480,395,'#b3c5e1',2,[5,5]);for(let i=0;i<count;i++){let a=i*7.491,spread=Math.min(380,t*rate*13),xx=255+Math.sin(a)*80+Math.sin(t*.8+a)*spread,yy=268+Math.cos(a*2+t*rate*.28)*100;circ(g,Math.max(92,Math.min(862,xx)),yy,5.5,i%3===0?orange:blue)}pill(g,`Diffusion rate ×${rate}`,42,102);pill(g,`Particles ${count}`,322,102,'#e8faf5');bottom(g,'Random motion spreads an initially concentrated collection across more of the available space.');break}
default:bottom(g,'Change the variables to study an idealized physical system.');
}}
function drawReadingCanvas(){let c=$('#readingCanvas');if(c){try{drawScene(c,getLesson().sim,1.2)}catch(e){console.error('Reading diagram',e)}}}
function mountSim(){cancelAnimationFrame(raf);const c=$('#simCanvas');if(!c)return;const sim=state.view==='lab'?state.labSim:(state.view==='class'||(state.view==='book'&&state.bookTab==='animate'))?getLesson().sim:null;if(!sim)return;
 const weekly=$('#weeklyCanvas');if(weekly){const s=weekSpec();if(state.weekSceneKey!==s.id){state.weekSceneKey=s.id;state.weekCase=0;if(!packOwnsSliders()){state.params={};if(s.first)state.params[s.first[0]]=s.a;const input=s.first?document.querySelector(`[data-param="${s.first[0]}"]`):null;if(input){input.value=s.a;const o=input.closest('label')?.querySelector('output');if(o)o.textContent=s.a+s.first[6]}}}}
 else state.weekSceneKey=null;
 let start=performance.now();lastFrame=start;let io=null;const vis=new Map();if(mountSim.io)mountSim.io.disconnect();try{io=mountSim.io=new IntersectionObserver(es=>{for(const e of es)vis.set(e.target,e.isIntersecting)});io.observe(c);if(weekly)io.observe(weekly)}catch(e){}const onScreen=()=>{if(!vis.size)return true;for(const v of vis.values())if(v)return true;return false};let drawn=false;function frame(now){if(!document.contains(c)){if(io)io.disconnect();return;}if(drawn&&(!onScreen()||document.hidden)){lastFrame=now;raf=requestAnimationFrame(frame);return}drawn=true;let dt=Math.max(0,Math.min(.05,(now-lastFrame)/1000));/* a first frame can be stamped before the page asked for it */lastFrame=now;if(state.playing&&!LOOK.still())state.time+=dt*(state.simRate||1);try{drawScene(c,sim,state.time);if(window.PU&&PU.simFrame)PU.simFrame(sim,state.time);if(!packOwnsSliders())paintAnimationTeachingOverlay(c,sim,state.step);if(weekly)drawWeeklyStoryboard(weekly,sim,state.time)}catch(e){console.error('Model error',e);cancelAnimationFrame(raf);return;}let r=$('#simReadout');if(r){let extra='';try{extra=window.PU&&PU.simReadout?PU.simReadout(sim):''}catch(e){}let vals=(SIM_CONTROLS[sim]||[]).slice(0,2).map(row=>row[1]+': '+param(sim,row[0]));const txt=extra||vals.join(' · ');if(r.textContent!==txt)r.textContent=txt}raf=requestAnimationFrame(frame)}raf=requestAnimationFrame(frame)}
const $ = s => document.querySelector(s);
const $$ = s => Array.from(document.querySelectorAll(s));
const esc = x => String(x ?? '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
// SCHOOL_YEARS are the grades, with physics; SUBJECT_YEARS the other subjects' years ("chem-g9"). See src/app/core/subjects.js.
const YEAR_BY_ID=Object.fromEntries([...SCHOOL_YEARS,...SUBJECT_YEARS].map(x=>[x.id,x]));
const gradeId = id => (YEAR_BY_ID[id]||{}).grade||id;
const TOTAL_DAYS = 180;
const DAY_LABELS=['Explore & learn','Examples & solve','Animation lab','Investigate & apply','Review & reflect'];
const DAY_EMOJI=['📖','✏️','🎞️','🧪','🏅'];
const RESEARCH_DAYS=['Read & question','Methods & models','Research practice','Seminar & critique','Research log & review'];
const ALL_CHAPTERS=SCHOOL_YEARS.flatMap(y=>{let n=0;return y.units.flatMap(u=>u.weeks.map(t=>({year:y.id,yearName:y.name,week:++n,unit:u.title,title:t})))});
const TERMS=['Term 1','Term 2','Term 3','Term 4'];
const yearFor = (id) => YEAR_BY_ID[id]||SCHOOL_YEARS[6];
const yearIndex = id => SCHOOL_YEARS.findIndex(y=>y.id===gradeId(id));
const isYoung = id => yearIndex(id)<7;
const isResearch = id => gradeId(id).startsWith('phd');
// How many weeks the main path of a year has: 36, or fewer in a subject that needs fewer.
const yearWeeks = y => y.units.reduce((n,u)=>n+u.weeks.length,0);
// Units may have any number of weeks (Grade 9's new order); weeks above 100 are off the main path.
const unitAt = (y,w) => {let n=w;for(let i=0;i<y.units.length;i++){const L=y.units[i].weeks.length;if(n<=L)return [i,n-1];n-=L}const i=y.units.length-1;return [i,y.units[i].weeks.length-1]};
// Off the main path: lessons for higher classes (101 up), the lessons written for ICSE and IGCSE (201 up) and a path's own open weeks (301 up).
// Old lessons that newer ones replaced are gone; a link to one, or a place saved on one, leads to the newer lesson.
const retiredWeek = (y,w) => (y.retired||[]).find(e=>e.week===w)||null;
const newerWeek = (y,w) => {const r=retiredWeek(y,w),c=r&&r.to[0],s=c&&((y.slots||[]).find(x=>x.code===c)||(y.more||[]).find(x=>x.code===c));return s?s.week:w};
const extraWeek = (y,w) => (y.extras||[]).find(e=>e.week===w)||(y.more||[]).find(e=>e.week===w)||(w>300&&w<337&&y.more?{week:w,title:'Open week',unit:'Open weeks'}:null);
const getWeek = (y,w) => {const x=extraWeek(y,w),old=x?null:retiredWeek(y,w);if(old)return {...getWeek(y,newerWeek(y,w)),number:w,unit:'Older lessons · '+old.unit,weekTitle:old.title};if(x)return {number:w,unit:w>300?x.unit:(w>200?'Optional lessons · ':'For higher classes · ')+x.unit,weekTitle:x.title,unitNumber:0,yearId:y.id,extra:true,sim:WEEK_SIM[y.id+':'+w]||smartSim(x.unit,x.title,'motion')};const [i,j]=unitAt(y,w),u=y.units[i];return {number:w,unit: u.title,weekTitle:u.weeks[j],unitNumber:i+1,yearId:y.id,sim:WEEK_SIM[y.id+':'+w]||smartSim(u.title,u.weeks[j],u.sim)}};




const MONTHS=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
let storage=STORED;
const today=new Date();
function dateISO(d){const z=new Date(d);return `${z.getFullYear()}-${String(z.getMonth()+1).padStart(2,'0')}-${String(z.getDate()).padStart(2,'0')}`}
function monday(d){let x=new Date(d.getFullYear(),d.getMonth(),d.getDate()),weekday=(x.getDay()+6)%7;x.setDate(x.getDate()-weekday);return x}
const state={atlasSearch:'',year:YEAR_BY_ID[storage.year]?storage.year:'g9',week:(storage.week>100&&storage.week<337)?storage.week:Math.min(36,Math.max(1,storage.week||1)),day:Math.min(5,Math.max(1,storage.day||1)),view:'home',bookTab:'read',terms:0,selectedLab:'motion',time:0,params:{},playing:true,step:0,tab:'animate',labSim:'motion',start:storage.start||dateISO(monday(today)),done:storage.done||{},notes:storage.notes||{},ratings:storage.ratings||{},attendance:storage.attendance||{},places:(storage.places&&typeof storage.places==='object')?storage.places:{},coachStage:0,audioRate:1,search:''};
if(state.week<=36)state.week=Math.min(state.week,yearWeeks(yearFor(state.year)));
if(retiredWeek(yearFor(state.year),state.week)){state.week=newerWeek(yearFor(state.year),state.week);state.day=1}
let raf=0,lastFrame=0,voiceActive=false,voiceParts=[],voiceIndex=0,currentUtterance=null;
// Where the learner is in each year of each subject, so that coming back to one opens it where they left it.
function notePlace(){state.places[state.year]={week:state.week,day:state.day}}
function persist(){notePlace();try{localStorage.setItem(dataKey(),JSON.stringify({schemaVersion:3,g9Order:(window.PU&&PU.g9Order)||3,year:state.year,week:state.week,day:state.day,start:state.start,done:state.done,notes:state.notes,ratings:state.ratings,attendance:state.attendance,places:state.places,skip:XS.skip,quiz:XS.quiz,lab:XS.lab,path:window.PU&&PU.savedPath?PU.savedPath():STORED.path,subjectsOff:window.PU&&PU.savedOff?PU.savedOff():STORED.subjectsOff}))}catch(e){$('#pageMessage')?.replaceChildren(document.createTextNode('Browser storage is full; export your progress from Settings.'))}}
function currentYear(){return yearFor(state.year)}
function currentWeek(){return getWeek(currentYear(),state.week)}
function getLesson(){return {sim:currentWeek().sim}}
function key(w=state.week,d=state.day,y=state.year){return `${y}:${w}:${d}`}
// A week's place on the learner's path (1 to 36, 0 when it is off it) and the week at a place: see src/app/core/yearplan.js.
function pathPos(w=state.week,y=state.year){return window.PU&&PU.path?PU.path.pos(y,Number(w)):w<=36?Number(w):0}
function pathAt(n,y=state.year){return window.PU&&PU.path?PU.path.at(y,n):n}
function pathCount(y=state.year){return window.PU&&PU.path?PU.path.count(y):{done:countDone(y),total:180}}
function countDone(year=state.year){return Object.entries(state.done).filter(([k,v])=>k.startsWith(year+':')&&v).length}
function weekDone(year,w){return [1,2,3,4,5].filter(d=>state.done[key(w,d,year)]).length}
function dateSequence(){const sk=skipSet();let d=new Date(state.start+'T12:00:00');if(isNaN(d)){d=monday(new Date())};let dates=[];for(let i=0;i<180;i++){while(d.getDay()===0||d.getDay()===6||sk.has(isoDay(d)))d.setDate(d.getDate()+1);dates.push(new Date(d));d.setDate(d.getDate()+1)}return dates}
function prettyDate(d){if(!d||isNaN(d))return '';return `${d.getDate()} ${MONTHS[d.getMonth()]} ${d.getFullYear()}`}
function todaySlot(){const dates=dateSequence(),t=dateISO(new Date());let n=dates.findIndex(d=>dateISO(d)>=t);return n===-1?180:n+1}
function currentDate(){return dateSequence()[(pathPos()-1)*5+state.day-1]}
function setYear(id,quiet){if(!YEAR_BY_ID[id])return;stopVoice();notePlace();const to=id!==state.year&&state.places[id];state.year=id;state.week=to&&(to.week>100?extraWeek(yearFor(id),to.week):to.week>=1&&to.week<=yearWeeks(yearFor(id)))?to.week:1;state.day=to&&to.day>=1&&to.day<=5?to.day:1;state.bookTab='read';state.step=0;state.params={};persist();if(!quiet)draw()}
function jump(w,d=1,view='class'){stopVoice();w=newerWeek(currentYear(),Number(w));state.week=extraWeek(currentYear(),Number(w))?Number(w):Math.max(1,Math.min(yearWeeks(currentYear()),Number(w)));state.day=Math.max(1,Math.min(5,Number(d)));state.view=view;state.bookTab='read';state.coachStage=0;state.params={};state.time=0;state.playing=true;persist();draw();window.scrollTo({top:0,behavior:'instant'})}
function navigate(view){stopVoice();if(state.view!==view)LOOK.enter();state.view=view;draw();window.scrollTo({top:0,behavior:'instant'})}
function escLines(s){return esc(s).replace(/\n/g,'<br>')}
function scoreWords(text,words){let t=text.toLowerCase();return words.reduce((a,w)=>a+(t.includes(w)?1:0),0)}
function sourceBand(id){const j=yearIndex(id);return j<2?'nursery':j<4?'primary':j<7?'elementary':j<10?'middle':j<12?'secondary':j<14?'senior':j<17?'university':'research'}
function companion(y,w){let g=sourceBand(y.id),c=getWeek(y,w),words=(c.weekTitle+' '+c.unit).toLowerCase().split(/[^a-z]+/).filter(x=>x.length>3);let ranked=LESSONS.map(l=>{let n=0;if(l.level===g)n+=4;if(l.sim===c.sim)n+=7;n+=scoreWords(l.title+' '+l.domain+' '+l.mechanism,words);return {l,n}});ranked.sort((a,b)=>b.n-a.n);return ranked[0].l}
function termOf(w){return Math.floor((w-1)/9)+1}
function termName(w){const n=pathPos(w),L=window.PU&&PU.path?PU.path.length(state.year):36;return n?L===36?`TERM ${termOf(n)} · WEEK ${n} / 36`:L>1?`WEEK ${n} / ${L}`:'TRIAL LESSON':w>100&&w<200?'FOR HIGHER CLASSES':'OPTIONAL LESSON'}
function sessionTitle(w=state.week,d=state.day){const c=getWeek(currentYear(),w);return `${c.weekTitle} — ${isResearch(state.year)?RESEARCH_DAYS[d-1]:DAY_LABELS[d-1]}`}
function introQuestion(c,lesson,day){if(day===1)return `Before we study “${c.weekTitle}”, what do you think we might observe or measure? How might your explanation be tested?`;
 if(day===2)return `Can you identify the quantities, assumptions and units needed to work through “${c.weekTitle}”? Predict what a change in one value would do.`;
 if(day===3)return `In the model for “${c.weekTitle}”, which slider should you change first, and what result do you predict?`;
 if(day===4)return `How would you design a fair test of an idea connected with “${c.weekTitle}” while changing only one variable?`;
 return `Which idea from “${c.weekTitle}” can you explain without notes? What evidence would convince a sceptical classmate?`}
function actionFor(day,young,advanced){const youngs=[
 'Look at a real object, point out one pattern, and tell an adult what you think will happen next.',
 'Explain the example using your own words, drawings or counting. Ask an adult to read the numbers if needed.',
 'Try the animation with an adult. Move one control; tell your prediction before you move it.',
 'Make a safe paper model or draw two situations. Keep one thing the same and change just one thing.',
 'Teach the idea to a teddy bear or a family member. Name one thing you still wonder about.'];
 const others=[
 'Read the core concept. Make a labelled diagram, identify assumptions, and write two predictions.',
 'Work through the example without looking at the final calculation. Check units, assumptions and limiting cases.',
 'Use the interactive model. Record at least three settings and compare observations with predictions.',
 'Design a fair investigation or mathematical derivation; record methods, controls and sources of uncertainty.',
 'Submit a short explanation, attempt the challenge, and rate your confidence for the next revision cycle.'];
 const research=[
 'Read two relevant research sources. Write the precise question, disputed assumptions, and methodological limitations.',
 'Specify the model or method, derive its testable predictions, and formulate a falsifiable alternative.',
 'Conduct a reproducible pilot calculation or experiment with clear input, output and validation checks.',
 'Critique your result in a seminar-style note; consider counterevidence and the strongest competing explanation.',
 'Write a research log with deliverables, unresolved problems, risk and next-week decisions.'];
 return (advanced?research:stageBand()==="early"?youngs:others)[day-1]
}
function progressHeader(){let {done,total}=PU.headCount(),pct=done/(total||180)*100;$('#progressTop').textContent=`${done} / ${total||180} days · ${Math.round(pct)}%`;
 $('#yearSelect').innerHTML=SCHOOL_YEARS.map(y=>`<option value="${y.id}" ${y.id===gradeId(state.year)?'selected':''}>${esc(y.name)}</option>`).join('');
 $('#breadcrumb').textContent=`${PU.yearLabel()} / ${PU.crumb()}`;
 $$('.view').forEach(v=>{const active=v.id==='view-'+state.view;v.classList.toggle('active',active);if(!active)v.innerHTML='';});
 $$('#nav [data-nav]').forEach(b=>b.classList.toggle('active',PU.sectionOf(b.dataset.nav)===PU.sectionOf(state.view)));
}
/* The Today page and the course map are drawn by src/app/features/today.js and courseMap.js. */
function deepPack(c){return DEEP_LIBRARY[c.sim]||DEEP_LIBRARY.energy||{terms:[],examples:[],idea:'',mis:'',steps:[]}}
function specialFocus(c){const yk=(c.yearId||state.year)+':'+String(c.weekTitle||'').toLowerCase();if(TOPIC_FOCUS[yk])return {word:c.weekTitle,about:TOPIC_FOCUS[yk][0],task:TOPIC_FOCUS[yk][1],exact:true};const fields=[String(c.weekTitle||'').toLowerCase(),String(c.unit||'').toLowerCase()];const matches=Object.entries(TOPIC_FOCUS).filter(([k])=>!k.includes(':')).sort((a,b)=>b[0].length-a[0].length);for(const phrase of fields){for(const [word,value] of matches){if(phrase.includes(word))return {word,about:value[0],task:value[1],exact:word===String(c.weekTitle||'').toLowerCase()}}}return {word:c.weekTitle,about:'This chapter develops '+c.weekTitle+' by relating observable patterns to a physical explanation. The animated model is a nearby teaching analogy and may not represent every detail of this exact topic.',task:'Describe the observable feature and identify the assumptions that link this chapter to the model.'}}
function stageBand(){let i=yearIndex(state.year);return i<=1?'early':i<=6?'primary':i<=9?'middle':i<=13?'secondary':i<=16?'undergrad':i<=18?'masters':'research'}
function stagePlan(c){const b=stageBand();const messages={
 early:{label:'Explore with an adult',method:'Point, talk, draw and play with safe household objects. A correct observation in your own words is more important than a formula.',success:'I can point to an example, name one change and tell an adult what I saw.'},
 primary:{label:'Notice, compare and explain',method:'Read one short section, sketch a labelled example, compare two situations and say what caused the difference.',success:'I can use new words, describe a fair comparison and explain one cause and effect.'},
 middle:{label:'Measure and build evidence',method:'Define a variable and unit, measure or compare at least three outcomes, draw a graph or annotated sketch, then explain a trend.',success:'I can plan a fair investigation, show a data table and defend a conclusion using evidence.'},
 secondary:{label:'Model, calculate and test',method:'Define the physical system, draw a diagram, choose a suitable relationship, solve with units and check limiting cases or data.',success:'I can calculate a result, show units, explain the assumption and identify uncertainty.'},
 undergrad:{label:'Derive and validate',method:'State boundary conditions, derive or justify governing relations, compare analytical predictions with simulation and comment on model error.',success:'I can demonstrate a derivation, dimensional check and an independent validation approach.'},
 masters:{label:'Evaluate and extend',method:'Connect the model to broader theory, distinguish approximations, check numerical stability and compare with a credible external reference.',success:'I can defend the model selection, quantify uncertainty and articulate a valid extension.'},
 research:{label:'Critique and investigate',method:'Specify the research question, review primary literature, describe a reproducible protocol and test assumptions with independent evidence.',success:'I can produce a research log with a testable claim, provenance, limitations, validation and next action.'}}
 return messages[b]||messages.middle
}
function vocabHtml(c){return `<div class="study-glossary">${deepPack(c).terms.map(([t,d])=>`<div class="study-term"><b>${esc(t)}</b><span>${esc(d)}</span></div>`).join('')}</div>`}
function chapterExamples(c){if(stageBand()==='early'&&EARLY_EXAMPLES[c.sim])return EARLY_EXAMPLES[c.sim];const title=String(c.weekTitle||'').toLowerCase();for(const k of Object.keys(TOPIC_EXAMPLE_BANK).sort((a,b)=>b.length-a.length)){if(title.includes(k))return [...TOPIC_EXAMPLE_BANK[k],...(EXTRA_EXAMPLES[c.sim]||[])].slice(0,5)}return EXTRA_EXAMPLES[c.sim]||[]}
function tutorPrompt(c,l){return state.day===5?`Explain “${c.weekTitle}” to a student one stage below you. What is the mechanism, and what evidence supports it?`:`${introQuestion(c,l,state.day)} ${state.day===2?l.challenge:''}`}
function stopVoice(){voiceActive=false;voiceIndex=0;if('speechSynthesis'in window)window.speechSynthesis.cancel()}
function speakParts(parts){if(!('speechSynthesis'in window)){alert('Browser speech is unavailable here. Chrome or Edge typically supports read-aloud voices.');return}stopVoice();voiceParts=parts.filter(Boolean).map(String);voiceActive=true;function next(){if(!voiceActive||voiceIndex>=voiceParts.length){voiceActive=false;return}const u=new SpeechSynthesisUtterance(voiceParts[voiceIndex]);u.lang='en-IN';u.rate=state.audioRate;u.onend=()=>{if(!voiceActive)return;voiceIndex++;next()};u.onerror=()=>{voiceActive=false};currentUtterance=u;window.speechSynthesis.speak(u)}next()}
function lessonAudio(c,l){const d=deepPack(c),f=specialFocus(c),g=stagePlan(c),ex=SCIENCE_GUIDE[c.sim]||SCIENCE_GUIDE.energy;
 const base=[`Today's lesson is ${c.weekTitle}, part of ${c.unit}. Start with your own prediction: ${introQuestion(c,l,state.day)}`,
 `The main idea is this. ${d.idea}. The specific focus is ${f.about}`,
 ...d.steps.map((v,i)=>`Explanation step ${i+1}. ${v}`),
 `A real world example. ${d.examples[0]}`,
 ...chapterExamples(c).map((v,i)=>`Further example ${i+1}. ${v}`),
 `A worked physics example. ${d.examples[1]}. A useful model is ${ex.math}`,
 `Learning vocabulary. ${d.terms.map(v=>v[0]+': '+v[1]).join('. ')}`,
 `Avoid these common misconceptions. ${d.mis.join(' ')}`,
 `Suggested experiment. ${d.test}`,
 `For this level, your goal is ${g.success}. Here is your focus question. ${f.task}`];
 if(['undergrad','masters','research'].includes(stageBand()))base.push(`Advanced interpretation. ${d.advanced}`);
 return base}

function simLessonContext(sim){if(state.view==='lab')return {sim,weekTitle:SIM_NAMES[sim],unit:SIM_NAMES[sim]};return currentWeek()}
function animatedStory(sim){const c=simLessonContext(sim),d=deepPack(c),f=state.view==='lab'?{about:d.idea,task:'Which control alters the result? Predict before testing.'}:specialFocus(c),x=chapterExamples(c);return [
 `DEFINITION: ${f.about} Foundation: ${d.idea} Notice what scientific quantity or process the moving model represents.`,
 `STARTING CONDITIONS: ${d.steps[0]} Look carefully at the labels, colours, arrows and starting values. What is already moving?`,
 `MECHANISM: ${d.steps[1]} ${d.steps[2]} An arrow shows an interaction or direction; it is not necessarily a stream of particles.`,
 `EXPERIMENT: Change one adjustable variable using the controls. ${f.task} Watch the picture and numerical readouts change together.`,
 `COMPARE: ${x[0]||d.examples[0]} Then compare: ${x[1]||d.examples[1]} What underlying physics stays the same?`,
 `EXPLAIN: ${d.steps[3]} The model is idealised. State a prediction, describe evidence, and name one real-world limitation.`
]}
function packOwnsSliders(){try{return (state.view==='class'||state.view==='book')&&!!(window.PU&&window.PU.currentPack&&window.PU.currentPack())}catch(e){return false}}
function applyAnimationScenePreset(sim,scene){if(packOwnsSliders())return;const rows=SIM_CONTROLS[sim]||[];if(scene!==3&&scene!==4)return;const row=rows[0];if(!row)return;const [id,label,min,max,defaultValue,step]=row;const val=scene===3?min+(max-min)*.28:min+(max-min)*.75;const snapped=Math.max(min,Math.min(max,Math.round(val/step)*step));state.params[id]=Number(snapped.toFixed(4));document.querySelectorAll(`[data-param="${id}"]`).forEach(inp=>{inp.value=snapped;const out=inp.closest('label')?.querySelector('output');if(out)out.textContent=snapped+(row[6]||'')})}
function paintAnimationTeachingOverlay(canvas,sim,scene){if(canvas.height>canvas.width)return;/* the phone layout has no room for the scene label */const ctx=canvas.getContext('2d');if(!ctx)return;ctx.save();ctx.setTransform(canvas.width/960,0,0,canvas.height/480,0,0);const labels=['WHAT IS IT?','OBSERVE','FOLLOW THE CAUSE','CHANGE ONE INPUT','COMPARE TWO CASES','EXPLAIN IT'];const x=440,w=224;ctx.fillStyle='rgba(19,35,65,.91)';ctx.beginPath();ctx.roundRect(x,24,w,36,11);ctx.fill();ctx.fillStyle='#ffffff';ctx.font='700 14px system-ui';ctx.textAlign='left';ctx.fillText(labels[scene]||labels[0],x+12,47);ctx.font='12px system-ui';ctx.fillStyle='#cae4ff';ctx.textAlign='right';ctx.fillText(`Scene ${scene+1} / 6`,x+w-12,47);ctx.textAlign='left';ctx.fillStyle='#ffd06c';ctx.fillRect(x+6,63,Math.max(20,(w-12)*(scene+1)/6),3);ctx.restore()}
function animationSceneHtml(sim){const scenes=animatedStory(sim);return `<div class="teaching-story"><div class="row" style="flex-wrap:wrap;gap:6px">${ANIMATION_SCENE_TITLES.map((v,i)=>`<button class="scene-pill ${state.step===i?'selected':''}" data-scene="${i}" aria-pressed="${state.step===i}">${esc(v)}</button>`).join('')}</div><div class="callout green"><strong id="sceneNarrativeTitle">${esc(ANIMATION_SCENE_TITLES[state.step]||ANIMATION_SCENE_TITLES[0])}</strong><p id="animationNarrative">${esc(scenes[state.step])}</p></div><p class="muted small">Guided sequence: understand the definition → locate the physical elements → track the mechanism → change one control → compare examples → explain it back. The animation shows a simplified model, not every detail of the chapter.</p></div>`}

// TOPIC-SPECIFIC WEEKLY ANIMATIC.  Each year/week has its own narrated six-stage
// storyboard, scenario markers and starting parameters; it uses the original
// 24 science engines as an explicitly labelled underlying physics model.


const weeklyPreviewCanvas=document.createElement('canvas');weeklyPreviewCanvas.width=960;weeklyPreviewCanvas.height=480;
function weekSpec(){const c=currentWeek(),rows=SIM_CONTROLS[c.sim]||[],first=rows[0],f=specialFocus(c),d=deepPack(c),ex=chapterExamples(c);const slot=(state.week-1)%4;
 let a=null,b=null;
 if(first){const [id,lab,lo,hi,initial,step,unit]=first;let k=(state.week*7+yearIndex(state.year)*3)%5;
  const snap=v=>Number(Math.max(lo,Math.min(hi,lo+Math.round((v-lo)/step)*step)).toFixed(4));
  a=snap(lo+(hi-lo)*(.17+.025*k));b=snap(lo+(hi-lo)*(.7+.025*k));if(a===b)b=snap(hi);
 }
 return {c,f,d,ex,slot,first,a,b,id:state.year+':'+state.week,visual:WEEK_VISUAL[state.year+':'+state.week]||'sim:'+c.sim,accent:WEEK_COLOR[c.sim]||'#586bc2'};
}
function weeklyText(spec,scene){const sc=stageCaption(spec,scene);if(sc)return sc;const {c,f,d,ex,first,a,b}=spec;const quantity=first?first[1]:'the physical variable';const units=first?first[6]:'';
 return [
 `This week's question is: ${c.weekTitle}. ${f.about} Look for the exact physical objects, quantities and cause-and-effect relationships in the picture.`,
 `Identify the parts of the model. ${d.steps[0]} Think about which features matter for ${c.weekTitle} and which are deliberately simplified.`,
 `Now follow the process: ${d.steps[1]} ${d.steps[2]} Explain why the observed change occurs, not just what moves.`,
 `Let's test ${quantity}. Compare setting A (${a??'baseline'}${units}) with setting B (${b??'alternative'}${units}). Predict which visible feature or reading will change before selecting the second case.`,
 `Compare the two cases in the illustrated model. ${ex[0]||d.examples[0]} A model's response may involve other quantities too; distinguish a controlled input from an observed result.`,
 `Explain the evidence for ${c.weekTitle}. ${f.task} ${d.steps[3]} Name one idealisation or limitation before applying the idea to a real situation.`
 ][scene]||'';
}
function weeklyStoryboardMarkup(sim){if(state.view!=='class'&&state.view!=='book')return '';
 const s=weekSpec(),c=s.c;const txt=weeklyText(s,state.step);
 return `<section class="weekly-animation" aria-label="Week ${state.week} topic-specific animation for ${esc(c.weekTitle)}">
 <div class="weekly-heading"><div><span class="pill mint">🎞 WEEK ${state.week} · SPECIFIC CHAPTER STORYBOARD</span><h3 style="margin-top:10px">${esc(c.weekTitle)}</h3><p class="muted small">Six illustrated scenes built around this week's concept · ${esc(c.unit)}</p></div><span class="pill">${esc(currentYear().name)}</span></div>
 <canvas id="weeklyCanvas" class="weekly-canvas" width="960" height="460" role="img" aria-label="Animated six-scene instructional diagram of ${esc(c.weekTitle)}"></canvas>
 <div class="weekly-scene-buttons"><div class="row"><button class="btn sm outline" data-step="prev" ${state.step===0?'disabled':''} >← Previous scene</button><button class="btn sm secondary" data-step="next" ${state.step===5?'disabled':''} >Next scene →</button><button class="btn sm outline" data-speak="step" aria-label="Listen to this scene">🔊 Listen</button></div><div class="row"><button class="btn sm outline" data-animation="toggle">${state.playing?'⏸ Pause':'▶ Play'}</button><button class="btn sm outline" data-animation="restart">↻ Replay</button></div></div>
 ${packOwnsSliders()?'':` <div class="weekly-control-bar"><span class="small muted"><strong>Compare the model:</strong> ${esc(s.first?s.first[1]:'starting conditions')}</span><div class="row"><button type="button" class="btn sm ${state.weekCase===1?'outline':'secondary'}" data-weekcase="0" aria-pressed="${state.weekCase!==1}">A · ${s.a??'Baseline'}</button><button type="button" class="btn sm ${state.weekCase===1?'secondary':'outline'}" data-weekcase="1" aria-pressed="${state.weekCase===1}">B · ${s.b??'Variation'}</button></div></div>`}
 ${labBenchHtml(s)}
 <div class="week-scene-head"><strong>SCENE ${state.step+1} / 6 · ${esc(stageLabels()[state.step])}</strong><span class="small muted" id="weeklySceneReadout">${esc(c.weekTitle)}</span></div>
 <p id="weeklySceneText" class="weekly-story-text">${esc(txt)}</p>
 <p class="small muted">This is a topic-specific animated teaching diagram assembled from the week's chapter and an underlying idealised model; it is not an independent high-fidelity experiment. The shared adjustable physics model remains available below.</p>
 </section>`;
}
function weeklySetCase(n){state.weekCase=n===1?1:0;const s=weekSpec();if(s.first&&!packOwnsSliders()){state.params[s.first[0]]=state.weekCase?s.b:s.a;const input=document.querySelector(`[data-param="${s.first[0]}"]`);if(input){input.value=state.params[s.first[0]];const o=input.closest('label')?.querySelector('output');if(o)o.textContent=state.params[s.first[0]]+s.first[6]}}state.time=0;
 document.querySelectorAll('[data-weekcase]').forEach(b=>{const selected=Number(b.dataset.weekcase)===state.weekCase;b.classList.toggle('secondary',selected);b.classList.toggle('outline',!selected);b.setAttribute('aria-pressed',String(selected))});
}
function weekRounded(g,x,y,w,h,r,color){g.fillStyle=color;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}
function weekText(g,msg,x,y,maxWidth=400,font='600 19px system-ui',color='#233350',lineHeight=26,maxLines=3){
 g.font=font;g.fillStyle=color;const words=String(msg||'').replace(/\s+/g,' ').split(' ');let line='',yy=y,n=0;
 for(const word of words){const next=line?line+' '+word:word;if(g.measureText(next).width>maxWidth && line){g.fillText(line,x,yy);yy+=lineHeight;n++;if(n>=maxLines){return yy}line=word}else line=next}
 if(line&&n<maxLines){g.fillText(line,x,yy);yy+=lineHeight}return yy;
}
function weekArrow(g,x,y,dx,dy,color){const z=dx||1,n=Math.hypot(dx,dy)||1;const tx=x+dx,ty=y+dy,ang=Math.atan2(dy,dx);g.strokeStyle=color;g.lineWidth=4;g.beginPath();g.moveTo(x,y);g.lineTo(tx,ty);g.stroke();g.fillStyle=color;g.beginPath();g.moveTo(tx,ty);g.lineTo(tx-11*Math.cos(ang-.5),ty-11*Math.sin(ang-.5));g.lineTo(tx-11*Math.cos(ang+.5),ty-11*Math.sin(ang+.5));g.closePath();g.fill()}
