
/* One city for everybody. Among the players near each other the server names a leader: his game moves passers-by, traffic, buses and cats,
   the others draw what he tells. What the others do to them (hit, steal, scare) goes to him as a deed. Alone, or offline, everything runs as before. */
const buildShare=C=>{
const {T,city,me,hero,cars,folk,buses,LINES,LIFE,CR,snd,touch,toast,isFoot,busShow,busDress,busOff,spawn,col,fleet,KID}=C,SITE=window.SITE,H=city.H,NP=city.PPL.types.length;
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),num=(v,a,b)=>typeof v==='number'&&isFinite(v)?clamp(v,a,b):null,TAU=Math.PI*2,NET=()=>C.net(),foc=()=>isFoot()?{x:hero.px,z:hero.pz}:me;
let head=0,led=[],F=false,heard=-1e9,sendT=0,seenAt=0,own=[];
const on=()=>!!(SITE&&NET()&&NET().on),up=(...e)=>{if(F)SITE.tell({e,to:head})},all=(...e)=>{if(on())SITE.tell({e})},to=(l,...e)=>{if(on())SITE.tell({e,to:l})};

/* the eyes the leader keeps the city alive for: his own and those of the players he leads */
let V=[{x:0,z:0}];const eyes=()=>{const o=[foc()];if(led.length&&on())for(const l of led){const q=NET().P.get(l);if(q)o.push({x:q.x,z:q.z})}V=o;return V};
const dist=(x,z)=>{let d=1e9;for(const p of V)d=Math.min(d,Math.hypot(p.x-x,p.z-z));return d},eye=()=>V.length<2?V[0]:V[Math.floor(Math.random()*V.length)];

/* names: a car is its kind and place in the fleet, a bus its number, a passer-by his number */
const CAR=[];for(const c of cars)if(!c.bus&&!c.pol)(CAR[c.k]=CAR[c.k]||[])[c.slot]=c;buses.forEach((b,i)=>b.bi=i);folk.forEach((c,i)=>c.fi=i);
const idOf=c=>c.nid!==undefined?c.nid:c.bus?216+c.bi:c.man?c.fi:c.k*24+c.slot,ROW={c:new Map(),b:new Map(),f:new Map()},kindOf=c=>c.man?'f':c.bus?'b':'c';
const byId=(k,i)=>k==='f'?folk[i]:k==='b'?buses[i-216]:(CAR[Math.floor(i/24)]||[])[i%24],any=(k,i)=>F?ROW[k].get(i):byId(k,i);

/* ---- the leader tells ---- */
/* a car lying on its side or roof: how far it is turned over, in 63 steps */const E3=new T.Euler(0,0,0,'YZX'),rollOf=b=>{E3.setFromQuaternion(b.q);return(Math.round(((E3.x%TAU)+TAU)%TAU/TAU*63)%63)<<2};
const B8=x=>Math.round(((x%TAU)+TAU)%TAU/TAU*256)&255,pack=()=>{const L=[];for(const l of led){const q=NET().P.get(l);if(q)L.push(q)}if(!L.length)return null;const nr=(c,r)=>{for(const q of L)if(Math.abs(c.x-q.x)<r&&Math.abs(c.z-q.z)<r)return true;return false},o=foc(),ox=Math.round(o.x),oz=Math.round(o.z),fit=c=>Math.abs(c.x-ox)<1600&&Math.abs(c.z-oz)<1600;
 const a=cars.filter(c=>c.s&&!c.bus&&!c.pol&&c.x<1e5&&nr(c,430)&&fit(c)),b=buses.filter(c=>c.s&&c.x<1e5&&nr(c,480)&&fit(c)),f=folk.filter(c=>c.s&&c.x<1e5&&nr(c,140)&&fit(c)),k=LIFE.cats.map((c,i)=>[c,i]).filter(([c])=>c.x<1e5&&c.g.visible&&nr(c,80)&&fit(c)),fl=LIFE.flock;
 let n=22+a.length*8+b.length*10+f.length*8+k.length*7;if(n===484)n++;const u=new Uint8Array(n),d=new DataView(u.buffer);u[0]=0x57;u[1]=0x31;u[2]=NP;u[3]=a.length;u[4]=b.length;u[5]=f.length;u[6]=k.length;u[7]=fl&&Math.abs(fl[0]-ox)<1600&&Math.abs(fl[1]-oz)<1600?1:0;d.setInt32(8,ox);d.setInt32(12,oz);if(u[7]){d.setInt16(16,Math.round((fl[0]-ox)*20));d.setInt16(18,Math.round((fl[1]-oz)*20))}let p=22;
 const xz=(x,z)=>{d.setInt16(p,Math.round((x-ox)*20));d.setInt16(p+2,Math.round((z-oz)*20));p+=4},v8=(v,m)=>d.setInt8(p++,clamp(Math.round(v*m),-127,127));
 for(const c of a){u[p++]=c.k*24+c.slot;xz(c.x,c.z);u[p++]=B8(c.h);v8(c.v||0,3);u[p++]=(c.empty?1:0)|(c.dyn?2:0)|(c.dyn&&c.dyn.B?rollOf(c.dyn.B):0)}
 for(const c of b){u[p++]=216+c.bi;d.setUint16(p,c.l?LINES.indexOf(c.l):65535);p+=2;xz(c.x,c.z);u[p++]=B8(c.h);v8(c.v||0,3);u[p++]=c.empty?1:0}
 for(const c of f){u[p++]=c.fi;xz(c.x+(c.ox||0),c.z+(c.oz||0));u[p++]=B8(c.h);u[p++]=clamp(Math.round((c.v||0)*20),0,255);u[p++]=c.fl?64:c.rx?c.rx.m:c.run>0?65:255}
 for(const [c,i] of k){u[p++]=i;xz(c.x,c.z);u[p++]=B8(c.h);u[p++]=['sit','walk','run','pet','follow'].indexOf(c.st)&7}
 return u};

/* ---- the others draw ---- */
const NOSEG={bus:1,ax:0,az:0,tx:1,tz:0,l:1,w:3,cls:5},hide=c=>{const k=kindOf(c);if(c.nid!==undefined)ROW[k].delete(c.nid);c.nid=undefined;c.net=null;c.dyn=null;c.loc=0;c.nr=c.nrs=0;c.fl=null;if(c.bus)busOff(c);else{c.s=null;c.x=c.z=1e6}};
const seat=(k,i,kd,x,z)=>{let c=ROW[k].get(i);if(c)return c;const free=o=>o&&!o.hold&&o.nid===undefined,pool=k==='f'?folk:k==='b'?buses:CAR[kd]||[],same=k==='f'?folk[i]:byId(k,i);
 if(free(same)&&(k!=='f'||same.fi%NP===kd))c=same;if(!c)for(const o of pool)if(free(o)&&(k!=='f'||o.fi%NP===kd)){c=o;break}
 /* a phone keeps fewer of them than a computer: then the nearest ones are drawn */
 if(!c){const W=foc(),d=Math.hypot(x-W.x,z-W.z);let bd=d+25;for(const o of pool)if(o.net&&!o.loc&&!o.fl&&(k!=='f'||o.fi%NP===kd)){const q=Math.hypot(o.net.x-W.x,o.net.z-W.z);if(q>bd){bd=q;c=o}}if(!c)return null;hide(c)}
 c.nid=i;c.net=null;ROW[k].set(i,c);return c};
const put=(k,i,kd,x,z,h,v)=>{const c=seat(k,i,kd,x,z);if(!c)return null;const n=c.net;if(!n){Object.assign(c,{x,z,h,v,dyn:null,loc:0,fl:null,rx:null,run:0,ox:0,oz:0,sx:0,sz:0,cross:0,dg:0,push:0,segT:0});if(!c.bus)c.s=NOSEG}else if(Math.hypot(x-c.x,z-c.z)>14&&!c.loc&&!c.fl){c.x=x;c.z=z;c.h=h}c.net={x,z,h,v,t:0,at:performance.now()};return c};
const read=(l,u)=>{if(l!==head||u.length<22)return;const d=new DataView(u.buffer,u.byteOffset,u.length),np=u[2]||NP,ox=d.getInt32(8),oz=d.getInt32(12),na=u[3],nb=u[4],nf=u[5],nk=u[6];if(u.length<22+na*8+nb*10+nf*8+nk*7||Math.abs(ox)>4e4||Math.abs(oz)>4e4)return;
 if(!F){F=true;for(const c of cars)if(!c.pol&&!c.hold&&!c.net)hide(c);for(const c of folk)hide(c);for(const c of LIFE.cats)c.net=null}heard=performance.now();let p=22;const X=()=>ox+d.getInt16(p)/20,Z=()=>oz+d.getInt16(p+2)/20,A=o=>u[o]/256*TAU;
 LIFE.flock=u[7]?[ox+d.getInt16(16)/20,oz+d.getInt16(18)/20]:null;
 for(let i=0;i<na;i++,p+=8){const id=u[p];p++;const c=put('c',id,Math.floor(id/24),X(),Z(),A(p+4),d.getInt8(p+5)/3);if(c){c.empty=!!(u[p+6]&1);c.nr=(u[p+6]>>2)/63*TAU}p--}
 for(let i=0;i<nb;i++,p+=10){const id=u[p],li=d.getUint16(p+1);p+=3;const c=put('b',id,0,X(),Z(),A(p+4),d.getInt8(p+5)/3);if(c){c.s={bus:1};c.empty=!!(u[p+6]&1);const L=LINES[li]||null;if(c.nl!==li||!c.g.visible){c.nl=li;c.l=L;busDress(c,L)}c.g.visible=true}p-=3}
 for(let i=0;i<nf;i++,p+=8){const id=u[p];p++;const m=u[p+6],c=put('f',id,id%np%NP,X(),Z(),A(p+4),u[p+5]/20);if(c){if(m===64){if(!c.fl&&!(c.fell>performance.now()))fallen(c)}else if(m===65)c.run=.6;else if(m<32){if(!(c.rxL>performance.now()))c.rx={m,t:.7,h:c.net.h,net:1}}else if(c.rx&&c.rx.net)c.rx=null}p--}
 for(let i=0;i<nk;i++,p+=7){const c=LIFE.cats[u[p]];p++;if(c){const n={x:X(),z:Z(),h:A(p+4),at:heard};if(!c.net||Math.hypot(c.x-n.x,c.z-n.z)>8){c.x=n.x;c.z=n.z;c.h=n.h}c.net=n;c.st=['sit','walk','run','pet','follow'][u[p+5]]||'sit'}p--}};
const fallen=c=>{c.fell=performance.now()+5500;C.TR().knock(c,Math.cos(c.h)*2,-Math.sin(c.h)*2,1.2,true)};
let sg=0;const puppets=dt=>{const now=performance.now();sg=(sg+1)%30;let j=0;
 for(const k of ['c','b','f'])for(const c of [...ROW[k].values()]){const n=c.net;if(!n||now-n.at>1400){hide(c);continue}n.t+=dt;if(c.push>0)c.push-=dt;
  if(c.fl){C.TR().fall(c,dt);if(!c.fl)c.fell=now+2500;continue}
  if(c.loc>0&&c.dyn){c.loc-=dt;CR.move(c,dt);if(c.loc<=0){c.loc=0;c.dyn=null}continue}
  const q=Math.min(n.t,.45),x=n.x+Math.cos(n.h)*n.v*q,z=n.z-Math.sin(n.h)*n.v*q,e=Math.min(1,dt*(k==='f'?6:9));c.x+=(x-c.x)*e;c.z+=(z-c.z)*e;const dh=wrap(n.h-c.h);c.h+=dh*e;c.v+=(n.v-c.v)*Math.min(1,dt*8);
  if(k==='b'){c.ste=clamp(dh*3,-.5,.5);busShow(c,dt)}
  else if((j++%30)===sg||c.s===NOSEG){const s=city.near(c.x,c.z,14,s=>s.cls<8);c.s=s?s.o.s:{...NOSEG}}}};

/* the leader has gone, or we have driven apart: what was only drawn comes alive here, from the place where it is */
const wake=()=>{F=false;for(const c of [...ROW.c.values()]){const n=city.near(c.x,c.z,12,s=>s.cls<7);if(!n||c.empty&&!n){hide(c);continue}const s=n.o.s,dir=Math.cos(c.h)*s.tx-Math.sin(c.h)*s.tz>=0?1:-1;ROW.c.delete(c.nid);Object.assign(c,{nid:undefined,net:null,loc:0,dyn:null,s,dir:s.ow||dir,r:Math.random(),want:10+Math.random()*6,push:0,mood:Math.random(),lof:undefined,av:0,bl:0,blend:3,side:1,lat:1});c.f=c.dir>0?n.o.t:s.l-n.o.t;if(c.empty){c.dyn={vx:0,vz:0,w:0,t:0};c.wreck=1}}
 for(const c of [...ROW.b.values()]){const l=c.l;if(!l){hide(c);continue}let b=0,bd=1e9;l.p.forEach((p,i)=>{const d=Math.hypot(p[0]-c.x,p[1]-c.z);if(d<bd){bd=d;b=i}});if(bd>40){hide(c);continue}ROW.b.delete(c.nid);Object.assign(c,{nid:undefined,net:null,d:l.L[b],off:null,wait:0,s:{bus:1}});c.st=l.stops.findIndex(s=>s>c.d+15);if(c.st<0)c.st=1e6}
 for(const c of [...ROW.f.values()]){ROW.f.delete(c.nid);Object.assign(c,{nid:undefined,net:null,rx:null,want:1.1+Math.random()*.6,cross:0,seen:1});if(!c.fl)C.TR().snapTo(c)}
 for(const c of LIFE.cats)c.net=null};

/* ---- deeds ---- */
const hex=c=>'#'+c.getHexString(),grab=c=>{const k=new T.Color();if(c.bus)c.b.getColorAt(0,k);else fleet[c.k].getColorAt(c.slot,k);return k};
let asked=0;
const DO={
 kn:(l,i,vx,vz,u)=>{const c=folk[i];if(c&&c.s&&!c.fl)C.TR().knock(c,num(vx,-30,30)||0,num(vz,-30,30)||0,num(u,0,8)||1)},
 sc:(l,x,z,r,s)=>{if(num(x,-4e4,4e4)!==null&&num(z,-4e4,4e4)!==null)C.TR().scare(x,z,num(r,0,60)||10,!!s)},
 wk:(l,x,z,r,m)=>{if(num(x,-4e4,4e4)!==null&&num(z,-4e4,4e4)!==null)C.TR().wake(x,z,num(r,0,30)||4,num(m,1,10)||6)},
 bm:(l,x,z)=>{if(num(x,-4e4,4e4)!==null&&num(z,-4e4,4e4)!==null)C.TR().boom(x,z)},
 fe:(l,i,x,z)=>{const c=folk[i];if(c&&c.s)C.TR().flee(c,num(x,-4e4,4e4)||0,num(z,-4e4,4e4)||0)},
 rx:(l,i,m,t,h)=>{const c=folk[i];if(c&&c.s&&!c.fl&&num(m,0,31)!==null)c.rx={m:m|0,t:num(t,0,20)||2,h:num(h,-7,7)||0}},
 rm:(l,i,vx,vz,w,nx,nz,v)=>{const c=byId('c',i);if(!c||!c.s)return;const d=CR.wake(c);d.vx+=num(vx,-30,30)||0;d.vz+=num(vz,-30,30)||0;d.w=clamp(d.w+(num(w,-5,5)||0),-4.5,4.5);d.t=0;CR.dmg(c,num(nx,-1,1)||0,num(nz,-1,1)||0,num(v,0,40)||0);CR.fling(c,num(nx,-1,1)||0,num(nz,-1,1)||0,num(v,0,40)||0)},
 ps:(l,i)=>{const c=i>=216?buses[i-216]:byId('c',i);if(c)c.push=1.5},
 gs:(l,i)=>{const c=byId('c',i);if(c&&c.s){c.hur=6;c.v=Math.max(c.v||0,6)}},
 pt:(l,i)=>{const c=LIFE.cats[i];if(c&&c.x<1e5){c.st='pet';c.w=3.4}},
 /* somebody led takes a car out of the traffic: the first one gets it */
 jk:(l,i)=>{const c=i>=216?buses[i-216]:byId('c',i),id=c&&(c.bus?'bus':KID[c.k]);if(!id||!c.s||c.hold||c.x>1e5)return;const m=['jo',id,i,Math.round(c.x*100)/100,Math.round(c.z*100)/100,Math.round(c.h*1000)/1000,hex(grab(c)),c.empty?1:0];if(!c.empty)C.TR().eject(c);C.TR().lift(c,l);to(l,...m)},
 jo:(l,id,i,x,z,h,k,e)=>{if(l!==head&&performance.now()-asked>4000||performance.now()-asked>6000)return;asked=0;if(!isFoot()||num(x,-4e4,4e4)===null||num(z,-4e4,4e4)===null||Math.hypot(x-hero.px,z-hero.pz)>25||!(id==='bus'||KID.includes(id)))return;const c=ROW[i>=216?'b':'c'].get(i);if(c)hide(c);C.TR().got(id,{x,z,h:num(h,-10,10)||0},/^#[0-9a-f]{6}$/.test(k)?new T.Color(k):null,!e)},
 dr:(l,id,x,z,h,k)=>{const n=id==='bus'?3:KID.indexOf(id);if(n<0||num(x,-4e4,4e4)===null||num(z,-4e4,4e4)===null)return;C.TR().place(n,x,z,num(h,-10,10)||0,/^#[0-9a-f]{6}$/.test(k)?new T.Color(k):null,null,l)},
 wh:l=>NET().wheel(l),wm:(l,to)=>NET().wheelMoved(l,to),wn:(l,w)=>NET().wheelNo(l,w),wg:(l,...a)=>NET().wheelMine(l,...a),
 gn:(l,a)=>{if(Array.isArray(a)&&a.length<=24)for(let i=0;i+1<a.length;i+=2)if(num(a[i],-4e4,4e4)!==null&&num(a[i+1],-4e4,4e4)!==null)C.TR().vanish(a[i],a[i+1])}
};
const LED=new Set(['kn','sc','wk','bm','fe','rx','rm','ps','gs','pt','jk','dr']);
let parkAsk=null;const parked=(r,go)=>{if(!on())return go();parkAsk={r,go,t:performance.now()};SITE.tell({pk:[r.x,r.z]})};
if(SITE&&SITE.on){SITE.world.on(read);SITE.on(m=>{if(m.w!==undefined){const h=typeof m.w==='string'?m.w:0;if(h!==head){head=h;if(F)wake()}led=Array.isArray(m.f)?m.f.filter(q=>typeof q==='string').slice(0,59):[];return}
 if(m.pks)return void m.pks.forEach(q=>city.CARS.gone(+q[0],+q[1]));
 if(m.pk){const q=parkAsk;if(m.me&&q&&Math.hypot(q.r.x-m.pk[0],q.r.z-m.pk[1])<1){parkAsk=null;if(isFoot())q.go();else city.CARS.gone(m.pk[0],m.pk[1])}else if(m.no&&q){parkAsk=null;city.CARS.gone(m.pk[0],m.pk[1]);toast('Эту машину уже взяли')}else city.CARS.gone(+m.pk[0],+m.pk[1]);return}
 if(m.ride!==undefined)return;/* seats are settled between the games, see net.js */
 if(Array.isArray(m.e)&&typeof m.i==='string'){const [k,...a]=m.e;if(LED.has(k)&&(F||!led.includes(m.i)))return;try{if(DO[k])DO[k](m.i,...a);else C.FUN()&&C.FUN().hear(m.i,k,...a)}catch(e){console.warn(e)}}})}

const steal=c=>{if(performance.now()-asked<1500)return;asked=performance.now();up('jk',idOf(c));toast('Дёргаю дверь…')};
/* who starts a street scene when several walk together: one of them, always the same */
const first=r=>{if(!on()||!SITE.me)return true;const W=foc();for(const q of NET().P.values())if(q.f&&!q.ri&&!q.z0&&q.id<SITE.me&&Math.hypot(q.x-W.x,q.z-W.z)<r)return false;return true};
let hT=0;const tick=dt=>{eyes();if(F&&(!on()||!head||performance.now()-heard>2600)){wake()}
 if(on()&&!F&&led.length&&(sendT-=dt)<0){sendT=.2;const u=pack();if(u)SITE.world.send(u)}
 if((hT-=dt)<0){hT=4;for(const c of cars)if(typeof c.hold==='string'&&!(on()&&NET().P.has(c.hold)))c.hold=false}
 if(!on()&&(led.length||head)){led=[];head=0}};
return{tick,puppets,eyes,dist,eye,up,all,to,idOf,steal,parked,first,hex,grab,on,hide,ROW,DO,get F(){return F},get head(){return head},get led(){return led},get V(){return V}}};
