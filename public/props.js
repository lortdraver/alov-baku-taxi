 
const buildProps=C=>{const {T,S,city,me,FX,CR,snd,touch,size,shake,toast}=C,{H,PRP,solid}=city,R=v=>(Math.random()-.5)*2*v,cl=(x,a,b)=>Math.min(b,Math.max(a,x));
 
const K={bin:{m:.03,th:1.6,r:.24,h:.95,way:'fly',up:3.4,go:1.05,spin:8,b:.34,s:['bump',.5,1.35],junk:1},
 cab:{m:.14,th:3.6,r:.45,h:1.3,way:'fly',up:1.5,go:.62,spin:2.6,b:.16,s:['clang',.8,.8],zap:1},
 lamp:{m:.2,th:5.5,r:.24,h:6.8,way:'fall',g:1,s:['clang',.95,.62],glass:6.65,stump:.5},
 mast:{m:.24,th:7,r:.2,h:9.5,way:'fall',g:.8,s:['crash',.55,1.25],glass:9.5,stump:.55},
 pole:{m:.32,th:8,r:.2,h:7.4,way:'fall',g:1.15,s:['crash',.7,.72],chips:1,stump:.7},
 sig:{m:.12,th:4.5,r:.2,h:3.6,way:'fall',g:1.3,s:['clang',.85,1],glass:3,zap:1},
 plamp:{m:.08,th:3,r:.18,h:3.8,way:'fall',g:1.5,s:['clang',.6,1.3],glass:3.75},
 umb:{m:.03,th:1.8,r:.45,h:2.6,way:'fly',up:4.6,go:.8,spin:3.2,b:.12,drag:1.5,s:['bump',.6,1.2]},
 cart:{m:.2,th:3,r:1,h:2.6,way:'fly',up:1.7,go:.6,spin:1.5,b:.1,s:['crash',.6,1.3],junk:3,glass:1.6},
 crate:{m:.01,th:1,r:.32,h:.34,way:'fly',up:2.4,go:.8,spin:5,b:.2,s:['bump',.4,1.5],soft:1,chipw:1},
 box:{m:.006,th:1,r:.3,h:.38,way:'fly',up:2.8,go:.9,spin:6,b:.14,drag:.5,s:['bump',.3,1.7],soft:1},
 chair:{m:.012,th:1,r:.28,h:.88,way:'fly',up:2.6,go:.85,spin:5,b:.26,s:['bump',.4,1.6],soft:1},
 table:{m:.02,th:1.4,r:.4,h:.74,way:'fly',up:2.2,go:.75,spin:4,b:.2,s:['bump',.5,1.3],soft:1},
 cone:{m:.006,th:1,r:.2,h:.55,way:'fly',up:3.2,go:1,spin:8,b:.42,s:['bump',.35,1.8],soft:1},
 ball:{m:0,th:.3,r:.13,h:.24,way:'fly',up:2.2,go:1.15,spin:9,b:.68,s:['bump',.4,1.5],soft:1,roll:1},
 fen:{m:.05,th:3.2,r:1.1,h:2.4,way:'flat',g:2,s:['clang',.7,1.15]}};
const live=[],MAX=touch?26:70,Q=new T.Quaternion(),Q2=new T.Quaternion(),A=new T.Vector3(),M=new T.Matrix4(),Z=new T.Matrix4().makeScale(0,0,0),mt=new T.Matrix4();
const JUNK=['#d9d4c4','#e8e6de','#8b3b2f','#3f6d8a','#4f7a45','#c9a23c','#1d1f20'];
const drop=i=>{const b=live[i];S.remove(b.g);b.own.forEach(g=>g.dispose());live.splice(i,1)};
 
const smash=(e,vx,vz)=>{const k=K[e.k],v=Math.hypot(vx,vz)||.01,dx=vx/v,dz=vz/v,g=new T.Group(),own=[],y=H(e.x,e.z)+(e.k==='plamp'?0:.1);let col=null;
 for(const [o,i] of e.parts){if(!o.parent)continue;o.getMatrixAt(i,mt);if(!col){g.position.setFromMatrixPosition(mt);g.rotation.y=e.a}const c=new T.Mesh(o.geometry,o.material.isShaderMaterial||o.kind==='bulb'?null:o.material);if(o.kind!=='bulb'){let m=o.material;if(o.instanceColor){const q=new T.Color();o.getColorAt(i,q);m=o.material.clone();if(m.color)m.color.copy(o.material.color).multiply(q);m.onBeforeCompile=o.material.onBeforeCompile;m.customProgramCacheKey=o.material.customProgramCacheKey;own.push(m)}c.material=m;c.scale.setScalar(e.s);c.castShadow=!touch;g.add(c)}col=1;o.setMatrixAt(i,Z);o.instanceMatrix.needsUpdate=true}
 PRP.gone(e);if(!col)return;S.add(g);if(live.length>=MAX)drop(0);
 const b={g,own,k,t:0,e,rest:0,y0:g.position.y};
 if(k.way==='fly'){const f=Math.min(26,v)*k.go;Object.assign(b,{vx:dx*f+R(1),vz:dz*f+R(1),vy:k.up*(.45+Math.min(1,v/14)),w:k.spin*(.5+v/16),ax:new T.Vector3(dz,R(.25),-dx).normalize(),q:g.quaternion.clone(),half:k.h/2}); for(const c of g.children)c.position.y=-k.h/2*e.s;g.position.y+=k.h/2*e.s}
 else{const an=Math.atan2(dx,dz);Object.assign(b,{ax:new T.Vector3(dz,0,-dx).normalize(),q:g.quaternion.clone(),th:.02,om:Math.min(3.4,.35+v*.085)*(k.way==='flat'?1.6:1),sv:v>12?v*.32:v*.1,dx,dz,L:k.h*e.s});
  if(k.stump){for(let i=0;i<3;i++)CR.part(e.x+R(.2),y+.2,e.z+R(.2),dx*v*.2+R(2),1.5+Math.random()*2,dz*v*.2+R(2),.09,.05,.14,k.chips?'#8f8a80':'#4a4f52',0,12);const s=new T.Mesh(new T.CylinderGeometry(.09,.17,k.stump,7),new T.MeshLambertMaterial({color:new T.Color(k.chips?'#8d867a':'#33393c').convertSRGBToLinear()}));s.position.set(e.x,y+k.stump/2-.05,e.z);s.rotation.set(R(.12),0,R(.12));S.add(s);b.st=s}}
 live.push(b);const n=touch?.5:1;snd.hit(k.s[0],e.x,e.z,k.s[1]*Math.min(1.1,.5+v/16),k.s[2]*(.92+Math.random()*.16));if(!k.soft)FX.sparks(e.x,y+.6,e.z,dx,dz,Math.min(8,v*.5),Math.round((e.k==='bin'||e.k==='umb'?3:9)*n));
 if(k.glass&&v>4){CR.shards(e.x,y+Math.min(k.glass,4),e.z,vx*.4,vz*.4,Math.round(14*n),'#f2ead2');snd.hit(Math.random()<.5?'glassb':'glassc',e.x,e.z,.5,1.1)}
 if(k.junk)for(let i=0;i<8*k.junk*n;i++)CR.part(e.x+R(.3),y+.7+R(.3),e.z+R(.3),vx*.5+R(3),2+Math.random()*3.4,vz*.5+R(3),.05+Math.random()*.1,.02+Math.random()*.06,.06+Math.random()*.1,JUNK[Math.floor(Math.random()*7)],Math.random()*6,26);
 if(k.chips)for(let i=0;i<12*n;i++){CR.part(e.x+R(.3),y+.4+Math.random()*.6,e.z+R(.3),vx*.3+R(3),1+Math.random()*3,vz*.3+R(3),.05+Math.random()*.12,.05+Math.random()*.08,.06+Math.random()*.12,'#a39c8f',Math.random()*6,20);if(i<4)FX.smoke(e.x,y+.5,e.z,dx,dz,{a:.35,s1:2.2})}
 if(k.zap)b.zap=2.6};
 
const sweep=(x,z,h,L,W,vx,vz)=>{const c=Math.cos(h),s=-Math.sin(h),v=Math.hypot(vx,vz);if(v<1.2)return 1;let left=1;for(const e of PRP.near(x,z,L+2)){const k=K[e.k];if(!k)continue;const dx=e.x-x,dz=e.z-z,a=dx*c+dz*s,b=-dx*s+dz*c,r=k.r*e.s;if(Math.abs(a)>L+r+.12||Math.abs(b)>W+r+.05)continue;if((dx*vx+dz*vz)<-.6*v)continue;if(v<k.th)continue;smash(e,vx,vz);left*=1-k.m*cl(1.25-v/60,.5,1.1);if(k.m>.1)hurt=Math.max(hurt,k.m*v)}return left};let hurt=0;
const kickL=(x,z,r,vx,vz,k0=1)=>{const v=Math.hypot(vx,vz);if(v<.8)return;for(const b of live){if(b.k.way!=='fly')continue;const p=b.g.position,dx=p.x-x,dz=p.z-z,d=Math.hypot(dx,dz);if(d>r+b.k.r||dx*vx+dz*vz<0||b.kt>b.t)continue;b.kt=b.t+.12;b.rest=0;const u=Math.min(18,v)*k0*(b.k.go>.7?.95:.6);b.vx=vx/v*u*.8+dx/(d||1)*u*.45;b.vz=vz/v*u*.8+dz/(d||1)*u*.45;b.vy=Math.max(b.vy||0,.5+u*.17);b.w=u*1.4;b.ax.set(b.vz,0,-b.vx).normalize();if(v>3)snd.hit(b.k.s[0]==='crash'?'clang':'bump',p.x,p.z,Math.min(.7,.15+v*.05),b.k.s[2])}};
/* somebody running into a bin turns it over, walking pushes what lies on the ground */
const foot=(h,v,jy)=>{if(jy>.6)return;const vx=Math.cos(h)*v,vz=-Math.sin(h)*v;kickL(me.HX,me.HZ,.45,vx,vz,.75);if(v>.8)for(const e of PRP.near(me.HX,me.HZ,1.4)){const k=K[e.k];if(!k||k.way!=='fly'||k.m>.05||v<(k.roll?.8:k.soft?2.6:4))continue;const dx=e.x-me.HX,dz=e.z-me.HZ,d=Math.hypot(dx,dz);if(d<k.r*e.s+.62&&dx*vx+dz*vz>0)smash(e,vx*(k.roll?1.5:.55),vz*(k.roll?1.5:.55))}};
return{live,smash,kickL,foot,car(){hurt=0;{const c=Math.cos(me.h),s=-Math.sin(me.h),l=size()[0]*.35;kickL(me.x+c*l,me.z+s*l,1.25,me.vx,me.vz);kickL(me.x-c*l,me.z-s*l,1.2,me.vx,me.vz)}const [L,W]=size(),q=sweep(me.x,me.z,me.h,Math.max(L/2+.3,2.78),Math.max(W/2+.1,1.2),me.vx,me.vz);if(q<1){const v=Math.hypot(me.vx,me.vz);me.vx*=q;me.vz*=q;shake(cl((1-q)*1.6,.05,.4));if(hurt>1.6){const l=v||1;CR.hurt(-me.vx/l/q,-me.vz/l/q,Math.min(16,5+hurt*2.4),true);me.w=(me.w||0)+R(.5)}}},other(c,vx,vz){return sweep(c.x,c.z,c.h,2.2,.95,vx,vz)},
 tick(dt){for(let i=live.length-1;i>=0;i--){const b=live[i],k=b.k,g=b.g;b.t+=dt;const far=(g.position.x-me.x)**2+(g.position.z-me.z)**2;if(b.t>90||far>62500&&b.t>12){if(b.st)S.remove(b.st);drop(i);continue}
  if(b.zap>0){b.zap-=dt;if(Math.random()<dt*9){FX.sparks(b.e.x,H(b.e.x,b.e.z)+.5,b.e.z,R(1),R(1),3,touch?3:7)}}
  if(b.rest)continue;
  if(k.way==='fly'){b.vy-=9.81*dt;if(k.drag){const f=Math.exp(-k.drag*dt);b.vx*=f;b.vz*=f;b.vy*=Math.exp(-k.drag*.7*dt)}let nx=g.position.x+b.vx*dt,nz=g.position.z+b.vz*dt;const h=city.hit(nx,nz,.3);if(h){const vn=b.vx*h[0]+b.vz*h[1];if(vn<0){b.vx-=1.5*vn*h[0];b.vz-=1.5*vn*h[1];if(vn<-3)snd.hit('thud',nx,nz,.7,1.2)}nx=g.position.x+h[0]*h[2];nz=g.position.z+h[1]*h[2]}g.position.x=nx;g.position.z=nz;g.position.y+=b.vy*dt;b.q.premultiply(Q.setFromAxisAngle(b.ax,b.w*dt));g.quaternion.copy(b.q);
    A.set(0,1,0).applyQuaternion(b.q);const low=Math.abs(A.y)*b.half+Math.sqrt(1-A.y*A.y)*k.r*.8,fl=H(nx,nz)+.1+low*b.e.s;if(g.position.y<fl){g.position.y=fl;if(b.vy<-1.2){snd.hit(k.s[0]==='crash'?'clang':'bump',nx,nz,Math.min(.6,-b.vy*.09),k.s[2]*1.15);if(-b.vy>4)FX.smoke(nx,fl-low+.1,nz,0,0,{a:.25,s1:1.2})}b.vy=b.vy<-.9?-b.vy*k.b:0;const f=Math.exp(-(k.roll?.55:k.r<.5?2.2:4)*dt*(b.vy&&!k.roll?6:1));b.vx*=f;b.vz*=f;const sp=Math.hypot(b.vx,b.vz);if(!b.vy){ const roll=sp/(k.r*1.1);b.w+=(roll-b.w)*Math.min(1,dt*6);b.ax.set(b.vz,0,-b.vx);if(sp>.05)b.ax.divideScalar(sp);else b.ax.set(1,0,0);
      if(Math.abs(A.y)>.25&&Math.abs(A.y)<.985){Q2.setFromUnitVectors(A,new T.Vector3(A.x,0,A.z).normalize());Q.identity().slerp(Q2,Math.min(1,dt*7));b.q.premultiply(Q)}if(sp<.12){b.vx=b.vz=b.w=0;if(Math.abs(A.y)<.27||Math.abs(A.y)>.98)b.rest=1}}}}
  else{ b.om+=1.5*9.81/b.L*Math.sin(b.th)*k.g*dt;b.th+=b.om*dt;if(b.sv>.05){const f=Math.exp(-2.6*dt);b.sv*=f;const nx=g.position.x+b.dx*b.sv*dt,nz=g.position.z+b.dz*b.sv*dt;if(!city.hit(nx,nz,.2)){g.position.x=nx;g.position.z=nz;g.position.y+=(H(nx,nz)+.12-g.position.y)*Math.min(1,dt*8)}else b.sv=0}
   const tx=g.position.x+b.dx*b.L,tz=g.position.z+b.dz*b.L,sl=Math.atan2(H(tx,tz)-g.position.y+.12,b.L),end=Math.PI/2-sl;if(b.th>=end){b.th=end;if(b.om>.7){snd.hit(k.way==='flat'?'clang':'crash',(g.position.x+tx)/2,(g.position.z+tz)/2,Math.min(.75,b.om*.22),k.way==='flat'?1.3:.9);for(let q=0;q<(touch?2:6);q++){const u=Math.random();FX.smoke(g.position.x+b.dx*b.L*u,g.position.y+.2,g.position.z+b.dz*b.L*u,R(1),R(1),{a:.3,s1:1.8})}FX.sparks(tx,H(tx,tz)+.2,tz,b.dx,b.dz,4,touch?3:8);b.om*=-.16}else{b.om=0;if(b.sv<.05)b.rest=1}}
   g.quaternion.copy(b.q).premultiply(Q.setFromAxisAngle(b.ax,b.th))}}}}};
