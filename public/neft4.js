/* Neftçilər, the finishing layer: lanterns and their light down the park, light by the clock, the exits and the shops, flowers in the kiosk,
   and small things that are not nailed down: crates, café chairs, cones, boxes, a ball. They lie in city.PRP, props.js knocks them about */
const buildNeft4=({T,city,G,F,P,RY,add,bx,cy,pl,H,hit,cirS,onRoad,touch,MAT,EX})=>{
const {PRP,merge,REL}=city;let sd=4242;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647,V=(x,y,z)=>new T.Vector3(x,y,z),Y=V(0,1,0);
const free=(x,z,r=.4)=>!onRoad(x,z,.25)&&!hit(x,z,r)&&!REL.pit(x,z);
/* ---- light on the ground: soft round patches laid over the slope */
const PL=[],pool=(x,z,w)=>PL.push([x,z,w]);
/* ---- lanterns of the park: a fluted post, two globes */
const lamp=(x,z,a)=>{const f=F(x,z,a);f.add('v',cy(.19,.26,.5,10),'#1f2725',0,.25,0);f.add('v',cy(.05,.085,3.5,8),'#1f2725',0,2.1,0);f.add('v',cy(.1,.1,.08,8),'#1f2725',0,1.1,0);f.add('v',bx(.9,.05,.05),'#1f2725',0,3.55,0);f.add('v',cy(.03,.03,.5,6),'#1f2725',0,3.95,0);for(const u of [-.42,.42]){f.add('v',cy(.09,.05,.12,8),'#1f2725',u,3.62,0);f.add('l',new T.SphereGeometry(.17,touch?8:12,touch?6:8),'#ffe9c2',u,3.83,0)}f.add('v',new T.SphereGeometry(.06,6,5),'#1f2725',0,4.22,0);cirS(x,z,.18);pool(x,z,17)};
let k=0;for(let s=44;s<522;s+=touch?30:21,k++){const o=k%2?2.75:-2.75;let q=null;for(const d of [0,2,-2,4,-4]){const p=P(s+d,o);if(free(p[0],p[1],.45)){q=p;break}}if(q)lamp(q[0],q[1],RY+Math.PI/2)}
/* the clock is lit from its foot and its own rim, the kiosk and the exits light the paving before them */
{const p=P(535,0);pool(p[0],p[1],20);const e=P(523,0);pool(e[0],e[1],16);const q=P(537,6.5);pool(q[0],q[1],13)}
for(const [x,z,ry] of EX){pool(x+Math.sin(ry)*3,z+Math.cos(ry)*3,16)}
for(let s=60;s<530;s+=touch?26:17){const p=P(s,-27.6);if(!onRoad(p[0],p[1],-1))pool(p[0],p[1],14)}
for(const [x,z] of [[7852,-2974],[7801,-2951],[7915,-2742],[7962,-2768],[7926,-2822],[7905,-2830],[7884,-2797],[7966,-2760],[7974,-2742],[7936,-2719],[7893,-2979]])pool(x,z,18);
const pools=new T.Group(),pM=city.poolM.clone();pM.opacity=1;pM.color.setRGB(1.75,1.6,1.4);pM.polygonOffsetFactor=-2;{const by=new Map();for(const p of PL){const c=Math.floor(p[0]/120)+','+Math.floor(p[1]/120);by.has(c)||by.set(c,[]);by.get(c).push(p)}const m=touch?2:4;for(const l of by.values()){const A=[],U=[],I=[];for(const [x,z,w] of l){const n=A.length/3;for(let i=0;i<=m;i++)for(let j=0;j<=m;j++){const a=x+(i/m-.5)*w,b=z+(j/m-.5)*w;A.push(a,H(a,b)+Math.max(city.step(a,b)||0,.05)+.2,b);U.push(i/m,j/m)}for(let i=0;i<m;i++)for(let j=0;j<m;j++){const a=n+i*(m+1)+j;I.push(a,a+1,a+m+2,a,a+m+2,a+m+1)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(A,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);const o=new T.Mesh(g,pM);o.renderOrder=2;pools.add(o)}G.add(pools)}
/* ---- the flower kiosk: bunches behind the glass, pails with roses and tulips outside */
{const C=['#d8263c','#f08fb4','#f6d24a','#ffffff','#b04cc0','#f07a3a'],q=[P(533,6.5),P(530,7),P(526,7),P(533,-6)],kp=city.KIOSK||q[0],f=F(kp[0],kp[1],RY+1.571);
 const bunch=(u,h,w,c,r=.15)=>{for(let i=0;i<(touch?4:9);i++){const a=i*2.4,d=r*Math.sqrt(i/9);f.add('v',new T.IcosahedronGeometry(.062,0),i%5===4?'#5f9a4a':c,u+Math.cos(a)*d,h+.06*Math.cos(a*2),w+Math.sin(a)*d*.8)}f.add('v',new T.ConeGeometry(r*.8,.26,7),'#4c7f43',u,h-.17,w,0,Math.PI)};
 f.add('l',bx(2.62,1.92,.02),'#4a4238',0,1.35,1.435);for(let j=0;j<2;j++){f.add('v',bx(2.6,.05,.3),'#c9b79a',0,.72+j*.82,1.56);for(let i=0;i<6;i++)bunch(-1.1+i*.44,1.08+j*.82,1.58,C[(i*2+j*3)%6])}
 for(let i=0;i<6;i++){const u=-1.6+i*.62,w=2.15+(i%2)*.3,g=f.at(u,w);if(onRoad(g[0],g[1],.2))continue;f.add('v',cy(.17,.12,.34,9),['#3a86c0','#e9e9e4','#6f7a78'][i%3],u,.2,w);bunch(u,.62,w,C[(i*5+1)%6],.2)}}
/* ---- loose things */
const vm=MAT.v,loose=(kind,geo,l)=>{l=l.filter(p=>p&&free(p[0],p[1],.25));if(!l.length)return;const o=new T.InstancedMesh(geo,vm,l.length),M=new T.Matrix4(),Q=new T.Quaternion(),C=new T.Color();l.forEach((p,i)=>{const s=p[4]||1;M.compose(V(p[0],H(p[0],p[1])+.05+(p[5]||0),p[1]),Q.setFromAxisAngle(Y,p[2]||0),V(s,s,s));if(PRP.isDead(p[0],p[1]))M.makeScale(0,0,0);o.setMatrixAt(i,M);o.setColorAt(i,C.set(p[3]||'#ffffff').convertSRGBToLinear())});o.frustumCulled=false;o.castShadow=!touch;o.receiveShadow=true;G.add(o);l.forEach((p,i)=>PRP.add(p[0],p[1],kind,o,i,p[2]||0,p[4]||1))};
const crate=merge([[bx(.56,.04,.38),'#c99f68',0,.03],...[0,1].flatMap(i=>[[bx(.56,.09,.025),'#d0a870',0,.1+i*.13,.18],[bx(.56,.09,.025),'#d0a870',0,.1+i*.13,-.18],[bx(.025,.09,.38),'#c0965e',.27,.1+i*.13,0],[bx(.025,.09,.38),'#c0965e',-.27,.1+i*.13,0]]),...(touch?[]:[0,1,2,3,4,5].map(i=>[new T.IcosahedronGeometry(.085,0),['#d8432f','#e58a2a','#d9b92e'][i%3],-.18+(i%3)*.18,.24,i>2?.08:-.08]))]),
 box=merge([[bx(.5,.36,.4),'#b58a5a',0,.18],[bx(.5,.012,.07),'#d8c39a',0,.366]]),
 chair=merge([[bx(.42,.04,.42),'#f1efe9',0,.44],[bx(.42,.42,.035),'#f1efe9',0,.68,-.2],...[-.18,.18].flatMap(x=>[-.18,.18].map(z=>[bx(.035,.43,.035),'#d9d6cf',x,.215,z]))]),
 table=merge([[cy(.4,.4,.035,14),'#f4f2ec',0,.72],[cy(.035,.035,.7,6),'#d9d6cf',0,.36],[cy(.24,.27,.03,10),'#d9d6cf',0,.02]]),
 cone=merge([[bx(.36,.03,.36),'#d2541e',0,.015],[cy(.03,.13,.5,10),'#ef6a22',0,.28],[cy(.07,.094,.11,10),'#f6f4ee',0,.33]]),
 ball=(()=>{const g=new T.IcosahedronGeometry(.12,2);g.translate(0,.12,0);return merge([[g,'#f7f7f4'],...[[0,.24,0],[.1,.15,.04],[-.09,.13,.06],[.02,.12,-.115]].map(p=>[new T.IcosahedronGeometry(.045,0),'#1d1f22',...p])])})();
const L={crate:[],box:[],chair:[],table:[],cone:[],ball:[]};
/* fruit by the greengrocer, boxes behind the shops, chairs before the cafés, cones by the road, a ball on the lawn */
for(const s of [512,514,515.6,430,376,318,276]){const n=2+(rnd()*3|0);for(let i=0;i<n;i++)L.crate.push([...P(s+rnd()*2.6,-25.1-rnd()*.9),RY+(rnd()-.5)*.5])}
for(const s of [500,462,402,366,300,252,190,140]){const n=1+(rnd()*3|0);for(let i=0;i<n;i++)L.box.push([...P(s+rnd()*2,-28.4+rnd()*.7),rnd()*3,'#ffffff',.8+rnd()*.5])}
const cafe=(x,z,c)=>{if(!free(x,z,.9))return;L.table.push([x,z,rnd()*3]);const a0=rnd()*6;for(let i=0;i<3;i++){const a=a0+i*2.09;L.chair.push([x+Math.sin(a)*.72,z+Math.cos(a)*.72,a+Math.PI,c])}};
for(const [s,o,c] of [[484,-28.2,'#7fc08a'],[487,-27,'#ffffff'],[440,-28,'#e7a34a'],[436.6,-27.2,'#e7a34a'],[332,-28.2,'#d9665a'],[329,-27.2,'#ffffff'],[222,-28,'#7fa6d6'],[218.6,-27.3,'#7fa6d6']]){const p=P(s,o);cafe(p[0],p[1],c)}
for(const [x,z,c] of [[7962,-2782,'#d9665a'],[7958,-2785,'#ffffff'],[7803,-2886,'#7fc08a'],[7799,-2884,'#7fc08a']])cafe(x,z,c);
for(const [x,z] of [[7843,-2955],[7845.5,-2953.6],[7848,-2952.2],[7922,-2826],[7924,-2828]])L.cone.push([x,z,rnd()*3]);
for(const [s,o] of [[505,8.5],[402,-8.6],[236,9]])L.ball.push([...P(s,o),rnd()*6]);
for(const [n,g] of [['crate',crate],['box',box],['chair',chair],['table',table],['cone',cone],['ball',ball]])loose(n,g,L[n]);
return{L,tick(){pools.visible=MAT.q.emissiveIntensity>.12}}};
