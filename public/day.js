 
const buildDay=C=>{
const {T,S,city,hemi,sun,SK,TIMES,post,touch,rain,beams,car,rich,mem,toast}=C,clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,cc=v=>new T.Color(v).convertSRGBToLinear();
const DAWN={n:.3,l:.35,fog:'#d9b4ab',hc:'#c9c3e0',hg:'#94786a',hi:.9,sc:'#ffb887',si:1.35,z:'#456aa8',h:'#e8b7a2',s:'#ff9a66',cl:.03},NIGHT={n:1,l:.8,fog:'#3c3140',hc:'#8b93b8',hg:'#4a4036',hi:.84,sc:'#a9b4d6',si:.17,z:'#071430',h:'#46384a',s:'#2c1c22',cl:0};
 
const K=[[0,NIGHT,1],[5.2,NIGHT,1],[6.6,DAWN,2],[8.3,TIMES[0],0],[16.4,TIMES[0],0],[18.3,TIMES[2],2],[19.5,TIMES[1],1],[22.5,TIMES[1],1],[24,NIGHT,1]].map(([h,q,g])=>({h,g,n:q.n,l:q.l,hi:q.hi,si:q.si,cl:q.cl,fog:cc(q.fog),hc:cc(q.hc),hg:cc(q.hg),sc:cc(q.sc),z:cc(q.z),hh:cc(q.h),s:cc(q.s)}));
const grey=cc('#8f979d'),greyN=cc('#4b4c58'),zen=cc('#5b6874'),zenN=cc('#141c2c'),A=new T.Color(),D=new T.Vector3(),MOON=new T.Vector3(-.55,.68,.44).normalize();
let hour=+(mem.get('hour')||10.2);if(!(hour>=0&&hour<24))hour=10.2;let on=false,ut=0,rn=0,left=0,next=2.5+Math.random()*3,wet=0,nite=null,sv=0,dens={c:1,p:1};
const mix=(o,k,a,b,t)=>o.copy(a[k]).lerp(b[k],t);
const apply=dt=>{let i=0;while(i<K.length-2&&hour>=K[i+1].h)i++;const a=K[i],b=K[i+1],t0=clamp((hour-a.h)/(b.h-a.h),0,1),t=t0*t0*(3-2*t0),n=lerp(a.n,b.n,t),l=lerp(a.l,b.l,t),r=rn,L=Math.max(l,r*.35);
 mix(S.fog.color,'fog',a,b,t).lerp(A.copy(grey).lerp(greyN,n),r*.85);S.fog.far=(touch?2500:4600)*(1-.5*r);mix(hemi.color,'hc',a,b,t).lerp(A.set(.55,.6,.66),r*.4*(1-n));mix(hemi.groundColor,'hg',a,b,t);hemi.intensity=lerp(a.hi,b.hi,t)*(1-.06*r);
 mix(sun.color,'sc',a,b,t);mix(SK.uZen.value,'z',a,b,t).lerp(A.copy(zen).lerp(zenN,n),r*.85);mix(SK.uHor.value,'hh',a,b,t).lerp(A.copy(grey).lerp(greyN,n),r*.85);mix(SK.uSunC.value,'s',a,b,t).multiplyScalar(1-.85*r);
  
 const up=hour>5.9&&hour<19.3,u=clamp((hour-5.9)/13.4,0,1)*Math.PI;let si=lerp(a.si,b.si,t);if(up){D.set(Math.cos(u)*.86,Math.max(.09,Math.sin(u)*.78),.34+.22*Math.sin(u)).normalize();si*=clamp(Math.min(hour-5.95,19.25-hour)*2.2,0,1)}else{D.copy(MOON);si*=clamp(hour>12?(hour-19.35)*2.5:(5.85-hour)*2.5,0,1)}
 SK.uSun.value.copy(D);sun.intensity=si*(1-.86*r);SK.uNight.value=n;SK.uCl.value=lerp(lerp(a.cl,b.cl,t),-.2,r);SK.uWet.value=wet;rain.visible=r>.12;city.poolM.opacity=lerp(.6,.4,r);
 city.lit.forEach(m=>m.emissiveIntensity=m.isHall?.12+L:L);const N=L>.12;if(N!==nite){nite=N;city.setNight(N);beams.forEach(q=>q.visible=N);C.dark(n>.5)}
 post.blend(a.g,b.g,t,r,n>.5);
 const rush=Math.max(0,1-Math.abs(hour-8.6)/1.4,1-Math.abs(hour-18.2)/1.7);dens.c=hour<5.5||hour>23.2?.3:hour>21.5?.55:clamp(.72+.4*rush,0,1);dens.p=(hour<6||hour>23.5?.28:hour>22?.55:1)*(1-.35*r)};
const envs=()=>{const k=lerp(1,.3,clamp(SK.uNight.value*1.4-.3,0,1));car.parent.traverse(o=>{const m=o.material;if(m&&m.envMap&&m.isMeshStandardMaterial)m.envMapIntensity=k*(m.kinoL?.4:1)})};
let was=0;let et=0;const tick=dt=>{if(!on)return;const NT=C.now?C.now():0;if(NT){was=1;share(NT)}else{if(was){was=0;next=3+Math.random()*4}hour+=dt/60}if(hour>=24)hour-=24;next-=dt/60;if(next<0&&left<=0){left=1.4+Math.random()*2.4;next=left+5+Math.random()*7}if(left>0)left-=dt/60;const want=left>0?1:0;rn+=clamp(want-rn,-dt/14,dt/12);wet+=clamp((rn>.3?rn:0)-wet,-dt/80,dt/16);ut-=dt;if(ut<0){ut=.2;apply()}et-=dt;if(et<0&&rich){et=2;envs()}sv+=dt;if(sv>8){sv=0;mem.set('hour',hour.toFixed(2))}};
/* played together, the hour and the rain come from the clock of the server: a day is 24 minutes, and in every ten minutes there is one shower */
const share=t=>{const h=(t/6e4)%24;if(Math.abs(h-hour)>.02&&Math.abs(h-hour)<23.9)ut=0;hour=h;const n=Math.floor(t/6e5),r=k=>{const x=Math.sin(n*12.9898+k*78.233)*43758.5453;return x-Math.floor(x)},a=r(1)*3e5,s=t%6e5;left=s>a&&s<a+85e3+r(2)*14e4?1:0;next=99};
const start=v=>{on=v;if(v){nite=null;apply();if(rich)envs()}else dens.c=dens.p=1};
return{tick,start,dens,get on(){return on},get hour(){return hour},set hour(h){hour=h;if(on)apply()},shower(m){left=m;next=99},get rain(){return rn},set rain(v){rn=v;wet=v;left=v?9:0;apply()},text(){const h=Math.floor(hour),m=Math.floor((hour-h)*60);return h+':'+String(m-m%5).padStart(2,'0')}}};
