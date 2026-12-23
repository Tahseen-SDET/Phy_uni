import { shape, wide, phone } from './frame.js';

/* Phase 5 (A3): live motion graphs. A cart runs along a marked track for 4 s while its position–time and velocity–time
   graphs are drawn as it moves, in real time. A dot is left on the track every second; the dashed tangent's gradient is the
   velocity, and the shaded area is the displacement (area below the axis counts as negative). With a moving jogger, the
   graphs are the ones the jogger would draw. L places the parts: side by side on a wide screen, stacked on a phone. */
const GRAPHS_WIDE={track:[70,820,176],one:[78,398,360,160],two:[540,398,350,160],fs:11,push:5,timeAt:1.028};
const GRAPHS_PHONE={track:[34,410,146],one:[52,366,404,166],two:[52,598,404,166],fs:13,push:3.4,timeAt:0.875,phone:true};
export function motionGraphs(g,t,L=GRAPHS_WIDE){
 const sim='graphs',u=param(sim,'u'),ac=param(sim,'a'),ob=param(sim,'obs'),T=4,tau=t===0?T:Math.min(T,t%5.8),fs=L.fs;
 const xg=s=>u*s+ac*s*s/2,xr=s=>xg(s)-ob*s,vr=s=>u-ob+ac*s,vn=vr(tau);
 const sg=(n,d)=>(Math.abs(n)<0.05&&d!==undefined?0:n).toFixed(d===undefined?(n%1?1:0):d).replace('-','−');
 const turn=v0=>ac&&-v0/ac>0&&-v0/ac<T?[-v0/ac]:[],ext=(f,ts)=>{const v=[0,T,...ts].map(f);return[Math.min(...v),Math.max(...v)]};
 const scale=([lo,hi],steps)=>{const big=Math.max(-lo,hi)-1e-6,M=steps.find(k=>k>=big)||steps[steps.length-1];return[lo<-1e-6?-M:0,M]};
 // the track, its dots, the jogger and the cart
 const g0=ext(xg,turn(u)),tr=scale([Math.min(g0[0],0),Math.max(g0[1],ob*T)],[20,40,80]),[tx0,tw,ry]=L.track,TX=m=>tx0+(m-tr[0])/(tr[1]-tr[0])*tw;
 line(g,tx0-18,ry,tx0+tw+18,ry,'#8a9bb8',4);
 for(let i=0;i<=4;i++){const m=tr[0]+(tr[1]-tr[0])*i/4;line(g,TX(m),ry,TX(m),ry+9,'#8a9bb8',2);text(g,sg(m)+' m',TX(m),ry+20,fs,muted,'750','center')}
 line(g,TX(0),ry-40,TX(0),ry,'#9aa8bd',2,[4,4]);if(!ob||Math.abs(ob*tau)>4)text(g,'start',TX(0)+5,ry-36,fs,muted,'750','left');
 for(let k=0;k<=Math.floor(tau+1e-6);k++)circ(g,TX(xg(k)),ry,5,'#ffb66b','#cb7d4a');
 if(ob){const jx=TX(ob*tau),sw=6*Math.sin(tau*9);circ(g,jx,ry-36,6,'#0da4a6');line(g,jx,ry-30,jx,ry-15,teal,4);line(g,jx,ry-15,jx-sw,ry-2,teal,3);line(g,jx,ry-15,jx+sw,ry-2,teal,3);text(g,'jogger',jx,ry-49,fs,'#0b7d7f','850','center')}
 const cx=TX(xg(tau)),vg=u+ac*tau;rect(g,cx-24,ry-29,48,17,'#6c83eb',6);circ(g,cx-13,ry-8,6,'#2b496c');circ(g,cx+13,ry-8,6,'#2b496c');line(g,cx,ry-12,cx,ry,ink,2);
 if(Math.abs(vg)>0.05)arrow(g,cx,ry-21,cx+Math.sign(vg)*(26+Math.abs(vg)*L.push),ry-21,purple,4);
 // the two graphs
 const panel=([gx,gy,gw,gh],f,rng,title)=>{const X=s=>gx+s/T*gw,Y=v=>gy-(v-rng[0])/(rng[1]-rng[0])*gh;rect(g,gx,gy-gh,gw,gh,'#f7faff');for(let i=0;i<=4;i++){const v=rng[0]+(rng[1]-rng[0])*i/4;line(g,gx,Y(v),gx+gw,Y(v),v===0?'#8a9bb8':'#dce8f8',v===0?2:1);text(g,sg(v),gx-8,Y(v),fs,muted,'750','right')}for(let i=0;i<=T;i++){line(g,X(i),gy,X(i),gy-gh,i?'#dce8f8':'#8a9bb8',i?1:2);text(g,i,X(i),gy+13,fs,muted,'750','center')}text(g,'time (s)',gx+gw*L.timeAt,gy+13,fs,muted,'800',L.phone?'center':'left');text(g,title,gx,gy-gh-13,fs+1,ink,'850','left');return[X,Y]};
 const note=([gx,gy,gw,gh],t2,c)=>text(g,t2,gx+gw,gy-gh-13,fs+1,c,'850','right');
 const rel=ob?' seen by jogger':'',tz=turn(u-ob),[X1,Y1]=panel(L.one,xr,scale(ext(xr,tz),[20,40,80]),`Position${rel} (m)`),[X2,Y2]=panel(L.two,vr,scale(ext(vr,[]),[12,24]),`Velocity${rel} (m/s)`);
 const pts=[];for(let i=0;i<=60;i++)pts.push([X1(tau*i/60),Y1(xr(tau*i/60))]);path(g,pts,blue,4);
 g.save();g.beginPath();g.rect(L.one[0],L.one[1]-L.one[3]-2,L.one[2],L.one[3]+4);g.clip();path(g,[[X1(tau-0.7),Y1(xr(tau)-0.7*vn)],[X1(tau+0.7),Y1(xr(tau)+0.7*vn)]],orange,2.5,[6,5]);g.restore();
 circ(g,X1(tau),Y1(xr(tau)),6,blue);note(L.one,`gradient = ${sg(vn,1)} m/s`,'#b5562a');
 const tc=tz.length&&tz[0]<tau?tz[0]:null;let pos=0,neg=0;
 for(const [a0,b0] of tc===null?[[0,tau]]:[[0,tc],[tc,tau]]){const A=(vr(a0)+vr(b0))/2*(b0-a0);if(Math.abs(A)<1e-6)continue;if(A>0)pos+=A;else neg-=A;g.beginPath();g.moveTo(X2(a0),Y2(0));g.lineTo(X2(a0),Y2(vr(a0)));g.lineTo(X2(b0),Y2(vr(b0)));g.lineTo(X2(b0),Y2(0));g.closePath();g.fillStyle=A>0?'rgba(128,85,196,0.22)':'rgba(237,150,96,0.34)';g.fill()}
 path(g,[[X2(0),Y2(vr(0))],[X2(tau),Y2(vn)]],purple,4);circ(g,X2(tau),Y2(vn),6,purple);
 note(L.two,!ob&&pos>0.05&&neg>0.05?`area = ${pos.toFixed(1)} − ${neg.toFixed(1)} = ${sg(pos-neg,1)} m`:`${ob?'':'shaded '}area = ${sg(pos-neg,1)} m`,'#6a4fb0');
 // the values, and the line under the model
 let px=L.phone?14:40;const chip=(long,short,c)=>{px+=(L.phone?8:12)+pill(g,L.phone?short:long,px,L.phone?70:102,c)};
 chip(`Time ${tau.toFixed(1)} s`,`${tau.toFixed(1)} s`,'#fff4d6');chip(`Starting velocity ${sg(u)} m/s`,`Start ${sg(u)} m/s`,'#e7f0ff');chip(ac?`Acceleration ${sg(ac)} m/s²`:'Acceleration 0: steady velocity',`Accel. ${sg(ac)} m/s²`,'#f1ecfb');if(ob)chip(`Jogger ${sg(ob)} m/s`,`Jogger ${sg(ob)} m/s`,'#e0faf2');
 const msg=ob?'On the jogger’s graphs, the cart’s velocity is its own velocity minus the jogger’s velocity.':'The gradient of the position graph is the velocity; the area under the velocity graph is the displacement.';
 if(!L.phone){bottom(g,msg);return}
 let c='';try{c=window.PU&&PU.simCaption?PU.simCaption():''}catch(e){}rect(g,10,626,460,50,'#e7effc',10);weekText(g,c||msg,22,646,436,'700 13.5px system-ui, sans-serif','#34598e',19,2);
}
// On a narrow canvas the wide scene would shrink its numbers past reading, so this animation has a taller phone layout.
export function graphs(canvas,t){
 if(!shape(canvas,686)){const g=wide(canvas,'graphs');if(g)motionGraphs(g,t);return}
 const g=phone(canvas,'graphs',686);if(g)motionGraphs(g,t,GRAPHS_PHONE);
}
