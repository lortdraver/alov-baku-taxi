/* Places of Baku built after photographs: the metro halls of 28 May, Koroğlu and Elmlər Akademiyası, the bus and rail hub at Koroğlu, the Bravo hypermarket,
   Sevinc Mall, shops of the big chains, fences of building sites. What the map had there instead is left out by PLACES.gone. */
const PLACES=(()=>{const B=new Set([3786,7289,2032,2033,2591]);
/* houses drawn twice in the map, one inside another (kept: the taller), and specks smaller than a room: numbers as steps from one to the next */
{let n=0;for(const d of [7889,12,1206,76,1,3,1,1,12564,1,1,1,401,47,1,1,1,1,1,1,26,1,10742])B.add(n+=d)}let on=false;const CH=[[/^(İrşad|Irşad|Irshad)/,'irs'],[/^Kontakt/,'kon'],[/^Baku ?[Ee]lectronics/,'bak'],[/^(Optimal)/,'opt'],[/^Soliton/,'sol'],[/^Bravo/,'bra'],[/^Bazarstore/,'baz'],[/^Araz$/,'ara'],[/^OBA/,'oba']];return{CH,
 /* these have a front of their own, no plate */
 chain:n=>on&&CH.some(q=>q[0].test(n)),
 /* a ball pitch the map filler had put in the middle of the station square */
 prep:X=>{if(on&&X.park&&X.park.pit)X.park.pit=X.park.pit.filter(p=>Math.hypot(p[0]+126.7,p[1]-600.2)>2)},
 check:n=>{on=n===35929;return on},get on(){return on},
 /* houses that never stood on the bus yard at Koroğlu */
 gone:b=>on&&(B.has(b.i)||b.t===5&&b.f<4&&b.x>5742&&b.x<5985&&b.z>-4012&&b.z<-3600&&b.i>10000),
 /* Rüstəm Rüstəmov by the metro Neftçilər: neft.js hangs the boards there itself */
 own:(x,z)=>{const dx=x-7400,dz=z+2506,s=dx*.8715-dz*.4904,o=dx*.4904+dz*.8715;return on&&(s>118&&s<526&&o>-48&&o<-28||x>7856&&x<7962&&z>-2934&&z<-2824)},
 still:(()=>{const l=[],P=(s,o,a)=>l.push([7400+s*.8715+o*.4904,-2506-s*.4904+o*.8715,.5126+a]);/* one between every two trees, so that people keep the kerb and the side of the shops */for(let i=0;i<46;i++){const s=36.4+i*10.5;if([[202,240],[252,298],[352,404],[422,462]].some(q=>s>q[0]&&s<q[1]))P(s,-26.1,Math.PI/2)}/* slantwise before İrşad */for(let s=434,i=0;s<472;s+=3.1,i++)if(i%6!==4)P(s,27.3,.45);return l})(),
 /* a hall of its own stands here: no common red canopy */
 /* everywhere else one simply goes down: a stone parapet round the steps */
 stairs:(bake,bx,x,y,z,r)=>{const s=Math.sin(r),c=Math.cos(r),p=(k,u,v,a,d,h0,h1)=>bake(bx(a,h1-h0,d),k,x+u*c+v*s,y+(h0+h1)/2,z-u*s+v*c,r);p('#d8ccb4',0,-1.5,6,.35,0,1.05);p('#d8ccb4',0,1.5,6,.35,0,1.05);p('#d8ccb4',-2.85,0,.35,3.3,0,1.05);p('#efe6d2',0,-1.5,6.2,.5,1.05,1.15);p('#efe6d2',0,1.5,6.2,.5,1.05,1.15);p('#1d1c1a',-1.6,0,2.4,2.7,.03,.05);for(let i=0;i<7;i++)p(i%2?'#8c8374':'#6b6458',2.6-i*.42,0,.42,2.7,.03,.06-i*.004);p('#9aa0a3',.2,0,5.2,.06,.95,1.02);p('#9aa0a3',2.7,0,.06,.06,0,1);p('#5f666a',-2.85,1.5,.16,.16,1,4.4)},
 hall:(x,z)=>on&&[[-2930,1090,30],[5770,-3985,34]].some(p=>Math.hypot(x-p[0],z-p[1])<p[2])}})();
const buildPlaces=C=>{if(!PLACES.on)return null;
const {T,S,city,touch,night,AU,X}=C,{H,boxS,segS,cirS,col}=city,hc=c=>{const q=col(c);return[q.r,q.g,q.b]},GL=[],lampM=[],L=[];
const plain=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide}),litM=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide,emissive:col('#c99a55'),emissiveIntensity:0}),glass=new T.MeshPhongMaterial({vertexColors:true,side:T.DoubleSide,specular:0x8fb0b8,shininess:70,emissive:0xffd9a0,emissiveIntensity:0});
const mk=(x,z,an,y)=>{const c=Math.cos(an),s=Math.sin(an),B={p:[[],[]],g:[[],[]]};y=y===undefined?H(x,z):y;const g=new T.Group();g.position.set(x,y,z);g.rotation.y=an;
 const w=(u,v)=>[x+u*c+v*s,z-u*s+v*c],tri=(k,a,b,d,cl)=>{B[k][0].push(...a,...b,...d);B[k][1].push(...cl,...cl,...cl)};
 const F={x,z,y,an,g,w,
  q(a,b,d,e,cl,k){cl=hc(cl);tri(k||'p',a,b,d,cl);tri(k||'p',a,d,e,cl);return F},
  t(a,b,d,cl,k){tri(k||'p',a,b,d,hc(cl));return F},
  /* a box by its middle, its size and the heights of floor and top */
  b(cl,u,v,a,d,h0,h1,k){const A=u-a/2,B2=u+a/2,V=v-d/2,W=v+d/2;F.q([A,h0,W],[B2,h0,W],[B2,h1,W],[A,h1,W],cl,k);F.q([B2,h0,V],[A,h0,V],[A,h1,V],[B2,h1,V],cl,k);F.q([B2,h0,W],[B2,h0,V],[B2,h1,V],[B2,h1,W],cl,k);F.q([A,h0,V],[A,h0,W],[A,h1,W],[A,h1,V],cl,k);return F.q([A,h1,W],[B2,h1,W],[B2,h1,V],[A,h1,V],cl,k)},
  solid(u,v,a,d,r){const p=w(u,v);boxS(p[0],p[1],a/2,d/2,an+(r||0));return F},
  wall(u0,v0,u1,v1){const a=w(u0,v0),b=w(u1,v1);segS(a[0],a[1],b[0],b[1]);return F},
  /* a painted board, w wide and h high, its middle at u,y,v, turned by r */
  sign(W,Hh,u,yy,v,r,paint,o){const pw=Math.min(1024,2**Math.ceil(Math.log2(W*(touch?48:80)))),ph=Math.max(32,2**Math.round(Math.log2(pw*Hh/W))),t=city.canvas(pw,ph,(q,a,b)=>{q.save();q.scale(a/W,b/Hh);paint(q,W,Hh);q.restore()});t.anisotropy=touch?4:8;const m=o&&o.glow?new T.MeshBasicMaterial({map:t,toneMapped:false,transparent:!!o.clear,alphaTest:o.clear?.3:0}):new T.MeshLambertMaterial({map:t,emissive:0xffffff,emissiveMap:t,emissiveIntensity:0,transparent:!!(o&&o.clear),alphaTest:o&&o.clear?.3:0});if(!(o&&o.glow))lampM.push(m);const e=new T.Mesh(new T.PlaneGeometry(W,Hh),m);e.position.set(u,yy,v);e.rotation.y=r||0;g.add(e);return F},
  end(R,lit){for(const k of ['p','g'])if(B[k][0].length){const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(B[k][0],3));q.setAttribute('color',new T.Float32BufferAttribute(B[k][1],3));q.computeVertexNormals();const m=new T.Mesh(q,k==='g'?glass:lit?litM:plain);m.castShadow=k==='p';m.receiveShadow=true;g.add(m)}g.visible=false;S.add(g);L.push({x,z,g,R:(R||900)*(touch?.7:1)});return F}};return F};
const FT='"Golos Text",system-ui,sans-serif',txt=(q,s,x,y,h,c,mw,w)=>{q.font=`${w||800} ${h}px ${FT}`;q.textAlign='center';q.textBaseline='middle';q.fillStyle=c;q.fillText(s,x,y,mw)};
/* the coloured M of the metro */
const metroM=(q,x,y,h)=>{q.lineWidth=h*.2;q.lineCap='round';q.lineJoin='round';const P=[[-.55,.4],[-.28,-.4],[0,.3],[.28,-.4],[.55,.4]].map(p=>[x+p[0]*h,y+p[1]*h]),K=['#e4002b','#f39200','#7ab800','#0085ca'];for(let i=0;i<4;i++){q.strokeStyle=K[i];q.beginPath();q.moveTo(...P[i]);q.lineTo(...P[i+1]);q.stroke()}};
const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
/* a folded surface between two edges, with dark joints like on the real shell */
const fold=(F,a,b,c,d,n,cl)=>{for(let i=0;i<n;i++){const t0=i/n,t1=(i+1)/n-.012;F.q(mix(a,d,t0),mix(b,c,t0),mix(b,c,t1),mix(a,d,t1),cl);F.q(mix(a,d,t1),mix(b,c,t1),mix(b,c,(i+1)/n),mix(a,d,(i+1)/n),'#3a332c')}};

/* ---- 28 May: a beige shell on one leg, its corner stretched far over the square ---- */
{const s=city.DATA.LM.station,F=mk(s[0],s[1],s[4]),c='#f7e8cd',d='#ecdabc',R={a:[-37,8.5,-22],b:[31,9.5,-22],c:[31,10.5,22],t:[-39,17,30]},U={a:[-28,4.6,-15],b:[25,4.6,-15],c:[25,4.6,13],t:[-15,4.6,10]};
 fold(F,U.t,U.c,R.c,R.t,5,c);fold(F,U.a,U.t,R.t,R.a,5,d);fold(F,U.c,U.b,R.b,R.c,4,d);fold(F,U.b,U.a,R.a,R.b,4,c);F.q(R.a,R.b,R.c,R.t,'#d8cbb6');F.q(U.a,U.b,U.c,U.t,'#a8967d');
 F.b('#25484b',-1,-1,46,24,0,4.6,'g');for(let u=-23;u<=22;u+=3)F.b('#3b3f40',u,11.1,.14,.2,0,4.6);
 F.q([-19,0,12.6],[-11,0,12.6],[-8.5,4.8,13],[-21.5,4.8,13],c);F.q([-19,0,7],[-11,0,7],[-8.5,4.8,7],[-21.5,4.8,7],d);F.q([-19,0,7],[-19,0,12.6],[-21.5,4.8,13],[-21.5,4.8,7],d);F.q([-11,0,7],[-11,0,12.6],[-8.5,4.8,13],[-8.5,4.8,7],d);
 F.sign(6.4,3,-15,3.1,13.1,0,(q,w,h)=>{txt(q,'28 MAY',w/2,h*.24,1,'#6b5a45',w*.9,700);metroM(q,w/2,h*.62,1);txt(q,'metro',w/2,h*.9,.5,'#3a332c',w,700)},{clear:1});
 F.b('#a59a88',-4,17,48,9,.02,.16);F.b('#a59a88',-4,16,46,6,.16,.32);
 for(const [u,v] of [[8,27],[16,29],[24,27],[-30,30]]){F.b('#5b4336',u,v,1.9,1.9,.0,1);const p=F.w(u,v);cirS(p[0],p[1],1);for(const [a,b2,r] of [[0,0,1.1],[.6,.5,.8],[-.6,.3,.8]])F.b('#6f8154',u+a,v+b2,r*1.5,r*1.5,1.7,1.7+r*1.4);F.b('#6d5a42',u,v,.25,.25,1,1.9)}
 F.solid(-1,-1,46,24);F.solid(-15,9.8,8,5.6);F.end(1100)}
/* the railway station beside it: its name along the edge that looks at the square */
{const a=[-39,470],b=[-5,550],an=Math.atan2(-(b[1]-a[1]),b[0]-a[0]),F=mk((a[0]+b[0])/2,(a[1]+b[1])/2,an);F.b('#e8eaea',0,-.9,64,1,5.6,8.4);F.sign(44,2.1,0,7,-1.46,Math.PI,(q,w,h)=>{q.fillStyle='#e8eaea';q.fillRect(0,0,w,h);txt(q,'BAKI DƏMİRYOL VAĞZALI',w*.42,h*.54,1.5,'#1b3f8b',w*.72);q.fillStyle='#1b3f8b';q.fillRect(w*.82,h*.1,w*.16,h*.8);txt(q,'ADY',w*.9,h*.54,1.35,'#ffffff',w*.15)});F.end(700)}

/* ---- Koroğlu: a wedge of greenish glass that rises out of the ground ---- */
{const F=mk(5770,-3981,0),P=[[-30,3],[10,23],[25,-23]],h=[.5,12.5,12.5],a=[P[0][0],h[0],P[0][1]],b=[P[1][0],h[1],P[1][1]],c=[P[2][0],h[2],P[2][1]],a0=[a[0],0,a[2]],b0=[b[0],0,b[2]],c0=[c[0],0,c[2]],n=touch?7:12,G='#4d7f78',E='#2f4d4a';
 const net=(A,B2,A0,B0)=>{F.q(A0,B0,B2,A,G,'g');for(let i=0;i<=n;i++){const t=i/n,p=mix(A0,B0,t),q=mix(A,B2,t),e=mix(A0,B0,Math.min(1,t+.006)),f=mix(A,B2,Math.min(1,t+.006));F.q(p,e,f,q,'#dfe6e3')}for(let y=2.5;y<12.5;y+=2.5){const t=(y-A[1])/(B2[1]-A[1]);if(A[1]===B2[1])F.q([A[0],y,A[2]],[B2[0],y,B2[2]],[B2[0],y+.12,B2[2]],[A[0],y+.12,A[2]],'#dfe6e3');else if(t>0&&t<1){const p=mix(A,B2,t);F.q(p,[B2[0],y,B2[2]],[B2[0],y+.12,B2[2]],[p[0],y+.12,p[2]],'#dfe6e3')}}};
 net(a,b,a0,b0);net(a,c,a0,c0);net(b,c,b0,c0);F.t(a,b,c,'#5c8a83','g');for(let i=1;i<n;i++){const t=i/n,p=mix(a,b,t),q=mix(a,c,t);p[1]+=.05;q[1]+=.05;F.q(p,q,[q[0]+.18,q[1]+.06,q[2]],[p[0]+.18,p[1]+.06,p[2]],'#dfe6e3')}
 const an=Math.atan2(-(c[2]-b[2]),c[0]-b[0]),mu=(b[0]+c[0])/2,mv=(b[2]+c[2])/2,nx=Math.cos(an+Math.PI/2)*-1,out=[Math.sin(an)*1,Math.cos(an)*1],sg=(out[0]*mu+out[1]*mv)>0?1:-1;
 F.sign(15,2.4,mu+out[0]*sg*.25,8.6,mv+out[1]*sg*.25,an+(sg<0?Math.PI:0),(q,w,h)=>{q.fillStyle='#123a36';q.fillRect(0,0,w,h);metroM(q,1.6,h/2,1.4);txt(q,'KOROĞLU',w*.58,h*.54,1.7,'#ffffff',w*.72)},{glow:1});
 F.b('#1c2a2a',mu+out[0]*sg*.3,mv+out[1]*sg*.3,3,3,0,3);
 for(const [p,q] of [[a,b],[a,c],[b,c]])F.wall(p[0],p[2],q[0],q[2]);F.end(1300)}
/* the bus yard: platforms under flat white roofs, buses in rows */
{const an=Math.atan2(-175,90),c=Math.cos(an),s=Math.sin(an),busG=AU.bus&&(touch?AU.bus.l:AU.bus.b||AU.bus.m),busAt=[],F0=mk(5800,-3900,0),step=5,ok=(x,z,m)=>city.land(x,z)&&!city.onRoad(x,z,m);
 /* paving laid over the ground, only where no road runs */
 const cy=(x,z)=>H(x,z)-F0.y+.06;for(let x=5742;x<5880;x+=step)for(let z=-3962;z<-3770;z+=step){const e=[[x,z],[x+step,z],[x+step,z+step],[x,z+step]];if(e.some(p=>!ok(p[0],p[1],1.2)))continue;F0.q(...e.map(p=>[p[0]-5800,cy(p[0],p[1]),p[1]+3900]),((x+z)/step|0)%9?'#5b5d5f':'#626466')}F0.end(1000);
 let n=0;for(let row=0;row<7;row++){const ox=5764+row*17*Math.abs(s),oz=-3948+row*17*c*-1;let run=[];const flush=()=>{if(run.length>=5){const p=run[0],q=run[run.length-1],x=(p[0]+q[0])/2,z=(p[1]+q[1])/2,l=Math.hypot(p[0]-q[0],p[1]-q[1]),F=mk(x,z,an);n++;F.b('#b9bbb8',0,0,l,3.4,0,.2);F.b('#e3b51c',0,1.62,l,.16,.2,.22);F.b('#e3b51c',0,-1.62,l,.16,.2,.22);F.b('#e9ecee',0,0,l-2,4.6,3.5,3.82);F.b('#c4c9cc',0,0,l-3,.5,3.3,3.5);for(let u=-l/2+3;u<l/2-1;u+=7){F.b('#8d9498',u,0,.24,.24,.2,3.4);const a=F.w(u,0);cirS(a[0],a[1],.2);F.b('#9a7a55',u+3,0,2,.5,.55,.65)}
    F.sign(3.4,1.1,-l/2+3,4.6,0,0,(q,w,h)=>{q.fillStyle='#0b4ea2';q.fillRect(0,0,w,h);txt(q,'Platforma '+n,w/2,h*.55,.62,'#fff',w*.9)});F.sign(3.4,1.1,-l/2+3,4.6,-.02,Math.PI,(q,w,h)=>{q.fillStyle='#0b4ea2';q.fillRect(0,0,w,h);txt(q,'Platforma '+n,w/2,h*.55,.62,'#fff',w*.9)});F.end(700);
    for(let u=-l/2+9;u<l/2-7;u+=15){const r=Math.sin(u*12.9+row*78.2)*43758.5,k=r-Math.floor(r);if(k<.28)continue;const a=F.w(u,4.2);if(ok(a[0],a[1],2))busAt.push([a[0],a[1],an,k])}}run=[]};
   for(let d=0;d<190;d+=3){const x=ox+c*d,z=oz-s*d;if(x<5744||x>5882||z>-3775||z<-3962||Math.hypot(x-5770,z+3981)<34||!ok(x,z,4.5)||!ok(x+s*6,z+c*6,2.5)||city.hit(x,z,1.5)){flush();continue}run.push([x,z])}flush()}
 if(busG&&busAt.length){const m=new T.InstancedMesh(busG,city.carM,busAt.length),M=new T.Matrix4(),Q=new T.Quaternion(),U=new T.Vector3(0,1,0),one=new T.Vector3(1,1,1),K=['#c8202a','#c8202a','#f2f2ee','#1f7a4a','#2468b2'];busAt.forEach(([x,z,a,k],i)=>{M.compose(new T.Vector3(x,H(x,z)+.12,z),Q.setFromAxisAngle(U,a),one);m.setMatrixAt(i,M);m.setColorAt(i,col(K[Math.floor(k*97)%5]));boxS(x,z,5.6,1.25,a)});m.castShadow=true;m.frustumCulled=false;const g=new T.Group();g.add(m);g.visible=false;S.add(g);L.push({x:5815,z:-3870,g,R:touch?450:800})}
 PLACES.buses=busAt.length;PLACES.rows=n;
 {let p=null;for(const q of [[5752,-3952],[5760,-3945],[5790,-3950],[5800,-3955]])if(!p&&ok(q[0],q[1],3))p=q;if(p){const F=mk(p[0],p[1],-.45);for(const u of [-5,5]){F.b('#7d8488',u,0,.4,.4,0,5);const a=F.w(u,0);cirS(a[0],a[1],.3)}for(const r of [0,Math.PI])F.sign(12,2.6,0,6.1,r?-.06:.06,r,(q,w,h)=>{q.fillStyle='#0b4ea2';q.fillRect(0,0,w,h);q.fillStyle='#fff';q.fillRect(.3,.35,2.9,h-.7);txt(q,'BNA',1.75,h*.54,1.35,'#0b4ea2',2.6);txt(q,'KOROĞLU',w*.62,h*.34,1,'#fff',w*.66);txt(q,'Nəqliyyat Mübadilə Mərkəzi',w*.62,h*.74,.6,'#fff',w*.68,600)});F.end(900)}}}
/* the ADY halt at Koroğlu */
{const F=mk(5894,-3852,1.37+Math.PI);F.b('#dfe3e4',0,0,16,5.4,0,.25);F.b('#3d5f73',0,0,14,4.4,.25,3.3,'g');for(let u=-7;u<=7;u+=2)F.b('#eef1f1',u,2.24,.12,.12,.25,3.3);F.b('#f1f3f3',0,.6,17,7,3.3,3.75);F.sign(13,1.5,0,4.6,4,0,(q,w,h)=>{q.fillStyle='#1b3f8b';q.fillRect(0,0,w,h);txt(q,'ADY',w*.14,h*.55,1.15,'#fff',w*.2);q.fillStyle='#fff';q.fillRect(w*.27,h*.18,.06,h*.64);txt(q,'KOROĞLU',w*.62,h*.55,1,'#fff',w*.62)});F.b('#1b3f8b',0,3.9,13.1,.12,3.8,5.4);F.solid(0,0,14,4.4);F.end(600)}

/* the buses' stands at 28 May, where their lines end */
{let k=0;for(const [x,z] of [[-12,633],[-67,627],[73,596]]){/* the lines end on the open square, no street of the map passes there */const n=city.near(x,z,160,s=>s.cls<7&&s.l>8);if(!n)continue;const s=n.o.s,an=Math.atan2(-s.tz,s.tx);let done=0;for(const of of [0,5,-5,10,-10,16,-16,24,-24])for(const sh of [0,8,-8,16,-16,26,-26]){if(done)break;const px=x-s.tz*of+s.tx*sh,pz=z+s.tx*of+s.tz*sh,at=u=>[px+Math.cos(an)*u,pz-Math.sin(an)*u];if([-8,-4,0,4,8].some(u=>{const p=at(u);return city.onRoad(p[0],p[1],.9)||city.hit(p[0],p[1],1)||!city.land(p[0],p[1])}))continue;done=1;k++;const F=mk(px,pz,an);F.b('#b9bbb8',0,0,17,2.8,0,.18);F.b('#e9ecee',0,0,16,3.4,3.1,3.36);for(const u of [-6.5,0,6.5]){F.b('#8d9498',u,0,.2,.2,.18,3.1);const p=at(u);cirS(p[0],p[1],.18);F.b('#9a7a55',u+2.6,0,2,.5,.5,.6)}for(const r of [0,Math.PI])F.sign(7,1.3,0,4.1,r?-.05:.05,r,(q,w,h)=>{q.fillStyle='#0b4ea2';q.fillRect(0,0,w,h);q.fillStyle='#fff';q.fillRect(.15,.18,1.7,h-.36);txt(q,'BNA',1,h*.54,.75,'#0b4ea2',1.5);txt(q,'28 MAY',w*.63,h*.55,.85,'#fff',w*.62)});F.end(500)}}PLACES.stands=k}

/* ---- Bravo: a dark wedge in a white frame, one end lifted high ---- */
{const an=Math.atan2(-(-3746+3794),5387-5454)+Math.PI,F=mk(5421,-3728,an),W=78,D=78,f=D/2,hL=5.5,hR=14,w=1.5;/* the long front looks at Heydər Əliyev avenue */
 const front=-1,v0=front*f,vb=-front*f;F.b('#d9dcda',0,4*-front,W-4,D-10,0,5.2);F.q([-W/2+2,5.2,v0*.8],[W/2-2,5.2,v0*.8],[W/2-2,5.2,vb],[-W/2+2,5.2,vb],'#c9ccca');
 F.q([-W/2,1,v0],[W/2,1,v0],[W/2,hR,v0],[-W/2,hL,v0],'#17191b');F.q([-W/2,1,v0*.55],[W/2,1,v0*.55],[W/2,hR,v0*.55],[-W/2,hL,v0*.55],'#202326');
 const V=[v0*1.02,v0*.5],band=(a,b,c,d)=>{for(const v of V)F.q([...a,v],[...b,v],[...c,v],[...d,v],'#f4f5f3');F.q([...a,V[0]],[...b,V[0]],[...b,V[1]],[...a,V[1]],'#f4f5f3');F.q([...d,V[0]],[...c,V[0]],[...c,V[1]],[...d,V[1]],'#e6e8e6')};
 band([-W/2-1,hL],[W/2+1,hR],[W/2+1,hR+w],[-W/2-1,hL+w*.6]);band([-W/2-1,.3],[W/2+1,.3],[W/2+1,1.2],[-W/2-1,1.2]);band([W/2,.3],[W/2+w,1.2],[W/2+w,hR+.4],[W/2,hR+w]);
 const ry=front<0?Math.PI:0,sx=front<0?-1:1;F.sign(34,8,W*.24,6,v0*1.012,ry,(q,a,b)=>{q.fillStyle='#17191b';q.fillRect(0,0,a,b);q.strokeStyle='#d3342c';q.lineWidth=.09;const r=.95;for(let i=0;i<24;i++)for(let j=0;j<6;j++){if(Math.sin(i*7.1+j*3.7)<-.35)continue;const x=i*r*1.5,y=j*r*1.732+(i%2)*r*.866;q.beginPath();for(let k=0;k<7;k++)q[k?'lineTo':'moveTo'](x+Math.cos(k*Math.PI/3)*r,y+Math.sin(k*Math.PI/3)*r);q.stroke()}q.fillStyle='#17191b';q.fillRect(a*.2,b*.24,a*.6,b*.52);q.strokeStyle='#fff';q.lineWidth=.85;q.beginPath();for(let k=0;k<7;k++)q[k?'lineTo':'moveTo'](a*.29+Math.cos(k*Math.PI/3)*1.45,b/2+Math.sin(k*Math.PI/3)*1.45);q.stroke();txt(q,'Bravo',a*.57,b*.53,4,'#fff',a*.42)},{glow:1});
 F.b('#2b4a44',-W*.2,v0*.98,W*.42,1,1.2,4,'g');F.b('#22262a',-W*.17,v0*1.14,18,9,4.2,7);F.b('#4a6a78',-W*.17,v0*1.262,16,.3,4.8,6.5,'g');
 F.b('#a3281f',-W*.42,v0*1.04,9,2,.2,4.2);F.sign(8.4,1.6,-W*.42,3.2,v0*1.04+front*1.05,ry,(q,a,b)=>{q.fillStyle='#a3281f';q.fillRect(0,0,a,b);txt(q,"McDonald's",a/2,b*.55,1.05,'#ffc72c',a*.9)});
 const gr=v0*1.15,g1=v0*1.7;for(let u=-W/2;u<W/2;u+=6)for(let k=0;k<4;k++){const a=gr+(g1-gr)*k/4,b=gr+(g1-gr)*(k+1)/4,e=[[u,a],[u+6,a],[u+6,b],[u,b]],p=e.map(q=>F.w(...q));if(p.some(q=>city.onRoad(q[0],q[1],2)))continue;F.q(...e.map((q,i)=>[q[0],H(p[i][0],p[i][1])-F.y+.07,q[1]]),'#5a6b3c')}
 F.solid(0,0,W,D);F.end(1300)}

/* ---- Elmlər Akademiyası: three pointed arches of limestone between piers of dark granite ---- */
{const F=mk(-2920,1092,1.67),W=40,st='#d9c79c',st2='#cbb88c',gr='#4b4742',top=12.6,B=7.2,aw=2.75,sp=5.2,ap=9.4;/* v looks at Hüseyn Cavid avenue */
 F.b(st2,0,-50,W+2,82,0,11.4);for(let k=0;k<13;k++)for(const s of [-1,1])for(const y of [2,6])F.b('#39474d',s*(W/2+1.02),-14-k*6,.12,3.4,y,y+2.8,'g');
 F.b('#cfc4ae',0,-4,W,9,-.2,.9);for(let i=0;i<5;i++)F.b(i%2?'#bfb49f':'#c9beaa',0,1.6+i*.62,W-(i<1?0:0),.62,-.4,.9-i*.18);
 /* the wall with its arches, cut from a sheet */
 {const s=new T.Shape();s.moveTo(-W/2,.9);s.lineTo(W/2,.9);s.lineTo(W/2,top);s.lineTo(-W/2,top);s.lineTo(-W/2,.9);for(const c of [-B,0,B]){const h=new T.Path();h.moveTo(c-aw,.91);h.lineTo(c-aw,sp);h.quadraticCurveTo(c-aw,sp+2.9,c,ap);h.quadraticCurveTo(c+aw,sp+2.9,c+aw,sp);h.lineTo(c+aw,.91);h.lineTo(c-aw,.91);s.holes.push(h)}const g=new T.ExtrudeGeometry(s,{depth:1,bevelEnabled:false,curveSegments:touch?5:9}),m=new T.Mesh(g,new T.MeshLambertMaterial({color:col(st),side:T.DoubleSide}));m.castShadow=m.receiveShadow=true;F.g.add(m)}
 for(const u of [-B*1.5,-B*.5,B*.5,B*1.5])F.b(gr,u,1.1,.95,.5,.9,10.9);for(const s of [-1,1])for(let i=0;i<7;i++)F.b(i%2?'#55504a':gr,s*(B*1.5+1.2+i*1.12),1.1+(i%2)*.12,1.06,.4,.9,10.9);
 F.b(st,0,.6,W+1.4,2.4,top-1.7,top);F.b('#ece0bf',0,.6,W+2,3,top,top+.5);
 /* the porch behind: doors, stone lattice over them, arched windows */
 F.b(gr,0,-8.6,W,.5,.9,11);F.q([-W/2,10.6,0],[W/2,10.6,0],[W/2,10.6,-8.6],[-W/2,10.6,-8.6],'#d8d2c2');for(const c of [-B,0,B]){F.b('#26302f',c,-8.3,3.9,.2,.9,3.3,'g');for(let i=-1;i<=1;i++)F.b('#9aa3a4',c+i*1.3,-8.18,.1,.1,.9,3.3);F.sign(3.9,3,c,5,-8.18,0,(q,w,h)=>{q.fillStyle='#8c8577';q.fillRect(0,0,w,h);q.strokeStyle='#d8cdb2';q.lineWidth=.07;for(let x=0;x<=w+.01;x+=.39)for(let y=0;y<=h+.01;y+=.375){q.beginPath();q.arc(x,y,.2,0,7);q.stroke()}});F.b('#2f3d40',c,-8.2,4,.2,7,9.4,'g')}
 for(const s of [-1,1])for(const y of [1.6,4.6,7.6])F.b('#33474c',s*B*1.5+s*.3,-8.2,2,.2,y,y+2.2,'g');
 F.sign(22,1.25,0,top-.85,1.86,0,(q,w,h)=>{txt(q,'ELMLƏR AKADEMİYASI',w*.55,h*.56,1.02,'#3b3226',w*.84,700);metroM(q,1,h/2,.75)},{clear:1});
 F.b('#d8141c',-W/2-3,4,1.5,.4,4.4,5.9);F.b('#5f666a',-W/2-3,4,.2,.2,0,4.4);F.sign(1.4,1.4,-W/2-3,5.15,4.22,0,(q,w,h)=>{q.fillStyle='#d8141c';q.fillRect(0,0,w,h);txt(q,'M',w/2,h*.56,1.15,'#fff')},{glow:1});
 F.solid(0,-49.8,W+2,82);for(const u of [-B*1.5,-B*.5,B*.5,B*1.5]){const a=F.w(u,.7);cirS(a[0],a[1],.75)}for(const s of [-1,1]){F.wall(s*(B*1.5+.6),1.4,s*W/2,1.4);F.wall(s*W/2,1.4,s*W/2,-9)}F.end(900)}

/* ---- Sevinc Mall ---- there was no clear picture of its front: the size and the place are right, the front is simplified */
{const F=mk(6895,-3796,.24),W=43,D=27,h=17;F.b('#e4e2dd',0,0,W,D,0,h);F.b('#2f4a58',-4,D/2+.15,W-12,.5,4.6,h-2,'g');F.b('#2b3d47',0,D/2+.2,W-2,.5,.2,4,'g');for(let u=-24;u<17;u+=3.4)F.b('#cfd3d4',u,D/2+.45,.14,.14,4.6,h-2);for(const y of [8,11.4])F.b('#cfd3d4',-4,D/2+.45,W-12,.14,y,y+.14);
 F.b('#c2187a',W/2-3.4,D/2+.5,5.4,1.4,0,h+3.2);F.b('#b9bdbf',0,0,W+.8,D+.8,h,h+.7);F.b('#d9dcdc',-6,-3,14,9,h+.7,h+3.2);
 const sg=(q,w,b)=>{q.fillStyle='#c2187a';q.fillRect(0,0,w,b);txt(q,'SEVINC MALL',w/2,b*.56,b*.66,'#fff',w*.92)};F.sign(22,3,-4,h-.4,D/2+.62,0,sg,{glow:1});F.sign(14,2.4,0,h-2.2,-D/2-.06,Math.PI,sg,{glow:1});F.sign(8.4,1.6,-17,5.6,D/2+.72,0,(q,w,b)=>{q.fillStyle='#14213d';q.fillRect(0,0,w,b);txt(q,'PARK CINEMA',w/2,b*.56,.95,'#ffd166',w*.9)},{glow:1});F.sign(5,1.3,-8,5.6,D/2+.72,0,(q,w,b)=>{q.fillStyle='#e4002b';q.fillRect(0,0,w,b);txt(q,'MINISO',w/2,b*.56,.9,'#fff',w*.9)},{glow:1});F.sign(5,1.3,0,5.6,D/2+.72,0,(q,w,b)=>{q.fillStyle='#111';q.fillRect(0,0,w,b);txt(q,'sinsay',w/2,b*.54,.95,'#fff',w*.9)},{glow:1});
 F.solid(0,0,W,D);F.end(900)}

/* ---- the chains: a shop front one knows from afar instead of a small plate ---- */
const CH=PLACES.CH;
const LOOK={
 irs:{c:'#2a9d4a',n:'#1d7436',p(q,w,h){txt(q,'irşad',w*.5,h*.5,h*.86,'#fff',w*.6);q.fillStyle='#f28c1e';q.fillRect(w*.3,h*.9,w*.4,h*.07)}},
 kon:{c:'#fa0f43',n:'#c10a33',p(q,w,h){q.strokeStyle='#fff';q.lineWidth=h*.11;q.lineCap='round';const x=w*.5-h*1.75,y=h*.46;q.beginPath();q.arc(x,y,h*.3,.35,2.8);q.stroke();q.beginPath();q.moveTo(x-h*.08,y-h*.3);q.lineTo(x-h*.08,y);q.lineTo(x+h*.18,y-h*.24);q.stroke();txt(q,'kontakt',w*.5+h*.45,h*.52,h*.74,'#fff',h*3.4)}},
 bak:{c:'#d90a1c',n:'#a50714',p(q,w,h){const x=w*.5-h*1.9;q.fillStyle='#fff';q.beginPath();q.arc(x,h/2,h*.42,0,7);q.fill();txt(q,'ba',x,h*.38,h*.32,'#d90a1c');txt(q,'kU',x,h*.64,h*.32,'#d90a1c');q.textAlign='left';txt(q,'Baku Electronics',w*.5+h*.75,h*.53,h*.5,'#fff',h*4.2)}},
 opt:{c:'#1f4fa3',n:'#173c7d',p(q,w,h){txt(q,'OPTIMAL',w/2,h*.54,h*.7,'#fff',w*.8)}},sol:{c:'#e2231a',n:'#a81812',p(q,w,h){txt(q,'SOLİTON',w/2,h*.54,h*.7,'#fff',w*.8)}},
 bra:{c:'#17191b',n:'#000',p(q,w,h){txt(q,'Bravo',w/2,h*.54,h*.78,'#fff',w*.8)}},baz:{c:'#d71920',n:'#a01015',p(q,w,h){txt(q,'bazarstore',w/2,h*.52,h*.72,'#fff',w*.86)}},
 ara:{c:'#e3242b',n:'#a8171c',p(q,w,h){txt(q,'ARAZ',w/2,h*.54,h*.78,'#fff',w*.8)}},oba:{c:'#0a8a3c',n:'#06662b',p(q,w,h){txt(q,'OBA',w/2,h*.54,h*.8,'#ffe14d',w*.8)}}};
/* one drawing for every chain, shared by all its shops */
const mats={},bandM=k=>mats[k]||(mats[k]=(()=>{const t=city.canvas(touch?512:1024,touch?64:128,(q,a,b)=>{q.scale(a/16,b/2);const l=LOOK[k];q.fillStyle=l.c;q.fillRect(0,0,16,2);q.fillStyle=l.n;q.fillRect(0,1.86,16,.14);l.p(q,16,2)});t.anisotropy=touch?4:8;return new T.MeshBasicMaterial({map:t,toneMapped:false})})());
const shopT=city.canvas(512,128,q=>{const g=q.createLinearGradient(0,0,0,128);g.addColorStop(0,'#dfe9ec');g.addColorStop(.5,'#b9c9cf');g.addColorStop(1,'#8fa0a6');q.fillStyle=g;q.fillRect(0,0,512,128);q.fillStyle='#f7f7f2';for(let i=0;i<8;i++)q.fillRect(8+i*64,8,46,6);for(let i=0;i<10;i++){q.fillStyle=['#1a1c20','#20242a','#14161a'][i%3];q.fillRect(16+i*49,34,38,24);q.fillStyle=['#2d7dd2','#e4572e','#3bb273','#f3a712','#7768ae'][i%5];q.fillRect(18+i*49,36,34,20)}q.fillStyle='#e8ebec';q.fillRect(0,78,512,8);for(let i=0;i<14;i++){q.fillStyle=['#fff','#d0d5d8','#2b2f33'][i%3];q.fillRect(10+i*36,88,22,34)}q.fillStyle='#3a4044';for(let i=0;i<=8;i++)q.fillRect(i*64-1,0,3,128)}),shopM=new T.MeshLambertMaterial({map:shopT,emissive:0xffffff,emissiveMap:shopT,emissiveIntensity:.12}),shops=[];
/* the wall a shop is in: its front is no wider than that wall and does not stick out past a corner; two chains side by side share the wall */
const FR=PLACES.fronts=[],wallOf=(g,a)=>{const q=C.B&&C.B[g[9]]&&C.B[g[9]][2];if(!q)return null;const P=[[q[0]/10,q[1]/10]];for(let i=2;i<q.length;i+=2){const p=P[P.length-1];P.push([p[0]+q[i]/10,p[1]+q[i+1]/10])}const X0=g[0]/10,Z0=g[1]/10;let b=null;P.forEach((p,i)=>{const e=P[(i+1)%P.length],l=Math.hypot(e[0]-p[0],e[1]-p[1]);if(l<2)return;const tx=(e[0]-p[0])/l,tz=(e[1]-p[1])/l,t=(X0-p[0])*tx+(Z0-p[1])*tz,d=Math.abs((X0-p[0])*tz-(Z0-p[1])*tx);if(Math.abs(tx*Math.sin(a)+tz*Math.cos(a))>.25||d>2.5||t<-1||t>l+1)return;if(!b||d<b.d){const at=W=>Math.max(W/2+.2,Math.min(l-W/2-.2,t));b={d,l,x:W=>X0+(at(W)-t)*tx,z:W=>Z0+(at(W)-t)*tz}}});return b};
let nS=0;for(const g of X.sg||[]){const nm=X.sn[g[5]],h=CH.find(q=>q[0].test(nm));if(!h)continue;const a=g[2]/100,k=h[1],big=/irs|kon|bak/.test(k),fit=wallOf(g,a),W=Math.min(big?14:10,fit?fit.l-.5:99);if(W<3.4)continue;const x=fit?fit.x(W):g[0]/10,z=fit?fit.z(W):g[1]/10,y=H(x+Math.sin(a),z+Math.cos(a)),G=new T.Group();{const c=Math.cos(a),s=Math.sin(a);if(FR.some(o=>Math.cos(o.a-a)>.5&&Math.abs((o.x-x)*c-(o.z-z)*s)<(o.w+W)/2&&Math.abs((o.x-x)*s+(o.z-z)*c)<3))continue;FR.push({x,z,a,w:W,h:5.4,y:y-.5})}G.position.set(x,y,z);G.rotation.y=a;const add=(geo,m,u,yy,v,r)=>{const e=new T.Mesh(geo,m);e.position.set(u,yy,v);e.rotation.y=r||0;G.add(e);return e};
 const lm=mats['l'+k]||(mats['l'+k]=new T.MeshLambertMaterial({color:col(LOOK[k].n)}));add(new T.BoxGeometry(W+.4,1.8,.5),lm,0,4.05,.12);add(new T.PlaneGeometry(W,1.6),bandM(k),0,4.05,.38);add(new T.PlaneGeometry(W,3.05),shopM,0,1.62,.2);for(const u of [-W/2-.1,W/2+.1])add(new T.BoxGeometry(.3,3.2,.5),lm,u,1.6,.12);
 /* and a board across the pavement, to be read while driving along */
 for(const r of [Math.PI/2,-Math.PI/2])add(new T.PlaneGeometry(1.5,1.5*.6),bandM(k),W/2-.4+(r>0?.05:-.05),5.6,1,r);G.visible=false;S.add(G);L.push({x,z,g:G,R:touch?260:420});nS++}
PLACES.shops=nS;

/* ---- building sites: sheets of iron on posts all round, a gate, heaps and a frame of concrete behind ---- */
let nF=0;for(const [i,[cx,cz]] of ((C.cranes)||[]).entries()){const an=(i*.7)%1.5,F=mk(cx+Math.cos(an)*9,cz-Math.sin(an)*9,an),W=52,D=38,K=[['#2f6fb0','#2a639d'],['#3f8f5a','#387f50'],['#8f979c','#838b90'],['#b9bfc2','#acb2b5']][i%4],gate=[W/2-12,W/2-5];
 const side=(u0,v0,u1,v1,gt)=>{const l=Math.hypot(u1-u0,v1-v0),n=Math.round(l/2.4),du=(u1-u0)/l,dv=(v1-v0)/l;let st=null,la=null;const fl=()=>{if(st)F.wall(...st,...la);st=null};for(let k=0;k<n;k++){const a=k*l/n,b=(k+1)*l/n,p=[u0+du*a,v0+dv*a],q=[u0+du*b,v0+dv*b],m=F.w((p[0]+q[0])/2,(p[1]+q[1])/2);if(gt&&p[0]>gate[0]&&q[0]<gate[1]+2||city.onRoad(m[0],m[1],1.2)||city.hit(m[0],m[1],1)||!city.land(m[0],m[1])){fl();continue}const wp=F.w(...p),wq=F.w(...q),y0=H(...wp)-F.y,y1=H(...wq)-F.y,rib=touch?2:4;for(let r=0;r<rib;r++){const t0=r/rib,t1=(r+1)/rib,o=r%2?.06:0,A=mix([p[0],y0,p[1]],[q[0],y1,q[1]],t0),E=mix([p[0],y0,p[1]],[q[0],y1,q[1]],t1);A[0]+=dv*o;A[2]-=du*o;E[0]+=dv*o;E[2]-=du*o;F.q(A,E,[E[0],E[1]+2.5,E[2]],[A[0],A[1]+2.5,A[2]],K[r%2])}F.b('#6b6f72',p[0],p[1],.12,.12,y0-.2,y0+2.7);if(!st)st=p;la=q;nF++}fl()};
 side(-W/2,D/2,W/2,D/2,1);side(W/2,D/2,W/2,-D/2);side(W/2,-D/2,-W/2,-D/2);side(-W/2,-D/2,-W/2,D/2);
 {const m=F.w(-8,D/2);if(!city.onRoad(m[0],m[1],1.2))F.sign(4.2,2,-8,H(m[0],m[1])-F.y+1.45,D/2+.12,0,(q,w,h)=>{q.fillStyle='#f4c20d';q.fillRect(0,0,w,h);txt(q,'TİKİNTİ SAHƏSİ',w/2,h*.34,.46,'#111',w*.92);txt(q,'Kənar şəxslərin girişi qadağandır',w/2,h*.7,.24,'#111',w*.92,600)})}
 for(const [u,v,r,h] of [[-17,8,5,2.4],[-11,11,3.6,1.7],[15,-9,4.4,2]]){const m=F.w(u,v);if(city.onRoad(m[0],m[1],r)||city.hit(m[0],m[1],r*.7))continue;const y=H(m[0],m[1])-F.y-.2;for(let k=0;k<7;k++){const a=k*6.283/7,b=(k+1)*6.283/7;F.t([u+Math.cos(a)*r,y,v+Math.sin(a)*r],[u+Math.cos(b)*r,y,v+Math.sin(b)*r],[u,y+h,v],k%2?'#a58a63':'#b0956c')}cirS(m[0],m[1],r*.7)}
 F.end(520)}
PLACES.fences=nF;

for(const f of PLACES.more||[])f({mk,txt,mix,city,touch,B:C.B||[],T,S,L});

let was=-1;const tick=(x,z)=>{for(const o of L)o.g.visible=Math.hypot(o.x-x,o.z-z)<o.R;const n=night()?1:0;if(n!==was){was=n;glass.emissiveIntensity=n?.42:0;litM.emissiveIntensity=n?.5:0;shopM.emissiveIntensity=n?.95:.12;for(const m of lampM)m.emissiveIntensity=n?.8:.05}};
return{tick,L}};
