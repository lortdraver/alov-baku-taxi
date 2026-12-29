 
const buildCar=async (T,R)=>{
if(BR())await BRK();const state={show:'fire'};
if(BR())await BRK();const V=(x,y,z)=>new T.Vector3(x,y,z);
if(BR())await BRK();const G=(x,c,w)=>Math.exp(-(((x-c)/w)**2));
if(BR())await BRK();const mix=(a,b,t)=>a+(b-a)*t, clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
 
if(BR())await BRK();const keyed=k=>x=>{
  if(x<=k[0][0])return k[0][1];
  const n=k.length;if(x>=k[n-1][0])return k[n-1][1];
  let i=0;while(x>k[i+1][0])i++;
  const m=j=>j<=0||j>=n-1?0:(k[j+1][1]-k[j-1][1])/(k[j+1][0]-k[j-1][0]);
  const h=k[i+1][0]-k[i][0],t=(x-k[i][0])/h,a=t*t,b=a*t;
  return (2*b-3*a+1)*k[i][1]+(b-2*a+t)*h*m(i)+(3*a-2*b)*k[i+1][1]+(b-a)*h*m(i+1);
};
if(BR())await BRK();const canvas=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return SLIM.tex(t)};

if(BR())await BRK();const skyTex=canvas(16,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);
  [[0,'#031a22'],[.3,'#07404a'],[.43,'#2c7377'],[.485,'#e08a62'],[.5,'#ffab72'],[.505,'#0a2f35'],[1,'#04191d']].forEach(s=>q.addColorStop(...s));
  g.fillStyle=q;g.fillRect(0,0,w,h)});
if(BR())await BRK();let env;
if(BR())await BRK();{const E=new T.Scene();
 E.add(new T.Mesh(new T.SphereGeometry(50,24,24),new T.MeshBasicMaterial({map:skyTex,side:T.BackSide})));
 const box=(x,y,z,w,h,c,k)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);E.add(m)};
 box(0,14,0,16,4,'#fff6ea',7);box(0,6,17,26,1.6,'#ffe2c8',7);box(0,6,-17,26,1.6,'#d8f4ff',6);
 box(20,5,3,3,8,'#ffb184',5);box(-20,5,-3,3,8,'#ff8a5a',5);
 const P=new T.PMREMGenerator(R);env=P.fromScene(E,.02).texture;P.dispose()}
 
if(BR())await BRK();const std=(c,r,m,o)=>new T.MeshStandardMaterial(Object.assign({color:c,roughness:r,metalness:m},o));
if(BR())await BRK();const lit=c=>new T.MeshBasicMaterial({color:c,toneMapped:false,side:T.DoubleSide});
if(BR())await BRK();const paint=new T.MeshPhysicalMaterial({color:"#c92a12",roughness:.32,metalness:.45,clearcoat:1,clearcoatRoughness:.04,side:T.DoubleSide});
if(BR())await BRK();const black=std('#0a0c0e',.45,.3,{side:T.DoubleSide}),matte=std('#050607',.95,0,{side:T.DoubleSide}),
 rubber=std('#0b0b0c',.85,0),metal=std('#c9cdd0',.22,1),dark=std('#2a2e32',.3,.9),
 white=lit('#fff3df'),red=lit('#ff1f14'),orange=lit('#ff6a3d');

 
if(BR())await BRK();const LW=96,LH=40,heat=new Float32Array(LW*(LH+1));
if(BR())await BRK();const small=document.createElement('canvas');if(BR())await BRK();small.width=LW;if(BR())await BRK();small.height=LH;
if(BR())await BRK();const sg=small.getContext('2d'),px=sg.createImageData(LW,LH);
if(BR())await BRK();const led=(sx,sy,fade)=>{const c=document.createElement('canvas');c.width=LW*sx;c.height=LH*sy;const g=c.getContext('2d');
  const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.anisotropy=4;
  return {t,draw(){g.imageSmoothingEnabled=false;g.globalCompositeOperation='source-over';g.drawImage(small,0,0,c.width,c.height);
    g.fillStyle='rgba(0,0,0,.72)';for(let x=0;x<LW;x++)g.fillRect(x*sx,0,Math.max(1,sx*.28),c.height);for(let y=0;y<LH;y++)g.fillRect(0,y*sy,c.width,Math.max(1,sy*.28));
    if(fade){const q=g.createLinearGradient(0,0,c.width,0);q.addColorStop(.5,'rgba(0,0,0,0)');q.addColorStop(.72,'#000');g.fillStyle=q;g.fillRect(0,0,c.width,c.height)}
    t.needsUpdate=true}}};
if(BR())await BRK();const roofLed=led(8,8,true),towerLed=led(6,8,false);
if(BR())await BRK();const fireStep=()=>{
  for(let x=0;x<LW;x++)heat[LH*LW+x]=.72+.28*Math.random();
  for(let y=0;y<LH;y++)for(let x=0;x<LW;x++){
    const s=(x+Math.floor(Math.random()*3)-1+LW)%LW;
    heat[y*LW+x]=Math.max(0,heat[(y+1)*LW+s]-Math.random()*.052)}
};
if(BR())await BRK();const drawLed=t=>{
  const d=px.data;if(state.show==='fire')fireStep();
  for(let y=0;y<LH;y++)for(let x=0;x<LW;x++){
    let r=0,g=0,b=0;const i=(y*LW+x)*4;
    if(state.show==='fire'){const h=heat[y*LW+x];r=255*Math.min(1,h*2.1);g=235*clamp(h*1.7-.45,0,1);b=170*clamp(h*3-2.15,0,1)}
    else if(state.show==='flag'){const w=y+2.2*Math.sin(x*.13-t*2.2),k=.82+.18*Math.sin(x*.13-t*2.2+1);
      [r,g,b]=w<LH/3?[0,150,205]:w<LH*2/3?[230,25,45]:[40,160,60];r*=k;g*=k;b*=k}
    else if(state.show==='sea'){const l=LH*.42+4*Math.sin(x*.11+t*1.3)+2.5*Math.sin(x*.23-t*1.9);
      if(y>l){const k=1-(y-l)/LH;const foam=y-l<1.6?1:0;r=foam?215:8;g=foam?255:175*k;b=foam?250:190*k}}
    d[i]=r;d[i+1]=g;d[i+2]=b;d[i+3]=255}
  sg.putImageData(px,0,0);roofLed.draw();towerLed.draw();
};
if(BR())await BRK();const glass=new T.MeshPhysicalMaterial({color:'#05090b',roughness:.06,metalness:.2,clearcoat:1,clearcoatRoughness:.02,side:T.DoubleSide,emissive:'#ffffff',emissiveMap:roofLed.t,emissiveIntensity:1.15});

 
if(BR())await BRK();const L=2.32,CX=[1.42,-1.42],WR=.35,AR=.4,SILL=.17,K=.6;
if(BR())await BRK();const plan=(x,p,q)=>Math.pow(Math.max(0,1-Math.pow(Math.min(1,Math.abs(x)/L),p)),1/q);
if(BR())await BRK();const topK=keyed([[-2.32,.98],[-2.05,.97],[-1.4,.95],[-.4,.93],[.5,.9],[1.1,.855],[1.7,.775],[2.32,.67]]);
if(BR())await BRK();const midK=keyed([[-2.32,.7],[-1.9,.71],[-1.42,.7],[-.6,.63],[.6,.6],[1.42,.665],[1.9,.6],[2.32,.52]]);
if(BR())await BRK();const wide=x=>(.885+.075*G(x,1.42,.55)+.1*G(x,-1.42,.62))*plan(x,9,2.3);
 
if(BR())await BRK();const body=(x,s)=>{
  const e=plan(x,15,2.3),w=wide(x),mid=midK(x),top=topK(x);
  if(s<=K){
    const a=(1-s/K)*Math.PI/2,n=3.6,c=Math.pow(Math.max(0,Math.cos(a)),2/n),h=Math.pow(Math.max(0,Math.sin(a)),2/n);
    const f=(.06*G(x,1.42,.5)+.05*G(x,-1.45,.6))*G(c,.76,.2)*e*h;
    const vent=-.022*G(c,.32,.14)*G(x,1.45,.42)*h;
    return V(x,mid+(top-mid)*e*h+f+vent,w*c);
  }
  const q=(s-K)/(1-K),y=mid-(mid-SILL)*(.86+.14*e)*q;
  const scoop=.075*G(x,-.25,.75)*G(y,.4,.13);
  return V(x,y,Math.max(0,w-(.085*q*q+scoop)*plan(x,9,2.3)));
};
if(BR())await BRK();const normal=(x,s)=>{
  const e=.0015,x0=clamp(x-e,-L+1e-5,L-1e-5),x1=clamp(x+e,-L+1e-5,L-1e-5),s0=clamp(s-e,0,1),s1=clamp(s+e,0,1);
  const xm=clamp(x,-L+.0008,L-.0008);
  const n=body(x1,s).sub(body(x0,s)).cross(body(xm,s1).sub(body(xm,s0)));
  if(n.lengthSq()<1e-18)return V(Math.sign(x)||1,0,0);
  n.normalize();const p=body(x,s);
  if(n.dot(V(p.x*.15,p.y-.5,p.z))<0&&n.dot(V(x,0,0))<=0||n.dot(V(x*.4,(p.y-.5)*2,p.z))<0)n.negate();
  if(s===0){n.z=0;n.normalize()}
  return n;
};
 
if(BR())await BRK();const cut=x=>{for(const c of CX){const d=x-c;if(Math.abs(d)<AR){const y=WR+Math.sqrt(AR*AR-d*d);let a=.25*K,b=1;for(let i=0;i<26;i++){const m=(a+b)/2;body(x,m).y>y?a=m:b=m}return a}}return 1};
if(BR())await BRK();const xs=[];if(BR())await BRK();{
  const add=(a,b,n,f)=>{for(let i=0;i<=n;i++)xs.push(mix(a,b,f?f(i/n):i/n))};
  const arch=t=>(1-Math.cos(Math.PI*t))/2,E=.0012;
  add(-L+1e-5,-1.42-AR-E,34,t=>t*t*t*.55+t*.45*t);add(-1.42-AR+1e-5,-1.42+AR-1e-5,36,arch);
  add(-1.42+AR+E,1.42-AR-E,48);add(1.42-AR+1e-5,1.42+AR-1e-5,36,arch);
  add(1.42+AR+E,L-1e-5,34,t=>{const u=1-t;return 1-(u*u*u*.55+u*u*.45)});
}
if(BR())await BRK();const loft=(rows,cols,pt)=>{  
  const P=[],N=[],U=[],I=[];
  for(let i=0;i<rows;i++)for(let j=0;j<cols;j++){const o=pt(i,j);P.push(o.p.x,o.p.y,o.p.z);if(o.n)N.push(o.n.x,o.n.y,o.n.z);U.push(o.u||0,o.v||0);
    if(i<rows-1&&j<cols-1){const a=i*cols+j,b=a+cols;I.push(a,b,a+1,b,b+1,a+1)}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);
  N.length?g.setAttribute('normal',new T.Float32BufferAttribute(N,3)):g.computeVertexNormals();return g};
 
if(BR())await BRK();const wind=g=>{const p=g.attributes.position,n=g.attributes.normal,x=g.index.array,a=V(),b=V(),c=V(),m=V();
  for(let i=0;i<x.length;i+=3){a.fromBufferAttribute(p,x[i]);b.fromBufferAttribute(p,x[i+1]).sub(a);c.fromBufferAttribute(p,x[i+2]).sub(a);
    m.set(0,0,0);for(let k=0;k<3;k++){a.fromBufferAttribute(n,x[i+k]);m.add(a)}
    if(b.cross(c).dot(m)<0){const t=x[i+1];x[i+1]=x[i+2];x[i+2]=t}}
  return g};
if(BR())await BRK();const M=46,car=new T.Group();
if(BR())await BRK();const add=(g,m,par)=>{const o=new T.Mesh(g,m);(par||car).add(o);return o};
if(BR())await BRK();const cuts=xs.map(cut);
if(BR())await BRK();const shell=add(wind(loft(xs.length,2*M+1,(i,j)=>{const k=j-M,s=Math.abs(k)/M*cuts[i],p=body(xs[i],s),n=normal(xs[i],s);if(k<0){p.z*=-1;n.z*=-1}return{p,n}})),paint);

 
if(BR())await BRK();const bodyY=(x,z)=>{let a=0,b=K;for(let i=0;i<24;i++){const m=(a+b)/2;body(x,m).z<z?a=m:b=m}return body(x,a).y};
if(BR())await BRK();const C0=-1.82,C1=1.12;
if(BR())await BRK();const roofK=keyed([[C0,.93],[-1.35,1.075],[-.75,1.225],[-.2,1.285],[.2,1.255],[.6,1.115],[C1,.84]]);
if(BR())await BRK();const cabK=keyed([[C0,.42],[-1.2,.61],[-.4,.725],[.3,.735],[.8,.7],[C1,.62]]);
if(BR())await BRK();const roof=(x,a,off)=>{const w=cabK(x),base=bodyY(x,w)-.03,h=Math.max(0,roofK(x)-base),n=2.5;
  const c=Math.sign(Math.cos(a))*Math.pow(Math.abs(Math.cos(a)),2/n),q=Math.pow(Math.max(0,Math.sin(a)),2/n);
  return V(x,base+h*q+(off||0)*Math.sin(a),(w*(1-.17*q)+(off||0))*c)};
if(BR())await BRK();const outward=g=>{const p=g.attributes.position,n=g.attributes.normal;for(let i=0;i<p.count;i++)if(n.getY(i)*(p.getY(i)-.7)+n.getZ(i)*p.getZ(i)<0)n.setXYZ(i,-n.getX(i),-n.getY(i),-n.getZ(i));return wind(g)};
if(BR())await BRK();add(outward(loft(70,41,(i,j)=>{const x=mix(C0,C1,i/69),a=j/40*Math.PI,p=roof(x,a);return{p,u:i/69,v:1-Math.abs(j/20-1)}})),glass);
 
if(BR())await BRK();for(const sd of [0,1])add(outward(loft(64,7,(i,j)=>{const x=mix(C0+.02,C1-.04,i/63),wd=.17+.1*G(x,-1.1,.5),a0=.86+wd*(j/6-.5);return{p:roof(x,sd?Math.PI-a0:a0,.012)}})),paint);

 
if(BR())await BRK();const tube=(pts,r,m,seg)=>add(new T.TubeGeometry(new T.CatmullRomCurve3(pts),seg||pts.length*3,r,8,false),m);
if(BR())await BRK();const line=(n,f)=>Array.from({length:n+1},(_,i)=>f(i/n));
if(BR())await BRK();const side=(p,z)=>z<0?V(p.x,p.y,-p.z):p;
if(BR())await BRK();const lift=(x,s,o)=>body(x,s).addScaledVector(normal(x,s),o);
if(BR())await BRK();shell.updateMatrixWorld();if(BR())await BRK();const ray=new T.Raycaster();
 
 
if(BR())await BRK();const TRI=(()=>{const l=[],a=new T.Vector3(),b=new T.Vector3(),c=new T.Vector3();shell.traverse(m=>{if(!m.isMesh)return;const p=m.geometry.attributes.position,x=m.geometry.index,n=x?x.count:p.count,q=(v,i)=>v.fromBufferAttribute(p,x?x.getX(i):i).applyMatrix4(m.matrixWorld);for(let i=0;i<n;i+=3){q(a,i);q(b,i+1);q(c,i+2);l.push(a.x,a.y,a.z,b.x,b.y,b.z,c.x,c.y,c.z)}});return new Float32Array(l)})();
if(BR())await BRK();const hit=(z,y,dir,o)=>{let X=-1e9;for(let i=0;i<TRI.length;i+=9){const y0=TRI[i+1],y1=TRI[i+4],y2=TRI[i+7];if(y0<y&&y1<y&&y2<y||y0>y&&y1>y&&y2>y)continue;const z0=TRI[i+2],z1=TRI[i+5],z2=TRI[i+8];if(z0<z&&z1<z&&z2<z||z0>z&&z1>z&&z2>z)continue;const d=(y1-y2)*(z0-z2)+(z2-z1)*(y0-y2);if(Math.abs(d)<1e-12)continue;const u=((y1-y2)*(z-z2)+(z2-z1)*(y-y2))/d,v=((y2-y0)*(z-z2)+(z0-z2)*(y-y2))/d,w=1-u-v;if(u<-1e-6||v<-1e-6||w<-1e-6)continue;X=Math.max(X,dir*(u*TRI[i]+v*TRI[i+3]+w*TRI[i+6]))}return X>-1e8?V(dir*(X+o),y,z):V(dir*(L-.15),y,z)};
if(BR())await BRK();const decal=(sh,dir,m,o)=>{const g=new T.ShapeGeometry(sh,10),p=g.attributes.position;for(let i=0;i<p.count;i++){const q=hit(p.getX(i),p.getY(i),dir,o||.014);p.setXYZ(i,q.x,q.y,q.z)}g.computeVertexNormals();return add(g,m)};
if(BR())await BRK();const patch=(z0,z1,y0,y1,dir,m,o)=>add(loft(29,7,(i,j)=>({p:hit(mix(z0,z1,i/28),mix(y0,y1,j/6),dir,o||.006),u:i/28,v:j/6})),m);
if(BR())await BRK();const flame=(x,y,w,h,k)=>{const s=new T.Shape();s.moveTo(x-w/2,y);s.bezierCurveTo(x-w*.75,y+h*.45,x-w*.1*k,y+h*.6,x+w*.28*k,y+h);s.bezierCurveTo(x+w*.45,y+h*.6,x+w*.75,y+h*.35,x+w/2,y);s.closePath();return s};

 
if(BR())await BRK();const wrap=(dir,x0,m,r,s=K)=>{const f=t=>{const u=Math.abs(t),x=dir*(L-.002-(L-x0)*Math.pow(u,2.6));const p=s===1?body(x,1):lift(x,K,.004);return side(p,t)};tube(line(60,t=>f(t*2-1)),r,m,160)};
if(BR())await BRK();wrap(1,1.98,white,.011);if(BR())await BRK();wrap(-1,1.96,red,.014);
if(BR())await BRK();for(const z of [-1,1]){if(BR())await BRK();
  [[.66,.05,.1],[.575,.055,.125],[.49,.045,.085]].forEach(([q,w,h])=>{decal(flame(q*z,.535,w,h,z),1,white);});
  [[.68,.055,.12],[.585,.06,.155],[.49,.05,.105]].forEach(([q,w,h])=>{decal(flame(q*z,.725,w,h,z),-1,red);});
}
if(BR())await BRK();patch(-.56,.56,.235,.375,1,matte,.006);
if(BR())await BRK();for(const y of [.27,.305,.34])tube(line(24,t=>hit(mix(-.54,.54,t),y,1,.012)),.0035,metal,60);
if(BR())await BRK();patch(-.6,.6,.235,.42,-1,matte,.006);
if(BR())await BRK();for(const z of [-.42,-.21,0,.21,.42]){if(BR())await BRK();const p=hit(z,.26,-1,0);const f=add(new T.BoxGeometry(.24,.11,.012),black);f.position.set(p.x+.08,.225,z)}
if(BR())await BRK();const plate=canvas(520,112,(g,w,h)=>{g.fillStyle='#f6f6f2';g.fillRect(0,0,w,h);g.strokeStyle='#111';g.lineWidth=6;g.strokeRect(5,5,w-10,h-10);
  g.fillStyle='#0092bc';g.fillRect(20,22,44,22);g.fillStyle='#e4002b';g.fillRect(20,44,44,22);g.fillStyle='#00af66';g.fillRect(20,66,44,22);
  g.fillStyle='#111';g.font='700 78px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('10-BK-028',292,60)});
if(BR())await BRK();for(const [d,y] of [[1,.44],[-1,.535]]){if(BR())await BRK();const b=add(new T.BoxGeometry(.018,.1,.45),black),p=hit(.2,y,d,.02);p.z=0;b.position.copy(p);
  const f=add(new T.PlaneGeometry(.44,.092),std('#ffffff',.5,0,{map:plate}));f.position.set(p.x+d*.011,y,0);f.rotation.y=d*Math.PI/2}

 
if(BR())await BRK();for(const z of [-1,1]){if(BR())await BRK();
  const seam=(x0,x1,s0,s1)=>tube(line(22,t=>side(lift(mix(x0,x1,t*t),mix(s0,s1,t),.0005),z)),.0035,matte,60);
  seam(.86,.72,.44,.97);seam(-.62,-.5,.44,.97);
  tube(line(20,t=>side(lift(mix(-.5,.72,t),.965,.0005),z)),.0035,matte,50);
  tube(line(20,t=>side(lift(mix(1.12,2.02,t),.3,.0005),z)),.003,matte,50);
  for(const c of CX)tube(line(40,t=>{const a=mix(.02,Math.PI-.02,t),x=c+AR*Math.cos(a)*.9999;return side(lift(x,cut(x),.002),z)}),.013,black,120);
  tube(line(24,t=>side(lift(mix(-.98,.98,t),.995,.008),z)),.022,black,60);
  tube(line(24,t=>side(lift(mix(-.94,.94,t),.955,.006),z)),.005,orange,60);
  tube([0,.5,1].map(t=>side(lift(mix(-.42,-.2,t),.66,.006),z)),.008,metal,20);
  const m=add(new T.SphereGeometry(1,24,16),paint);m.scale.set(.07,.052,.105);m.position.set(.62,1.0,z*.87);
  const f=add(new T.CircleGeometry(1,24),metal);f.scale.set(.085,.04,1);f.position.set(.565,1.0,z*.87);f.rotation.y=-Math.PI/2;
  tube([V(.66,.9,z*.7),V(.64,.95,z*.77),V(.62,.985,z*.84)],.014,black,14);
}
 
if(BR())await BRK();wrap(1,1.86,black,.018,1);if(BR())await BRK();wrap(-1,1.86,black,.014,1);
if(BR())await BRK();tube(line(30,t=>{const z=mix(-.54,.54,t),x=-2.1+.12*z*z;return V(x,bodyY(x,Math.abs(z))+.012,z)}),.016,black,80);
if(BR())await BRK();{const b=add(new T.BoxGeometry(3.9,.3,1.16),matte);b.position.set(0,.33,0);const c=add(new T.BoxGeometry(1.94,.12,1.6),matte);c.position.set(0,.22,0)}

 
if(BR())await BRK();const wheels=[];
if(BR())await BRK();const tyre=new T.LatheGeometry([[.255,-.125],[.31,-.135],[.34,-.12],[.35,-.09],[.35,.09],[.34,.12],[.31,.135],[.255,.125]].map(p=>new T.Vector2(...p)),64);if(BR())await BRK();tyre.rotateX(Math.PI/2);
if(BR())await BRK();const rim=new T.LatheGeometry([[.235,-.12],[.262,-.12],[.262,.125],[.25,.13],[.236,.12],[.225,.03],[.225,-.1]].map(p=>new T.Vector2(...p)),64);if(BR())await BRK();rim.rotateX(Math.PI/2);
if(BR())await BRK();const spoke=(()=>{const s=new T.Shape();s.moveTo(-.022,.03);s.bezierCurveTo(-.05,.12,-.004,.17,.03,.24);s.bezierCurveTo(.052,.17,.05,.1,.022,.03);s.closePath();return new T.ExtrudeGeometry(s,{depth:.018,bevelEnabled:true,bevelSize:.004,bevelThickness:.005,bevelSegments:2,curveSegments:10})})();
if(BR())await BRK();for(const c of CX)for(const z of [-1,1]){if(BR())await BRK();
  const hub=new T.Group(),spin=new T.Group();hub.position.set(c,WR,z*(c>0?.79:.815));if(z<0)hub.rotation.y=Math.PI;car.add(hub);hub.add(spin);
  add(tyre,rubber,spin);add(rim,std('#c9cdd0',.22,1,{side:T.DoubleSide}),spin);
  for(let i=0;i<9;i++){if(BR())await BRK();const m=add(spoke,i%3?metal:dark,spin);m.rotation.z=i/9*Math.PI*2;m.position.z=.085}
  const cap=add(new T.CylinderGeometry(.042,.048,.04,32),dark,spin);cap.rotation.x=Math.PI/2;cap.position.z=.1;
  const disc=add(new T.CylinderGeometry(.19,.19,.02,48),std('#8d9296',.35,.9),spin);disc.rotation.x=Math.PI/2;
  const cal=add(new T.TorusGeometry(.165,.032,10,20,1),std('#ff5a2a',.4,.1),hub);cal.position.z=.025;cal.rotation.z=.3;
  const liner=add(new T.CylinderGeometry(AR-.004,AR-.004,.36,40,1,true),matte);liner.rotation.x=Math.PI/2;liner.position.set(c,WR,z*.7);
  wheels.push([spin,z,hub]);
}
if(BR())await BRK();{const done=new Set();car.traverse(o=>{const m=o.material;if(m&&m.color&&!done.has(m)){done.add(m);m.color.convertSRGBToLinear()}})}
if(BR())await BRK();const setPaint=(c,m)=>{paint.color.set(c).convertSRGBToLinear();paint.metalness=m};
if(BR())await BRK();const setShow=k=>{state.show=k;glass.emissiveIntensity=k==='off'?0:1.15;if(k==='fire')for(let i=0;i<70;i++)fireStep();drawLed(1)};
return {car,wheels,env,skyTex,towerTex:towerLed.t,drawLed,setPaint,setShow,canvas,loft};
};
