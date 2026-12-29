 
const buildGun=C=>{
const {T,S,cam,city,me,hero,cars,folk,FX,snd,CR,LIFE,TR,POL,touch,toast,$,isFoot,play}=C,{H}=city,D=new T.Vector3(),O=new T.Vector3(),aim=$('aim'),fire=$('bfire');let cd=0,ammo=12,rel=0,down=false,seen=0;
const on=()=>LIFE.held==='gun'&&isFoot()&&play();
const tg=new T.BufferGeometry();tg.setAttribute('position',new T.BufferAttribute(new Float32Array(6),3));const tr=new T.Line(tg,new T.LineBasicMaterial({color:0xffe2a0,transparent:true,opacity:0,toneMapped:false,depthWrite:false}));tr.frustumCulled=false;S.add(tr);
 
const cast=()=>{cam.getWorldDirection(D);O.copy(cam.position);const L=95,help=touch?.075:.028,start=Math.hypot(hero.px-O.x,hero.pz-O.z)*.8;let wall=L;for(let t=start+.6;t<L;t+=.7){const x=O.x+D.x*t,y=O.y+D.y*t,z=O.z+D.z*t,h=H(x,z);if(y<h+.05){wall=t;break}if(y<h+12&&city.hit(x,z,.02)){wall=t;break}}
 let best=null,bt=wall;const probe=(x,y,z,r,hh,o,k)=>{const dx=x-O.x,dz=z-O.z,t=dx*D.x+dz*D.z,len=Math.hypot(D.x,D.z)||1,T2=t/(len*len);if(T2<start+.3||T2>bt)return;const px=O.x+D.x*T2-x,pz=O.z+D.z*T2-z,py=O.y+D.y*T2,sl=k===0?help*T2:0;if(Math.hypot(px,pz)<r+sl&&py>y-.1-sl&&py<y+hh+sl){best={o,k,t:T2};bt=T2}};
 for(const c of folk)if(c.s&&c.x<1e5&&!c.fl){const x=c.x+(c.ox||0),z=c.z+(c.oz||0);probe(x,H(x,z),z,.32,1.8,c,0)}
 for(const c of cars)if(c.s&&c.x<1e5)probe(c.x,H(c.x,c.z),c.z,c.bus?1.8:1.35,c.bus?3:1.5,c,1);
 if(Math.hypot(me.x-hero.px,me.z-hero.pz)>2)probe(me.x,H(me.x,me.z),me.z,1.3,1.4,me,2);
 return{b:best,t:bt,wall:bt>=wall}};
const bang=()=>snd.hit('shot1',undefined,undefined,.8,.94+Math.random()*.12);
const shoot=()=>{if(!on()||cd>0||rel>0||hero.kn>0)return;if(ammo<=0){rel=1.3;snd.click(700,.05,.12,'square');snd.click(1100,.05,.12,'square',.7);toast('Перезарядка');return}
 ammo--;cd=.24;hero.yaw+=(Math.random()-.5)*.012;hero.pitch=Math.max(-.35,hero.pitch-.012);hero.h=hero.yaw;hero.drag=1.5;const r=cast(),y=H(hero.px,hero.pz)+1.42,c=Math.cos(hero.h),s=Math.sin(hero.h),gx=hero.px+c*.95+s*.2,gz=hero.pz-s*.95+c*.2,X=O.x+D.x*r.t,Y=O.y+D.y*r.t,Z=O.z+D.z*r.t;
 tg.attributes.position.array.set([gx,y,gz,X,Y,Z]);tg.attributes.position.needsUpdate=true;tr.material.opacity=.75;FX.glow.put({x:gx,y,z:gz,vx:0,vy:0,vz:0,l:.06,s0:.5,s1:.15,a:1,c:[3,2,.8]});FX.smoke(gx,y,gz,c*1.5,-s*1.5,{a:.16,s0:.08,s1:.6,l:.7});bang();C.shake(.05);
 TR.wake(hero.px+c*14,hero.pz-s*14,16,touch?4:10);TR.scare(hero.px,hero.pz,46,true);POL.crime('shot',8);
 const b=r.b;if(b&&b.k===0){const o=b.o;TR.knock(o,D.x*2.4,D.z*2.4,.7);if(o.fl)o.fl.len=9+Math.random()*7;POL.crime('wound',9);LIFE.rep(-1)}
 else if(b&&b.k===1){const o=b.o;FX.sparks(X,Y,Z,-D.x,-D.z,3,touch?4:9);if(!o.bus){const SH=C.sh();if(SH.F&&o.nid!==undefined)SH.up('gs',o.nid);CR.dmg(o,-D.x,-D.z,6);o.hur=6;o.v=Math.max(o.v||0,6);o.shots=(o.shots||0)+1}CR.noise(5,X,Z)}
 else if(b&&b.k===2){FX.sparks(X,Y,Z,-D.x,-D.z,3,6);CR.dmg(me,-D.x,-D.z,5)}
 else if(r.t<94){FX.sparks(X,Y,Z,-D.x*.6,-D.z*.6,2,touch?2:4);FX.smoke(X,Y,Z,-D.x,-D.z,{a:.3,s0:.1,s1:.8,l:.8,c:[.6,.56,.5]})}};
addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&e.button===0&&e.target&&e.target.id==='gl'&&on()){down=true;shoot()}});addEventListener('pointerup',()=>down=false);
fire.addEventListener('pointerdown',e=>{e.preventDefault();try{fire.setPointerCapture(e.pointerId)}catch(_){}down=true;shoot()});for(const v of ['pointerup','pointercancel','lostpointercapture'])fire.addEventListener(v,()=>down=false);
let u=0,was=false;const tick=dt=>{cd-=dt;if(rel>0&&(rel-=dt)<=0)ammo=12;if(tr.material.opacity>0)tr.material.opacity=Math.max(0,tr.material.opacity-dt*9);const o=on();hero.aimAt(o,-(hero.pitch-.16)*.8,dt);if(o){if(hero.v<.4)hero.h=hero.yaw}if(o!==was){was=o;aim.hidden=!o;fire.hidden=!o||!$('hud').classList.contains('t');if(!o)down=false}if(!o)return;if(down)shoot();u-=dt;if(u<0){u=.12;const r=cast();aim.classList.toggle('on',!!(r.b&&r.b.k<2))}};
return{tick,shoot,cast,get ammo(){return ammo}}};
