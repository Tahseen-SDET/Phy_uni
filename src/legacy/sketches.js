/* The weekly storyboard's topic drawings: about 110 KB that only the template pages use (a year without week packs, and
 * the Animation Lab). On the hosted site this is its own file, fetched with the template tables (core/content.js,
 * ensureTemplates), so it doesn't count towards start-up. In the single file it is part of the older code.
 * Readable, topic-aware diagrams for the weekly animatic. The changing diagram
 * is intentionally qualitative; the original physics model beneath provides
 * adjustable quantitative controls where appropriate. */
function weeklyTopicSketch(g,s,t){
 const topic=s.c.weekTitle.toLowerCase(),unit=s.c.unit.toLowerCase(),sim=s.c.sim,slot=s.slot;
 const accent=s.accent,controlled=s.first?Number(param(sim,s.first[0])):1,normalized=s.first?(controlled-s.first[2])/Math.max(.0001,s.first[3]-s.first[2]):.5,drive=.65+Math.max(0,Math.min(1,normalized))*.9,phase=t*1.15*drive,wiggle=Math.sin(phase)*10;
 const scene=state.step;
 const placed=[[56,135,215,24],[392,128,160,96]];
 const drawLabel=(txt,x,y,color='#354969')=>{g.font='650 13px system-ui';const tw=g.measureText(txt).width+4,w=Math.min(210,tw),h=tw>210?36:18;x=Math.max(42,Math.min(x,548-w));
  const clash=yy=>placed.some(([px,py,pw,ph])=>x<px+pw&&x+w>px&&yy-13<py+ph&&yy-13+h>py);let yy=Math.max(180,Math.min(y,358-(h-18)));
  if(clash(yy)){for(const d of [20,-20,40,-40,60,-60,80,-80]){const c=yy+d;if(c>=180&&c<=358-(h-18)&&!clash(c)){yy=c;break}}}
  placed.push([x,yy-13,w,h]);weekText(g,txt,x,yy,210,'650 13px system-ui',color,18,2)};
 const dot=(x,y,r,col)=>{g.fillStyle=col;g.beginPath();g.arc(x,y,r,0,7);g.fill()};
 const L=(x1,y1,x2,y2,col='#7891b5',w=3)=>{g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke()};
 const rnd=(x,y,w,h,r,c)=>weekRounded(g,x,y,w,h,r,c);
 g.save();g.beginPath();g.rect(39,125,512,238);g.clip();
 const V=s.visual||'sim:'+sim;
 const axes=V==='axes-graph';
 const forces=V==='cart';
 const optics=V.startsWith('optics');
 const circuit=V==='circuit-loop';
 const magnet=V==='bar-magnet';
 const oscillation=V==='wave';
 const grav=V==='orbit';
 const fluids=V==='fluid-block';
 const thermal=V==='hot-cold-boxes';
 const mechanics=false;
 const particle=V==='particle-cloud';
 const model=V==='noisy-curve';
 // Never substitute a graph for a ray diagram: choose by the actual week's wording.
 if(axes){
  L(96,325,96,156,'#3b527a',3);L(96,325,486,325,'#3b527a',3);
  for(let i=1;i<5;i++){L(96+i*75,164,96+i*75,324,'#e2eaf6',1);L(96,325-i*35,486,325-i*35,'#e2eaf6',1)}
  drawLabel('Quantity',67,148);drawLabel('Time →',420,346);
  g.strokeStyle=accent;g.lineWidth=5;g.beginPath();
  for(let i=0;i<=72;i++){let x=110+i*5.1;let y=slot===0?315-i*(1.0+drive*.28):slot===1?313-(i*i)*(.017+drive*.004):slot===2?314-Math.min(155,i*(2.3+drive*.55)):298-Math.sin(i*.09)*45-i*.8;
   if(i===0)g.moveTo(x,y);else g.lineTo(x,y)}g.stroke();
  const px=110+(((t*20)%71)*5.1),u=(px-110)/5.1,py=slot===0?315-u*(1.0+drive*.28):slot===1?313-(u*u)*(.017+drive*.004):slot===2?314-Math.min(155,u*(2.3+drive*.55)):298-Math.sin(u*.09)*45-u*.8;
  dot(px,py,9,accent);drawLabel('Read the axes and slope',120,365);
 }else if(optics){
  const reflect=V==='optics-mirror',lens=V==='optics-lens',shadow=V==='optics-shadow';
  if(reflect){L(289,166,289,320,'#687fa5',6);for(let i=0;i<5;i++)L(290,170+i*30,303,182+i*30,'#b3c4e1',2);L(288,158,288,335,'#d1dbee',2);weekArrow(g,104,288,180,-74,'#e4a32a');weekArrow(g,289,214,169,74,accent);L(289,153,289,323,'#97adc9',1);drawLabel('Mirror',307,182);drawLabel('Incident ray',96,292);drawLabel('Reflected ray',349,317)}
  else if(lens){L(287,164,287,320,'#5da4c5',9);for(let i=-1;i<=1;i++){const y=225+i*30;weekArrow(g,100,y,186,0,'#e7a62e');weekArrow(g,290,y,193,(y-225)*-.8,accent)}dot(394,225,7,'#e7a62e');drawLabel('Lens',309,172);drawLabel('Focus rays',344,315)}
  else if(shadow){dot(113,220,25,'#ffc368');rnd(244,173,40,103,9,'#5667a4');rnd(448,146,12,170,5,'#87a5c5');L(126,207,245,174,'#e8a83d',2);L(126,232,245,277,'#e8a83d',2);L(282,176,454,138,'#b8bed3',2);L(282,274,454,311,'#b8bed3',2);rnd(447,160,9,145,0,'#8298ba');drawLabel('Source',66,277);drawLabel('Blocks rays',211,302);drawLabel('Shadow',415,338)}
  else{dot(102,236,24,'#ffcb61');L(120,236,280,236,'#e4a63a',4);L(280,236,425,166,accent,4);L(280,236,428,288,accent,4);rnd(274,180,24,125,4,'#7ec0ce');drawLabel('Ray direction changes',309,332)}
 }else if(circuit||magnet){
  const m=magnet;
  if(m){rnd(170,205,107,67,7,'#dc6375');rnd(277,205,107,67,7,'#698fdb');drawLabel('N',213,245,'#ffffff');drawLabel('S',320,245,'#ffffff');for(let j=0;j<4;j++){g.strokeStyle=accent;g.lineWidth=2;g.beginPath();g.ellipse(275,238,159+j*19,62+j*7,0,0,7);g.stroke()}dot(395+wiggle,161,9,'#f2b458');drawLabel('Magnetic field',140,354)}
  else{g.strokeStyle=accent;g.lineWidth=5;g.beginPath();g.roundRect(153,168,260,150,17);g.stroke();rnd(141,212,27,70,4,'#ecc06b');rnd(422,211,11,64,3,'#ffffff');dot(414,241,22,'#f6c768');weekArrow(g,234+(t*15)%125,167,34,0,'#eda65f');drawLabel('Energy source',122,347);drawLabel('Closed path',336,347);}
 }else if(oscillation){
  const a=(slot===0?17:slot===1?28:slot===2?40:23)*drive;const cycles=slot===1?5:slot===2?9:7;
  L(90,236,499,236,'#bdd0df',2);g.beginPath();for(let i=0;i<=410;i+=3){let yy=236-Math.sin(i/410*Math.PI*2*cycles-phase*2)*a;if(i===0)g.moveTo(90,yy);else g.lineTo(90+i,yy)}g.strokeStyle=accent;g.lineWidth=4;g.stroke();dot(145,236-Math.sin(55/410*Math.PI*2*cycles-phase*2)*a,8,'#e59c5d');drawLabel('Oscillation / vibration',130,321);drawLabel('Time →',415,346);}
 else if(grav){
  g.strokeStyle='#b5c5df';g.lineWidth=3;g.beginPath();g.ellipse(292,237,174,66+slot*10,0,0,7);g.stroke();dot(284,236,26,'#ffc66c');const a=phase*.5*drive+slot;dot(284+Math.cos(a)*175,236+Math.sin(a)*(66+slot*10),15,accent);drawLabel('Gravity bends the path',141,350);
 }else if(fluids){
  rnd(101,236,371,91,10,'#b4e0ed');L(101,236,474,236,'#48a9cb',4);rnd(247,208+wiggle*.4+normalized*10,94,72,12,accent);weekArrow(g,273,293,0,-52,'#308ab0');weekArrow(g,319,186,0,50,'#e28e5f');drawLabel('Fluid pushes upward',130,358);
 }else if(thermal){
  rnd(106,178,135,145,13,'#ffceb5');rnd(337,178,135,145,13,'#bae0f5');for(let i=0;i<7;i++){dot(260+i*9+wiggle*.2,214+(i%3)*26,5,accent)}weekArrow(g,242,265,85,0,'#ef996e');drawLabel('Warmer',135,346);drawLabel('Cooler',368,346)
 }else if(mechanics||forces){
  L(93,322,488,322,'#9fb5d1',5);let dx=(t*31*drive+slot*25)%200;rnd(118+dx,255,132,67,11,accent);dot(150+dx,323,12,'#31486e');dot(224+dx,323,12,'#31486e');weekArrow(g,207+dx,244,62+slot*8,0,'#e69655');if(/friction|drag|stop|slow/.test(topic))weekArrow(g,168+dx,339,-47,0,'#6288c9');drawLabel(/friction|drag/.test(topic)?'Resistance opposes motion':/balance/.test(topic)?'Compare two forces':'Watch direction and change',120,356)
 }else if(model){
  L(93,324,93,176,'#5e759c',3);L(92,325,493,325,'#5e759c',3);g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let i=0;i<=370;i+=3){let x=i/370*7+1;let y=251-44*Math.sin(x*2+t*.4)*Math.cos(x*.7+slot);if(i===0)g.moveTo(104+i,y);else g.lineTo(104+i,y)}g.stroke();drawLabel('Test a model against evidence',113,353)
 }else if(particle){
  for(let i=0;i<35;i++){let aa=i*2.4;let rr=24+Math.sqrt(i)*26;let x=287+Math.cos(aa+phase*.17)*rr*(.75+.2*drive), y=242+Math.sin(aa+phase*.18)*rr*.54;dot(x,y,3+i%4,i%3===0?'#ef9b64':accent)}drawLabel('Particles / probability',162,355)
 }else if(V==='ray-lens'){const f=70,lx=300,ay=245,doo=110+normalized*90+Math.sin(phase)*6,di=f*doo/(doo-f),ho=52,hi=ho*di/doo,ox=lx-doo,ix=lx+di;
  L(70,ay,540,ay,'#c3d0e6',2);g.strokeStyle='#5b86d6';g.lineWidth=4;g.beginPath();g.ellipse(lx,ay,11,74,0,0,7);g.stroke();
  dot(lx-f,ay,4,'#8b9bb8');dot(lx+f,ay,4,'#8b9bb8');drawLabel('F',lx-f-4,ay+20);drawLabel('F',lx+f-4,ay+20);
  weekArrow(g,ox,ay,0,-ho,'#d9586b');weekArrow(g,ix,ay,0,hi,'#4d9a6b');
  L(ox,ay-ho,lx,ay-ho,accent,2);L(lx,ay-ho,ix,ay+hi,accent,2);L(ox,ay-ho,ix,ay+hi,'#e69655',2);
  drawLabel('Object',ox-24,ay-ho-10);drawLabel('Real, inverted image',Math.min(ix-70,330),Math.min(ay+hi+22,356));
 }else if(V==='ray-mirror'){const th=(24+normalized*34+Math.sin(phase)*3)*Math.PI/180,mx=300,my=300,Ln=150,sx=Math.sin(th)*Ln,cy=Math.cos(th)*Ln;
  L(110,my,490,my,'#6d83a8',6);for(let x=120;x<490;x+=18)L(x,my,x-9,my+12,'#9fb0cc',2);
  g.setLineDash([6,5]);L(mx,my-170,mx,my,'#9fb0cc',2);g.setLineDash([]);
  L(mx-sx,my-cy,mx,my,accent,3);L(mx,my,mx+sx,my-cy,'#e69655',3);
  g.strokeStyle='#8a99b5';g.lineWidth=2;g.beginPath();g.arc(mx,my,52,-Math.PI/2-th,-Math.PI/2);g.stroke();g.beginPath();g.arc(mx,my,52,-Math.PI/2,-Math.PI/2+th);g.stroke();
  drawLabel('θi',mx-sx*.35-26,my-cy*.4-14);drawLabel('θr',mx+sx*.25+10,my-cy*.4-14);drawLabel('Angle in = angle out',130,182);
 }else if(V==='ray-refraction'){const n=1.2+normalized*.7,ti=40*Math.PI/180,tr=Math.asin(Math.sin(ti)/n),mx=300,my=245,Ln=120;
  g.fillStyle='rgba(120,170,230,.22)';g.fillRect(70,my,470,115);L(70,my,540,my,'#6d83a8',3);g.setLineDash([6,5]);L(mx,my-115,mx,my+115,'#9fb0cc',2);g.setLineDash([]);
  L(mx-Math.sin(ti)*Ln,my-Math.cos(ti)*Ln,mx,my,accent,3);L(mx,my,mx+Math.sin(tr)*Ln,my+Math.cos(tr)*Ln,'#e69655',3);
  drawLabel('Air  n = 1',80,my-14);drawLabel('Glass  n = '+n.toFixed(1),80,my+30);drawLabel('θ₁ = 40°',mx-110,my-50);drawLabel('θ₂ = '+Math.round(tr*180/Math.PI)+'°',mx+14,my+58);
 }else if(V==='field-lines'){const cx0=230,cy0=245,N=8+Math.round(normalized*8),rc=16+normalized*10;
  g.setLineDash([5,5]);for(const r of [55,100,145]){g.strokeStyle='#b9c8e2';g.lineWidth=2;g.beginPath();g.arc(cx0,cy0,r,0,7);g.stroke()}g.setLineDash([]);
  for(let i=0;i<N;i++){const a=i*2*Math.PI/N;L(cx0+Math.cos(a)*rc,cy0+Math.sin(a)*rc,cx0+Math.cos(a)*150,cy0+Math.sin(a)*150,'#d9586b',2);weekArrow(g,cx0+Math.cos(a)*100,cy0+Math.sin(a)*100,Math.cos(a)*14,Math.sin(a)*14,'#d9586b')}
  dot(cx0,cy0,rc,'#d9586b');weekText(g,'+',cx0-7,cy0+8,20,'800 24px system-ui','#ffffff',24,1);
  dot(cx0+40+pm(phase*14,110),cy0+2,6,'#2f7d4f');drawLabel('Field lines leave +',392,200);drawLabel('Closer = stronger',392,250);drawLabel('Dashed: equal potential',380,300);
 }else if(V==='forces-contact'){const gy=305,bx=96+Math.sin(phase)*10*drive;
  L(50,gy,300,gy,'#9fb5d1',5);rnd(bx+66,gy-48,70,48,6,'#7f9ad8');dot(bx+34,gy-26,14,'#e0a98b');weekArrow(g,bx+14,gy-26,52,0,'#e69655');drawLabel('Push: a contact force',60,gy+32);
  rnd(346,150,60,26,5,'#dc6375');rnd(406,150,60,26,5,'#698fdb');g.setLineDash([4,5]);L(380,176,380,232,'#b9c8e2',2);g.setLineDash([]);
  const by=250-Math.abs(Math.sin(phase*.8))*26*(.6+normalized*.4);dot(380,by,13,'#8a99b5');weekArrow(g,380,by-16,0,-26,'#dc6375');drawLabel('Magnet pull',326,300);drawLabel('(no touching)',326,320);
  dot(500,230,13,'#8a99b5');weekArrow(g,500,248,0,46,'#2f7d4f');drawLabel('Gravity',470,320);
 }else if(V==='free-body'){const fx=40+normalized*70,fr=50,bx0=300,by0=250,sh=Math.sin(phase)*(fx-fr)*.12;
  rnd(bx0-45+sh,by0-28,90,56,6,'#7f9ad8');weekText(g,'Object',bx0-24+sh,by0+5,60,'700 12px system-ui','#ffffff',14,1);
  weekArrow(g,bx0+sh,by0+28,0,60,'#2f7d4f');drawLabel('Weight',bx0+sh+10,by0+84);weekArrow(g,bx0+sh,by0-28,0,-60,'#4d79d6');drawLabel('Normal',bx0+sh+10,by0-70);
  weekArrow(g,bx0+45+sh,by0,fx,0,'#e69655');drawLabel('Push',bx0+50+sh,by0-12);weekArrow(g,bx0-45+sh,by0,-fr,0,'#c0546b');drawLabel('Friction',bx0-130+sh,by0-12);drawLabel('Net force = push − friction',110,352);
 }else if(V==='interference'){const sx=110,s1=205,s2=285,sp=.05+normalized*.05;
  rnd(sx-6,125,12,s1-125-8,3,'#6d83a8');rnd(sx-6,s1+8,12,s2-s1-16,3,'#6d83a8');rnd(sx-6,s2+8,12,355-s2,3,'#6d83a8');
  g.lineWidth=2;for(const sy of [s1,s2])for(let k=0;k<7;k++){const r=pm(k*34+phase*26,238)+6;g.strokeStyle='rgba(88,107,194,'+Math.max(.08,.6-r/420)+')';g.beginPath();g.arc(sx,sy,r,-1.2,1.2);g.stroke()}
  for(let y=130;y<360;y+=3){const I=Math.pow(Math.cos((y-245)*sp),2);g.fillStyle='rgba(224,160,59,'+(.12+.88*I)+')';g.fillRect(508,y,34,3)}
  drawLabel('Two slits',40,352);drawLabel('Bright and dark fringes',330,160);
 }else if(V==='shm-spring'){const A=.55+normalized*.45,x0=250,bx=x0+Math.sin(phase)*80*A,ay=250;
  L(60,150,60,340,'#6d83a8',6);g.strokeStyle='#8a99b5';g.lineWidth=3;g.beginPath();g.moveTo(60,ay);const n=14,x1=bx-30;for(let i=1;i<n;i++)g.lineTo(60+(x1-60)*i/n,ay+(i%2?-14:14));g.lineTo(x1,ay);g.stroke();
  rnd(bx-30,ay-26,60,52,6,'#7f9ad8');L(x0,300,x0,330,'#b9c8e2',2);drawLabel('Equilibrium',x0-40,348);
  L(370,ay,540,ay,'#c3d0e6',2);g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let i=0;i<=170;i+=3){const y=ay+Math.sin(phase-i*.05)*60*A;i?g.lineTo(370+i,y):g.moveTo(370,y)}g.stroke();dot(370,ay+Math.sin(phase)*60*A,6,'#e69655');drawLabel('Displacement vs time',372,170);
 }else if(V==='energy-track'){const A=.6+normalized*.4,tx=u=>250+u*170,ty=u=>310-150*u*u;
  g.strokeStyle='#8a99b5';g.lineWidth=5;g.beginPath();for(let i=-1;i<=1.001;i+=.05){const x=tx(i),y=ty(i);i<-.99?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  const u=A*Math.sin(phase*.7),bx=tx(u),by=ty(u),h=310-by,E=150*A*A;dot(bx,by-12,12,accent);
  const pe=h/150*110,ke=Math.max(0,(E-h)/150*110);rnd(470,330-pe,26,pe,3,'#4d79d6');rnd(505,330-ke,26,ke,3,'#e69655');drawLabel('PE',470,352);drawLabel('KE',507,352);drawLabel('Total energy stays constant',60,352);
 }else if(V==='heating-curve'){const p=pm(phase*.09*drive,1),pts=[[0,0],[.22,.25],[.4,.25],[.55,.6],[.72,.6],[1,.95]],md=(v,m)=>((v%m)+m)%m;
  g.strokeStyle='#9db3d4';g.lineWidth=3;g.beginPath();pts.forEach((q,i)=>{const x=380+q[0]*150,y=335-q[1]*170;i?g.lineTo(x,y):g.moveTo(x,y)});g.stroke();
  let seg=0;for(let i=1;i<pts.length;i++)if(p>=pts[i-1][0]&&p<=pts[i][0])seg=i-1;
  const q0=pts[seg],q1=pts[seg+1],ff=(p-q0[0])/(q1[0]-q0[0]);dot(380+p*150,335-(q0[1]+(q1[1]-q0[1])*ff)*170,7,'#e69655');
  const names=['Solid warming','Melting','Liquid warming','Boiling','Gas warming'],jit=[2,5,6,9,22][seg];rnd(70,150,250,200,8,'#eef4fc');
  for(let i=0;i<16;i++){let x=110+(i%4)*52,y=195+Math.floor(i/4)*34;if(seg>=3){x=90+md(i*97+Math.sin(phase*2+i)*40+i*53,200);y=170+md(i*61+Math.cos(phase*2+i*2)*30+i*41,160)}else{x+=Math.sin(phase*3+i)*jit;y+=Math.cos(phase*3+i*2)*jit}dot(x,y,9,accent)}
  drawLabel(names[seg],340,150);drawLabel('Temperature vs heat',376,172);
 }else if(V==='quantum-levels'){const kq=.8+normalized*.5,ly=[310,310-48*kq,310-78*kq,310-96*kq],cyc=pm(phase*.35,3),step=Math.floor(cyc),f=cyc-step,path=[[0,2],[2,1],[1,0]],[a,b]=path[step],y=ly[a]+(ly[b]-ly[a])*Math.min(1,f*1.6);
  ly.forEach((yy,i)=>{L(90,yy,270,yy,'#8a99b5',3);drawLabel('n = '+(i+1),278,yy+5)});dot(180,y-9,9,accent);
  if(f<.8){const wy=(ly[a]+ly[b])/2,x0w=step===0?40:200;g.strokeStyle='#e69655';g.lineWidth=3;g.beginPath();for(let i=0;i<=90;i++){const x=x0w+i+f*40,yy=wy+Math.sin(i*.45-phase*5)*6;i?g.lineTo(x,yy):g.moveTo(x,yy)}g.stroke()}
  rnd(350,175,190,150,8,'#1a2c4d');[[385,'#ff6b6b'],[430,'#5fd6c1'],[500,'#7aa2ff']].forEach(([x,c],i)=>{L(x,195,x,305,c,i===step?6:2)});drawLabel(step===0?'Photon absorbed':'Photon emitted',356,345);
 }else if(V==='light-clock'){const v=.3+normalized*.6,gam=1/Math.sqrt(1-v*v),yT=170,yB=320,ph2=pm(phase*.5,2),pp=ph2<1?ph2:2-ph2,d=v*120;
  L(100,yT,170,yT,'#6d83a8',5);L(100,yB,170,yB,'#6d83a8',5);dot(135,yB-(yB-yT)*pp,7,'#e69655');drawLabel('At rest: time t₀',90,350);
  L(280,yT,540,yT,'#6d83a8',5);L(280,yB,540,yB,'#6d83a8',5);L(290,yB,290+d,yT,'#e69655',2);L(290+d,yT,290+2*d,yB,'#e69655',2);
  const pt=ph2/2,px=290+2*d*pt,py=pt<.5?yB-(yB-yT)*pt*2:yT+(yB-yT)*(pt-.5)*2;dot(px,py,7,accent);drawLabel('Moving: longer path, slower tick',280,350);drawLabel('γ = '+gam.toFixed(2),470,200);
 }else if(V==='workflow'){const names=['Question','Plan','Collect','Analyse','Validate','Share'],pos=[[120,200],[300,200],[480,200],[480,285],[300,285],[120,285]];
  const act=/literature|question|hypothes|synthes|foundation|reading|tension|gap|ask|guess|predict|look closely/.test(topic)?0:/design|plan|propos|protocol|apparatus|select|architecture|method|assum|equation|approx|risk|milestone|contingen|governing|symmetr|limiting|variable|fair|control/.test(topic)?1:/collect|acqui|calibrat|drift|monitor|data|instrument|experiment|simulat|code|version|test|measur|observ|sort|repeat/.test(topic)?2:/analy|model|infer|likelihood|statist|sensitiv|error|fit|compar|systematic|bias|robust|estimat|graph|pattern/.test(topic)?3:/reproduc|replic|valid|check|audit|integrity|blind|verify|committee|feedback|review|assess|revision/.test(topic)?4:5;
  for(let i=0;i<5;i++){const [x1,y1]=pos[i],[x2,y2]=pos[i+1],hz=y1===y2,sg=Math.sign(hz?x2-x1:y2-y1);weekArrow(g,hz?x1+sg*60:x1,hz?y1:y1+sg*24,hz?sg*52:0,hz?0:sg*38,'#9db3d4')}
  names.forEach((nm,i)=>{const [x,y]=pos[i];rnd(x-56,y-20,112,40,10,i===act?accent:'#e8eefb');weekText(g,nm,x-44,y+5,96,'800 14px system-ui',i===act?'#ffffff':'#233e70',16,1)});
  const pr=pm(phase*.3,5),i0=Math.floor(pr),ff=pr-i0,pa=pos[i0],pb=pos[i0+1];dot(pa[0]+(pb[0]-pa[0])*ff,pa[1]+(pb[1]-pa[1])*ff,5,'#e69655');
  rnd(70,325,420,30,10,'#fff7e6');weekText(g,'You are here: '+s.c.weekTitle,82,345,400,'700 13px system-ui','#7a4b00',16,1);
 }else if(V==='circuit-series'){const br=.25+normalized*.75,rp=u=>{u=pm(u,1)*1060;if(u<380)return[110+u,170];u-=380;if(u<150)return[490,170+u];u-=150;if(u<380)return[490-u,320];u-=380;return[110,320-u]};
  g.strokeStyle='#6d83a8';g.lineWidth=4;g.beginPath();g.rect(110,170,380,150);g.stroke();
  rnd(98,222,24,46,3,'#ffffff');L(98,236,122,236,'#26426f',3);L(104,252,116,252,'#26426f',9);
  for(const bx of [235,365]){g.fillStyle='rgba(255,214,90,'+br+')';g.beginPath();g.arc(bx,170,22,0,7);g.fill();g.strokeStyle='#8a99b5';g.lineWidth=3;g.stroke();L(bx-10,160,bx+10,180,'#8a99b5',2);L(bx+10,160,bx-10,180,'#8a99b5',2)}
  rnd(280,312,60,16,4,'#ffffff');L(290,320,330,320,'#2f7d4f',4);
  for(let i=0;i<12;i++){const [x,y]=rp(i/12+phase*.04);dot(x,y,5,'#e69655')}
  drawLabel('Battery',46,215);drawLabel('Bulb',212,138);drawLabel('Bulb',342,138);drawLabel('Switch (closed)',262,352);drawLabel('Same current everywhere',200,250);
 }else if(V==='circuit-parallel'){const br=.25+normalized*.75;
  L(110,190,110,300,'#6d83a8',4);L(490,190,490,300,'#6d83a8',4);L(110,190,490,190,'#6d83a8',4);L(110,300,490,300,'#6d83a8',4);
  rnd(98,226,24,38,3,'#ffffff');L(98,238,122,238,'#26426f',3);L(104,252,116,252,'#26426f',9);
  for(const by of [190,300]){g.fillStyle='rgba(255,214,90,'+br+')';g.beginPath();g.arc(300,by,22,0,7);g.fill();g.strokeStyle='#8a99b5';g.lineWidth=3;g.stroke();L(290,by-10,310,by+10,'#8a99b5',2);L(310,by-10,290,by+10,'#8a99b5',2);
   for(let i=0;i<6;i++){const x=110+pm(i/6+phase*.04,1)*380;if(Math.abs(x-300)>26)dot(x,by,5,'#e69655')}}
  drawLabel('Branch 1',150,172);drawLabel('Branch 2',150,330);drawLabel('Each branch has the full voltage',170,250);
 }else if(V==='magnet-field'){const cx0=300,cy0=245,k=1.5+normalized*2.5;
  g.strokeStyle='rgba(88,107,194,.55)';g.lineWidth=k;for(let i=1;i<=3;i++){g.beginPath();g.ellipse(cx0,cy0,62+i*40,24+i*28,0,0,7);g.stroke()}
  rnd(cx0-62,cy0-18,62,36,4,'#dc6375');rnd(cx0,cy0-18,62,36,4,'#698fdb');weekText(g,'N',cx0-38,cy0+6,20,'800 16px system-ui','#ffffff',18,1);weekText(g,'S',cx0+24,cy0+6,20,'800 16px system-ui','#ffffff',18,1);
  for(const [dx,dy] of [[-170,-70],[-170,70],[-120,0],[120,0],[170,-70],[170,70],[0,-100],[0,100],[-70,-85],[70,85],[-70,85],[70,-85]]){const r2=dx*dx+dy*dy,a=Math.atan2(-3*dx*dy/r2,-(3*dx*dx/r2-1));g.save();g.translate(cx0+dx,cy0+dy);g.rotate(a);L(-12,0,12,0,'#26426f',3);g.fillStyle='#dc3b4a';g.beginPath();g.moveTo(15,0);g.lineTo(5,-5);g.lineTo(5,5);g.fill();g.restore()}
  drawLabel('Compass needles follow the field',60,352);
 }else if(V==='electromagnet'){const n=1+Math.round(normalized*5),cx0=300;
  rnd(cx0-14,150,28,130,5,'#8a99b5');for(let i=0;i<9;i++){g.strokeStyle='#e0a13b';g.lineWidth=5;g.beginPath();g.ellipse(cx0,172+i*12,26,6,0,0,7);g.stroke()}
  L(cx0-26,172,160,172,'#6d83a8',3);L(160,172,160,330,'#6d83a8',3);L(160,330,190,330,'#6d83a8',3);rnd(190,316,36,28,4,'#ffffff');L(198,330,218,330,'#26426f',4);L(226,330,cx0+26,184,'#6d83a8',3);
  for(let i=0;i<n;i++)dot(cx0+Math.sin(phase+i)*2,292+i*13,6,'#9aa7bd');for(let j=0;j<6-n;j++)dot(390+j*24,345,6,'#9aa7bd');
  drawLabel('Coil with current',330,190);drawLabel('Iron core',330,236);drawLabel('More current: more clips lifted',350,300);
 }else if(V==='motor'){const a=phase*.9,w=Math.abs(Math.cos(a))*130+6;
  rnd(110,170,60,150,6,'#dc6375');rnd(430,170,60,150,6,'#698fdb');weekText(g,'N',132,252,20,'800 16px system-ui','#ffffff',18,1);weekText(g,'S',452,252,20,'800 16px system-ui','#ffffff',18,1);
  g.strokeStyle=accent;g.lineWidth=7;g.beginPath();g.ellipse(300,245,w,70,0,0,7);g.stroke();dot(300,245,6,'#26426f');
  weekArrow(g,300-w,262,0,-34,'#e69655');weekArrow(g,300+w,228,0,34,'#e69655');drawLabel('Forces turn the coil',230,345);
 }else if(V==='sound-wave'){const A=3+normalized*7,kk=.11+normalized*.05;
  rnd(54,200,24,90,4,'#6d83a8');g.fillStyle='#8a99b5';g.beginPath();g.moveTo(78,215);g.lineTo(112,185);g.lineTo(112,305);g.lineTo(78,275);g.fill();
  for(let r=0;r<6;r++)for(let c=0;c<34;c++){const x0=130+c*12,x=x0+Math.sin(x0*kk-phase*3)*A*1.6;dot(x,190+r*24,3.2,accent)}
  drawLabel('Bunched = compression, spread = rarefaction',150,345);
 }else if(V==='gas-piston'){const W=240,sp=.18+normalized*.22,tri=v=>Math.abs(pm(v,2)-1);
  rnd(120,170,W+14,150,4,'#eef4fc');g.strokeStyle='#6d83a8';g.lineWidth=5;g.strokeRect(120,170,W+14,150);L(374,245,432,245,'#6d83a8',6);
  for(let i=0;i<14;i++)dot(130+tri(i*.37+phase*sp*(1+(i%3)*.3))*(W-10),180+tri(i*.61+phase*sp*(1+(i%4)*.2)+.3)*125,6,accent);
  const ga=-Math.PI+Math.min(1,normalized+.15+Math.sin(phase)*.03)*Math.PI;g.strokeStyle='#6d83a8';g.lineWidth=3;g.beginPath();g.arc(482,245,38,Math.PI,2*Math.PI);g.stroke();L(482,245,482+Math.cos(ga)*30,245+Math.sin(ga)*30,'#c0394b',4);
  drawLabel('Particles hit the walls',130,342);drawLabel('Pressure',452,300);
 }else if(V==='pipe-flow'){const hh=x=>x<190?52:x<260?52-(x-190)/70*26:x<370?26:x<440?26+(x-370)/70*26:52,cy0=262;
  g.fillStyle='#dbe9fb';g.beginPath();for(let x=70;x<=530;x+=6)g.lineTo(x,cy0-hh(x));for(let x=530;x>=70;x-=6)g.lineTo(x,cy0+hh(x));g.closePath();g.fill();g.strokeStyle='#6d83a8';g.lineWidth=3;g.stroke();
  const xs=[],Fs=[];let acc=0;for(let x=70;x<=530;x+=6){xs.push(x);Fs.push(acc);acc+=hh(x)/52*6}
  for(let i=0;i<10;i++){const tau=pm(phase*26+i*acc/10,acc);let j=0;while(j<Fs.length-1&&Fs[j+1]<tau)j++;dot(xs[j],cy0+Math.sin(i*2.1)*hh(xs[j])*.5,4.5,accent)}
  [[120,.8],[315,.4],[470,.8]].forEach(([x,f])=>{const top=150,h=cy0-hh(x)-top;g.strokeStyle='#8a99b5';g.lineWidth=2;g.strokeRect(x-7,top,14,h);g.fillStyle='#5b86d6';g.fillRect(x-6,top+h*(1-f),12,h*f)});
  drawLabel('Wide: slow, high pressure',80,348);drawLabel('Narrow: fast, low pressure',300,348);
 }else if(V==='conduction-rod'){const th=.4+normalized*.6;
  for(let i=0;i<24;i++){const f=i/23;rnd(110+i*15,225,16,50,2,'rgb('+Math.round(232-f*112*(1-th*.4))+','+Math.round(90+f*120)+','+Math.round(70+f*160)+')')}
  for(let i=0;i<24;i++){const f=i/23,jit=(1-f)*6*th+1;dot(118+i*15+Math.sin(phase*3+i*2)*jit,250+Math.cos(phase*3+i)*jit,3.5,'#ffffff')}
  g.fillStyle='#f08a24';g.beginPath();g.moveTo(80,300);g.quadraticCurveTo(68+Math.sin(phase*4)*4,268,94,245);g.quadraticCurveTo(108,268,102,300);g.fill();
  weekArrow(g,140,205,250,0,'#e69655');drawLabel('Heat flows from hot to cold',200,190);drawLabel('Hot end',90,326);drawLabel('Cold end',440,326);
 }else if(V==='ramp-roll'){const ang=.25+normalized*.3,x0=100,y0=320,len=330,x1=x0+Math.cos(ang)*len,y1=y0-Math.sin(ang)*len;
  g.fillStyle='#dbe4f2';g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y0);g.lineTo(x1,y1);g.closePath();g.fill();L(x0,y0,x1,y1,'#6d83a8',4);L(50,y0,540,y0,'#9fb5d1',4);
  const u=pm(phase*.2*drive,1.7),pp=Math.min(u,1);let bx,by;if(u<=1){bx=x1-(x1-x0)*pp-Math.sin(ang)*13;by=y1+(y0-y1)*pp-Math.cos(ang)*13}else{bx=x0-(u-1)*150;by=y0-13}
  dot(bx,by,13,accent);L(bx,by,bx+Math.cos(phase*4)*12,by+Math.sin(phase*4)*12,'#ffffff',2);weekArrow(g,bx,by,-Math.cos(ang)*40,Math.sin(ang)*40,'#e69655');
  drawLabel('Steeper ramp: faster roll',330,190);drawLabel('Gravity pulls it down the slope',60,350);
 }else if(V==='friction-surface'){const rough=.3+normalized*.7,gy=300,s=Math.min(1,pm(phase*.16,1.5)),bx=100+250*(1-(1-s)*(1-s));
  g.strokeStyle='#8a99b5';g.lineWidth=3;g.beginPath();g.moveTo(60,gy);for(let x=60;x<=540;x+=6)g.lineTo(x,gy+(Math.floor(x/6)%2?1:-1)*rough*5);g.stroke();
  rnd(bx,gy-44,70,44,6,'#7f9ad8');weekArrow(g,bx+70,gy-22,(1-s)*70+4,0,'#2f7d4f');weekArrow(g,bx,gy-12,-rough*60,0,'#c0546b');
  drawLabel('Friction opposes the motion',90,200);drawLabel(rough>.65?'Rough surface: big friction':'Smoother surface: less friction',90,345);
 }else if(V==='motion-graph'){const u=pm(phase*.18,1.2),tt=Math.min(u,1),ex=1+normalized*1.5,p=Math.pow(tt,ex);
  L(70,300,300,300,'#9fb5d1',5);rnd(80+p*170,262,50,30,6,'#7f9ad8');dot(95+p*170,298,7,'#6d83a8');dot(125+p*170,298,7,'#6d83a8');
  L(340,330,340,160,'#9fb5d1',2);L(340,330,540,330,'#9fb5d1',2);g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let i=0;i<=40;i++){const q=i/40,x=340+q*190,y=330-Math.pow(q,ex)*160;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();dot(340+tt*190,330-p*160,6,'#e69655');
  drawLabel('Position vs time',350,176);drawLabel('Steeper curve = faster',350,352);
 }else if(V==='collision'){const u=pm(phase*.18,1),sp=130,y0=285;let x1,x2,a1=0,a2=0;if(u<.5){x1=100+u*2*sp;x2=330;a1=60}else{x1=230;x2=330+(u-.5)*2*sp;a2=60}
  L(60,y0+40,540,y0+40,'#9fb5d1',4);rnd(x1,y0,70,40,6,'#7f9ad8');rnd(x2,y0,70,40,6,'#dc8a63');for(const q of [x1+16,x1+54,x2+16,x2+54])dot(q,y0+40,8,'#6d83a8');
  if(a1)weekArrow(g,x1+35,y0-14,a1*(.6+normalized*.6),0,'#e69655');if(a2)weekArrow(g,x2+35,y0-14,a2*(.6+normalized*.6),0,'#e69655');
  drawLabel(u<.5?'Before: cart 1 has the momentum':'After: the momentum passes on',100,200);
 }else if(V==='circular-motion'){const cx0=300,cy0=250,R=95,a=phase*(.7+normalized*1.1),bx=cx0+Math.cos(a)*R,by=cy0+Math.sin(a)*R;
  g.setLineDash([6,5]);g.strokeStyle='#b9c8e2';g.lineWidth=2;g.beginPath();g.arc(cx0,cy0,R,0,7);g.stroke();g.setLineDash([]);L(cx0,cy0,bx,by,'#8a99b5',3);dot(cx0,cy0,6,'#6d83a8');dot(bx,by,13,accent);
  weekArrow(g,bx,by,-Math.sin(a)*50,Math.cos(a)*50,'#e69655');weekArrow(g,bx,by,-Math.cos(a)*40,-Math.sin(a)*40,'#c0546b');
  drawLabel('Velocity: along the tangent',380,180);drawLabel('Force: towards the centre',380,340);
 }else if(V==='lever-balance'){const tilt=Math.max(-.22,Math.min(.22,(normalized-.5)*.45))+Math.sin(phase*1.3)*.03,px=300,py=300,w2=22+normalized*22;
  g.fillStyle='#8a99b5';g.beginPath();g.moveTo(px,py-6);g.lineTo(px-30,py+40);g.lineTo(px+30,py+40);g.closePath();g.fill();
  g.save();g.translate(px,py-6);g.rotate(tilt);rnd(-190,-7,380,14,5,'#6d83a8');rnd(-170,-41,34,34,4,'#7f9ad8');rnd(120,-7-w2,w2,w2,4,'#dc8a63');g.restore();
  drawLabel('Pivot',px-20,py+62);drawLabel('Balanced when force × distance match',130,190);
 }else if(V==='vector-add'){const o=[110,330],a=[150,-50],bs=.5+normalized*.5,b=[90*bs,-110*bs],r=[a[0]+b[0],a[1]+b[1]],f=.5+.5*Math.abs(Math.sin(phase*.7));
  g.setLineDash([5,5]);L(o[0]+a[0],o[1]+a[1],o[0]+r[0],o[1]+r[1],'#b9c8e2',2);L(o[0]+b[0],o[1]+b[1],o[0]+r[0],o[1]+r[1],'#b9c8e2',2);g.setLineDash([]);
  weekArrow(g,o[0],o[1],a[0],a[1],'#4d79d6');weekArrow(g,o[0]+a[0],o[1]+a[1],b[0],b[1],'#2f7d4f');weekArrow(g,o[0],o[1],r[0]*f,r[1]*f,'#e69655');
  drawLabel('A',o[0]+a[0]/2-8,o[1]+a[1]/2+26);drawLabel('B',o[0]+a[0]+b[0]/2+10,o[1]+a[1]+b[1]/2);drawLabel('A + B: the resultant',o[0]+r[0]/2-60,o[1]+r[1]/2-28);
 }else if(V==='moon-phases'){const ex=250,ey=250,R=100,th=pm(phase*.35*(.5+normalized*.8),2*Math.PI),mx=ex-Math.cos(th)*R,my=ey-Math.sin(th)*R;
  for(let i=-3;i<=3;i++)L(60,ey+i*22,ex-R-40,ey+i*22,'rgba(240,190,60,.5)',2);dot(60,ey,26,'#f0b43c');dot(ex,ey,24,'#4d79d6');
  g.strokeStyle='#b9c8e2';g.setLineDash([5,5]);g.lineWidth=2;g.beginPath();g.arc(ex,ey,R,0,7);g.stroke();g.setLineDash([]);dot(mx,my,11,'#cfd6e2');
  const cx2=480,cy2=235,r2=32,cs=Math.cos(th),w=Math.sin(th)>=0?1:-1;dot(cx2,cy2,r2,'#26334f');g.fillStyle='#f4f1e4';g.beginPath();g.arc(cx2,cy2,r2,-Math.PI/2,Math.PI/2,w<0);g.fill();
  g.beginPath();g.ellipse(cx2,cy2,Math.abs(cs)*r2,r2,0,0,7);g.fillStyle=cs<0?'#f4f1e4':'#26334f';g.fill();
  const nm=['New Moon','Waxing crescent','First quarter','Waxing gibbous','Full Moon','Waning gibbous','Last quarter','Waning crescent'];drawLabel(nm[Math.round(th/(Math.PI/4))%8],430,290);drawLabel('Sunlight',70,330);drawLabel('Moon seen from Earth',420,190);
 }else if(V==='day-night-season'){const cx0=370,cy0=250,R=78,tilt=-23.5*Math.PI/180,a=phase*(.5+normalized*.9);
  for(let i=-3;i<=3;i++)L(60,cy0+i*24,cx0-R-14,cy0+i*24,'rgba(240,190,60,.55)',2);dot(50,cy0,24,'#f0b43c');
  dot(cx0,cy0,R,'#26334f');g.fillStyle='#5b86d6';g.beginPath();g.arc(cx0,cy0,R,Math.PI/2,Math.PI*1.5);g.fill();
  g.save();g.translate(cx0,cy0);g.rotate(tilt);L(0,-R-26,0,R+26,'#8a99b5',3);g.restore();dot(cx0-Math.cos(a)*R*.95,cy0+Math.sin(a)*R*.3,6,'#ffd34d');
  drawLabel('Day side',270,350);drawLabel('Night side',390,350);drawLabel('Tilted axis: seasons',400,172);
 }else if(V==='kepler-ellipse'){const e=.3+normalized*.35,A=190,B=A*Math.sqrt(1-e*e)*.6,cx0=290,cy0=245,fx=cx0+A*e;
  const E=M=>{let x=M;for(let i=0;i<5;i++)x=x-(x-e*Math.sin(x)-M)/(1-e*Math.cos(x));return x},P=M=>{const x=E(M);return[cx0+A*Math.cos(x),cy0+B*Math.sin(x)]};
  g.strokeStyle='#b9c8e2';g.lineWidth=2;g.beginPath();g.ellipse(cx0,cy0,A,B,0,0,7);g.stroke();
  [[0,'rgba(88,107,194,.28)'],[Math.PI,'rgba(224,160,59,.38)']].forEach(([M0,c])=>{g.fillStyle=c;g.beginPath();g.moveTo(fx,cy0);for(let i=0;i<=12;i++){const q=P(M0-.35+i*.7/12);g.lineTo(q[0],q[1])}g.closePath();g.fill()});
  dot(fx,cy0,12,'#f0b43c');const q=P(phase*.45);dot(q[0],q[1],8,accent);drawLabel('Equal areas in equal times',230,345);drawLabel('Fast near the Sun',60,250);
 }else if(V==='satellite-orbit'){const R=190,cx0=300,cy0=235+R,vc=2,vx=vc*(.55+normalized*.8);let x=cx0,y=cy0-R-45,vxx=vx,vy=0;const pts=[];
  for(let i=0;i<1300;i++){const dx=x-cx0,dy=y-cy0,r=Math.sqrt(dx*dx+dy*dy);if(r<R)break;const a=R*vc*vc/(r*r);vxx-=a*dx/r*.5;vy-=a*dy/r*.5;x+=vxx*.5;y+=vy*.5;pts.push([x,y]);if(Math.abs(x-cx0)>700||y<-300)break}
  g.fillStyle='#4d79d6';g.beginPath();g.arc(cx0,cy0,R,0,7);g.fill();g.fillStyle='#8a99b5';g.beginPath();g.moveTo(cx0-44,cy0-R+8);g.lineTo(cx0,cy0-R-45);g.lineTo(cx0+44,cy0-R+8);g.closePath();g.fill();
  g.strokeStyle='#e69655';g.lineWidth=3;g.beginPath();pts.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke();
  if(pts.length){const q=pts[Math.floor(pm(phase*30,pts.length))];dot(q[0],q[1],8,accent)}drawLabel('Faster launch: lands farther',330,190);drawLabel('Fast enough: it keeps missing the Earth',60,205);
 }else if(V==='gravity-fall'){const gg=.5+normalized*1.5,gy=330;rnd(60,gy,480,20,4,'#8a99b5');
  for(let k=0;k<6;k++){const y=150+gg*12*k*k;if(y<gy-14){g.globalAlpha=.25+k*.1;dot(300,y,12,accent);g.globalAlpha=1}}
  const tf=pm(phase*.5,1.8),yy=Math.min(gy-14,150+gg*48*tf*tf);dot(440,yy,13,'#e69655');weekArrow(g,440,yy,0,34+gg*18,'#2f7d4f');drawLabel('Equal time steps: gaps grow',320,200);drawLabel('Weight = mass × g',450,300);
 }else if(V==='water-cycle'){const n=3+Math.round(normalized*4);dot(80,170,26,'#f0b43c');g.fillStyle='#9ec3ee';g.fillRect(40,300,300,60);
  g.fillStyle='#8a99b5';g.beginPath();g.moveTo(340,360);g.lineTo(430,230);g.lineTo(520,360);g.closePath();g.fill();dot(400,175,24,'#dfe7f5');dot(430,165,28,'#dfe7f5');dot(465,177,22,'#dfe7f5');
  for(let i=0;i<n;i++){const u=pm(phase*.25+i/n,1);weekArrow(g,90+i*50,300-u*70,0,-22,'#e69655');dot(410+(i%4)*14,200+u*100,3,'#4d79d6')}
  drawLabel('Evaporation',60,262);drawLabel('Clouds form',380,150);drawLabel('Rain falls',440,330);
 }else if(V==='spacetime-grid'){const D=30+normalized*55,mx=300,my=250,wl=(x,y)=>[x,y+D*Math.exp(-((x-mx)*(x-mx)+(y-my)*(y-my))/(2*70*70))];
  g.strokeStyle='#9db3d4';g.lineWidth=2;for(let yy=150;yy<=350;yy+=25){g.beginPath();for(let x=60;x<=540;x+=8){const q=wl(x,yy);x===60?g.moveTo(q[0],q[1]):g.lineTo(q[0],q[1])}g.stroke()}
  for(let xx=100;xx<=500;xx+=40){g.beginPath();for(let yy=140;yy<=360;yy+=8){const q=wl(xx,yy);yy===140?g.moveTo(q[0],q[1]):g.lineTo(q[0],q[1])}g.stroke()}
  dot(mx,my+D,16+normalized*8,'#f0b43c');const a=phase*.9,q=wl(mx+Math.cos(a)*105,my+Math.sin(a)*60);dot(q[0],q[1]-8,7,accent);drawLabel('Mass curves space-time',340,185);drawLabel('The ball follows the curve',340,350);
 }else if(V==='expanding-universe'){const sc=1+.7*pm(phase*.15,1),cx0=300,cy0=250,gal=[[60,-30],[-70,45],[110,70],[-115,-60],[170,-20],[-170,25],[40,100],[-30,-95],[140,-85]];
  gal.forEach(([x,y],i)=>{const px=cx0+x*sc,py=cy0+y*sc*.8;if(px>50&&px<540&&py>140&&py<350){dot(px,py,7,i%2?'#7f9ad8':'#dc8a63');const d=Math.hypot(x,y);weekArrow(g,px,py,x/d*(10+d*.12),y/d*(10+d*.12)*.8,'#e69655')}});
  dot(cx0,cy0,8,accent);drawLabel('You are here',cx0-40,cy0+30);drawLabel('Farther galaxies recede faster',320,350);
 }else if(V==='random-walk'){const tau=pm(phase*.12,1.4),sd=18+Math.sqrt(tau)*60*(.5+normalized*.9);
  for(let i=0;i<40;i++)dot(190+rh(i,1)*2*sd*(1+.05*Math.sin(phase*3+i)),245+rh(i,2)*2*sd*.8*(1+.05*Math.cos(phase*3+i)),5,accent);
  L(380,330,540,330,'#9fb5d1',2);g.strokeStyle='#e69655';g.lineWidth=3;g.beginPath();const s2=Math.max(14,sd*.45);for(let i=0;i<=40;i++){const x=380+i*4,y=330-Math.min(150,2400/s2)*Math.exp(-((x-460)*(x-460))/(2*s2*s2));i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();
  drawLabel('Particles spread out at random',60,350);drawLabel('Concentration evens out',360,175);
 }else if(V==='spin-lattice'){const p=1-normalized*.48;
  for(let r=0;r<5;r++)for(let c=0;c<9;c++){const i=r*9+c,up=(rh(i,3)+.5+.12*Math.sin(phase*1.5+i))<p,x=90+c*44,y=170+r*36;rnd(x-16,y-14,32,28,5,up?'#f3c3c9':'#c3d3f3');weekArrow(g,x,up?y+10:y-10,0,up?-20:20,up?'#c0394b':'#2f55b5')}
  const m=Math.abs(2*p-1);rnd(490,170,26,160,4,'#e8eefb');rnd(490,330-160*m,26,160*m,4,accent);drawLabel('Low temperature: spins line up',60,355);drawLabel('Order',470,160);
 }else if(V==='crystal-lattice'){const d=30+normalized*14,y0=200,tn=Math.tan(.5),xa=220,xb=290;
  for(let r=0;r<4;r++){L(70,y0+r*d,520,y0+r*d,'rgba(88,107,194,.25)',1.5);for(let c=0;c<11;c++)dot(90+c*40,y0+r*d,5.5,'#7f9ad8')}
  const rr=(xh,yh)=>{L(xh-(yh-140)/tn,140,xh,yh,accent,3);L(xh,yh,xh+(yh-140)/tn,140,'#e69655',3)};rr(xa,y0);rr(xb,y0+d);
  drawLabel('Plane spacing d',60,352);drawLabel('Rays add up at special angles',250,352);
 }else if(V==='wavefunction-barrier'){const V0=1+normalized*7,kap=.026*Math.sqrt(V0),x0=270,x1=340,ay=245,k=.14,tr=Math.exp(-kap*(x1-x0)*1.4);
  rnd(x0,ay-30-V0*8,x1-x0,90+V0*8,3,'rgba(220,100,100,.35)');L(60,ay+80,540,ay+80,'#c3d0e6',2);
  g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let x=60;x<=540;x+=3){let y;if(x<x0)y=Math.sin(k*x-phase*3)*28+Math.sin(-k*x-phase*3)*28*(1-tr)*.9;else if(x<x1)y=Math.exp(-kap*(x-x0)*1.4)*Math.sin(k*x0-phase*3)*34;else y=tr*Math.sin(k*x-phase*3)*28;x===60?g.moveTo(x,ay+y):g.lineTo(x,ay+y)}g.stroke();
  drawLabel('Barrier',x0-6,ay+100-10);drawLabel('The wave fades inside, a little passes through',60,350);
 }else if(V==='scattering'){const kk=40+normalized*90,sm=v=>1/(1+Math.exp(-2*v));
  [-90,-60,-30,-12,12,30,60,90].forEach((b,i)=>{const def=kk/(Math.abs(b)+8)*Math.sign(b)*1.2,Y=x=>245+b+def*sm((x-300)/50);g.strokeStyle='rgba(88,107,194,.45)';g.lineWidth=2;g.beginPath();for(let x=60;x<=540;x+=6){x===60?g.moveTo(x,Y(x)):g.lineTo(x,Y(x))}g.stroke();const px=60+pm(phase*.2+i*.13,1)*480;dot(px,Y(px),4.5,accent)});
  dot(300,245,16,'#dc6375');weekText(g,'+',293,251,14,'800 16px system-ui','#ffffff',16,1);drawLabel('Beam of particles',64,345);drawLabel('Closer pass: bigger deflection',330,345);
 }else if(V==='feynman'){const lw=2+normalized*3;
  [[80,170,200,245],[80,320,200,245],[400,245,520,170],[400,245,520,320]].forEach(([a,b,c,d])=>L(a,b,c,d,'#5b86d6',lw));
  g.strokeStyle='#e69655';g.lineWidth=lw;g.beginPath();for(let i=0;i<=60;i++){const x=200+i*200/60,y=245+Math.sin(i*.9-phase*4)*11;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();
  dot(200,245,6,'#26426f');dot(400,245,6,'#26426f');const u=pm(phase*.3,1);dot(80+u*120,170+u*75,5,accent);weekArrow(g,60,350,150,0,'#8a99b5');drawLabel('Time',220,352);drawLabel('Exchanged particle',250,215);
 }else if(V==='decay'){const Th=.7+(1-normalized)*1.3,tt=pm(phase*.1,1)*4,fr=Math.pow(.5,tt/Th);
  for(let r=0;r<5;r++)for(let c=0;c<9;c++){const i=r*9+c;dot(90+c*32,175+r*32,10,(rh(i,5)+.5)<fr?accent:'#d5dcea')}
  L(400,330,540,330,'#9fb5d1',2);L(400,330,400,175,'#9fb5d1',2);g.strokeStyle='#e69655';g.lineWidth=3;g.beginPath();for(let i=0;i<=40;i++){const q=i/40*4,x=400+i*3.5,y=330-Math.pow(.5,q/Th)*150;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();dot(400+tt/4*140,330-fr*150,6,accent);
  drawLabel('Undecayed nuclei: '+Math.round(fr*100)+'%',70,352);drawLabel('Half decay each half-life',370,352);
 }else if(V==='band-gap'){const gap=24+normalized*50,vb=290,cb=vb-gap-40,n=Math.round(8*Math.exp(-gap/40)*(1+.25*Math.sin(phase*2)));
  rnd(110,vb,280,40,4,'#9db3d4');rnd(110,cb,280,40,4,'#f0c58a');
  for(let i=0;i<8;i++){const x=135+i*32;if(i<n){dot(x,cb+20,6,'#2f55b5');g.strokeStyle='#2f55b5';g.lineWidth=2;g.beginPath();g.arc(x,vb+20,6,0,7);g.stroke()}else dot(x,vb+20,6,'#2f55b5')}
  weekArrow(g,430,vb,0,-gap,'#c0546b');weekArrow(g,430,cb+40,0,gap,'#c0546b');drawLabel('Conduction band',290,cb-6);drawLabel('Valence band',290,vb+58);drawLabel('Gap',444,vb-gap/2);
 }else if(V==='occupation'){const T=.5+normalized*2.2,lv=k=>330-k*36,cnt=[0,1,2,3,4].map(k=>Math.exp(-k/T)),sm=cnt.reduce((a,b)=>a+b,0),nb=cnt.map(v=>Math.round(8*v/sm));
  for(let k=0;k<5;k++){L(90,lv(k),240,lv(k),'#8a99b5',3);L(330,lv(k),480,lv(k),'#8a99b5',3);if(!(k===4&&Math.sin(phase*3)>0))dot(165,lv(k)-10,6,'#2f55b5');for(let j=0;j<nb[k];j++)dot(350+j*15,lv(k)-10,5.5,'#dc8a63')}
  drawLabel('Fermions: one per level',70,182);drawLabel('Bosons: can share a level',320,182);
 }else if(V==='pitch-string'){const n=1+Math.round(normalized*3);L(90,150,90,340,'#6d83a8',6);L(510,150,510,340,'#6d83a8',6);
  g.strokeStyle=accent;g.lineWidth=4;g.beginPath();for(let x=90;x<=510;x+=4){const y=245+Math.sin(n*Math.PI*(x-90)/420)*Math.sin(phase*n*1.3)*60;x===90?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  for(let i=0;i<=n;i++)dot(90+i*420/n,245,4.5,'#26426f');drawLabel('Harmonic '+n+': '+n+' loop'+(n>1?'s':''),230,345);drawLabel('More loops = higher pitch',170,190);
 }else if(V==='doppler'){const v=.15+normalized*.45,xs=150+pm(phase*.1,1)*260;
  for(let k=1;k<=8;k++){g.strokeStyle='rgba(88,107,194,'+(.7-k*.07)+')';g.lineWidth=2;g.beginPath();g.arc(xs-v*26*k,245,k*26,0,7);g.stroke()}
  dot(xs,245,9,'#e69655');weekArrow(g,xs+12,245,40,0,'#e69655');dot(70,300,7,'#6d83a8');dot(520,300,7,'#6d83a8');drawLabel('Compressed in front: higher pitch',300,180);drawLabel('Stretched behind: lower pitch',60,345);
 }else if(V==='echo'){const u=pm(phase*.18,2),right=u<1,x=right?110+u*340:450-(u-1)*340;
  rnd(54,215,22,60,4,'#6d83a8');g.fillStyle='#8a99b5';g.beginPath();g.moveTo(76,226);g.lineTo(100,208);g.lineTo(100,282);g.lineTo(76,264);g.fill();
  rnd(470,170,22,150,3,'#6d83a8');for(let i=0;i<5;i++)L(470,180+i*30,482,170+i*30,'#9fb0cc',2);
  for(let k=0;k<3;k++){g.strokeStyle='rgba(88,107,194,'+((right?.8:.5)-k*.18)+')';g.lineWidth=3;g.beginPath();if(right)g.arc(x-60-k*14,245,60,-1,1);else g.arc(x+60+k*14,245,60,Math.PI-1,Math.PI+1);g.stroke()}
  drawLabel(right?'Sound goes out':'The echo comes back',190,190);drawLabel('Echo time = 2 × distance ÷ speed',150,345);
 }else if(V==='resonance-tube'){const amp=.25+.75*Math.exp(-Math.pow((normalized-.5)/.2,2));
  g.strokeStyle='#6d83a8';g.lineWidth=5;g.beginPath();g.moveTo(120,200);g.lineTo(480,200);g.moveTo(120,300);g.lineTo(480,300);g.moveTo(120,200);g.lineTo(120,300);g.stroke();
  g.setLineDash([5,5]);g.strokeStyle='#b9c8e2';g.lineWidth=2;g.beginPath();for(let x=120;x<=480;x+=6){const env=Math.sin(1.5*Math.PI*(x-120)/360)*amp*40;x===120?g.moveTo(x,250-env):g.lineTo(x,250-env)}g.stroke();g.beginPath();for(let x=120;x<=480;x+=6){const env=Math.sin(1.5*Math.PI*(x-120)/360)*amp*40;x===120?g.moveTo(x,250+env):g.lineTo(x,250+env)}g.stroke();g.setLineDash([]);
  for(let r=0;r<3;r++)for(let i=0;i<22;i++){const x0=130+i*16,env=Math.sin(1.5*Math.PI*(x0-120)/360);dot(x0+env*Math.sin(phase*4)*amp*14,222+r*28,3.5,accent)}
  rnd(488,205,16,90,3,'#8a99b5');drawLabel('Closed end: node',90,325);drawLabel('Open end: antinode',380,325);drawLabel('Biggest at resonance',230,352);
 }else if(V==='loudness-meter'){const A=10+normalized*60,h=40+normalized*130;
  rnd(54,205,24,80,4,'#6d83a8');g.fillStyle='#8a99b5';g.beginPath();g.moveTo(78,220);g.lineTo(112,190);g.lineTo(112,300);g.lineTo(78,270);g.fill();
  L(130,245,400,245,'#c3d0e6',2);g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let x=130;x<=400;x+=3){const y=245+Math.sin((x-130)*.12-phase*4)*A;x===130?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  rnd(470,150,36,180,6,'#e8eefb');rnd(470,330-h,36,h,6,h>130?'#c0394b':'#2f9d6a');drawLabel('Sound level',440,142);drawLabel('Bigger wave = louder sound',140,350);
 }else if(V==='float-sink'){const wy=200,by=335,f=.2+normalized*.8,bob=Math.sin(phase*1.5)*3;g.fillStyle='rgba(120,170,230,.3)';g.fillRect(100,wy,400,by-wy);L(100,wy,500,wy,'#5b86d6',3);L(100,by,500,by,'#8a99b5',4);
  rnd(140,wy-28+f*(by-wy-10)*f+bob,60,28,4,'#c79a5b');rnd(280,by-28,60,28,4,'#8a99b5');rnd(390,wy-12+bob,80,12,4,'#dc8a63');rnd(425,wy-36+bob,8,24,2,'#6d83a8');drawLabel('Depends on density',130,172);drawLabel('Stone sinks',270,352);drawLabel('Boat shape floats',390,172);
 }else if(V==='pour-flow'){const a=.25+normalized*.55,lv=pm(phase*.12,1),jx=170,jy=185;g.save();g.translate(jx,jy);g.rotate(a);rnd(-30,-40,60,70,8,'#9db3d4');rnd(-30,-40,60,10,4,'#7f9ad8');g.restore();
  g.strokeStyle='#5b86d6';g.lineWidth=5;g.beginPath();for(let i=0;i<=30;i++){const q=i/30,x=jx+30+q*(150+a*60),y=jy+10+q*q*150;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();
  rnd(380,260,120,80,10,'#eef4fc');g.fillStyle='rgba(120,170,230,.55)';g.fillRect(384,332-lv*55,112,8+lv*55);drawLabel('Water takes the shape of its container',60,352);drawLabel('Pours downhill',230,215);
 }else if(V==='air-space'){const dp=pm(phase*.15,1)*60*(.5+normalized*.6);g.fillStyle='rgba(120,170,230,.3)';g.fillRect(100,215,400,120);L(100,215,500,215,'#5b86d6',3);
  rnd(272,152+dp,66,Math.max(10,58-dp*.8),3,'rgba(255,255,255,.8)');g.strokeStyle='#8a99b5';g.lineWidth=4;g.beginPath();g.moveTo(270,250+dp);g.lineTo(270,150+dp);g.lineTo(340,150+dp);g.lineTo(340,250+dp);g.stroke();weekArrow(g,305,128,0,18+dp*.3,'#e69655');
  drawLabel('Air takes up space',360,200);drawLabel('Water cannot fill the cup',360,320);
 }else if(V==='displacement'){const dd=Math.min(1,pm(phase*.18,1.3)),sz=14+normalized*14,sy=140+dd*150,sub=Math.max(0,Math.min(1,(sy-215)/70)),lvl=250-sub*sz*1.2;
  g.fillStyle='rgba(120,170,230,.45)';g.fillRect(272,lvl,66,338-lvl);g.strokeStyle='#8a99b5';g.lineWidth=4;g.strokeRect(270,150,70,190);for(let i=0;i<6;i++)L(270,170+i*28,284,170+i*28,'#8a99b5',2);L(268,250,342,250,'#c0546b',2);
  dot(305,sy,sz*.7,'#8a99b5');drawLabel('Level rises by the stone\'s volume',360,230);drawLabel('Bigger stone: bigger rise',360,300);
 }else if(V==='hydraulic-press'){const w2=36+normalized*60,fl=34,fr=Math.min(120,fl*w2/36);g.fillStyle='rgba(120,170,230,.45)';g.fillRect(150,290,300,45);g.fillRect(150,230,36,60);g.fillRect(432-w2/2,230,w2,60);
  rnd(146,222,44,10,2,'#6d83a8');rnd(432-w2/2-4,222,w2+8,10,2,'#6d83a8');weekArrow(g,168,170,0,fl*(.8+.2*Math.sin(phase*2)),'#e69655');weekArrow(g,432,220,0,-fr*.8,'#2f7d4f');drawLabel('Small force',110,160);drawLabel('Large force',380,160);drawLabel('Same pressure everywhere in the fluid',150,356);
 }else if(V==='pressure-depth'){const wt=165+(1-normalized)*40,gy=342;g.fillStyle='rgba(120,170,230,.4)';g.fillRect(140,wt,120,gy-wt-2);g.strokeStyle='#8a99b5';g.lineWidth=4;g.strokeRect(140,150,120,gy-150);L(120,gy,540,gy,'#9fb5d1',3);
  for(const yh of [235,275,315]){if(yh<wt+12)continue;const R=60+(yh-wt)*1.5;g.strokeStyle='#5b86d6';g.lineWidth=3;g.beginPath();for(let i=0;i<=20;i++){const q=i/20,x=260+q*R,y=yh+(gy-yh)*q*q;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();dot(260,yh,4,'#26426f')}
  drawLabel('Deeper hole: stronger jet',290,190);drawLabel('Pressure grows with depth',290,230);
 }else if(V==='convection-cell'){const hot=.4+normalized*.6;rnd(120,170,360,170,8,'#eef4fc');rnd(300,330,60,14,3,'#e0642b');
  for(let i=0;i<4;i++){const u=pm(phase*.3+i/4,1),a=u*2*Math.PI,x=300+Math.cos(a+Math.PI)*110*(hot),y=250-Math.sin(a+Math.PI)*70;dot(x,y,7,i%2?'#e0642b':'#5b86d6')}
  g.strokeStyle='#9db3d4';g.lineWidth=2;g.beginPath();g.ellipse(300,250,110*hot,70,0,0,7);g.stroke();weekArrow(g,300,300,0,-30,'#e0642b');drawLabel('Hot fluid rises',330,200);drawLabel('Cool fluid sinks',150,320);
 }else if(V==='wind-turbine'){const a=phase*(.8+normalized*2.2),hx=330,hy=210;L(hx,hy,hx,335,'#8a99b5',8);L(80,340,540,340,'#9fb5d1',3);rnd(hx-8,hy-8,24,16,4,'#6d83a8');
  for(let i=0;i<3;i++){const aa=a+i*2.0944;L(hx,hy,hx+Math.cos(aa)*95,hy+Math.sin(aa)*95,'#dfe7f5',9);L(hx,hy,hx+Math.cos(aa)*95,hy+Math.sin(aa)*95,'#8a99b5',2)}dot(hx,hy,8,'#6d83a8');
  for(let i=0;i<3;i++)weekArrow(g,70+pm(phase*.4+i/3,1)*70,190+i*38,50,0,'#9db3d4');drawLabel('Wind carries energy',60,172);drawLabel('Generator makes electricity',380,300);
 }else if(V==='energy-sources'){const sc=.5+normalized*.7,nm=['Coal','Gas','Solar','Wind'],vals=[100,60,8,5],cols=['#6d6d6d','#9a8a7a','#e0a13b','#4d9a6b'];
  L(80,330,520,330,'#9fb5d1',3);vals.forEach((v,i)=>{const h=v*1.3*sc*(.85+.15*Math.sin(phase*2+i));rnd(110+i*105,330-h,64,h,4,cols[i]);weekText(g,nm[i],118+i*105,347,70,'700 12px system-ui','#233e70',14,1)});drawLabel('CO₂ per unit of electricity',200,172);
 }else if(V==='sankey-efficiency'){const e=.3+normalized*.6,tw=70;L(70,245,250,245,'#9db3d4',tw);L(250,245-(tw*(1-e))/2,480,245-(tw*(1-e))/2,'#2f9d6a',tw*e);L(250,245+tw*e/2,380,325,'#c0546b',tw*(1-e));
  drawLabel('Energy in: 100%',70,190);drawLabel('Useful: '+Math.round(e*100)+'%',390,190);drawLabel('Wasted as heat',390,320);
 }else if(V==='work-distance'){const bx=110+pm(phase*.15,1)*260,fl=40+normalized*60;L(80,300,540,300,'#9fb5d1',4);rnd(bx,258,70,42,6,'#7f9ad8');weekArrow(g,bx+70,279,fl,0,'#e69655');
  L(110,318,bx,318,'#c0546b',2);rnd(110,324,Math.max(2,bx-110),fl*.28,2,'rgba(224,160,59,.6)');drawLabel('Work = force × distance',130,200);drawLabel('The shaded area is the work done',130,352);
 }else if(V==='kinetic-energy'){const s=.5+normalized*1.5,x=80+pm(phase*s*.12,1)*300;L(60,300,420,300,'#9fb5d1',4);rnd(x,262,70,32,6,'#7f9ad8');dot(x+16,300,8,'#6d83a8');dot(x+54,300,8,'#6d83a8');weekArrow(g,x+70,278,20+s*30,0,'#e69655');
  const h=Math.min(150,s*s*50);rnd(470,330-150,30,150,4,'#e8eefb');rnd(470,330-h,30,h,4,'#e69655');drawLabel('KE',470,352);drawLabel('Double the speed: 4× the energy',90,200);
 }else if(V==='potential-height'){const h=40+normalized*130,y=335-30-h*(.55+.45*Math.sin(phase)),pe=h*.9;L(80,335,400,335,'#9fb5d1',4);rnd(200,y,50,30,4,'#c79a5b');L(225,y+30,225,335,'#b9c8e2',2);weekArrow(g,150,y+15,0,-22,'#2f7d4f');
  rnd(470,335-150,30,150,4,'#e8eefb');rnd(470,335-pe,30,pe,4,'#4d79d6');drawLabel('PE',470,356);drawLabel('PE = mgh',280,200);drawLabel('Higher means more stored energy',250,300);
 }else if(V==='potential-curve'){const k=1+normalized,U=x=>{const q=(x-300)/120;return 250-70*(q*q*q*q-q*q*k*1.3)};g.strokeStyle='#6d83a8';g.lineWidth=4;g.beginPath();for(let x=130;x<=470;x+=4){const y=U(x);x===130?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  const bx=300+105*Math.sin(phase*.8),by=U(bx),sl=(U(bx+2)-U(bx-2))/4;dot(bx,by-11,10,accent);weekArrow(g,bx,by-11,-30,-sl*30,'#e69655');drawLabel('Ball rolls in the potential well',160,172);drawLabel('Force = minus the slope',160,352);
 }else if(V==='bounce-energy'){const e=.55+normalized*.35,h0=150,ws=[];let tot=0;for(let k=0;k<5;k++){const h=h0*Math.pow(e,2*k),w=110*Math.sqrt(h/h0);ws.push([tot,w,h]);tot+=w}
  L(70,335,540,335,'#9fb5d1',4);ws.forEach(([x0,w,h])=>{g.strokeStyle='rgba(88,107,194,.35)';g.lineWidth=2;g.beginPath();for(let i=0;i<=20;i++){const q=i/20,x=80+x0*(400/tot)+q*w*(400/tot),y=335-4*h*q*(1-q);i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()});
  const u=pm(phase*.12,1)*tot;let kk=0;while(kk<4&&u>ws[kk][0]+ws[kk][1])kk++;const q=Math.min(1,(u-ws[kk][0])/ws[kk][1]);dot(80+(ws[kk][0]+q*ws[kk][1])*(400/tot),335-4*ws[kk][2]*q*(1-q)-10,10,accent);drawLabel('Each bounce is lower',300,190);drawLabel('Some energy becomes heat and sound',200,352);
 }else if(V==='wave-anatomy'){const lam=70+normalized*90,A=45;L(60,245,540,245,'#c3d0e6',2);g.strokeStyle=accent;g.lineWidth=4;g.beginPath();for(let x=60;x<=540;x+=3){const y=245-Math.sin((x-60)*2*Math.PI/lam-phase*2)*A;x===60?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  weekArrow(g,100,325,lam,0,'#e69655');weekArrow(g,100+lam,325,-lam,0,'#e69655');weekArrow(g,525,245,0,-A,'#2f7d4f');weekArrow(g,525,245,0,A,'#2f7d4f');drawLabel('Wavelength',100,348);drawLabel('Amplitude',440,350);
 }else if(V==='standing-wave'){const n=1+Math.round(normalized*3),k=n*Math.PI/420;L(90,150,90,340,'#6d83a8',6);L(510,150,510,340,'#6d83a8',6);
  for(const d of [1,-1]){g.strokeStyle=d>0?'rgba(88,107,194,.4)':'rgba(224,160,59,.5)';g.lineWidth=2;g.beginPath();for(let x=90;x<=510;x+=4){const y=245-Math.sin(k*(x-90)-d*phase*2)*30;x===90?g.moveTo(x,y):g.lineTo(x,y)}g.stroke()}
  g.strokeStyle=accent;g.lineWidth=4;g.beginPath();for(let x=90;x<=510;x+=4){const y=245-(Math.sin(k*(x-90)-phase*2)+Math.sin(k*(x-90)+phase*2))*30;x===90?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  for(let i=0;i<=n;i++)dot(90+i*420/n,245,4.5,'#26426f');drawLabel('Dots are nodes: no motion',130,352);drawLabel('Two travelling waves make a standing wave',100,190);
 }else if(V==='em-spectrum'){const nm=['Radio','Micro','IR','Visible','UV','X-ray','Gamma'],cols=['#9aa7bd','#b79adf','#d9586b','#5fae6f','#7a6df0','#4d79d6','#26426f'];
  nm.forEach((n,i)=>{rnd(64+i*66,250,62,46,4,cols[i]);weekText(g,n,70+i*66,278,56,'700 11px system-ui','#ffffff',13,1)});weekArrow(g,64+normalized*6*66+31,222,0,24,'#e69655');
  g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let x=64;x<=520;x+=2){const q=(x-64)/456,wl=36-q*30,y=190+Math.sin((x-64)*2*Math.PI/Math.max(5,wl)-phase*3)*14;x===64?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();drawLabel('Long wavelength, low energy',64,325);drawLabel('Short wavelength, high energy',330,325);
 }else if(V==='polarization'){const th=normalized*Math.PI/2,i2=Math.cos(th)*Math.cos(th);
  for(let i=0;i<5;i++){const a=i*Math.PI/5+phase*.2;L(110-Math.cos(a)*22,245-Math.sin(a)*22,110+Math.cos(a)*22,245+Math.sin(a)*22,'#9db3d4',3)}
  rnd(200,170,12,150,3,'#8a99b5');g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let x=215;x<=335;x+=3){const y=245-Math.sin(x*.12-phase*4)*35;x===215?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  g.save();g.translate(350,245);g.rotate(-th);rnd(-6,-75,12,150,3,'#8a99b5');g.restore();g.strokeStyle='#e69655';g.lineWidth=3;g.beginPath();for(let x=370;x<=490;x+=3){const y=245-Math.sin(x*.12-phase*4)*35*Math.cos(th);x===370?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  rnd(510,170,24,150,4,'#e8eefb');rnd(510,320-150*i2,24,150*i2,4,'#e69655');drawLabel('Unpolarised light',64,335);drawLabel('Turn the second filter: dimmer',250,352);
 }else if(V==='phasor'){const cx0=170,cy0=245,R=80,a=phase*(1+normalized*2);g.strokeStyle='#b9c8e2';g.lineWidth=2;g.beginPath();g.arc(cx0,cy0,R,0,7);g.stroke();L(cx0-100,cy0,cx0+100,cy0,'#c3d0e6',1.5);L(cx0,cy0-100,cx0,cy0+100,'#c3d0e6',1.5);
  const px=cx0+Math.cos(a)*R,py=cy0-Math.sin(a)*R;weekArrow(g,cx0,cy0,Math.cos(a)*R,-Math.sin(a)*R,accent);dot(px,py,6,'#e69655');L(px,py,330,py,'#e69655',1.5);L(330,150,330,340,'#c3d0e6',1.5);
  g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let i=0;i<=170;i+=3){const y=cy0-Math.sin(a-i*.045)*R;i?g.lineTo(330+i,y):g.moveTo(330,y)}g.stroke();dot(330,py,5,'#e69655');drawLabel('Rotating phasor',90,352);drawLabel('Its height traces a sine wave',340,352);
 }else if(V==='fourier-sum'){const N=1+Math.round(normalized*6);g.setLineDash([6,5]);g.strokeStyle='#b9c8e2';g.lineWidth=2;g.beginPath();for(let px=70;px<=530;px+=2){const x=(px-70)/55-phase*.3,y=245-Math.sign(Math.sin(x))*50;px===70?g.moveTo(px,y):g.lineTo(px,y)}g.stroke();g.setLineDash([]);
  g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let px=70;px<=530;px+=2){const x=(px-70)/55-phase*.3;let s=0;for(let k=1;k<=N;k++)s+=Math.sin((2*k-1)*x)/(2*k-1);const y=245-s*4/Math.PI*50;px===70?g.moveTo(px,y):g.lineTo(px,y)}g.stroke();drawLabel(N+' harmonic'+(N>1?'s':'')+' added up',64,335);drawLabel('More harmonics: closer to the square wave',64,355);
 }else if(V==='em-wave'){for(let x=90;x<=500;x+=10){const e=Math.sin(x*.14-phase*4)*50,b=Math.sin(x*.14-phase*4)*40;L(x,245,x,245-e,'#d9586b',2);L(x,245,x+b*.7,245+b*.7,'#4d79d6',2)}
  L(80,245,520,245,'#8a99b5',2);weekArrow(g,90,335,120,0,'#26426f');drawLabel('E field (up and down)',70,185);drawLabel('B field (at right angles)',300,185);drawLabel('Travels at the speed of light',240,352);
 }else if(V==='antenna-radiation'){const cx0=300,cy0=245;for(let k=0;k<6;k++){const r=pm(phase*30+k*28,168)+8;g.strokeStyle='rgba(88,107,194,'+Math.max(.1,.7-r/260)+')';g.lineWidth=2;g.beginPath();g.arc(cx0,cy0,r,-1.1,1.1);g.stroke();g.beginPath();g.arc(cx0,cy0,r,Math.PI-1.1,Math.PI+1.1);g.stroke()}
  L(cx0,cy0-60,cx0,cy0+60,'#6d83a8',6);dot(cx0,cy0+Math.sin(phase*4)*45,7,'#c0546b');drawLabel('Oscillating charge radiates',330,185);drawLabel('Strongest sideways, none along the antenna',60,352);
 }else if(V==='dispersion-packet'){const sp=.6+normalized*.6,c=130+pm(phase*25*sp,300);g.strokeStyle='#e69655';g.lineWidth=2;g.setLineDash([5,5]);g.beginPath();for(let x=60;x<=540;x+=3){const y=245-60*Math.exp(-Math.pow((x-c)/55,2));x===60?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();g.setLineDash([]);
  g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let x=60;x<=540;x+=2){const y=245-60*Math.exp(-Math.pow((x-c)/55,2))*Math.sin((x-60)*.3-phase*6*(1+normalized));x===60?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();drawLabel('Envelope: group speed',64,335);drawLabel('Crests: phase speed',64,355);
 }else if(V==='magnet-sticks'){const items=[['Nail',1],['Clip',1],['Wood',0],['Plastic',0]],mx=130+pm(phase*.12,1)*340;
  items.forEach(([n,m],i)=>{const x=130+i*110,near=Math.abs(mx-x)<45,lift=m&&near?30+normalized*30:0;rnd(x-24,310-lift,48,16,3,m?'#8a99b5':'#c79a5b');weekText(g,n+(m?' ✓':' ✗'),x-30,345,70,'700 12px system-ui',m?'#2f7d4f':'#c0546b',14,1)});
  rnd(mx-34,190,68,28,4,'#dc6375');rnd(mx,190,34,28,4,'#698fdb');drawLabel('A magnet pulls iron and steel',64,172);
 }else if(V==='magnet-poles'){const att=pm(phase*.15,2)<1,u=Math.sin(pm(phase*.15,1)*Math.PI),gap=att?150-u*100:60+u*90,xl=300-gap/2-110,xr=300+gap/2;
  rnd(xl,225,55,36,4,'#dc6375');rnd(xl+55,225,55,36,4,'#698fdb');rnd(xr,225,55,36,4,att?'#dc6375':'#698fdb');rnd(xr+55,225,55,36,4,att?'#698fdb':'#dc6375');
  weekText(g,'N',xl+22,249,20,'800 15px system-ui','#fff',16,1);weekText(g,'S',xl+77,249,20,'800 15px system-ui','#fff',16,1);weekText(g,att?'N':'S',xr+22,249,20,'800 15px system-ui','#fff',16,1);weekText(g,att?'S':'N',xr+77,249,20,'800 15px system-ui','#fff',16,1);
  if(att){weekArrow(g,xl+112,243,gap/2-6,0,'#e69655');weekArrow(g,xr-2,243,-(gap/2-6),0,'#e69655')}else{weekArrow(g,xl+108,205,-30,0,'#e69655');weekArrow(g,xr+2,205,30,0,'#e69655')}
  drawLabel(att?'Opposite poles attract':'Same poles repel',200,190);
 }else if(V==='compass-earth'){const cx0=250,cy0=250,R=70;g.strokeStyle='#b9c8e2';g.lineWidth=2;for(let i=1;i<=3;i++){g.beginPath();g.ellipse(cx0,cy0,R+i*30,R+i*32,0,0,7);g.stroke()}dot(cx0,cy0,R,'#5b86d6');dot(cx0,cy0,R-30,'#7fcf9f');L(cx0,cy0-R-30,cx0,cy0+R+30,'#8a99b5',3);
  const px=450,py=250,a=Math.sin(phase*.8)*.25*(1.2-normalized);dot(px,py,24,'#ffffff');g.strokeStyle='#8a99b5';g.lineWidth=2;g.beginPath();g.arc(px,py,24,0,7);g.stroke();g.save();g.translate(px,py);g.rotate(a);g.fillStyle='#dc3b4a';g.beginPath();g.moveTo(0,-20);g.lineTo(-6,0);g.lineTo(6,0);g.fill();g.fillStyle='#26426f';g.beginPath();g.moveTo(0,20);g.lineTo(-6,0);g.lineTo(6,0);g.fill();g.restore();
  drawLabel('Earth is a giant magnet',120,185);drawLabel('The compass points north',360,300);
 }else if(V==='wire-field'){const cx0=300,cy0=245,n=2+Math.round(normalized*3);for(let i=1;i<=n;i++){const r=26+i*26;g.strokeStyle='rgba(88,107,194,.5)';g.lineWidth=2;g.beginPath();g.arc(cx0,cy0,r,0,7);g.stroke();const a=phase*1.2/i+i;weekArrow(g,cx0+Math.cos(a)*r,cy0+Math.sin(a)*r,-Math.sin(a)*14,Math.cos(a)*14,'#4d79d6')}
  dot(cx0,cy0,12,'#e69655');dot(cx0,cy0,4,'#26426f');drawLabel('Current out of the page',380,185);drawLabel('Field circles around the wire',60,352);
 }else if(V==='magnet-pull'){const mx=140+pm(phase*.12,1)*300;rnd(80,255,420,14,2,'#e8d9b0');rnd(mx-30,200,60,26,4,'#dc6375');rnd(mx,200,30,26,4,'#698fdb');dot(mx,284+Math.sin(phase*3)*2,6,'#8a99b5');
  for(let i=0;i<5;i++){const x=120+i*80;if(Math.abs(x-mx)>20)dot(x,318,6,'#8a99b5')}drawLabel('The magnet pulls through the paper',80,185);drawLabel('The clip follows the magnet',80,352);
 }else if(V==='lorentz-path'){const r=40+normalized*70,cx0=300,cy0=245,a=phase*1.2;for(let x=90;x<=510;x+=45)for(let y=150;y<=340;y+=38){L(x-4,y-4,x+4,y+4,'#b9c8e2',1.5);L(x-4,y+4,x+4,y-4,'#b9c8e2',1.5)};
  g.strokeStyle='rgba(88,107,194,.4)';g.lineWidth=2;g.beginPath();g.arc(cx0,cy0,r,0,7);g.stroke();const px=cx0+Math.cos(a)*r,py=cy0+Math.sin(a)*r;dot(px,py,9,accent);weekArrow(g,px,py,-Math.sin(a)*42,Math.cos(a)*42,'#e69655');weekArrow(g,px,py,-Math.cos(a)*34,-Math.sin(a)*34,'#c0546b');
  drawLabel('Field into the page (×)',360,172);drawLabel('Force is sideways, so the path curves',60,352);
 }else if(V==='magnet-domains'){const p=normalized;for(let r=0;r<5;r++)for(let c=0;c<9;c++){const i=r*9+c,dom=(c<3?0:c<6?1:2)+(r<2?0:3),base=(rh(dom,7)+.5)*Math.PI*2,ang=base*(1-p),x=90+c*46,y=165+r*38;rnd(x-18,y-15,36,30,5,(dom%2)?'#e9eefb':'#f3ecdc');g.save();g.translate(x,y);g.rotate(ang);weekArrow(g,-9,0,18,0,'#c0394b');g.restore()}
  drawLabel('Domains point different ways',60,355);drawLabel('A strong field lines them up',330,355);
 }else if(V==='simple-circuit'){const closed=pm(phase*.12,2)<1.2,rp=u=>{u=pm(u,1)*1060;if(u<380)return[110+u,170];u-=380;if(u<150)return[490,170+u];u-=150;if(u<380)return[490-u,320];u-=380;return[110,320-u]};
  g.strokeStyle='#6d83a8';g.lineWidth=4;g.beginPath();g.moveTo(240,320);g.lineTo(110,320);g.lineTo(110,170);g.lineTo(490,170);g.lineTo(490,320);g.lineTo(340,320);g.stroke();L(240,320,closed?340:300,closed?320:285,'#2f7d4f',4);
  rnd(98,222,24,46,3,'#ffffff');L(98,236,122,236,'#26426f',3);L(104,252,116,252,'#26426f',9);g.fillStyle=closed?'rgba(255,214,90,.95)':'rgba(255,214,90,.12)';g.beginPath();g.arc(300,170,24,0,7);g.fill();g.strokeStyle='#8a99b5';g.lineWidth=3;g.stroke();
  if(closed)for(let i=0;i<10;i++){const q=rp(i/10+phase*.04);dot(q[0],q[1],5,'#e69655')}drawLabel(closed?'Switch closed: the bulb lights':'Switch open: no current',200,352);drawLabel('Battery',46,215);drawLabel('Bulb',276,138);
 }else if(V==='conductor-test'){const cond=pm(phase*.12,2)<1,rp=u=>{u=pm(u,1)*1060;if(u<380)return[110+u,170];u-=380;if(u<150)return[490,170+u];u-=150;if(u<380)return[490-u,320];u-=380;return[110,320-u]};
  g.strokeStyle='#6d83a8';g.lineWidth=4;g.beginPath();g.moveTo(240,320);g.lineTo(110,320);g.lineTo(110,170);g.lineTo(490,170);g.lineTo(490,320);g.lineTo(360,320);g.stroke();rnd(240,308,120,24,4,cond?'#e0a13b':'#9aa7bd');
  g.fillStyle=cond?'rgba(255,214,90,.95)':'rgba(255,214,90,.12)';g.beginPath();g.arc(300,170,24,0,7);g.fill();g.strokeStyle='#8a99b5';g.lineWidth=3;g.stroke();if(cond)for(let i=0;i<10;i++){const q=rp(i/10+phase*.04);dot(q[0],q[1],5,'#e69655')}
  drawLabel(cond?'Metal test piece: conductor':'Plastic test piece: insulator',180,352);drawLabel('Bulb lights only if current flows',150,205);
 }else if(V==='ohm-graph'){const R=.4+normalized*1.6;L(120,330,120,160,'#9fb5d1',2);L(120,330,500,330,'#9fb5d1',2);g.strokeStyle=accent;g.lineWidth=3;g.beginPath();g.moveTo(120,330);g.lineTo(500,330-Math.min(170,380*R*.3));g.stroke();
  const u=pm(phase*.15,1),px=120+u*380,py=330-Math.min(170,u*380*R*.3);dot(px,py,6,'#e69655');L(px,py,px,330,'#e69655',1.5);L(120,py,px,py,'#e69655',1.5);drawLabel('Voltage (V)',130,172);drawLabel('Current (I)',420,352);drawLabel('Slope = resistance R = V ÷ I',260,200);
 }else if(V==='power-bars'){const dev=[['LED',9],['Phone',12],['Kettle',150],['Heater',200]],sc=.6+normalized*.5;L(80,330,520,330,'#9fb5d1',3);dev.forEach(([n,p],i)=>{const h=p*.65*sc*(.92+.08*Math.sin(phase*2+i));rnd(110+i*105,330-h,60,h,4,i<2?'#4d9a6b':'#dc8a63');weekText(g,n,116+i*105,348,66,'700 12px system-ui','#233e70',14,1)});drawLabel('Power: energy used each second',150,172);
 }else if(V==='kirchhoff'){const a=50+normalized*40,b=45,o=a+b,o1=o*.6,o2=o-o1,l1=60+a*1.2,l2=60+b*1.2,l3=60+o1*1.2,l4=60+o2*1.2;dot(300,245,10,'#26426f');
  weekArrow(g,300-l1,205,l1-14,32,'#4d79d6');weekArrow(g,300-l2,285,l2-14,-32,'#4d79d6');weekArrow(g,314,238,l3,-30,'#e69655');weekArrow(g,314,254,l4,32,'#e69655');drawLabel('Current in = current out',200,172);drawLabel('At a junction the currents add up',150,352);
 }else if(V==='drift-electrons'){const sp=.4+normalized*1.4;rnd(100,200,400,90,10,'#eef4fc');for(let r=0;r<3;r++)for(let c=0;c<9;c++)dot(130+c*44,220+r*28,6,'#c9d6ea');
  for(let i=0;i<14;i++){const x=100+pm(i*53+phase*sp*20+Math.sin(phase*3+i)*6,400),y=215+((i*37)%70)+Math.sin(phase*4+i*2)*5;dot(x,y,4.5,accent)}weekArrow(g,120,320,160*sp*.7,0,'#e69655');drawLabel('Electrons drift along the wire',100,185);drawLabel('Bigger voltage: faster drift',100,352);
 }else if(V==='rc-filter'){const f=.3+normalized*3,A=45,Ao=A/Math.sqrt(1+f*f);L(80,200,520,200,'#d5dcea',1.5);L(80,300,520,300,'#d5dcea',1.5);g.strokeStyle='#9db3d4';g.lineWidth=3;g.beginPath();for(let x=80;x<=520;x+=3){const y=200-Math.sin(x*.05*(1+f)-phase*4)*A;x===80?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let x=80;x<=520;x+=3){const y=300-Math.sin(x*.05*(1+f)-phase*4-.6)*Ao;x===80?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();drawLabel('Input signal',90,172);drawLabel('Output: higher frequencies are cut',90,350);
 }else if(V==='diode-iv'){const th=.5*(.6+normalized*.6),Y=v=>290-(v<th?0:Math.min(130,Math.pow(v-th,2)*160));L(120,330,120,160,'#9fb5d1',2);L(80,290,520,290,'#9fb5d1',2);g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let x=100;x<=500;x+=3){const y=Y((x-300)/100);x===100?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  const px=pm(phase*40,400)+100;dot(px,Y((px-300)/100),6,'#e69655');drawLabel('Current flows one way only',330,172);drawLabel('Voltage across the diode',330,352);
 }else if(V==='resonance-swing'){const fr=.5+normalized,amp=.15+.85*Math.exp(-Math.pow((fr-1)/.25,2)),a=Math.sin(phase*2)*amp*.7,px=240,py=160,Ln=140;L(px-80,py,px+80,py,'#6d83a8',6);const bx=px+Math.sin(a)*Ln,by=py+Math.cos(a)*Ln;L(px,py,bx,by,'#8a99b5',3);dot(bx,by,13,accent);
  L(400,330,540,330,'#c3d0e6',1.5);g.strokeStyle='#9db3d4';g.lineWidth=3;g.beginPath();for(let x=400;x<=540;x+=3){const f=.5+(x-400)/140,am=.15+.85*Math.exp(-Math.pow((f-1)/.25,2));x===400?g.moveTo(x,330-am*100):g.lineTo(x,330-am*100)}g.stroke();dot(400+(fr-.5)*140,330-amp*100,6,'#e69655');
  drawLabel('Push at the natural frequency: big swings',60,352);drawLabel('Response',430,205);
 }else if(V==='torque-wrench'){const d=100+normalized*220,a=Math.sin(phase)*.06;g.save();g.translate(170,250);g.rotate(a);rnd(-20,-9,d+50,18,8,'#8a99b5');g.restore();dot(170,250,16,'#6d83a8');dot(170,250,6,'#26426f');
  weekArrow(g,170+d,215,0,34,'#e69655');g.strokeStyle='#2f7d4f';g.lineWidth=3;g.beginPath();g.arc(170,250,36,-2.4,-.7);g.stroke();weekArrow(g,170+36*Math.cos(-.7),250+36*Math.sin(-.7),8,10,'#2f7d4f');drawLabel('Torque = force × distance',250,185);drawLabel('A longer handle gives more turning effect',130,352);
 }else if(V==='angular-speed'){const cx0=300,cy0=245,R=95,a=phase*(1+normalized*3);dot(cx0,cy0,R,'#e8eefb');g.strokeStyle='#9db3d4';g.lineWidth=3;g.beginPath();g.arc(cx0,cy0,R,0,7);g.stroke();for(let i=0;i<4;i++)L(cx0,cy0,cx0+Math.cos(a+i*Math.PI/2)*R,cy0+Math.sin(a+i*Math.PI/2)*R,'#9db3d4',2);
  for(const r of [40,88]){const px=cx0+Math.cos(a)*r,py=cy0+Math.sin(a)*r;dot(px,py,7,accent);weekArrow(g,px,py,-Math.sin(a)*r*.6,Math.cos(a)*r*.6,'#e69655')}drawLabel('Same angular speed ω',60,172);drawLabel('The outer point moves faster',360,352);
 }else if(V==='skater-spin'){const cx0=300,cy0=245,r=20+normalized*55+Math.sin(phase*.8)*8,w=phase*3*Math.pow(70/r,2)*.4;dot(cx0,cy0,16,'#dc8a63');for(const s of [-1,1]){const ex=cx0+Math.cos(w)*r*s,ey=cy0+Math.sin(w)*r*s;L(cx0,cy0,ex,ey,'#dc8a63',6);dot(ex,ey,7,'#6d83a8')}
  g.setLineDash([5,5]);g.strokeStyle='#b9c8e2';g.lineWidth=2;g.beginPath();g.arc(cx0,cy0,r,0,7);g.stroke();g.setLineDash([]);drawLabel('Arms in: spins faster',60,172);drawLabel('Arms out: spins slower (L is conserved)',60,352);
 }else if(V==='centre-of-mass'){const m2=14+normalized*26,x1=170,x2=430,com=(x1*20+x2*m2)/(20+m2);L(120,250,480,250,'#8a99b5',8);rnd(x1-20,250-40,40,40,4,'#7f9ad8');rnd(x2-m2,250-m2*2,m2*2,m2*2,4,'#dc8a63');
  g.fillStyle='#6d83a8';g.beginPath();g.moveTo(com,258);g.lineTo(com-26,320);g.lineTo(com+26,320);g.closePath();g.fill();L(com-8,244,com+8,260,'#c0394b',3);L(com+8,244,com-8,260,'#c0394b',3);drawLabel('Balance point = centre of mass',120,185);drawLabel('It moves toward the heavier mass',120,352);
 }else if(V==='coupled-pendulums'){const k=.1*(1+normalized*3),a1=Math.cos(phase*k)*Math.sin(phase*2),a2=Math.sin(phase*k)*Math.sin(phase*2);L(150,160,450,160,'#6d83a8',6);const p=[[210,a1],[390,a2]],bs=p.map(([x,a])=>[x+Math.sin(a*.6)*130,160+Math.cos(a*.6)*130]);
  p.forEach(([x],i)=>{L(x,160,bs[i][0],bs[i][1],'#8a99b5',3);dot(bs[i][0],bs[i][1],14,i?'#dc8a63':accent)});g.strokeStyle='#9db3d4';g.lineWidth=2;g.beginPath();g.moveTo(bs[0][0],260);for(let i=1;i<14;i++)g.lineTo(bs[0][0]+(bs[1][0]-bs[0][0])*i/14,260+(i%2?-8:8));g.lineTo(bs[1][0],260);g.stroke();drawLabel('Energy passes back and forth',150,340);
 }else if(V==='phase-portrait'){const cx0=300,cy0=250,asp=.6+normalized*.8;L(120,cy0,480,cy0,'#c3d0e6',1.5);L(cx0,150,cx0,345,'#c3d0e6',1.5);for(let i=1;i<=4;i++){g.strokeStyle='rgba(88,107,194,.4)';g.lineWidth=2;g.beginPath();g.ellipse(cx0,cy0,i*38,i*38*asp,0,0,7);g.stroke()}
  const a=phase*1.1,r=3*38;dot(cx0+Math.cos(a)*r,cy0+Math.sin(a)*r*asp,7,accent);drawLabel('Position',440,268);drawLabel('Momentum',310,172);drawLabel('Each loop is one energy',130,352);
 }else if(V==='least-action'){const A=[90,320],hs=[40,80,120,160,200],best=120+normalized*60;hs.forEach(h=>{g.strokeStyle='rgba(88,107,194,.25)';g.lineWidth=2;g.beginPath();for(let i=0;i<=30;i++){const q=i/30,x=A[0]+q*420,y=320-4*h*q*(1-q)*.8;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()});
  g.strokeStyle=accent;g.lineWidth=4;g.beginPath();for(let i=0;i<=30;i++){const q=i/30,x=A[0]+q*420,y=320-4*best*q*(1-q)*.8;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();const u=pm(phase*.2,1);dot(90+u*420,320-4*best*u*(1-u)*.8,8,'#e69655');dot(90,320,5,'#26426f');dot(510,320,5,'#26426f');drawLabel('Many possible paths',330,185);drawLabel('The real path makes the action smallest',90,352);
 }else if(V==='equations-board'){rnd(80,150,440,200,10,'#1f3a2f');const eq=['F = ma','E = ½mv² + U','∇·E = ρ/ε₀','∂²ψ/∂t² = c²∇²ψ'],n=1+Math.floor(pm(phase*.6,4));eq.forEach((s,i)=>{if(i<n)weekText(g,s,110,195+i*38,380,'700 24px ui-monospace,monospace','#e8f5e8',28,1)});drawLabel('Write the governing equations',90,360);
 }else if(V==='symmetry-shapes'){const n=3+Math.round(normalized*3),cx0=300,cy0=245,R=80,a=Math.floor(pm(phase*.5,n))*2*Math.PI/n;for(let k=0;k<2;k++){g.strokeStyle=k?accent:'rgba(88,107,194,.3)';g.lineWidth=k?4:2;g.beginPath();for(let i=0;i<=n;i++){const t2=(k?a:0)+i*2*Math.PI/n-Math.PI/2;i?g.lineTo(cx0+Math.cos(t2)*R,cy0+Math.sin(t2)*R):g.moveTo(cx0+Math.cos(t2)*R,cy0+Math.sin(t2)*R)}g.stroke()}
  g.setLineDash([5,5]);L(cx0,150,cx0,345,'#9fb0cc',2);g.setLineDash([]);drawLabel(n+'-fold rotation symmetry',100,185);drawLabel('It looks the same after the turn',100,352);
 }else if(V==='approximation-series'){const ord=1+Math.round(normalized*2);L(80,250,520,250,'#c3d0e6',1.5);L(300,150,300,345,'#c3d0e6',1.5);const f=[x=>Math.sin(x),x=>x,x=>x-x*x*x/6,x=>x-x*x*x/6+Math.pow(x,5)/120];
  g.strokeStyle='#26426f';g.lineWidth=3;g.beginPath();for(let px=90;px<=510;px+=3){const x=(px-300)/55,y=250-f[0](x)*70;px===90?g.moveTo(px,y):g.lineTo(px,y)}g.stroke();g.strokeStyle=accent;g.lineWidth=3;g.beginPath();let st=true;for(let px=90;px<=510;px+=3){const x=(px-300)/55,y=250-f[ord](x)*70;if(y<150||y>345){st=true;continue}st?g.moveTo(px,y):g.lineTo(px,y);st=false}g.stroke();
  drawLabel('Dark: sin x. Coloured: approximation',90,172);drawLabel('More terms stay accurate for longer',90,352);
 }else if(V==='limits-plot'){L(100,330,100,160,'#9fb5d1',2);L(100,330,520,330,'#9fb5d1',2);g.setLineDash([6,5]);L(100,190,520,190,'#c0546b',2);g.setLineDash([]);g.strokeStyle=accent;g.lineWidth=4;g.beginPath();for(let px=100;px<=520;px+=3){const x=(px-100)/80,y=330-140*x/(1+x);px===100?g.moveTo(px,y):g.lineTo(px,y)}g.stroke();
  const x0=pm(phase*.5,5),py=330-140*x0/(1+x0);dot(100+x0*80,py,7,'#e69655');L(100,330,230,330-140*1.6*.62,'rgba(47,125,79,.5)',2);drawLabel('Large x: approaches the limit',250,172);drawLabel('Small x: a straight line',250,352);
 }else if(V==='error-bars-plot'){const e=8+normalized*28;L(100,330,100,160,'#9fb5d1',2);L(100,330,520,330,'#9fb5d1',2);L(100,320,500,190,'#e69655',3);for(let i=0;i<7;i++){const x=130+i*55,y=316-i*20+rh(i,9)*e*1.3;L(x,y-e,x,y+e,'#26426f',2);L(x-5,y-e,x+5,y-e,'#26426f',2);L(x-5,y+e,x+5,y+e,'#26426f',2);dot(x,y,5,accent)}
  drawLabel('Error bars show the uncertainty',130,172);drawLabel('The line fits within the bars',130,352);
 }else if(V==='wave-packet'){const sx=25+normalized*55,sp=3600/sx;for(const [y0,s,col] of [[200,sx,accent],[320,sp/2.2,'#e69655']]){L(80,y0,520,y0,'#c3d0e6',1.5);g.strokeStyle=col;g.lineWidth=3;g.beginPath();for(let x=80;x<=520;x+=3){const y=y0-52*Math.exp(-Math.pow((x-300)/s,2));x===80?g.moveTo(x,y):g.lineTo(x,y)}g.stroke()}
  drawLabel('Position spread',90,172);drawLabel('Momentum spread',90,262);drawLabel('Narrow in one means wide in the other',150,352);
 }else if(V==='numeric-steps'){const h=24+normalized*60,f=x=>Math.exp(x*.6);g.strokeStyle='#b9c8e2';g.lineWidth=3;g.setLineDash([6,5]);g.beginPath();for(let x=90;x<=510;x+=3){const y=330-f((x-90)/90)*22;x===90?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();g.setLineDash([]);L(90,330,90,160,'#9fb5d1',2);
  g.strokeStyle=accent;g.lineWidth=3;g.beginPath();let x=90,y=1;g.moveTo(90,330-22);while(x<510){const nx=Math.min(510,x+h),yy=y+.6*y*((nx-x)/90);g.lineTo(nx,330-yy*22);dot(nx,330-yy*22,3.5,'#e69655');x=nx;y=yy}g.stroke();drawLabel('Dashed: exact curve',110,172);drawLabel('Smaller steps follow the curve better',110,352);
 }else if(V==='chaos-attractor'){const rho=24+normalized*10;let x=1,y=1,z=1;const pts=[];for(let i=0;i<1400;i++){const dx=10*(y-x),dy=x*(rho-z)-y,dz=x*y-8/3*z;x+=dx*.006;y+=dy*.006;z+=dz*.006;if(i>100)pts.push([300+x*9,340-z*5.2])}
  g.strokeStyle='rgba(88,107,194,.55)';g.lineWidth=1.5;g.beginPath();pts.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke();const q=pts[Math.floor(pm(phase*80,pts.length))];dot(q[0],q[1],7,accent);drawLabel('A path that never repeats',360,172);drawLabel('Tiny changes grow: chaos',360,352);
 }else if(V==='monte-carlo-pi'){const N=20+Math.floor(pm(phase*.25,1)*220*(.4+normalized*.8));let inn=0;rnd(200,150,200,200,2,'#f6f9fd');g.strokeStyle='#9db3d4';g.lineWidth=2;g.beginPath();g.arc(200,350,200,-Math.PI/2,0);g.stroke();
  for(let i=0;i<N;i++){const px=rh(i,1)+.5,py=rh(i,2)+.5,ins=px*px+py*py<1;if(ins)inn++;dot(200+px*200,350-py*200,2.6,ins?accent:'#c0546b')}drawLabel('π ≈ '+(4*inn/Math.max(1,N)).toFixed(2)+'  ('+N+' points)',420,200);drawLabel('Random points estimate π',420,260);
 }else if(V==='particle-table'){const cols=[['u','c','t','#7a6df0'],['d','s','b','#7a6df0'],['e','μ','τ','#4d9a6b'],['νe','νμ','ντ','#4d9a6b']];cols.forEach((row,r)=>{for(let c=0;c<3;c++){rnd(100+c*66,160+r*46,60,40,6,row[3]);weekText(g,row[c],118+c*66,186+r*46,40,'800 16px system-ui','#ffffff',18,1)}});
  ['γ','g','W','Z','H'].forEach((b,i)=>{rnd(340+(i%2)*66,232+Math.floor(i/2)*42,60,38,6,'#e0a13b');weekText(g,b,362+(i%2)*66,256+Math.floor(i/2)*42,40,'800 16px system-ui','#ffffff',18,1)});const hi=Math.floor(pm(phase*.6,12));rnd(100+(hi%3)*66-3,160+Math.floor(hi/3)*46-3,66,46,8,'rgba(230,150,85,.35)');drawLabel('Matter',100,352);drawLabel('Forces and Higgs',210,352);
 }else if(V==='flock-arrows'){const al=normalized;for(let i=0;i<32;i++){const bx=90+((i*61+phase*14*(1+al))%420),by=165+((i*47)%170),ang=(1-al)*(rh(i,4)*6.28)+Math.sin(phase+i)*.15;weekArrow(g,bx,by,Math.cos(ang)*18,Math.sin(ang)*18,i%3?accent:'#e69655')}drawLabel('Each unit copies its neighbours',64,352);
 }else if(V==='sim-vs-data'){const off=2+normalized*22;L(100,330,100,160,'#9fb5d1',2);L(100,330,520,330,'#9fb5d1',2);g.strokeStyle='#e69655';g.lineWidth=3;g.beginPath();for(let x=100;x<=500;x+=3){const y=300-Math.sin((x-100)*.014)*110;x===100?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();
  for(let i=0;i<10;i++){const x=120+i*40,y=300-Math.sin((x-100)*.014)*110+off*(.6+.4*Math.sin(i))+rh(i,6)*10;dot(x,y,5,accent)}drawLabel('Line: simulation',130,172);drawLabel('Dots: measurements. The gap is the model error',130,352);
 }else if(V==='parallel-cores'){const n=1+Math.round(normalized*7);rnd(90,170,360,26,4,'#c9d6ea');weekText(g,'1 core: full time',100,189,300,'700 12px system-ui','#233e70',14,1);
  const w=360/n;rnd(90,230,w,26,4,accent);weekText(g,n+' cores: time ÷ '+n,100,249,300,'700 12px system-ui','#233e70',14,1);for(let i=0;i<8;i++)rnd(100+i*50,290,40,28,4,i<n?accent:'#e1e7f2');drawLabel('More cores: less time, but not endless',90,352);
 }else if(V==='thermometer'){const C=-20+normalized*120,h=20+(C+20)/120*150;rnd(290,160,20,175,10,'#e8eefb');rnd(293,330-h,14,h+6,6,'#e0432b');dot(300,338,18,'#e0432b');
  for(let i=0;i<=6;i++){const y=310-(i/6)*150;L(272,y,288,y,'#8a99b5',2);weekText(g,String(-20+i*20),240,y+4,30,'600 11px system-ui','#233e70',12,1)}drawLabel(C.toFixed(0)+' °C = '+(C*1.8+32).toFixed(0)+' °F = '+(C+273.15).toFixed(0)+' K',340,230);drawLabel('One temperature, three scales',340,270);
 }else if(V==='expansion'){const dL=normalized*34,x0=110,L0=300;L(60,270,540,270,'#9fb5d1',3);rnd(x0,236,L0+dL,28,3,'#8a99b5');rnd(450,224,40,50,3,'#6d83a8');rnd(70,224,40,50,3,'#6d83a8');for(let i=0;i<8;i++)rnd(x0+10+i*40,274,14,24,2,'#c79a5b');
  g.fillStyle='#f08a24';for(let i=0;i<4;i++){g.beginPath();g.moveTo(180+i*60,335);g.quadraticCurveTo(172+i*60+Math.sin(phase*4+i)*4,318,186+i*60,300);g.quadraticCurveTo(200+i*60,318,194+i*60,335);g.fill()}
  const gap=450-(x0+L0+dL);weekArrow(g,x0+L0+dL,215,Math.max(2,gap),0,'#e69655');drawLabel('Heated metal gets longer',130,185);drawLabel('Gaps leave room to expand',300,352);
 }else if(V==='heat-engine'){const w=14+normalized*26;rnd(200,150,200,40,8,'#e0643a');weekText(g,'Hot reservoir',246,176,120,'700 13px system-ui','#fff',16,1);rnd(200,320,200,36,8,'#5b86d6');weekText(g,'Cold reservoir',244,344,120,'700 13px system-ui','#fff',16,1);
  dot(300,252,34,'#e8eefb');g.strokeStyle='#6d83a8';g.lineWidth=3;g.beginPath();g.arc(300,252,34,0,7);g.stroke();weekText(g,'Engine',276,257,60,'700 12px system-ui','#233e70',14,1);L(300,194,300,216,'#e0643a',16);L(300,288,300,316,'#5b86d6',Math.max(8,16-w*.3));weekArrow(g,336,252,50+w,0,'#2f7d4f');drawLabel('Heat in',320,215);drawLabel('Waste heat out',320,308);drawLabel('Work out',430,242);
 }else if(V==='carnot-cycle'){const P=[[170,180],[300,215],[420,300],[250,270]],C=[[235,190],[380,235],[340,312],[190,225]];const seg=i=>{const a=P[i],b=P[(i+1)%4],c=C[i];return t=>[(1-t)*(1-t)*a[0]+2*(1-t)*t*c[0]+t*t*b[0],(1-t)*(1-t)*a[1]+2*(1-t)*t*c[1]+t*t*b[1]]};
  L(120,340,120,150,'#9fb5d1',2);L(120,340,520,340,'#9fb5d1',2);g.fillStyle='rgba(88,107,194,.15)';g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let i=0;i<4;i++){const f=seg(i);for(let k=0;k<=20;k++){const q=f(k/20);(i===0&&k===0)?g.moveTo(q[0],q[1]):g.lineTo(q[0],q[1])}}g.closePath();g.fill();g.stroke();
  const u=pm(phase*.25,4),i0=Math.floor(u),q=seg(i0)(u-i0);dot(q[0],q[1],7,'#e69655');drawLabel('Hot isotherm',150,172);drawLabel('Adiabatic',430,262);drawLabel('Area = work done',250,330);
 }else if(V==='rub-hands'){const s=Math.sin(phase*(3+normalized*5))*18,T=pm(phase*.1,1)*(.4+normalized*.6);rnd(190,180+s,70,160,18,'#e0a98b');rnd(250,200-s,70,160,18,'#e8b79c');for(let i=0;i<5;i++)dot(255+rh(i,2)*20,260+rh(i,3)*60,2+Math.abs(Math.sin(phase*6+i))*2,'#f0b43c');
  rnd(430,170,22,170,10,'#e8eefb');rnd(433,340-30-T*130,16,30+T*130,6,'#e0432b');dot(441,346,12,'#e0432b');drawLabel('Rubbing makes friction heat',70,172);drawLabel('The harder the rub, the warmer',70,352);
 }else if(V==='insulated-cups'){const tau=1+normalized*3;[[150,1,'Bare cup'],[400,tau,'Insulated cup']].forEach(([x,ta,n],i)=>{const T=Math.exp(-pm(phase*.12,1)*2/ta);rnd(x-40,200,80,100,8,'#eef4fc');if(i)rnd(x-46,196,92,108,10,'rgba(199,154,91,.5)');rnd(x-34,300-90*T,68,90*T,4,'rgba(224,100,58,'+(.3+.5*T)+')');weekText(g,n,x-40,322,110,'700 12px system-ui','#233e70',14,1);weekText(g,Math.round(20+60*T)+' °C',x-26,285,60,'700 12px system-ui','#233e70',14,1)});drawLabel('Insulation slows heat loss',200,185);
 }else if(V==='equilibrium-mix'){const d=40+normalized*60,u=Math.min(1,pm(phase*.15,1.3)),T1=70-u*d*.5,T2=70-d+u*d*.5;rnd(90,190,110,90,8,'#e0643a');rnd(240,190,110,90,8,'#5b86d6');g.globalAlpha=.6*(1-u);rnd(90,190,110,90,8,'#e0643a');g.globalAlpha=1;
  L(380,330,540,330,'#9fb5d1',2);L(380,330,380,170,'#9fb5d1',2);g.strokeStyle='#e0643a';g.lineWidth=3;g.beginPath();g.moveTo(380,330-70*1.6);g.lineTo(380+u*150,330-T1*1.6);g.stroke();g.strokeStyle='#5b86d6';g.beginPath();g.moveTo(380,330-(70-d)*1.6);g.lineTo(380+u*150,330-T2*1.6);g.stroke();drawLabel('Hot',120,305);drawLabel('Cold',266,305);drawLabel('They end at the same temperature',90,352);
 }else if(V==='entropy-mix'){const m=Math.min(1,pm(phase*.1,1.3)),spd=.5+normalized;rnd(110,170,380,170,6,'#f6f9fd');L(300,170,300,340,'rgba(138,153,181,'+(1-m)+')',3);
  for(let i=0;i<30;i++){const left=i<15,x0=left?190:410,x=x0+(rh(i,1)*2*180)*m*spd*.6+Math.sin(phase*3+i)*3,y=255+rh(i,2)*2*70+Math.cos(phase*3+i)*3;dot(Math.max(120,Math.min(480,x)),Math.max(180,Math.min(330,y)),6,left?'#d9586b':'#4d79d6')}drawLabel('Mixing is easy to do and hard to undo',110,352);
 }else if(V==='vt-graph'){const a=.3+normalized*1.2,tm=pm(phase*.15,1)*380,Y=t=>330-Math.min(165,t*a*.45);L(110,330,110,160,'#9fb5d1',2);L(110,330,520,330,'#9fb5d1',2);g.fillStyle='rgba(88,107,194,.25)';g.beginPath();g.moveTo(110,330);g.lineTo(110+tm,330);g.lineTo(110+tm,Y(tm));g.closePath();g.fill();
  g.strokeStyle=accent;g.lineWidth=3;g.beginPath();g.moveTo(110,330);g.lineTo(490,Y(380));g.stroke();dot(110+tm,Y(tm),6,'#e69655');drawLabel('Area under the line = distance',130,172);drawLabel('Slope = acceleration',300,352);
 }else if(V==='scatter-fit'){const m=.15+normalized*.5;L(110,330,110,160,'#9fb5d1',2);L(110,330,520,330,'#9fb5d1',2);for(let i=0;i<12;i++){const x=130+i*32,yl=320-(i*32)*m*.9,y=yl+rh(i,8)*38;L(x,y,x,yl,'rgba(192,84,107,.4)',2);dot(x,y,5,accent)}L(110,320,500,320-390*m*.9,'#e69655',3);drawLabel('Line of best fit',130,172);drawLabel('Gradient: how fast y changes with x',130,352);
 }else if(V==='repeat-measure'){const sd=8+normalized*34,n=3+Math.floor(pm(phase*.4,1)*14);L(100,250,520,250,'#e69655',2);let s=0;for(let i=0;i<n;i++){const o=rh(i,5)*2*sd;s+=o;dot(120+i*26,250+o,5.5,accent)}L(100,250+s/n,520,250+s/n,'#26426f',2);drawLabel('True value (orange line)',110,172);drawLabel('More readings: the mean settles (dark line)',110,352);
 }else if(V==='balanced-forces'){const fr=30+normalized*90,fl=60,net=fr-fl,flag=300+(net>2?1:net<-2?-1:0)*Math.min(80,Math.abs(net)*.9)*Math.min(1,pm(phase*.2,1.4));L(120,265,480,265,'#c79a5b',4);dot(flag,265,8,'#c0394b');dot(130,265,14,'#4d79d6');dot(470,265,14,'#e0643a');
  weekArrow(g,130,230,-fl*.9,0,'#4d79d6');weekArrow(g,470,230,fr*.55,0,'#e0643a');drawLabel(Math.abs(net)<3?'Balanced: no change in motion':'Unbalanced: moves toward the bigger force',120,330);
 }else if(V==='incline-fbd'){const th=.3+normalized*.5,x0=120,y0=330,len=340,x1=x0+Math.cos(th)*len,y1=y0-Math.sin(th)*len;g.fillStyle='#dbe4f2';g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y0);g.lineTo(x1,y1);g.closePath();g.fill();L(x0,y0,x1,y1,'#6d83a8',4);
  const t0=.55,bx=x0+(x1-x0)*t0,by=y0-(y0-y1)*t0;g.save();g.translate(bx,by);g.rotate(-th);rnd(-30,-44,60,44,4,'#7f9ad8');g.restore();const cx=bx-Math.sin(th)*22,cy=by-Math.cos(th)*22;
  weekArrow(g,cx,cy,0,58,'#2f7d4f');weekArrow(g,cx,cy,-Math.sin(th)*50,-Math.cos(th)*50,'#4d79d6');weekArrow(g,cx,cy,Math.cos(th)*36,-Math.sin(th)*36,'#c0546b');weekArrow(g,cx,cy,-Math.cos(th)*58*Math.sin(th),Math.sin(th)*58*Math.sin(th),'#e69655');drawLabel('Weight, normal, friction',60,172);drawLabel('Orange: part of the weight down the slope',60,352);
 }else if(V==='drag-fall'){const vt=.5+normalized*.5,tt=pm(phase*.2,1.6),v=Math.tanh(tt*2.2),y=185+Math.min(1,tt/1.6)*110*v;dot(220,y,12,'#dc8a63');L(220,y+12,220,y+38,'#dc8a63',5);g.fillStyle='rgba(88,107,194,.5)';g.beginPath();g.arc(220,y-26,38,Math.PI,0);g.fill();weekArrow(g,220,y+46,0,52,'#2f7d4f');weekArrow(g,220,y+46,0,-52*v,'#c0546b');
  L(380,330,540,330,'#9fb5d1',2);L(380,330,380,170,'#9fb5d1',2);g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let i=0;i<=40;i++){const q=i/40,x=380+q*150,yy=330-Math.tanh(q*1.6*2.2)*140*vt;i?g.lineTo(x,yy):g.moveTo(x,yy)}g.stroke();drawLabel('Drag grows until it equals the weight',60,172);drawLabel('Speed levels off',390,352);
 }else if(V==='newton-first'){const fr=normalized,u=pm(phase*.2,1.4),s=Math.min(1,u),x1=90+s*360,x2=90+360*(1-Math.pow(1-s,1+fr*3));L(70,215,540,215,'#c3d0e6',2);L(70,305,540,305,'#c3d0e6',2);rnd(x1-20,193,40,22,4,'#7f9ad8');rnd(x2-20,283,40,22,4,'#7f9ad8');weekArrow(g,x1+22,204,50,0,'#2f7d4f');weekArrow(g,x2+22,294,Math.max(4,50*(1-s)),0,'#2f7d4f');drawLabel('Smooth ice: keeps going',90,172);drawLabel('Rough floor: friction slows it',90,340);
 }else if(V==='static-kinetic'){const mu=.4+normalized*.6,fa=pm(phase*.2,1)*300,fs=mu*150,fk=fs*.7;L(120,330,120,160,'#9fb5d1',2);L(120,330,520,330,'#9fb5d1',2);g.strokeStyle=accent;g.lineWidth=3;g.beginPath();g.moveTo(120,330);g.lineTo(120+fs*1.6,330-fs);g.lineTo(128+fs*1.6,330-fk);g.lineTo(520,330-fk);g.stroke();
  const fr=fa<fs*1.6?fa/1.6:fk;dot(120+fa,330-fr,6,'#e69655');rnd(150,175,70,36,4,'#7f9ad8');weekArrow(g,222,193,Math.min(60,fa*.25),0,'#e69655');weekArrow(g,148,193,-Math.min(60,fr*.4),0,'#c0546b');drawLabel('Friction rises, then drops when it slips',250,200);drawLabel('Applied force',420,352);
 }else if(V==='spectra-lines'){rnd(70,200,90,60,10,'#26334f');rnd(80,215,70,30,6,'rgba(255,120,150,.8)');L(160,230,250,230,'rgba(255,255,255,.5)',3);rnd(330,190,180,70,4,'#10223f');[[350,'#ff5b5b'],[390,'#5fd6c1'],[430,'#6aa7ff'],[455,'#9c7bff']].forEach(([x,c],i)=>L(x,196,x,254,c,4+(Math.sin(phase*3+i)>.5?2:0)));
  for(let x=334;x<506;x+=3){g.fillStyle='hsl('+((x-334)/172*270)+',80%,60%)';g.fillRect(x,291,3,16)}drawLabel('Glowing gas',64,290);drawLabel('Atoms: only certain colours',330,172);drawLabel('Hot solid: all colours',330,335);
 }else if(V==='photoelectric'){const f=.1+normalized*.9,th=.35,emit=f>th,ke=Math.max(0,f-th);rnd(380,180,24,170,4,'#8a99b5');for(let i=0;i<4;i++){const u=pm(phase*.5+i/4,1),x=90+u*290,y=190+i*38;g.strokeStyle='hsl('+(240-f*240)+',80%,55%)';g.lineWidth=3;g.beginPath();for(let k=0;k<26;k++){const xx=x-k*1.6,yy=y+Math.sin(k*.9)*5;k?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.stroke()}
  if(emit)for(let i=0;i<4;i++){const u=pm(phase*.5+i/4+.25,1);dot(376-u*(40+ke*200),190+i*38+Math.sin(u*6)*6,5,'#2f55b5')}drawLabel(emit?'Above the threshold: electrons leave':'Below the threshold: none leave',90,340);
 }else if(V==='bohr-atom'){const cx0=300,cy0=245,rs=[34,76,126],cyc=pm(phase*.3,3),st=Math.floor(cyc),f=cyc-st,seq=[0,2,1,0],a=seq[st],b=seq[st+1],r=rs[a]+(rs[b]-rs[a])*Math.min(1,f*1.6),ang=phase*(2.2-(a+b)/3);dot(cx0,cy0,10,'#dc6375');rs.forEach(q=>{g.strokeStyle='#c9d6ea';g.lineWidth=2;g.beginPath();g.arc(cx0,cy0,q,0,7);g.stroke()});dot(cx0+Math.cos(ang)*r,cy0+Math.sin(ang)*r,8,accent);
  if(f<.7){g.strokeStyle='#e69655';g.lineWidth=3;g.beginPath();const sx=st===0?40:cx0+r+10;for(let i=0;i<=40;i++){const x=sx+i*(st===0?2.2:1.8),y=(st===0?200:cy0-r)+Math.sin(i*.6-phase*5)*6;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}drawLabel(st===0?'Photon absorbed: jumps up':'Photon emitted: drops down',330,185);
 }else if(V==='binding-energy'){L(100,330,100,160,'#9fb5d1',2);L(100,330,520,330,'#9fb5d1',2);const Yf=A=>330-(A<56?150*Math.pow(Math.log(A+1)/Math.log(57),.8):150-(A-56)*.3);g.strokeStyle=accent;g.lineWidth=4;g.beginPath();for(let px=100;px<=500;px+=3){const A=(px-100)/400*240+1;px===100?g.moveTo(px,Yf(A)):g.lineTo(px,Yf(A))}g.stroke();
  const A0=4+normalized*230;dot(100+(A0-1)/240*400,Yf(A0),7,'#e69655');drawLabel('Iron: most tightly bound',190,172);drawLabel('Light nuclei: fusion releases energy',110,352);drawLabel('Heavy: fission',420,300);
 }else if(V==='radiation-types'){const th=.3+normalized*.7;rnd(70,215,34,60,6,'#dc6375');[['α',185,'#d9586b','Paper',230],['β',245,'#e0a13b','Aluminium',330],['γ',305,'#4d79d6','Lead',430]].forEach(([n,y,c,mat,stop],i)=>{const bw=i===2?th*40:i===1?18:8;rnd(stop,y-22,bw,44,3,'#8a99b5');const u=pm(phase*.4+i*.3,1),len=i<2?stop-104-4:(th>.6?stop-104-4:430);dot(104+u*len,y,6,c);weekText(g,n,110,y-8,16,'800 14px system-ui',c,16,1);weekText(g,mat,stop-10,y+36,90,'600 11px system-ui','#233e70',12,1)});drawLabel('Different rays need different shielding',70,352);
 }else if(V==='distance-direction'){const pts=[[110,300],[200,230],[250,280],[340,200],[430,250]];g.setLineDash([6,5]);g.strokeStyle='#9db3d4';g.lineWidth=3;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke();g.setLineDash([]);weekArrow(g,110,300,320,-50,'#e69655');dot(110,300,8,'#2f7d4f');dot(430,250,8,'#c0546b');
  const u=pm(phase*.15,1)*4,i0=Math.min(3,Math.floor(u)),f=u-i0;dot(pts[i0][0]+(pts[i0+1][0]-pts[i0][0])*f,pts[i0][1]+(pts[i0+1][1]-pts[i0][1])*f,7,accent);drawLabel('Home',90,340);drawLabel('School',410,290);drawLabel('Path is longer than the displacement',110,185);
 }else if(V==='reference-frame'){const vt=.5+normalized,x=90+pm(phase*.1*vt,1)*220;L(60,330,540,330,'#9fb5d1',4);rnd(x,230,200,70,8,'#7f9ad8');dot(x+30,305,12,'#6d83a8');dot(x+170,305,12,'#6d83a8');const px=x+40+pm(phase*.5,1)*100;dot(px,262,10,'#e0a98b');L(px,272,px,292,'#e0a98b',5);weekArrow(g,x+200,215,40*vt,0,'#2f7d4f');weekArrow(g,px,245,30,0,'#e69655');drawLabel('Train moves right',100,185);drawLabel('Person walks inside the train',100,352);
 }else if(V==='force-resolution'){const th=.3+normalized*.9,F=130,ox=170,oy=300,fx=Math.cos(th)*F,fy=Math.sin(th)*F;L(100,oy,500,oy,'#9fb5d1',3);rnd(ox-30,oy-30,60,30,4,'#7f9ad8');weekArrow(g,ox,oy-15,fx,-fy,'#e69655');g.setLineDash([5,5]);L(ox+fx,oy-15,ox+fx,oy-15-fy,'#b9c8e2',2);L(ox,oy-15-fy,ox+fx,oy-15-fy,'#b9c8e2',2);g.setLineDash([]);weekArrow(g,ox,oy-15,fx,0,'#2f7d4f');weekArrow(g,ox,oy-15,0,-fy,'#4d79d6');
  drawLabel('F cosθ along the ground',ox+10,oy+32);drawLabel('F sinθ lifts',ox+fx+14,oy-15-fy/2);drawLabel('Split a force into two right-angled parts',110,185);
 }else if(V==='shadow-sun-length'){const al=.3+normalized*.8,sx=300-Math.cos(al)*120,sy=260-Math.sin(al)*120,sl=60/Math.tan(al);L(60,320,540,320,'#9fb5d1',4);L(300,320,300,260,'#8a99b5',6);dot(sx,sy,22,'#f0b43c');L(sx,sy,300,260,'rgba(240,190,60,.6)',2);L(300,260,300+sl,320,'rgba(240,190,60,.35)',2);L(300,322,Math.min(540,300+sl),322,'#26426f',6);
  drawLabel('Low Sun: long shadow',60,185);drawLabel('High Sun: short shadow',60,352);
 }else if(V==='transparency-sheets'){const k=.5+normalized*.5;[['Transparent',1],['Translucent',.4],['Opaque',0]].forEach(([n,op],i)=>{const y=190+i*55;rnd(80,y-14,40,28,4,'#8a99b5');g.fillStyle='rgba(240,190,60,'+.5*k+')';g.fillRect(120,y-6,160,12);rnd(285,y-22,14,44,2,op===1?'rgba(190,220,250,.5)':op?'rgba(220,220,230,.9)':'#4a4a55');if(op>0){g.fillStyle='rgba(240,190,60,'+op*k*.7+')';g.fillRect(300,y-6,140,12)}rnd(450,y-22,20,44,3,'rgba(240,190,60,'+(op*k)+')');weekText(g,n,480,y+4,70,'700 11px system-ui','#233e70',12,1)});drawLabel('How much light gets through?',130,172);
 }else if(V==='eclipse'){const my=245+Math.sin(phase*.5)*60*(1-normalized*.8),mx=270;dot(70,245,40,'#f0b43c');dot(mx,my,14,'#8a99b5');dot(490,245,28,'#4d79d6');g.fillStyle='rgba(30,40,70,.35)';g.beginPath();g.moveTo(mx,my-14);g.lineTo(490,my-5);g.lineTo(490,my+5);g.lineTo(mx,my+14);g.closePath();g.fill();
  const hit=Math.abs(my-245)<22;drawLabel(hit?'Shadow falls on Earth: eclipse':'Shadow misses Earth: no eclipse',130,185);drawLabel('Sun, Moon and Earth must line up',130,352);
 }else if(V==='vibrating-ruler'){const Lr=80+normalized*220,w=phase*(40000/(Lr*Lr)),A=26;rnd(60,262,110,30,4,'#c79a5b');rnd(70,250,100,12,2,'#8a99b5');g.strokeStyle='#6d83a8';g.lineWidth=7;g.beginPath();for(let x=0;x<=Lr;x+=4){const y=250-A*Math.sin(w)*Math.pow(x/Lr,2);x?g.lineTo(170+x,y):g.moveTo(170,y)}g.stroke();
  const ex=170+Lr,ey=250-A*Math.sin(w);for(let k=1;k<=3;k++){g.strokeStyle='rgba(88,107,194,'+(.6-k*.12)+')';g.lineWidth=2;g.beginPath();g.arc(ex,ey,k*18+((phase*30)%18),-.8,.8);g.stroke()}drawLabel('Shorter ruler: higher pitch',90,185);drawLabel('Longer ruler: lower pitch',90,352);
 }else if(V==='tap-listen'){const A=3+normalized*9,s=Math.sin(phase*10)*A;rnd(190,250,200,70,10,'#c79a5b');g.fillStyle='#f0e6cf';g.beginPath();g.ellipse(290,250,100,22+s*.3,0,0,7);g.fill();g.strokeStyle='#8a99b5';g.lineWidth=3;g.stroke();L(380,170,320,230+Math.abs(s),'#8a7a60',5);
  for(let k=1;k<=3;k++){g.strokeStyle='rgba(88,107,194,'+(.55-k*.1)+')';g.lineWidth=2;g.beginPath();g.arc(290,250,110+k*24+((phase*40)%24),-.7,.7);g.stroke();g.beginPath();g.arc(290,250,110+k*24+((phase*40)%24),Math.PI-.7,Math.PI+.7);g.stroke()}drawLabel('The drum skin vibrates',70,185);drawLabel('Vibration makes sound',70,352);
 }else if(V==='speed-timer'){const v=.5+normalized*1.5,x=90+pm(phase*v*.12,1)*400,t2=Math.max(0,Math.min(x,450)-150)/(v*60);L(60,300,540,300,'#9fb5d1',4);for(const mx of [150,450]){L(mx,270,mx,310,'#c0546b',4)}rnd(x-30,268,60,28,6,'#7f9ad8');dot(x-16,300,7,'#6d83a8');dot(x+16,300,7,'#6d83a8');
  rnd(260,175,80,40,8,'#e8eefb');weekText(g,t2.toFixed(1)+' s',276,202,60,'800 16px system-ui','#233e70',18,1);weekArrow(g,150,330,300,0,'#e69655');drawLabel('Distance between the markers',170,352);drawLabel('Speed = distance ÷ time',350,225);
 }else if(V==='tangent-slope'){const x0=pm(phase*.3,1)*320+90,Y=x=>330-Math.pow((x-90)/330,2)*170;L(90,330,90,150,'#9fb5d1',2);L(90,330,520,330,'#9fb5d1',2);g.strokeStyle=accent;g.lineWidth=3;g.beginPath();for(let x=90;x<=500;x+=3){x===90?g.moveTo(x,Y(x)):g.lineTo(x,Y(x))}g.stroke();
  const sl=(Y(x0+1)-Y(x0-1))/2;L(x0-70,Y(x0)-sl*70,x0+70,Y(x0)+sl*70,'#e69655',2);dot(x0,Y(x0),6,'#e69655');drawLabel('Slope of the tangent = speed at that moment',110,172);drawLabel('Steeper curve: faster',110,352);
 }else if(V==='ice-melt'){const m=pm(phase*.08*(.5+normalized),1),sz=80*(1-m*.9);rnd(300-sz/2,300-sz,sz,sz,6,'rgba(190,225,250,.9)');g.fillStyle='rgba(120,170,230,.5)';g.beginPath();g.ellipse(300,305,30+m*130,8+m*14,0,0,7);g.fill();dot(80,170,24,'#f0b43c');for(let i=0;i<3;i++)weekArrow(g,110+i*20,190+i*6,50,24,'#e69655');
  rnd(470,170,20,150,8,'#e8eefb');rnd(473,250,14,70,5,'#5b86d6');dot(480,326,12,'#5b86d6');drawLabel('Ice melts at 0 °C',330,200);drawLabel('The temperature stays at 0 °C while it melts',150,352);
 }else if(V==='calorimeter'){const T=pm(phase*.1,1)*(30+normalized*40);rnd(190,200,160,130,10,'#eef4fc');rnd(194,250-T*.4,152,76+T*.4,6,'rgba(120,170,230,.55)');g.strokeStyle='#e0643a';g.lineWidth=4;g.beginPath();for(let i=0;i<10;i++)g.lineTo(220+i*12,300+(i%2?-10:10));g.stroke();
  rnd(400,170,20,160,8,'#e8eefb');rnd(403,320-(T+20)*1.5,14,(T+20)*1.5,5,'#e0432b');dot(410,330,12,'#e0432b');drawLabel('Heat in raises the temperature',60,185);drawLabel('Q = m c ΔT',230,352);
 }else if(V==='curved-mirror'){const R=150+normalized*100,cx=480-R;g.strokeStyle='#6d83a8';g.lineWidth=6;g.beginPath();g.arc(cx,245,R,-.8,.8);g.stroke();dot(480-R/2,245,5,'#c0394b');L(70,245,520,245,'#c3d0e6',1.5);
  for(const h of [-70,-40,40,70]){const hx=cx+Math.sqrt(R*R-h*h);L(90,245+h,hx,245+h,accent,2);L(hx,245+h,480-R/2,245,'#e69655',2)}drawLabel('F',480-R/2-4,270);drawLabel('Parallel rays meet at the focus',110,185);
 }else if(V==='three-transfers'){const k=.4+normalized*.6;rnd(60,215,130,26,4,'#8a99b5');for(let i=0;i<8;i++){const f=i/7;dot(70+i*17,228+Math.sin(phase*3+i)*(1-f)*4*k,4,'rgb('+(230-f*110)+',90,70)')}weekText(g,'Conduction',70,330,110,'700 12px system-ui','#233e70',14,1);
  g.strokeStyle='#9db3d4';g.lineWidth=2;g.beginPath();g.ellipse(300,245,50,60,0,0,7);g.stroke();for(let i=0;i<3;i++){const a=phase*.8*k+i*2.1;dot(300+Math.cos(a)*50,245+Math.sin(a)*60,6,i%2?'#5b86d6':'#e0643a')}weekText(g,'Convection',260,330,100,'700 12px system-ui','#233e70',14,1);
  dot(470,200,22,'#f0b43c');for(let i=0;i<3;i++){g.strokeStyle='#e69655';g.lineWidth=3;g.beginPath();for(let j=0;j<=30;j++){const x=470-j-14+(i-1)*26,y=225+Math.sin(j*.7-phase*5)*5+j*3;j?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}weekText(g,'Radiation',440,330,100,'700 12px system-ui','#233e70',14,1);
 }else if(V==='viscosity-ball'){const vs=.5+normalized*3;[[190,.6,'Water'],[400,vs,'Honey']].forEach(([x,v,n],i)=>{rnd(x-34,170,68,170,8,i?'rgba(224,160,59,.35)':'rgba(120,170,230,.3)');const y=185+pm(phase*.3/v,1)*135;dot(x,y,10,'#6d83a8');weekText(g,n,x-26,356,60,'700 12px system-ui','#233e70',14,1)});drawLabel('Thick liquid: slower fall',230,185);
 }else if(V==='bernoulli-lift'){const sp=.6+normalized*.8,yy=(k,x)=>{const up=k<0;return 250+k*24-(up?34*Math.exp(-Math.pow((x-300)/85,2))*(1-(-k-1)*.25):-10*Math.exp(-Math.pow((x-300)/85,2))*(1-(k-1)*.25))};g.fillStyle='#8a99b5';g.beginPath();g.ellipse(300,250,95,15,-.12,0,7);g.fill();
  for(let k=-3;k<=3;k++){if(!k)continue;g.strokeStyle='rgba(88,107,194,.35)';g.lineWidth=2;g.beginPath();for(let x=70;x<=530;x+=4){const y=yy(k,x);x===70?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();const spd=(k<0?1.6:1)*sp,px=70+pm(phase*40*spd+k*57,460);dot(px,yy(k,px),3.5,accent)}weekArrow(g,300,235,0,-40,'#2f7d4f');drawLabel('Faster air above: lower pressure',330,172);drawLabel('Lift is the pressure difference',330,352);
 }else if(V==='observe-lens'){const mx=250+Math.sin(phase*.7)*70,my=245+Math.cos(phase*.5)*25;g.fillStyle='#7fcf9f';g.beginPath();g.ellipse(300,260,150,70,-.2,0,7);g.fill();for(let i=-3;i<=3;i++)L(180,260+i*12,420,255+i*14,'#4d9a6b',2);
  g.fillStyle='rgba(255,255,255,.78)';g.beginPath();g.arc(mx,my,54,0,7);g.fill();g.strokeStyle='#6d83a8';g.lineWidth=6;g.stroke();L(mx+38,my+38,mx+80,my+80,'#6d83a8',8);for(let i=-2;i<=2;i++)L(mx-40,my+i*16,mx+40,my+i*18,'#2f7d4f',5);drawLabel('A magnifying glass shows small details',90,185);
 }else if(V==='guess-predict'){const st=Math.floor(pm(phase*.5,3)),bx=[150,300,450],tx=['I think...','Test it','Was I right?'],ic=['?','▶','✓'];bx.forEach((x,i)=>{rnd(x-60,245,120,70,18,i===st?accent:'#e8eefb');weekText(g,ic[i],x-9,293,30,'800 30px system-ui',i===st?'#fff':'#233e70',32,1);weekText(g,tx[i],x-44,337,100,'700 13px system-ui','#233e70',16,1);if(i<2)weekArrow(g,x+62,280,52,0,'#9db3d4')});drawLabel('Predict, test, then compare',130,185);
 }else if(V==='question-board'){rnd(160,170,280,120,24,'#e8eefb');g.fillStyle='#e8eefb';g.beginPath();g.moveTo(230,288);g.lineTo(210,326);g.lineTo(270,290);g.fill();weekText(g,'?',280,265,60,'800 90px system-ui',accent,96,1);const k=Math.floor(pm(phase*.6,3));['Can I test it?','Can I measure it?'].forEach((s,i)=>{rnd(120+i*190,336,170,22,8,i<k?'#d8f2e2':'#f6f9fd');weekText(g,(i<k?'✓ ':'')+s,130+i*190,352,150,'700 12px system-ui','#233e70',14,1)});
 }else if(V==='sort-compare'){g.fillStyle='rgba(88,107,194,.25)';g.beginPath();g.arc(250,245,80,0,7);g.fill();g.fillStyle='rgba(224,160,59,.3)';g.beginPath();g.arc(350,245,80,0,7);g.fill();for(let i=0;i<9;i++){const side=i%3,x=side===0?200+rh(i,1)*50:side===1?300+rh(i,1)*36:400+rh(i,1)*50;dot(x,245+rh(i,2)*110+Math.sin(phase*2+i)*3,6,side===0?accent:side===1?'#2f7d4f':'#e0a13b')}drawLabel('Only in A',150,172);drawLabel('Both',280,172);drawLabel('Only in B',390,172);drawLabel('Compare: what is the same and different?',110,352);
 }else if(V==='fair-test-rig'){const k=Math.floor(pm(phase*.5,3)),cards=[['Change ONE thing','ramp height','#e69655'],['Keep the same','ball and floor','#2f7d4f'],['Measure','distance rolled','#4d79d6']];cards.forEach(([a,b,c],i)=>{rnd(70+i*150,228,140,100,12,i===k?c:'#e8eefb');weekText(g,a,80+i*150,260,120,'800 13px system-ui',i===k?'#fff':'#233e70',16,1);weekText(g,b,80+i*150,288,120,'600 12px system-ui',i===k?'#fff':'#233e70',16,2)});drawLabel('A fair test changes one variable only',70,358);
 }else if(V==='measure-tools'){L(80,280,420,280,'#8a99b5',10);for(let i=0;i<=17;i++)L(88+i*20,270,88+i*20,i%5?276:262,'#26426f',2);rnd(148,235,Math.max(40,120+Math.sin(phase)*30),26,4,'#7f9ad8');dot(470,230,44,'#e8eefb');g.strokeStyle='#8a99b5';g.lineWidth=4;g.beginPath();g.arc(470,230,44,0,7);g.stroke();L(470,230,470+Math.cos(phase*2-1.57)*34,230+Math.sin(phase*2-1.57)*34,'#c0546b',3);drawLabel('Ruler: length',110,310);drawLabel('Stopwatch: time',420,300);drawLabel('Use the same units every time',110,352);
 }else if(V==='science-fair'){rnd(150,150,300,190,6,'#ffffff');g.strokeStyle='#8a99b5';g.lineWidth=3;g.strokeRect(150,150,300,190);rnd(160,158,280,26,4,accent);for(let i=0;i<4;i++)rnd(178+i*40,320-30-i*14-Math.abs(Math.sin(phase+i))*8,26,30+i*14,2,'#7f9ad8');for(let i=0;i<3;i++)L(310,205+i*22,430,205+i*22,'#c3d0e6',5);drawLabel('A poster: question, results, conclusion',130,358);
 }else if(V==='revision-checklist'){const n=Math.floor(pm(phase*.5,6));['Plan','Measure','Record','Graph','Evaluate','Check units'].forEach((s,i)=>{const y=170+i*27;rnd(160,y,20,20,4,i<n?'#2f9d6a':'#e8eefb');if(i<n)weekText(g,'✓',164,y+16,16,'800 15px system-ui','#fff',16,1);weekText(g,s,194,y+16,200,'700 14px system-ui','#233e70',16,1)});rnd(400,200,70,70,35,'#f6f9fd');L(435,235,435+Math.cos(phase*1.5-1.57)*26,235+Math.sin(phase*1.5-1.57)*26,'#c0546b',3);
 }else if(V==='lit-map'){const nd=[];for(let i=0;i<13;i++)nd.push([110+((i*173)%380),170+((i*89)%160)]);for(let i=0;i<13;i++){const a=nd[i],b=nd[(i*5+3)%13];L(a[0],a[1],b[0],b[1],'#c9d6ea',2)}nd.forEach((p,i)=>dot(p[0],p[1],i===0?11:6,i===Math.floor(pm(phase*.6,13))?'#e69655':accent));dot(nd[0][0],nd[0][1],14,'rgba(88,107,194,.3)');drawLabel('Papers and how they connect',70,355);
 }else if(V==='hypothesis-funnel'){const rows=[['Topic',420],['Question',300],['Hypothesis',170]],k=Math.floor(pm(phase*.5,3));rows.forEach(([n,w],i)=>{rnd(300-w/2,170+i*56,w,46,10,i===k?accent:'#e8eefb');weekText(g,n,260,200+i*56,100,'800 15px system-ui',i===k?'#fff':'#233e70',18,1)});weekArrow(g,300,215,0,10,'#9db3d4');weekArrow(g,300,271,0,10,'#9db3d4');drawLabel('Narrow down to a testable idea',140,355);
 }else if(V==='gantt-plan'){const bars=[[0,.35],[.2,.6],[.45,.8],[.6,.95],[.8,1]],td=pm(phase*.1,1);bars.forEach(([a,b],i)=>{rnd(120+a*340,170+i*34,(b-a)*340,22,6,i%2?'#e0a13b':accent);weekText(g,'WP'+(i+1),70,186+i*34,44,'700 12px system-ui','#233e70',14,1)});L(120+td*340,160,120+td*340,350,'#c0546b',2);drawLabel('Work packages, milestones, today (red)',130,358);
 }else if(V==='proposal-slides'){rnd(120,160,300,190,8,'#ffffff');g.strokeStyle='#8a99b5';g.lineWidth=3;g.strokeRect(120,160,300,190);rnd(130,168,280,26,4,accent);for(let i=0;i<3;i++){dot(145,218+i*26,3,'#233e70');L(158,218+i*26,300,218+i*26,'#c3d0e6',5)}rnd(330,215,70,110,4,'#e8eefb');rnd(340,300-30-Math.abs(Math.sin(phase))*20,16,50,2,'#7f9ad8');dot(470,300,16,'#dc8a63');rnd(440,240,90,30,12,'#fff7e6');weekText(g,'Question?',452,260,80,'700 12px system-ui','#7a4b00',14,1);
 }else if(V==='data-pipeline'){const names=['Raw','Clean','Analyse','Archive'];names.forEach((n,i)=>{rnd(70+i*122,215,100,50,10,'#e8eefb');weekText(g,n,90+i*122,246,80,'800 14px system-ui','#233e70',16,1);if(i<3)weekArrow(g,172+i*122,240,18,0,'#9db3d4')});for(let k=0;k<6;k++){const u=pm(phase*.3+k/6,1)*366;dot(100+u,240+Math.sin(k*2+phase*3)*8,4,accent)}drawLabel('Keep the raw data unchanged',120,185);drawLabel('Every step is recorded',120,320);
 }else if(V==='error-budget'){const src=[['Stat',9],['Calib',14+normalized*18],['Syst',11],['Model',7]],tot=Math.sqrt(src.reduce((a,[,v])=>a+v*v,0));L(80,330,520,330,'#9fb5d1',3);src.forEach(([n,v],i)=>{rnd(100+i*80,330-v*6,50,v*6,4,'#7f9ad8');weekText(g,n,106+i*80,348,56,'700 11px system-ui','#233e70',12,1)});rnd(440,330-tot*6,50,tot*6,4,'#e69655');weekText(g,'Total',444,348,56,'700 11px system-ui','#233e70',12,1);drawLabel('Add in quadrature: the biggest bar dominates',90,185);
 }else if(V==='calibration-drift'){L(110,330,110,160,'#9fb5d1',2);L(110,330,520,330,'#9fb5d1',2);L(110,330,500,180,'#9db3d4',2);const n=3+Math.floor(pm(phase*.3,1)*10),dr=.2+normalized*.7;for(let i=0;i<n;i++){const x=130+i*34,y=330-(x-110)*.385-i*dr*3;dot(x,y,5,accent)}drawLabel('Reference (line) vs instrument (dots)',120,172);drawLabel('The reading drifts away over time',120,352);
 }else if(V==='fit-residuals'){const n=.5+normalized*1.5;L(110,215,520,215,'#c3d0e6',1.5);L(110,320,520,320,'#c3d0e6',1.5);g.strokeStyle='#e69655';g.lineWidth=3;g.beginPath();for(let x=110;x<=500;x+=3){const y=210-Math.sin((x-110)*.012)*45;x===110?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();for(let i=0;i<11;i++){const x=125+i*35,y=210-Math.sin((x-110)*.012)*45+rh(i,3)*14*n;dot(x,y,4.5,accent);dot(x,320+rh(i,3)*14*n*1.2,4,'#26426f')}drawLabel('Data and fit',120,172);drawLabel('Residuals should scatter around zero',120,352);
 }else if(V==='repro-package'){const nm=['data/','code/','env','README'];nm.forEach((n,i)=>{rnd(90,170+i*38,110,30,6,'#e8eefb');weekText(g,n,102,191+i*38,90,'700 13px system-ui','#233e70',15,1);weekArrow(g,202,185+i*38,70,(1.5-i)*14,'#9db3d4')});rnd(290,215,70,50,8,accent);weekText(g,'Run',308,246,50,'800 14px system-ui','#fff',16,1);weekArrow(g,362,240,50,0,'#9db3d4');rnd(420,205,90,70,6,'#fff');g.strokeStyle='#8a99b5';g.lineWidth=2;g.strokeRect(420,205,90,70);for(let i=0;i<4;i++)rnd(432+i*18,262-12-i*8-Math.abs(Math.sin(phase+i))*6,12,12+i*8,1,'#7f9ad8');drawLabel('Same inputs, same figure',300,330);
 }else if(V==='ethics-shield'){g.fillStyle='#e8eefb';g.beginPath();g.moveTo(300,160);g.lineTo(390,185);g.lineTo(380,270);g.quadraticCurveTo(350,320,300,340);g.quadraticCurveTo(250,320,220,270);g.lineTo(210,185);g.closePath();g.fill();g.strokeStyle=accent;g.lineWidth=5;g.stroke();weekText(g,'✓',276,270,60,'800 70px system-ui',accent,72,1);const k=Math.floor(pm(phase*.5,3));drawLabel(['Give credit','Protect people and safety','Report honestly'][k],200,355);
 }else if(V==='manuscript-draft'){rnd(200,150,200,200,6,'#ffffff');g.strokeStyle='#8a99b5';g.lineWidth=3;g.strokeRect(200,150,200,200);const secs=['Abstract','Methods','Results','Discussion'],k=Math.floor(pm(phase*.5,4));secs.forEach((s,i)=>{rnd(214,166+i*42,172,32,6,i===k?accent:'#e8eefb');weekText(g,s,226,187+i*42,150,'800 13px system-ui',i===k?'#fff':'#233e70',15,1)});drawLabel('Write results and figures first',200,358);
 }else if(V==='peer-review-loop'){dot(170,245,40,'#7f9ad8');dot(430,245,40,'#dc8a63');weekText(g,'Author',140,250,70,'700 13px system-ui','#fff',15,1);weekText(g,'Reviewer',398,250,80,'700 13px system-ui','#fff',15,1);const r=pm(phase*.4,2)<1;weekArrow(g,214,225,172,0,r?'#e69655':'#c9d6ea');weekArrow(g,386,265,-172,0,r?'#c9d6ea':'#e69655');rnd(250,170,100,28,10,'#fff7e6');weekText(g,r?'Draft':'Comments',266,189,80,'700 12px system-ui','#7a4b00',14,1);drawLabel('Respond to every comment, point by point',130,330);
 }else if(V==='convergence-log'){L(110,330,110,160,'#9fb5d1',2);L(110,330,520,330,'#9fb5d1',2);L(110,180,500,320,accent,3);for(let i=0;i<5;i++)dot(150+i*80,186+i*28,5,'#e69655');const k=Math.floor(pm(phase*.5,5));dot(150+k*80,186+k*28,10,'rgba(230,150,85,.4)');drawLabel('Error against step size (log scale)',130,172);drawLabel('Halve the step: the error falls by a fixed factor',130,352);
 }else if(V==='spectrum-fft'){const f2=2+normalized*5;L(80,200,520,200,'#d5dcea',1.5);L(80,320,520,320,'#d5dcea',1.5);g.strokeStyle=accent;g.lineWidth=2;g.beginPath();for(let x=80;x<=520;x+=2){const y=200-(Math.sin((x-80)*.06-phase*3)*22+Math.sin((x-80)*.06*f2-phase*3)*16);x===80?g.moveTo(x,y):g.lineTo(x,y)}g.stroke();[[1,22],[f2,16]].forEach(([f,a])=>{const x=130+f*40;rnd(x-4,320-a*3.2,8,a*3.2,2,'#e69655')});drawLabel('Signal in time',90,172);drawLabel('Spectrum: one peak for each frequency',90,352);
 }else if(V==='derivation-steps'){const n=1+Math.floor(pm(phase*.5,4)),ln=['Start: F = ma','Substitute a = dv/dt','Integrate both sides','Result: v = v₀ + at'];ln.forEach((s,i)=>{if(i<n){rnd(110,170+i*44,380,34,8,i===n-1?'#e8edff':'#f6f9fd');weekText(g,s,124,193+i*44,350,'700 15px system-ui','#233e70',18,1);if(i>0)weekArrow(g,300,166+i*44,0,8,'#9db3d4')}});drawLabel('Check every step',110,358);
 }else if(V==='charges'){const like=slot>=2,xL=190,xR=390,y0=245,r=24+normalized*8;
  g.strokeStyle='#b9c8e2';g.lineWidth=2;
  if(like){for(const x of [xL,xR])for(let k=0;k<10;k++){const a=k*Math.PI/5;L(x+Math.cos(a)*(r+4),y0+Math.sin(a)*(r+4),x+Math.cos(a)*(r+52),y0+Math.sin(a)*(r+52),'#b9c8e2',2)}}
  else{for(let i=-3;i<=3;i++){g.beginPath();g.moveTo(xL+r,y0+i*4);g.quadraticCurveTo(290,y0+i*34,xR-r,y0+i*4);g.stroke()}}
  dot(xL,y0,r,'#d9586b');dot(xR,y0,r,like?'#d9586b':'#4d79d6');
  weekText(g,'+',xL-7,y0+8,20,'800 24px system-ui','#ffffff',24,1);weekText(g,like?'+':'−',xR-7,y0+8,20,'800 24px system-ui','#ffffff',24,1);
  const fl=34+normalized*58*(.85+.15*Math.sin(phase));weekArrow(g,xL+(like?-r-6:r+6),y0-52,like?-fl:fl,0,'#e69655');weekArrow(g,xR+(like?r+6:-r-6),y0-52,like?fl:-fl,0,'#e69655');
  drawLabel('Force on each charge',62,180);drawLabel(like?'Like charges repel':'Opposite charges attract',200,342);
 }else if(V==='induction'){const mx=250+Math.sin(phase)*95,cx0=340,y0=245,emf=Math.cos(phase)*Math.min(1,.45+drive*.4);
  for(let i=0;i<6;i++){g.strokeStyle='#e0a13b';g.lineWidth=5;g.beginPath();g.ellipse(cx0-35+i*14,y0,12,48,0,0,7);g.stroke()}
  rnd(mx-50,y0-16,50,32,5,'#dc6375');rnd(mx,y0-16,50,32,5,'#698fdb');weekText(g,'N',mx-30,y0+6,20,'800 15px system-ui','#ffffff',16,1);weekText(g,'S',mx+22,y0+6,20,'800 15px system-ui','#ffffff',16,1);
  const gx=482,gy=318;g.strokeStyle='#6d83a8';g.lineWidth=3;g.beginPath();g.arc(gx,gy,36,Math.PI,0);g.stroke();L(gx,gy,gx+Math.sin(emf*1.1)*30,gy-Math.cos(emf*1.1)*30,accent,4);L(cx0+47,y0+46,gx-36,gy,'#6d83a8',2);
  drawLabel('Moving magnet',mx-50,y0-66);drawLabel('Induced current',gx-70,gy+26);
 }else if(V==='projectile'){const R=Math.min(380,200+drive*120),H=R*.34,x0=100,yg=322;
  g.setLineDash([7,6]);g.strokeStyle='#9db3d4';g.lineWidth=3;g.beginPath();for(let i=0;i<=60;i++){const uu=i/60,x=x0+uu*R,y=yg-4*H*uu*(1-uu);i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();g.setLineDash([]);
  L(80,yg,520,yg,'#9fb5d1',4);const uu=pm(t*.28*drive,1),bx=x0+uu*R,by=yg-4*H*uu*(1-uu);dot(bx,by,12,accent);weekArrow(g,bx,by,46,0,'#e69655');weekArrow(g,bx,by,0,-(1-2*uu)*44,'#5079cb');
  drawLabel('Horizontal velocity: constant',330,176);drawLabel('Vertical velocity: changes',330,198);
 }else{g.restore();weekSketch(g,sim,slot,s.step||0,t,accent);return}
 // Topic-specific annotation separates otherwise related units' weekly drawings.
 weekRounded(g,56,135,215,24,9,'#edf3fc');weekText(g,s.c.weekTitle,65,151,202,'750 12px system-ui',accent,15,1);
 if(scene===2){g.strokeStyle=accent;g.lineWidth=3;g.setLineDash([8,5]);g.beginPath();g.ellipse(280,241,110+Math.sin(t*1.5)*6,77,0,0,7);g.stroke();g.setLineDash([])}
 g.restore();
}
