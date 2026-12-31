 
const buildCrash=C=>{
const {T,S,city,me,cars,FX,snd,H,SK,touch,still,own,ui}=C,clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),R=(a=1)=>(Math.random()-.5)*2*a;
 
const SPEC={alov:[1350,14.6,.0042,0],visne:[1060,11.4,.0072,1],gece:[1480,13,.0058,0],firtina:[1850,14.2,.0044,0],gumus:[1520,13,.0055,0],qu:[1300,13.2,.0055,0],dalga:[1420,10.6,.0080,1],keci:[1210,10.4,.0095,1],bus:[11000,8.6,.0045,1]},MASS=[1300,1060,1400,11000,1210,1850,1520,1480,1420];
const sat=a=>{const x=a*7.5;return Math.sin(1.45*Math.atan(x))};
 
const drive=(dt,key,G,f,s)=>{const [m,mu0,soft,tall]=SPEC[G.id],wet=SK.uWet.value,road=C.road(),D=me.dm,mu=mu0*(1-.3*wet)*(road?1:.8),v=Math.abs(f),L=2.6,a=1.25,b=1.35,hurtP=1-.22*clamp(D.t-.8,0,1),dead=D.dead||me.dry||me.cough>0;
 const target=(key.left?1:0)-(key.right?1:0);me.steer+=clamp(target-me.steer,-dt*(target?3.4+v*.03:6),dt*(target?3.4+v*.03:6));
 const f0=f,up=!dead&&key.gas&&key.drift&&f>1&&f<15&&Math.abs(me.steer)<.35;
  
 let ax=0;if(key.gas&&!dead)ax+=f<0?mu*1.25:Math.min(mu*(up?1.1:1.02),G.pw*hurtP*(1-Math.max(0,f)/(G.top*hurtP)));if(key.brake)ax-=f>0?mu*1.3:f>-11&&!dead?7.5:0;if(key.drift&&!up)ax-=Math.sign(f)*Math.min(v/dt,mu*.42);
 f+=ax*dt;f-=f*(key.gas?.05:.32)*dt;if(!key.gas&&!key.brake&&Math.abs(f)<.25)f=0;
 const nose=clamp(ax/9.8*.16,-.2,.16),max=Math.min(.62,.10+Math.atan(L*mu/(v*v+1))*1.05),slip=v>5?Math.atan2(s,v):0;let d=clamp(me.steer*max-(v>7?slip*.62*Math.sign(f):0)+D.pull*.02*Math.min(1,v/9),-.72,.72);
 const w=me.w||0,af=Math.atan2(s-w*a,Math.max(1.5,v))+d*Math.sign(f||1),ar=Math.atan2(s+w*b,Math.max(1.5,v));
 const use=Math.sqrt(Math.max(.12,1-Math.pow(Math.min(1,Math.abs(key.gas?ax:0)/(mu*1.1)),2)*.55)),hb=key.drift&&!up?.34:1;
 const Ff=-mu*.5*(1-nose)*sat(af),Fr=-mu*.52*(1+nose)*sat(ar)*use*hb*(key.brake&&f>0?.93:1),k2=1.75;
 let wd=w+(-Ff*a+Fr*b)/k2*dt*1.15;wd*=Math.exp(-(hb<1?.7:1.5)*dt);const sd=s+(Ff*Math.cos(d)+Fr)*dt;
  
 const mix=clamp((v-3)/4,0,1),wk=f*Math.tan(d)/L;let w1=wk+(wd-wk)*mix;const s1=s*Math.exp(-10*dt)*(1-mix)+sd*mix;if(up)w1*=.94;w1=clamp(w1,-3,3);me.w=w1;me.h+=w1*dt;
  
 const la=clamp(w1*f,-mu*1.1,mu*1.1),acc=(f-f0)/Math.max(.001,dt),RT=la*soft,PT=up?.21:clamp(acc*(.0022+soft*.32),-.075,.055);
 me.rv=(me.rv||0)+((RT-me.roll)*62-(me.rv||0)*6.4)*dt;me.roll=clamp(me.roll+me.rv*dt,-.16,.16);
 const wasUp=me.pit>.07;me.pv=(me.pv||0)+((PT-(me.pit||0))*(up?26:58)-(me.pv||0)*(up?6:6.6))*dt;me.pit=clamp((me.pit||0)+me.pv*dt,-.09,.27);if(wasUp&&me.pit<.05&&f>3){C.shake(.12);ui.thud(70)}
 const lim=mu*(tall?.70:.93),ex=Math.max(0,Math.abs(la)-lim),tp=Math.sign(la)*Math.min(.3,ex*(tall?.085:.05));me.tilt=(me.tilt||0)+(tp-(me.tilt||0))*Math.min(1,dt*(tp?3:6));
 me.slip=Math.abs(s1);return[f,s1]};
 
const dmAttr=(m,n)=>{const g=new T.BufferGeometry(),o=m.geometry;for(const k in o.attributes)g.setAttribute(k,o.attributes[k]);g.setIndex(o.index);const a=new T.InstancedBufferAttribute(new Float32Array(n*4),4);for(let i=0;i<n;i++)a.array[i*4+3]=1;a.setUsage(T.DynamicDrawUsage);g.setAttribute('aDm',a);g.boundingSphere=o.boundingSphere;m.geometry=g;return m.dmA=a};
const put=(a,i,d)=>{a.array.set([d.f,d.r,d.l,1-d.rr],i*4);a.needsUpdate=true};
const fresh=()=>({f:0,r:0,l:0,rr:0,t:0,pull:0,dead:false,fire:0});me.dm=fresh();
 
let skin=null;const collect=()=>{skin=[];C.car.updateMatrixWorld(true);const inv=new T.Matrix4().copy(C.car.matrixWorld).invert(),skip=new Set();for(const w of C.alovWheels)w[2].traverse(o=>skip.add(o));const seen=new Map();for(const g of own)g.traverse(o=>{if(!o.isMesh||skip.has(o)||o.isInstancedMesh||!o.geometry.attributes.position||o.material.transparent&&o.material.isMeshBasicMaterial)return;const G=o.geometry.clone();o.geometry=G;skin.push({G,m:new T.Matrix4().multiplyMatrices(inv,o.matrixWorld),p:G.attributes.position.array.slice(),n:G.attributes.normal?G.attributes.normal.array.slice():null})})};
const dent=(px,py,pz,nx,nz,amt)=>{if(!skin)collect();const r=.55+.75*amt,V=new T.Vector3(),I=new T.Matrix4(),N=new T.Vector3();for(const q of skin){const a=q.G.attributes.position,b=q.G.attributes.normal;I.copy(q.m).invert();N.set(nx,0,nz).transformDirection(I);const sc=N.length()||1;let ch=false;for(let i=0;i<a.count;i++){V.fromBufferAttribute(a,i).applyMatrix4(q.m);const dx=V.x-px,dy=(V.y-py)*.75,dz=V.z-pz,d=Math.sqrt(dx*dx+dy*dy+dz*dz);if(d>r)continue;const k=(1-d/r),z=Math.sin(V.x*9+V.y*7)*Math.sin(V.z*8+V.x*5),e=k*k*amt*.55*(.75+.5*z);V.x+=nx*e;V.z+=nz*e;V.y+=z*.05*amt*k;V.applyMatrix4(I);a.setXYZ(i,V.x,V.y,V.z);if(b){b.setXYZ(i,b.getX(i)+N.x/sc*z*k*1.1,b.getY(i)+z*k*.5,b.getZ(i)+N.z/sc*k*.4)}ch=true}if(ch){a.needsUpdate=true;if(b){q.G.normalizeNormals();b.needsUpdate=true}}}};
const repair=()=>{me.dm=fresh();me.w=0;if(skin)for(const q of skin){q.G.attributes.position.array.set(q.p);q.G.attributes.position.needsUpdate=true;if(q.n){q.G.attributes.normal.array.set(q.n);q.G.attributes.normal.needsUpdate=true}}show()};
const show=()=>{const m=C.body();if(!m)return;if(!m.dmA)dmAttr(m,1);put(m.dmA,0,me.dm)};
 
const DN=touch?26:70,db=new T.InstancedMesh(new T.BoxGeometry(1,1,1),new T.MeshPhongMaterial({color:0xffffff,shininess:70,specular:0x444444}),DN);db.frustumCulled=false;db.castShadow=!touch;S.add(db);const P=[...Array(DN)].map(()=>({t:0})),M=new T.Matrix4(),Q=new T.Quaternion(),E=new T.Euler(),V3=new T.Vector3(),Z=new T.Matrix4().makeScale(0,0,0),K=new T.Color();for(let i=0;i<DN;i++){db.setMatrixAt(i,Z);db.setColorAt(i,K.set('#ffffff'))}let di=0;
const part=(x,y,z,vx,vy,vz,sx,sy,sz,c,h=0,l=14)=>{const i=di;di=(di+1)%DN;Object.assign(P[i],{t:l,x,y,z,vx,vy,vz,s:[sx,sy,sz],h,a:0,b:0,wa:R(9),wb:R(9),wh:R(6)});db.setColorAt(i,K.set(c).convertSRGBToLinear());db.instanceColor.needsUpdate=true};
const shards=(x,y,z,vx,vz,n,c)=>{for(let i=0;i<n;i++){const s=.03+Math.random()*.06;part(x+R(.4),y+R(.2),z+R(.4),vx*.5+R(2.4),1+Math.random()*2.6,vz*.5+R(2.4),s,.012,s*1.4,c,Math.random()*6,9)}};
const partTick=dt=>{let any=false;for(let i=0;i<DN;i++){const p=P[i];if(p.t<=0)continue;p.t-=dt;any=true;if(p.t<=0){db.setMatrixAt(i,Z);continue}if(!p.still){p.vy-=9.8*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;p.a+=p.wa*dt;p.b+=p.wb*dt;p.h+=p.wh*dt;const g=H(p.x,p.z)+.12+p.s[1]/2;if(p.y<g){p.y=g;p.vy=Math.abs(p.vy)>1.2?-p.vy*.32:0;p.vx*=.6;p.vz*=.6;p.wa*=.5;p.wb*=.5;p.wh*=.6;if(!p.vy){p.a+=(Math.round(p.a/Math.PI)*Math.PI-p.a)*.4;p.b+=(Math.round(p.b/Math.PI)*Math.PI-p.b)*.4}}}E.set(p.a,p.h,p.b,'YXZ');const k=Math.min(1,p.t);db.setMatrixAt(i,M.compose(V3.set(p.x,p.y,p.z),Q.setFromEuler(E),new T.Vector3(p.s[0]*k,p.s[1]*k,p.s[2]*k)))}db.visible=any;if(any)db.instanceMatrix.needsUpdate=true};
 
 
const noise=(v,x,z)=>{const k=Math.min(1,.35+v/26),r=.88+Math.random()*.26;if(v>11){snd.hit('crash',x,z,k,r);snd.hit(Math.random()<.5?'glassb':'glassc',x,z,k*.55,r);if(v>17)setTimeout(()=>snd.hit('clang',x,z,k*.5,r),260)}else if(v>5){snd.hit('bump',x,z,k*1.1,r);if(Math.random()<.5)snd.hit('clang',x,z,k*.28,1.1*r)}else snd.hit('thud',x,z,k,r)};
 
let last=0;const hurt=(nx,nz,v,quiet)=>{const t=performance.now();if(v<6.5||t-last<220)return;last=t;const D=me.dm,c=Math.cos(me.h),s=Math.sin(me.h),u=-(nx*c-nz*s),w=-(nx*s+nz*c),k=clamp((v-6)/42,.02,.45),L=C.size()[0]/2,W=C.size()[1]/2,al=clamp(Math.abs(u)*1.5-.35,0,1);if(!quiet)noise(v);
 if(u>.35)D.f=clamp(D.f+k*al,0,1);if(u<-.35)D.r=clamp(D.r+k*al,0,1);if(w>.45)D.rr=clamp(D.rr+k*(1.1-al*.8),0,1);if(w<-.45)D.l=clamp(D.l+k*(1.1-al*.8),0,1);D.t=Math.min(1.5,D.t+k*k*.5+k*.05);D.pull=clamp(D.pull+w*k*.12,-.35,.35);
 const px=u*L*(Math.abs(u)>.5?1:.6),pz=w*W*(Math.abs(w)>.4?1:.6),X=me.x+px*c+pz*s,Zz=me.z-px*s+pz*c;if(C.isAlov())dent(px,.62,pz,-u,-w,k);show();
 if(v>7){shards(X,me.y+.7,Zz,me.vx,me.vz,touch?4:Math.min(14,v|0),Math.random()<.5?'#dfeef2':'#f3f0e6');for(let i=0;i<4;i++)FX.smoke(X,me.y+.7,Zz,nx,nz,{a:.35,s1:2})}
 if(!D.bf&&D.f>.8){D.bf=1;part(me.x+c*(L+.1),me.y+.45,me.z-s*(L+.1),me.vx*.5+c*2,2.2,me.vz*.5-s*2,.16,.2,C.size()[1]*.96,C.tint(),me.h,40);C.toast('Бампер отвалился')}if(!D.br&&D.r>.8){D.br=1;part(me.x-c*(L+.1),me.y+.45,me.z+s*(L+.1),me.vx*.5-c*2,2,me.vz*.5+s*2,.16,.2,C.size()[1]*.96,C.tint(),me.h,40)}
 if(v>9&&C.crime)C.crime('crash',v)};
 
const cd=c=>c.dm||(c.dm=fresh());const cshow=c=>{const m=C.fleet[c.k];if(!m||c.bus||c.pol)return c.cshow&&c.cshow();if(!m.dmA)dmAttr(m,m.count);put(m.dmA,c.slot,cd(c))};
const fix=c=>{c.dyn=null;c.blend=0;c.wreck=0;if(c.dm&&c.dm.t){c.dm=fresh();cshow(c)}};
const wake=c=>c.dyn||(c.dyn={vx:Math.cos(c.h)*c.v,vz:-Math.sin(c.h)*c.v,w:0,t:0});
const dmg=(c,nx,nz,v)=>{if(v<3.5)return;const D=cd(c),cc=Math.cos(c.h),s=Math.sin(c.h),u=nx*cc-nz*s,w=nx*s+nz*cc,k=clamp((v-3)/18,.04,.9);if(u>.4)D.f=clamp(D.f+k,0,1);else if(u<-.4)D.r=clamp(D.r+k,0,1);if(w>.5)D.rr=clamp(D.rr+k*.9,0,1);else if(w<-.5)D.l=clamp(D.l+k*.9,0,1);D.t+=k*k*.6+k*.1;cshow(c);if(v>7)shards(c.x+nx*1.6,H(c.x,c.z)+.7,c.z+nz*1.6,0,0,touch?3:7,'#e8eef0')};
 
const cl0=x=>clamp(x,0,1);const ram=(c,nx,nz,ox,oz)=>{if(c.dyn&&c.dyn.B&&c.dyn.B.done){c.dyn.B.done=0;c.dyn.B.still=0}const m1=SPEC[C.id()][0],m2=MASS[c.k]||1300;if(c.slot===undefined&&!c.pol&&!c.bus)return false;const cv=c.dyn?[c.dyn.vx,c.dyn.vz]:[Math.cos(c.h)*c.v,-Math.sin(c.h)*c.v],rel=(me.vx-cv[0])*nx+(me.vz-cv[1])*nz;if(rel>=0)return true;const v=-rel,SH=C.sh(),far=SH&&SH.F&&c.nid!==undefined,j=1.28*v/(1/m1+1/m2);me.vx+=nx*j/m1;me.vz+=nz*j/m1;if(v>4)hurt(nx,nz,v*m2/(m1+m2)*1.8);if(c.bus){c.push=1.5;c.v*=.6;if(far)SH.up('ps',c.nid);return true}
 if(v>1.6){const d=wake(c);if(far){/* it is the leader who moves this car: he is told, and for a moment it rolls here by itself */c.loc=.8;const q=a=>Math.round(a*100)/100;SH.up('rm',c.nid,q(-nx*j/m2),q(-nz*j/m2),q((ox*-nz-oz*-nx)*-1*j/m2/2.1*.9),q(nx),q(nz),q(v))}d.vx-=nx*j/m2;d.vz-=nz*j/m2;d.t=0;if(d.B){d.B.v.x-=nx*j/m2;d.B.v.z-=nz*j/m2;d.B.v.y+=v*.08}d.w=clamp(d.w+(ox*-nz-oz*-nx)*-1*j/m2/2.1*.9,-4.5,4.5);dmg(c,nx,nz,v);fling(c,nx,nz,v);c.last=performance.now();if(v>3&&C.met)C.met(c,v)}else{c.push=1.2;c.v=0;if(far&&!(c.pst>performance.now())){c.pst=performance.now()+400;SH.up('ps',c.nid)}}return true};
const SZ=[[4.4,1.8],[4.1,1.7],[4.6,1.85],[11,2.5],[4.2,1.75],[4.7,1.9],[4.6,1.8],[4.7,1.8],[4.0,1.75]];let NB=0;
const fling=(c,nx,nz,v)=>{const d=c.dyn;if(!d||v<=8.5)return;const q=cl0((v-8)/14),cx=Math.cos(c.h),sx=-Math.sin(c.h),al=Math.abs(nx*cx+nz*sx),k=q*(al<.6?1:.45);if(k>.12)tumble(c,v*.16*(.6+q),-nz*v*.32*k,d.w,nx*v*.32*k)};
const tumble=(c,up,wx,wy,wz)=>{const d=c.dyn;if(!C.PH||d.B||c.bus||c.pol||c.k===3||C.sh()&&C.sh().F)return;let n=0;for(const o of cars)if(o.dyn&&o.dyn.B&&!o.dyn.B.done)n++;if(n>=(touch?2:5))return;const z=SZ[c.k]||SZ[0],b=d.B=C.PH.body(c.x,C.ground(c.x,c.z),c.z,c.h,0,0,z[0],z[1],SPEC_T.has(c.k));b.v.set(d.vx,up,d.vz);b.w.set(wx,wy,wz)};const SPEC_T=new Set([1,4,8]);
const rollOn=(c,dt)=>{const d=c.dyn,b=d.B;if(b.done)return;C.PH.wallBody(b,(h,v)=>{dmg(c,-h[0],-h[1],v);if(v>4){noise(v,c.x,c.z);FX.sparks(c.x-h[0]*1.2,b.p.y,c.z-h[1]*1.2,h[0],h[1],4,6)}});C.PH.stepBody(b,dt);c.x=b.p.x;c.z=b.p.z;const e=new T.Vector3(1,0,0).applyQuaternion(b.q);if(Math.hypot(e.x,e.z)>.2)c.h=Math.atan2(-e.z,e.x);d.vx=b.v.x;d.vz=b.v.z;d.w=b.w.y;c.v=0;if(b.hard>4&&!(b.nt>performance.now())){b.nt=performance.now()+250;noise(b.hard,c.x,c.z);cd(c).t=Math.min(1.4,cd(c).t+b.hard*.02);if(b.hard>5)shards(c.x,b.p.y,c.z,b.v.x,b.v.z,touch?3:8,'#e8eef0');cshow(c)}if(C.run)C.run(c,Math.hypot(d.vx,d.vz));if(b.on>.25){d.B=null;return}if(b.still>1){b.done=1;c.wreck=1;c.rest=9;d.vx=d.vz=d.w=0}};
const move=(c,dt)=>{if(c.dyn.B)return rollOn(c,dt);const d=c.dyn,cc=Math.cos(c.h),s=Math.sin(c.h);let f=d.vx*cc-d.vz*s,q=d.vx*s+d.vz*cc;const wet=1-.3*SK.uWet.value,ff=(2.6+Math.abs(d.w)*1.2)*wet*dt,fq=8.5*wet*dt;f-=Math.sign(f)*Math.min(Math.abs(f),ff);q-=Math.sign(q)*Math.min(Math.abs(q),fq);d.vx=cc*f+s*q;d.vz=-s*f+cc*q;d.w-=Math.sign(d.w)*Math.min(Math.abs(d.w),3.2*wet*dt);c.x+=d.vx*dt;c.z+=d.vz*dt;c.h+=d.w*dt;c.v=f;const v=Math.hypot(d.vx,d.vz);
 if(v>5&&Math.random()<.3)FX.smoke(c.x-cc*1.3,H(c.x,c.z)+.15,c.z+s*1.3,d.vx*.2,d.vz*.2,{a:.35,s0:.4,s1:2,c:[.85,.85,.87]});
 for(const o of [1.4,-1.4]){const h=city.hit(c.x+cc*o,c.z-s*o,1);if(h){c.x+=h[0]*h[2];c.z+=h[1]*h[2];const vn=d.vx*h[0]+d.vz*h[1];if(vn<0){d.vx-=1.35*vn*h[0];d.vz-=1.35*vn*h[1];d.w+=(cc*h[1]*-1-s*h[0])*o*vn*.28*-1;dmg(c,-h[0],-h[1],-vn);if(vn<-4){noise(-vn,c.x,c.z);FX.sparks(c.x-h[0]*1.2,H(c.x,c.z)+.6,c.z-h[1]*1.2,h[0],h[1],4,6)}}}}
 for(const o of cars){if(o===c||!o.s||o.x>1e5)continue;const dx=o.x-c.x,dz=o.z-c.z,l=Math.hypot(dx,dz);if(l>(o.bus?4:2.7)||l<.01)continue;const nx=dx/l,nz=dz/l,ov=o.dyn?[o.dyn.vx,o.dyn.vz]:[Math.cos(o.h)*o.v,-Math.sin(o.h)*o.v],rel=(d.vx-ov[0])*nx+(d.vz-ov[1])*nz;c.x-=nx*(2.7-Math.min(2.7,l))*.5;c.z-=nz*(2.7-Math.min(2.7,l))*.5;if(rel<1.5)continue;d.vx-=nx*rel*.6;d.vz-=nz*rel*.6;dmg(c,nx,nz,rel);if(!o.bus){const e=wake(o);e.vx+=nx*rel*.6;e.vz+=nz*rel*.6;e.w+=R(rel*.12);dmg(o,-nx,-nz,rel)}noise(rel,c.x,c.z)}
 if(C.run)C.run(c,v);
 if(!city.land(c.x,c.z)){d.vx*=-.4;d.vz*=-.4;c.x+=d.vx*dt*2;c.z+=d.vz*dt*2}
 if(v<.3&&Math.abs(d.w)<.15){d.t+=dt;d.vx=d.vz=d.w=0;const g=c.s;if(!g.bus&&g.ax!==undefined&&d.t>(c.rest||2.5)&&!c.wreck){const t=(c.x-g.ax)*g.tx+(c.z-g.az)*g.tz,lat=Math.abs(-(c.x-g.ax)*g.tz+(c.z-g.az)*g.tx),al=Math.cos(c.h)*g.tx*c.dir-Math.sin(c.h)*g.tz*c.dir;if(cd(c).t>.75||lat>g.w+4||t<-6||t>g.l+6||al<.25||c.empty){c.wreck=1}else{c.f=clamp(c.dir>0?t:g.l-t,0,g.l);c.dyn=null;c.v=0;c.blend=3;c.lof=undefined}}}else d.t=0};
 
const tick=dt=>{partTick(dt);const D=me.dm;if(D.t>.9&&C.live()){const c=Math.cos(me.h),s=Math.sin(me.h),L=C.size()[0]*.36,x=me.x+c*L,z=me.z-s*L;D.sm=(D.sm||0)+dt;if(D.sm>(D.t>1.25?.05:.13)){D.sm=0;const k=clamp((D.t-.9)/.6,0,1);FX.smoke(x+R(.3),me.y+1,z+R(.3),me.vx*.4,me.vz*.4,{a:.22+.4*k,vy:1.3+k,s0:.35,s1:2+k*1.6,l:1.7,c:k>.55?[.12,.12,.13]:[.6,.6,.62]});if(D.fire)for(let i=0;i<2;i++)FX.glow.put({x:x+R(.45),y:me.y+.95,z:z+R(.45),vx:me.vx*.5,vy:1.6+Math.random()*1.4,vz:me.vz*.5,d:.6,l:.35+Math.random()*.3,s0:.55,s1:.15,a:.9,c:[2.6,1+Math.random()*.6,.22]})}
  if(D.t>=1.45&&!D.fire){D.fire=.01;C.toast('Двигатель горит. Жми «Починить»')}if(D.fire&&!D.dead){D.fire+=dt;if(D.fire>12){D.dead=true;snd.hit('boom',me.x,me.z,1.4);noise(30);C.shake(.5);for(let i=0;i<(touch?14:34);i++)FX.glow.put({x,y:me.y+1,z,vx:R(7),vy:2+Math.random()*7,vz:R(7),g:-7,d:.8,b:1,l:.5+Math.random()*.8,s0:.6,s1:.05,a:1,c:[2.8,1.2,.3]});for(let i=0;i<14;i++)FX.smoke(x,me.y+1,z,R(3),R(3),{a:.7,vy:2+Math.random()*3,s0:1,s1:5,l:3,c:[.08,.08,.09]});if(C.boom)C.boom(x,z)}}}
 for(const c of cars){if(c.dyn&&cd(c).t>.6&&Math.random()<dt*6)FX.smoke(c.x+Math.cos(c.h)*1.5,H(c.x,c.z)+1,c.z-Math.sin(c.h)*1.5,0,0,{a:.3,vy:1.2,s0:.3,s1:2,l:1.6,c:[.5,.5,.52]})}};
return{tumble,fling,shards,part,drive,hurt,ram,move,fix,wake,repair,tick,noise,show,dmAttr,SPEC,cd,dmg}};
