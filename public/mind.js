/* What drivers and passers-by make of a car that comes at them. Whose way crosses theirs is worked out from both speeds, a couple of seconds ahead:
   a driver swerves to the side where there is room and hoots, a passer-by jumps aside and runs. Drivers also give way to each other where streets cross. */
const buildMind=C=>{
const {me,cars,snd,say,isFoot}=C,cl=(x,a,b)=>Math.min(b,Math.max(a,x)),pick=l=>l[Math.floor(Math.random()*l.length)];
const W=[['Hara gedirsən?!','Ты куда едешь?!'],['Ay kor!','Глаза разуй!'],['Zolağına qayıt!','Вернись в свою полосу!'],['Dəli olmusan?','С ума сошёл?']];
let T=[];
/* the cars driven by people */
const threats=()=>{T=[];const s=isFoot()?0:Math.hypot(me.vx,me.vz);if(s>3)T.push({x:me.x,z:me.z,vx:me.vx,vz:me.vz,h:me.h,v:s,y:me.gy,o:me});for(const c of C.near()){const v=c.q&&!c.q.f&&!c.q.lent?c.q.v:0;if(Math.abs(v)>3)T.push({x:c.x,z:c.z,vx:Math.cos(c.h)*v,vz:-Math.sin(c.h)*v,h:c.h,v:Math.abs(v),o:c})}return T};
/* when the two are nearest and how the other one lies then: along my way and to the right of it */
const meet=(c,cx,cz,v,o)=>{const dx=o.x-c.x,dz=o.z-c.z,rx=o.vx-cx*v,rz=o.vz-cz*v,q=rx*rx+rz*rz;if(q<1)return null;const t=-(dx*rx+dz*rz)/q;if(t<0)return null;const mx=dx+rx*t,mz=dz+rz*t;return{t,q,d:Math.hypot(mx,mz),b:-mx*cz+mz*cx}};
const room=(c,cx,cz,s)=>{for(const o of cars){if(o===c||!o.s||Math.abs(o.x-c.x)>26||Math.abs(o.z-c.z)>26)continue;const dx=o.x-c.x,dz=o.z-c.z,a=dx*cx+dz*cz,b=-dx*cz+dz*cx;if(a>-5&&a<20&&Math.abs(b-s)<1.9)return false}return true};
const car=(c,dt,want)=>{const cx=Math.cos(c.h),cz=-Math.sin(c.h);c.et=Math.max(0,(c.et||0)-dt);c.hk=(c.hk||0)-dt;
 for(const o of T){if(Math.abs(o.x-c.x)>75||Math.abs(o.z-c.z)>75||o.y!==undefined&&c.y!==undefined&&Math.abs(o.y-c.y)>3)continue;const m=meet(c,cx,cz,c.v,o);if(!m||m.t>2.5||m.q<30||m.d>(c.k===3?3.3:2.5))continue;
  if(!(c.et>.35)){const w=c.s.w-.95,near=m.t<1.4?.9:0,l=c.lof||0;let best=null;for(const k of m.b>.3?[-1,1]:[1,-1]){const s=cl(cl(m.b+k*2.7,-3.8,3.8),-w-near-l,w+near-l),gap=Math.abs(m.b-s)-(room(c,cx,cz,s)?0:1.2);if(!best||gap>best.gap+.35)best={s,gap}}c.eo=l+best.s;c.et=Math.max(.9,m.t+.5);c.eg=best.gap;
   if(c.hk<0){c.hk=2.5+Math.random()*2;snd.hit(pick(['horn1','horn2','horn4']),c.x,c.z,1);if(Math.random()<.35)say(c,pick(W),2.4,2)}}
  if(m.t<1.6||c.eg<2.2)want=Math.min(want,Math.max(c.eg<1.6?0:4,c.v*.7))}
 /* where ways cross: the smaller street waits; on equal ones, he who has the other on his right */
 c.yk=(c.yk===undefined?Math.random()*.2:c.yk)-dt;if(c.yk<0){c.yk=.2;c.yt=1e9;if((c.yn||0)>0)c.yn-=.2;else{for(const o of cars){if(o===c||!o.s||o.dyn||o.v<1||Math.abs(o.x-c.x)>30||Math.abs(o.z-c.z)>30||Math.abs(Math.cos(o.h-c.h))>.78||o.y!==undefined&&c.y!==undefined&&Math.abs(o.y-c.y)>3)continue;const m=meet(c,cx,cz,Math.max(c.v,2),{x:o.x,z:o.z,vx:Math.cos(o.h)*o.v,vz:-Math.sin(o.h)*o.v});if(!m||m.t>2.4||m.d>3.4)continue;const a=c.s.cls,b=o.s.cls===undefined?5:o.s.cls,r=-(o.x-c.x)*cz+(o.z-c.z)*cx;if(a>b||a===b&&r>0)c.yt=Math.min(c.yt,Math.max(0,m.t*Math.max(c.v,2)-5.5))}
  if(c.yt<1e8){c.yw=(c.yw||0)+.2;if(c.yw>4){c.yw=0;c.yn=3;c.yt=1e9}}else c.yw=0}}
 if(c.yt<1e8)want=Math.min(want,c.yt*1.3);
 return want};
/* a passer-by: does somebody drive at him? then to which side to jump, and how far */
const walker=(c,home)=>{const x=c.x+(home?0:c.ox||0)+(c.sx||0),z=c.z+(home?0:c.oz||0)+(c.sz||0);for(const o of T){const dx=x-o.x,dz=z-o.z;if(Math.abs(dx)>45||Math.abs(dz)>45)continue;const ux=o.vx/o.v,uz=o.vz/o.v,a=dx*ux+dz*uz,b=-dx*uz+dz*ux;if(a<-1.5||a>4+o.v*1.35||Math.abs(b)>2.1+Math.min(.7,o.v*.03))continue;let k=b>=0?1:-1;const far=2.4+Math.min(1.3,o.v*.07),px=-uz,pz=ux,wall=s=>C.hit(x+px*s*far,z+pz*s*far,.3);if(wall(k)&&!wall(-k)&&a>o.v*.55)k=-k;return{x:px*k,z:pz*k,far,v:o.v,a}}return null};
return{threats,car,walker,get T(){return T}}};
