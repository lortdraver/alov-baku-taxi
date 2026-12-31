/* Physics: a car as a solid body when it leaves its wheels, a person as a chain of joints when he is knocked down */
const buildPhys=({T,S,city,touch,FX,snd})=>{
const {H,PPL}=city,G=9.81,V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),cl=(x,a,b)=>Math.min(b,Math.max(a,x));
const near=(x,z,y,up)=>city.ground(x,z,y,up);
/* ================= a solid body of a car: four springs with tyres, a hull that scrapes and rolls */
const a1=V(),a2=V(),a3=V(),a4=V(),qi=new T.Quaternion(),dq=new T.Quaternion();
const RIDE=.52;/* from the ground to the centre */
const body=(x,gy,z,h,pitch,roll,L,W,tall)=>{const b={p:V(x,gy+RIDE,z),v:V(),w:V(),q:new T.Quaternion(),L,W,t:0,on:0,still:0,wheels:0,hard:0,up:1};
 b.q.setFromEuler(new T.Euler(roll,h,pitch,'YZX'));b.I=[1/((W*W+1.7)/12*1.25),1/((L*L+W*W)/12),1/((L*L+1.7)/12)];const wx=L*.31,wz=W*.43,k=tall?1.35:1;
 b.C=[[wx,-RIDE,wz,1],[wx,-RIDE,-wz,1],[-wx,-RIDE,wz,1],[-wx,-RIDE,-wz,1]];for(const s of [-1,1])for(const u of [-1,1]){b.C.push([s*L*.5,-.24,u*W*.47,0],[s*L*.47,.16*k,u*W*.47,0],[(s>0?.12:-.3)*L,.74*k,u*W*.36,0])}return b};
const kick=(b,J,r)=>{b.v.add(J);a4.crossVectors(r,J).applyQuaternion(qi.copy(b.q).conjugate());a4.set(a4.x*b.I[0],a4.y*b.I[1],a4.z*b.I[2]).applyQuaternion(b.q);b.w.add(a4)};
const effm=(b,r,n)=>{a3.crossVectors(r,n).applyQuaternion(qi.copy(b.q).conjugate());return 1/(1+a3.x*a3.x*b.I[0]+a3.y*a3.y*b.I[1]+a3.z*a3.z*b.I[2])};
const N=V(0,1,0),R=V(),VV=V(),J=V(),TG=V(),side=V(),fwd=V();
const stepBody=(b,dt,ctl)=>{b.t+=dt;const n=Math.max(1,Math.ceil(dt/.0056)),h=dt/n,x=b.p.x,z=b.p.z,y=b.p.y;
 {const e=1.1,g0=near(x,z,y,.3),gx=near(x+e,z,y,.5)-near(x-e,z,y,.5),gz=near(x,z+e,y,.5)-near(x,z-e,y,.5);if(Math.abs(gx)<2&&Math.abs(gz)<2)N.set(-gx/(2*e),1,-gz/(2*e)).normalize();else N.set(0,1,0);b.g0=g0}
 let scrape=0;b.hard=0;
 for(let i=0;i<n;i++){b.v.y-=G*h;let on=0;side.set(0,0,1).applyQuaternion(b.q);fwd.set(1,0,0).applyQuaternion(b.q);b.up=a1.set(0,1,0).applyQuaternion(b.q).y;
  if(ctl&&b.wheels<2){/* wheels turning in the air tip the nose a little, the way they do */const s=(ctl.gas?1:0)-(ctl.brake?1:0);if(s)b.w.addScaledVector(side,s*1.1*h);const u=(ctl.left?1:0)-(ctl.right?1:0);if(u)b.w.addScaledVector(fwd,-u*.8*h)}
  for(const c of b.C){R.set(c[0],c[1],c[2]).applyQuaternion(b.q);const px=b.p.x+R.x,py=b.p.y+R.y,pz=b.p.z+R.z,g=near(px,pz,b.p.y,.15),d=g-py;if(d<=0)continue;if(c[3]&&b.up<.25)continue;
   VV.crossVectors(b.w,R).add(b.v);const vn=VV.dot(N);
   if(c[3]&&d<.2){on++;const j=Math.max(0,(34*d-2.6*vn)*h);J.copy(N).multiplyScalar(j);TG.copy(VV).addScaledVector(N,-vn);const lat=TG.dot(side),lo=TG.dot(fwd),cap=j*1.05;J.addScaledVector(side,-cl(lat*.25,-cap,cap));J.addScaledVector(fwd,-cl(lo*.25,-cap*(ctl&&ctl.brake?.85:.02),cap*(ctl&&ctl.brake?.85:.02)));kick(b,J,R)}
   else{if(c[3])on++;const m=effm(b,R,N);if(vn<0){const e=vn<-2.2?.2:0,j=-(1+e)*vn*m;b.hard=Math.max(b.hard,-vn);J.copy(N).multiplyScalar(j);TG.copy(VV).addScaledVector(N,-vn);const t=TG.length();if(t>.02){TG.multiplyScalar(1/t);const mu=c[3]?.5:.42;J.addScaledVector(TG,-Math.min(mu*j,t*effm(b,R,TG)));if(!c[3]&&t>3.5)scrape=Math.max(scrape,t),b.sx=px,b.sy=py,b.sz=pz}kick(b,J,R)}b.p.y+=Math.max(0,d-.012)*.22}}
  b.wheels=on;const wd=Math.exp(-(on?1.4:.12)*h);b.w.multiplyScalar(wd);const wl=b.w.length();if(wl>14)b.w.multiplyScalar(14/wl);
  b.p.addScaledVector(b.v,h);dq.set(b.w.x*h/2,b.w.y*h/2,b.w.z*h/2,0).multiply(b.q);b.q.x+=dq.x;b.q.y+=dq.y;b.q.z+=dq.z;b.q.w+=dq.w;b.q.normalize()}
 if(b.p.y<near(b.p.x,b.p.z,b.p.y+2,.1)-.1&&b.p.y<H(b.p.x,b.p.z)){b.p.y=H(b.p.x,b.p.z)+.3;b.v.y=Math.max(0,b.v.y)}
 if(scrape&&FX&&Math.random()<.6)FX.sparks(b.sx,b.sy+.08,b.sz,-b.v.x/(scrape+1),-b.v.z/(scrape+1),5,touch?3:7);
 const sp=b.v.length()+b.w.length()*.6;b.still=sp<.45?b.still+dt:0;b.on=on4(b)?b.on+dt:0;return b};
const on4=b=>b.wheels>=3&&b.up>.9&&Math.hypot(b.w.x,b.w.z)<2.4&&b.v.y>-2;
/* walls round a body */
const wallBody=(b,hitIt)=>{const c=fwd.set(1,0,0).applyQuaternion(b.q),gy=b.p.y-RIDE;for(const o of [b.L*.33,-b.L*.33]){const x=b.p.x+c.x*o,z=b.p.z+c.z*o,h=city.hit(x,z,b.W*.6,gy);if(!h)continue;b.p.x+=h[0]*h[2];b.p.z+=h[1]*h[2];const v=b.v.x*h[0]+b.v.z*h[1];if(v<0){J.set(-h[0]*v*1.3,0,-h[1]*v*1.3);R.set(c.x*o-h[0]*.6,.05,c.z*o-h[1]*.6);kick(b,J,R);hitIt&&hitIt(h,-v)}}};
/* back on its wheels: slowly, as if several men had pushed it over */
const right=(b,dt)=>{b.fix=(b.fix||0)+dt;if(!b.q0){b.q0=b.q.clone();const f=a1.set(1,0,0).applyQuaternion(b.q),h=Math.abs(f.x)+Math.abs(f.z)>.1?Math.atan2(-f.z,f.x):0;b.q1=new T.Quaternion().setFromEuler(new T.Euler(0,h,0));b.y0=b.p.y}const k=cl(b.fix/1.1,0,1),e=k*k*(3-2*k);b.q.copy(b.q0).slerp(b.q1,e);const g=near(b.p.x,b.p.z,b.p.y,.5)+RIDE;b.p.y=b.y0+(g-b.y0)*e+Math.sin(k*Math.PI)*.45;b.v.set(0,0,0);b.w.set(0,0,0);if(k>=1){b.q0=null;b.fix=0;b.still=0;b.wheels=4;b.on=1;b.up=1;return true}return false};
 
/* ================= a person as joints */
const NAMES=['neck','head','shL','shR','elL','elR','wrL','wrR','hiL','hiR','knL','knR','anL','anR'],REST=[[.02,1.45,0],[.03,1.66,0],[.03,1.41,.18],[.03,1.41,-.18],[.03,1.2,.37],[.03,1.2,-.37],[-.04,.99,.55],[-.04,.99,-.55],[0,.92,.09],[0,.92,-.09],[.02,.5,.1],[.02,.5,-.1],[.05,.09,.12],[.05,.09,-.12]];
const LINK=[];{const D=(a,b,k=1,min=0)=>{const p=REST[a],q=REST[b];LINK.push([a,b,Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2]),k,min])};const TR=[0,2,3,8,9];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)D(TR[i],TR[j]);D(0,1);for(const [a,b] of [[2,4],[4,6],[3,5],[5,7],[8,10],[10,12],[9,11],[11,13]])D(a,b);
 /* what must not come closer: chin and chest, heel and thigh, knees together */
 const M=(a,b,l)=>LINK.push([a,b,l,.5,1]);M(1,2,.27);M(1,3,.27);M(1,8,.62);M(1,9,.62);M(2,6,.26);M(3,7,.26);M(8,12,.42);M(9,13,.42);M(10,11,.16);M(12,13,.14);M(2,10,.45);M(3,11,.45);M(4,5,.3);M(6,8,.16);M(7,9,.16)}
const seg=(y,z)=>{z=Math.abs(z);return y>1.49&&z<.11?1:z>.17&&y>1.2&&y<1.38?2:z>.17&&y>=1.05&&y<=1.2&&z<.52||z>.38&&y<1.2&&y>.8?3:y>=1.2?0:y>.84&&z<.08?4:y>=.45&&z<.2?5:z<.25?6:3};
/* 0 chest 1 head 2 upper arm 3 forearm 4 pelvis 5 thigh 6 shin */
const bones=a=>{if(a.seg)return a.seg;const g=a.g0||a.g,P=g.attributes.position.array,I=g.attributes.bi.array,W=g.attributes.bw.array,nb=a.bT.image.width/3,S=[...Array(nb)].map(()=>[0,0,0]);let top=0;for(let i=0;i<P.length/3;i++){top=Math.max(top,P[i*3+1]);for(let k=0;k<3;k++){const w=W[i*4+k],q=S[I[i*4+k]];if(!q||w<.02)continue;q[0]+=w;q[1]+=w*P[i*3+1];q[2]+=w*P[i*3+2]}}const s=top/1.74;a.dk=s;return a.seg=S.map(q=>q[0]?[seg(q[1]/q[0]/s,q[2]/q[0]/s),q[2]<0?1:0]:[0,0])};
const DMAX=touch?5:12,pool=[],live=[];
const F=[-1,1,-1];/* the drawing turns x and z round */
const take=(a,k,ph,cloth)=>{let d=pool.find(q=>q.a===a);if(d){pool.splice(pool.indexOf(d),1);d.setPh(k,ph)}else{if(live.length>=DMAX)return null;d=PPL.doll(a,k,ph,cloth);d.a=a;d.mesh.frustumCulled=false;d.mesh.castShadow=!touch;S.add(d.mesh)}live.push(d);d.mesh.visible=true;return d};
const drop=d=>{const i=live.indexOf(d);if(i<0)return;live.splice(i,1);d.mesh.visible=false;pool.push(d);if(pool.length>6){const o=pool.shift();S.remove(o.mesh);o.free()}};
/* o: x,y,z of the feet, h, v of the hit, low: how much more the legs get than the head */
const doll=(a,o,k,ph,cloth)=>{const d=take(a,k,ph,cloth);if(!d)return null;const B=bones(a),s=a.dk,c=Math.cos(o.h),q=Math.sin(o.h);Object.assign(d,{B,s,t:0,still:0,up:0,bx:o.x,bz:o.z,by:o.y,P:[],O:[],gh:[],gt:0});
 REST.forEach(([x,y,z],i)=>{/* arms hang, a knee is bent: nobody falls standing to attention */let X=-x*s,Y=y*s,Z=-z*s;if(i>3&&i<8){Z*=.62;X+=i>5?.12:.04}if(i===10)X+=.1;const wx=X*c+Z*q,wz=-X*q+Z*c,f=1+(o.low||0)*cl(1-Y/1.1,-.55,1),R=()=>(Math.random()-.5)*(o.jit===undefined?.9:o.jit);d.P.push([wx,Y,wz]);d.O.push([wx-(o.vx*f+R())/90,Y-(o.vy+R()*.4)/90,wz-(o.vz*f+R())/90])});paint(d);return d};
const boxes=[];/* cars near the falling: set each frame by the game */
const ITER=touch?5:8;let acc=0;
const stepDoll=(d,dt)=>{d.t+=dt;d.ac=(d.ac||0)+Math.min(dt,.05);const h=1/90,P=d.P,O=d.O;
 if(--d.gt<0){d.gt=2;for(let i=0;i<14;i++)d.gh[i]=near(d.bx+P[i][0],d.bz+P[i][2],d.by+P[i][1]+.2,.25)-d.by}
 let mv=0;while(d.ac>=h){d.ac-=h;for(let i=0;i<14;i++){const p=P[i],o=O[i],vx=(p[0]-o[0])*.9985,vy=(p[1]-o[1])*.9985,vz=(p[2]-o[2])*.9985;o[0]=p[0];o[1]=p[1];o[2]=p[2];p[0]+=vx;p[1]+=vy-G*h*h;p[2]+=vz}
  for(let n=0;n<ITER;n++){for(const [a,b,l0,k,min] of LINK){const p=P[a],q=P[b],l=l0*d.s;let x=q[0]-p[0],y=q[1]-p[1],z=q[2]-p[2];const e=Math.sqrt(x*x+y*y+z*z)||1e-4;if(min&&e>=l)continue;const f=(e-l)/e*.5*k;x*=f;y*=f;z*=f;p[0]+=x;p[1]+=y;p[2]+=z;q[0]-=x;q[1]-=y;q[2]-=z}
   for(let i=0;i<14;i++){const p=P[i],r=i===1?.11:i>11?.06:.075,g=d.gh[i]+r;if(p[1]<g){const o=O[i],pen=g-p[1],vy=p[1]-o[1];if(n===0&&vy<-.045)d.thud=Math.max(d.thud||0,-vy*90);p[1]=g;const fr=cl(.09+pen*2.2,0,.55);p[0]+=(o[0]-p[0])*fr;p[2]+=(o[2]-p[2])*fr;if(o[1]<g&&vy<0)o[1]=g+vy*.22}}}
  for(const b of boxes){const c=Math.cos(b.h),s=Math.sin(b.h);for(let i=0;i<14;i++){const p=P[i],X=d.bx+p[0]-b.x,Z=d.bz+p[2]-b.z;if(Math.abs(X)>4||Math.abs(Z)>4)continue;const u=X*c-Z*s,w=X*s+Z*c,y=d.by+p[1]-b.y,lu=b.L/2+.05-Math.abs(u),lw=b.W/2+.05-Math.abs(w),top=(u>b.L*.2?.95:u<-b.L*.38?1.0:1.42)+.06,lt=top-y;if(lu<=0||lw<=0||lt<=0||y<.12)continue;const o=O[i];if(lt<lu&&lt<lw&&lt<.5){p[1]+=lt;o[0]+=(p[0]-b.vx*h-o[0])*.12;o[2]+=(p[2]-b.vz*h-o[2])*.12}else{let nu=0,nw=0;if(lu<lw)nu=Math.sign(u)*lu;else nw=Math.sign(w)*lw;const nx=nu*c+nw*s,nz=-nu*s+nw*c;p[0]+=nx;p[2]+=nz;o[0]=p[0]-b.vx*h;o[2]=p[2]-b.vz*h}}}}
 for(const i of [1,8,9,10,11,6,7]){const p=P[i],w=city.hit(d.bx+p[0],d.bz+p[2],i===1?.14:.12,d.by);if(w){p[0]+=w[0]*w[2];p[2]+=w[1]*w[2];const o=O[i],v=(p[0]-o[0])*w[0]+(p[2]-o[2])*w[1];if(v<0){o[0]+=v*w[0]*1.25;o[2]+=v*w[1]*1.25}}}
 for(let i=0;i<14;i++)mv=Math.max(mv,Math.abs(P[i][0]-O[i][0])+Math.abs(P[i][1]-O[i][1])+Math.abs(P[i][2]-O[i][2]));d.still=mv*90<.55?d.still+dt:0;d.sp=mv*90;
 if(d.thud>2.2&&snd&&!(d.ht>performance.now())){d.ht=performance.now()+260;snd.hit('thud',d.bx+P[8][0],d.bz+P[8][2],Math.min(.9,d.thud*.12),.9+Math.random()*.2)}d.thud=0;paint(d)};
const pel=d=>[d.bx+(d.P[8][0]+d.P[9][0])/2,d.by+(d.P[8][1]+d.P[9][1])/2,d.bz+(d.P[8][2]+d.P[9][2])/2];
/* where he looks when he gets up */
const face=d=>{const P=d.P,x=(P[2][0]-P[3][0]),z=(P[2][2]-P[3][2]);if(Math.hypot(x,z)<.08){const u=P[0][0]-P[8][0],w=P[0][2]-P[8][2];return Math.atan2(-w,u)}return Math.atan2(-(x),-z)};
const rise=(d,dt,g)=>{if(!d.up){d.S=d.P.map(p=>[...p]);const p=pel(d);d.rh=face(d);d.rx=p[0]-d.bx;d.rz=p[2]-d.bz;d.rg=near(p[0],p[2],p[1]+.3,.3)-d.by}d.up+=dt/1.35;const k=cl(d.up,0,1),c=Math.cos(d.rh),q=Math.sin(d.rh);
 REST.forEach(([x,y,z],i)=>{let X=-x*d.s,Y=y*d.s,Z=-z*d.s;if(i>3&&i<8){Z*=.62;X+=i>5?.1:.02}/* first the feet come under him, then the body */const own=i>9?cl(k*2.1,0,1):i>7?cl(k*1.35-.15,0,1):cl(k*1.25-.25,0,1),e=own*own*(3-2*own),W=[X*c+Z*q+d.rx,Y+d.rg,-X*q+Z*c+d.rz],s=d.S[i],b=Math.sin(Math.PI*e)*(i<8?.24:0);for(let j=0;j<3;j++)d.P[i][j]=s[j]+(W[j]-s[j])*e;d.P[i][0]+=c*b;d.P[i][2]-=q*b});for(let n=0;n<4;n++)for(const [a,b,l0,kk,min] of LINK){if(min)continue;const p=d.P[a],r=d.P[b],l=l0*d.s;let x=r[0]-p[0],y=r[1]-p[1],z=r[2]-p[2];const e=Math.sqrt(x*x+y*y+z*z)||1e-4,f=(e-l)/e*.5*(1-k*.4);x*=f;y*=f;z*=f;p[0]+=x;p[1]+=y;p[2]+=z;r[0]-=x;r[1]-=y;r[2]-=z}paint(d);return k>=1};
/* joints into bones */
const m0=new T.Matrix4(),mr=new T.Matrix4(),qq=new T.Quaternion(),rx=V(),ry=V(),rz=V();
const frame=(up,sd,out)=>{ry.copy(up).normalize();rz.copy(sd).addScaledVector(ry,-sd.dot(ry)).normalize();rx.crossVectors(ry,rz);return out.makeBasis(rx,ry,rz)};
const rv=(i,s)=>V(-REST[i][0]*s,REST[i][1]*s,-REST[i][2]*s),pv=(d,i)=>V(...d.P[i]);
const paint=d=>{const s=d.s,X=[];d.mesh.position.set(d.bx,d.by,d.bz);d.mesh.updateMatrix();
 const mid=(a,b)=>a.clone().add(b).multiplyScalar(.5),r=i=>rv(i,s),p=i=>pv(d,i),R0=(u,w,u0,w0)=>{const A=frame(u,w,new T.Matrix4()),B=frame(u0,w0,new T.Matrix4()).transpose();return A.multiply(B)};
 const hr=mid(r(8),r(9)),hp=mid(p(8),p(9)),chest=R0(p(0).sub(hp),p(2).sub(p(3)),r(0).sub(hr),r(2).sub(r(3))),pelv=R0(p(0).sub(hp),p(8).sub(p(9)),r(0).sub(hr),r(8).sub(r(9)));
 const limb=(par,a,b)=>{const u0=r(b).sub(r(a)).applyMatrix4(par).normalize(),u1=p(b).sub(p(a)).normalize();return new T.Matrix4().makeRotationFromQuaternion(qq.setFromUnitVectors(u0,u1)).multiply(par)};
 const put=(k,L,M,a)=>{X[k*2+L]=[M,r(a),p(a)]};put(0,0,chest,0);put(0,1,chest,0);const hd=limb(chest,0,1);put(1,0,hd,0);put(1,1,hd,0);X[8]=X[9]=[pelv,hr,hp];
 for(const L of [0,1]){const ua=limb(chest,2+L,4+L),fa=limb(ua,4+L,6+L),th=limb(pelv,8+L,10+L),sh=limb(th,10+L,12+L);put(2,L,ua,2+L);put(3,L,fa,4+L);put(5,L,th,8+L);put(6,L,sh,10+L)}
 const D=d.data;d.B.forEach(([k,L],i)=>{const [M,r0,p0]=X[k*2+L],e=M.elements,o=i*12;/* raw point -> turned round -> rest joint off -> rotated -> joint on -> turned round again for the shader */for(let j=0;j<3;j++){const t=p0.getComponent(j)-(e[j]*r0.x+e[4+j]*r0.y+e[8+j]*r0.z);D[o+j*4]=F[j]*e[j]*F[0];D[o+j*4+1]=F[j]*e[4+j]*F[1];D[o+j*4+2]=F[j]*e[8+j]*F[2];D[o+j*4+3]=F[j]*t}});d.tex.needsUpdate=true};
return{body,stepBody,wallBody,right,kick,RIDE,doll,stepDoll,rise,drop,pel,face,boxes,live,bones}};
