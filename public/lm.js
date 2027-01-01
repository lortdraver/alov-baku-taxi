

const buildLM=(T,city,LIST,PIC,touch,rich)=>{
const {sky,SKYF,useSky,H,group}=city,g=new T.Group();group.add(g);
const N=16,SZ=GFXP.lm;
const arr=(img,srgb)=>{const c=document.createElement('canvas');c.width=SZ;c.height=SZ;const q=c.getContext('2d',{willReadFrequently:true}),o=new Uint8Array(SZ*SZ*4*N),w=img.width;for(let k=0;k<N;k++){q.drawImage(img,0,k*w,w,w,0,0,SZ,SZ);o.set(q.getImageData(0,0,SZ,SZ).data,k*SZ*SZ*4)}
 img.src='';c.width=c.height=0;const t=new T.DataTexture2DArray(o,SZ,SZ,N);t.format=T.RGBAFormat;t.type=T.UnsignedByteType;t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=touch?(rich?8:2):16;t.needsUpdate=true;return SLIM.tex(t)};
const ca={value:arr(PIC.c)},na={value:arr(PIC.n)};
const mat=new T.MeshStandardMaterial({color:0xffffff,roughness:1,metalness:0});mat.customProgramCacheKey=()=>'lm'+rich;
mat.onBeforeCompile=s=>{useSky(s);s.uniforms.ca=ca;s.uniforms.na=na;s.uniforms.uWet=sky.uWet;
 s.vertexShader=`attribute float aL;attribute vec2 aO,aU;attribute vec4 aC;varying float vL;varying vec2 vF;varying vec4 vC;varying vec3 vWP,vWN;varying float vH;
`+s.vertexShader.replace('#include <beginnormal_vertex>',`vec2 oc=aO/32000.;vec3 objectNormal=vec3(oc.x,1.-abs(oc.x)-abs(oc.y),oc.y);if(objectNormal.y<0.)objectNormal.xz=(1.-abs(oc.yx))*vec2(oc.x<0.?-1.:1.,oc.y<0.?-1.:1.);objectNormal=normalize(objectNormal);`)
 .replace('#include <begin_vertex>',`#include <begin_vertex>
 vL=aL;vF=aU/256.;vC=vec4(pow(aC.rgb,vec3(2.2)),aC.a);vWP=(modelMatrix*vec4(position,1.)).xyz;vWN=objectNormal;vH=position.y*length(modelMatrix[1].xyz);`);
 s.fragmentShader=`uniform highp sampler2DArray ca,na;uniform float uWet;varying float vL;varying vec2 vF;varying vec4 vC;varying vec3 vWP,vWN;varying float vH;
`+SKYF+`float h21(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*97.);}
/* a furnished room behind each pane, found by meeting the view ray with four walls and the back */
vec3 room(vec2 f,vec3 d,float r,float on){vec3 q=vec3(f,0.),s=vec3(step(0.,d.x),step(0.,d.y),1.),t=(s-q)/(d+vec3(1e-4));float m=min(min(t.x,t.y),t.z);vec3 p=q+d*m;vec3 w=mix(vec3(.62,.55,.45),vec3(.5,.56,.58),r);vec3 c;
 if(m==t.z){c=w*(.75+.25*step(.12,abs(p.x-.35-.3*r)));c=mix(c,vec3(.20,.13,.09),step(p.y,.34)*step(abs(p.x-.5-.2*(r-.5)),.27));c=mix(c,mix(vec3(.5,.2,.12),vec3(.15,.3,.4),r),step(abs(p.y-.62),.12)*step(abs(p.x-.7+.4*r),.13));}
 else if(m==t.y)c=d.y>0.?vec3(.85)+vec3(2.4,2.1,1.6)*on*step(length(p.xz-.5),.17):vec3(.26,.18,.12);else c=w*.72;
 c*=mix(.10+.32*(1.-p.z*.8),(1.15-.35*p.z),on);float cu=step(f.x,.10+.22*r)+step(1.-.10-.2*fract(r*5.),f.x);return mix(c,vec3(.72,.66,.56)*mix(.3,.95,on),min(cu,1.)*step(.35,r));}
vec3 flameLed(vec3 p,float h){float a=atan(p.x+2001.,p.z-2786.);float md=mod(uTime/11.,3.);vec2 u=vec2(p.x*.021+p.z*.017,h*.0085);
 if(md<1.4){float n=texture2D(uNz,u*vec2(1.,.8)-vec2(0.,uTime*.045)).r*.65+texture2D(uNz,u*2.3-vec2(0.,uTime*.09)).g*.45;float k=clamp(n*1.75-.35-h*.0021,0.,1.);return mix(mix(vec3(.35,.01,0.),vec3(1.5,.24,.02),smoothstep(.12,.5,k)),vec3(1.9,1.15,.25),smoothstep(.5,.92,k))*smoothstep(.02,.2,k);}
 if(md<2.2){float w=h+sin(p.x*.06+p.z*.05+uTime*1.6)*5.;return w>108.?vec3(.0,.36,1.2):w>54.?vec3(1.35,.03,.05):vec3(.0,.85,.16);}
 float n=texture2D(uNz,u*1.6+vec2(uTime*.02,-uTime*.03)).b;return mix(vec3(.02,.06,.5),vec3(.25,1.1,1.5),smoothstep(.4,.75,n));}
`+s.fragmentShader
 .replace('#include <map_fragment>',`float ly=floor(vL+.5);bool gls=ly>19.5&&ly<29.5,lamp=ly>29.5;vec3 Ng=normalize(vWN),Vw=normalize(cameraPosition-vWP),Nw=Ng;vec3 tT=abs(Ng.y)>.75?vec3(1.,0.,0.):normalize(vec3(Ng.z,0.,-Ng.x)),tB=abs(Ng.y)>.75?vec3(0.,0.,1.):cross(Ng,tT);float gRo=.9,gRe=0.,gMe=0.,fr3=pow(1.-max(dot(Vw,Ng),0.),4.);vec3 gEm=vec3(0.);float dw=length(cameraPosition-vWP);vec2 fw=fwidth(vF);
 if(!gls&&!lamp){vec3 uv3=vec3(vF.x,1.-vF.y,ly);vec4 c4=texture(ca,uv3);vec4 n4=texture(na,uv3);vec3 al=pow(c4.rgb,vec3(2.2))*vC.rgb;
  vec4 nz=texture2D(uNz,vec2(vWP.x*.7+vWP.z,vWP.y*.8)/41.);
  if(ly<1.5||ly==4.||ly==10.||ly==11.||ly==14.){al*=.84+.34*nz.r;float st=smoothstep(.52,.85,texture2D(uNz,vec2((vWP.x-vWP.z)/5.5,vWP.y/70.)).g)*(1.-abs(Ng.y));al*=mix(vec3(1.),vec3(.74,.69,.62),st*.55);al*=mix(vec3(.80,.77,.73),vec3(1.),smoothstep(-.4,2.6,vH));}
  vec2 nx=(n4.xy-.5)*2.*(1.-smoothstep(60.,240.,dw));Nw=normalize(Ng+(tT*nx.x+tB*nx.y)*.95);gRo=mix(n4.b,.35,uWet*step(.6,abs(Ng.y)));gMe=ly==6.||ly==15.?.75:ly==5.?.35:0.;gRe=ly==3.?.10+.4*fr3:ly==5.?.20+.45*fr3:ly==6.||ly==15.?.42:ly==2.?.05+.22*fr3:0.;gRe+=uWet*.3*max(Ng.y,0.);if(ly==2.){vec2 sg=abs(fract(vF+.5)-.5);vec2 aa=fw*1.1+.012;float ln=max(1.-smoothstep(0.,aa.x,sg.x),.6*(1.-smoothstep(0.,aa.y,sg.y)));al*=.74*(1.-.42*ln*(1.-smoothstep(.2,.7,max(fw.x,fw.y))));}diffuseColor.rgb=al*(1.-.5*gMe);}
 else if(gls){vec2 f=fract(vF),id=floor(vF);float bl=ly==20.||ly==25.?0.:ly-19.;vec3 tint=ly==20.?vec3(.085,.19,.27):ly==21.?vec3(.05,.21,.22):ly==22.?vec3(.10,.125,.15):ly==23.?vec3(.16,.18,.19):ly==25.?vec3(.09,.20,.27):vec3(.025,.03,.035);tint*=vC.rgb;
  float r=h21(id+floor(vWP.xz/60.)*3.7),far=smoothstep(.25,.9,max(fw.x,fw.y));vec2 e=min(f,1.-f);float ed=1.-smoothstep(.022,.022+max(fw.x,fw.y)*1.2,min(e.x,e.y));ed=mix(ed,.09,far);
  float nk=smoothstep(.25,.95,uNight),on=step(ly==23.?-1.:ly==22.?${KINO.on?'.5:.70':'.38:.52'},r)*nk,av=(ly==23.?1.:ly==22.?${KINO.on?'.5:.30':'.62:.48'})*nk;vec3 d=vec3(dot(-Vw,tT)*.42,dot(-Vw,tB)*.34,max(dot(Vw,Ng),.03)*.24);vec3 rm=room(f,d,fract(r*13.),on);vec3 warm=mix(vec3(1.,.74,.42),vec3(.86,.93,1.),step(.78,fract(r*7.)));
  float nr=1.-smoothstep(40.,130.,dw);vec3 inn=mix(tint*(.8+.4*fract(r*3.)),rm*mix(tint*4.2,vec3(1.),on*.85),nr*(ly==22.||ly==23.?.85:.45));diffuseColor.rgb=inn*(1.-uNight)*mix(1.,.7,ed);
  if(ly==23.)warm=vec3(.86,.50,.20);vec3 lo=mix(warm*(ly==23.?.62+.16*fract(r*19.):.55+.5*fract(r*19.))*(.55+.45*f.y),rm*warm*1.25,nr);gEm=mix(lo*on,warm*av*.42,far)*(1.-ed*.8);if(ly==24.)gEm*=.35;
  if(ly==25.){float bar=mix(.35+.9*smoothstep(.66,.74,f.y)*(1.-smoothstep(.94,1.,f.y)),.62,far);gEm=gEm*.12+flameLed(vWP,vH)*bar*uNight*1.15;}
  gRo=.12;gRe=(ly==22.?.24:ly==23.?.34:ly==24.?.30:.44)+.52*fr3;gRe*=mix(1.,.35,ed);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.17,.18,.19),ed*.8);
  Nw=normalize(Ng+(texture2D(uNz,(vWP.xz+vWP.y)*.021).rgb-.5)*.035);}
 else{diffuseColor.rgb=vC.rgb*.8;gEm=ly==32.?vec3(1.6,.05,.03)*step(.5,fract(uTime*.7))*(.3+uNight):vC.rgb*uNight;}`)
 .replace('#include <roughnessmap_fragment>','float roughnessFactor=gRo;').replace('#include <metalnessmap_fragment>','float metalnessFactor=gMe*.4;')
 .replace('#include <normal_fragment_maps>','normal=normalize((viewMatrix*vec4(Nw,0.)).xyz);')
 .replace('#include <emissivemap_fragment>',`totalEmissiveRadiance+=gEm;if(ly<19.5){float cool=ly==2.||ly==5.?1.:0.;float up=.10+.95*exp(-max(vH,0.)/6.5)+.36*exp(-mod(vH+3.,14.)/3.2)*step(3.,vH);totalEmissiveRadiance+=diffuseColor.rgb*mix(vec3(1.,.60,.27),vec3(.72,.82,1.),cool)*uNight*up*(1.-.75*max(Ng.y,0.))*(ly==9.?.25:1.)*mix(1.,.8,cool)*(.3+.7*vC.a);}`)
 .replace('#include <aomap_fragment>','float ao=mix(1.,vC.a,.92);reflectedLight.indirectDiffuse*=ao*ao*.25+ao*.75;reflectedLight.directDiffuse*=mix(.55,1.,smoothstep(.12,.6,ao));reflectedLight.indirectDiffuse*=mix(vec3(.93,.97,1.06),vec3(1.1,1.,.9),clamp(-Ng.y*.5+.35,0.,1.));')
 .replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );',`if(gRe>0.){vec3 Rr=reflect(-Vw,Nw);vec3 rc=skyAt(vec3(Rr.x,abs(Rr.y)*.85+.03,Rr.z));vec2 cu=Rr.xz/(abs(Rr.y)+.2)*.16;rc=mix(rc,vec3(1.05,1.03,1.),smoothstep(.55,.8,texture2D(uNz,cu).r)*.55*(1.-uNight));float sk=smoothstep(-.03,.05,Rr.y-(texture2D(uNz,vec2(atan(Rr.x,Rr.z)*1.9,.37)).r-.42)*.30);vec3 town=uHor*mix(vec3(.40,.37,.33),vec3(.62,.58,.52),texture2D(uNz,vec2(atan(Rr.x,Rr.z)*3.,Rr.y*2.)).g)+vec3(.9,.55,.25)*uNight*.5*step(.72,texture2D(uNz,vec2(atan(Rr.x,Rr.z)*9.,Rr.y*7.)).b);rc=mix(town,rc,sk);float sp=pow(max(dot(Rr,uSun),0.),ly<19.5?40.:420.)*(ly<19.5?.5:5.)*(1.-uNight);rc+=uSunC*sp;${KINO.on?'if(dw<420.&&(gls||gRe>.12)){vec4 s0=ssr(vWP+Ng*.12,normalize(Rr),gls?120.:60.);rc=mix(rc,s0.rgb,s0.a);}':''}if(ly==21.)rc*=vC.rgb;vec3 mt=gMe>.5?diffuseColor.rgb*2.6:vec3(1.);outgoingLight=mix(outgoingLight,rc*mt,clamp(gRe,0.,.96)*mix(.45,1.,vC.a));}
 gl_FragColor=vec4(outgoingLight,1.);`)};
const geo=m=>{const G=new T.BufferGeometry(),b=new T.InterleavedBuffer(m.V,8);G.setAttribute('position',new T.InterleavedBufferAttribute(b,3,0));G.setAttribute('aL',new T.InterleavedBufferAttribute(b,1,3));G.setAttribute('aO',new T.InterleavedBufferAttribute(b,2,4));G.setAttribute('aU',new T.InterleavedBufferAttribute(b,2,6));G.setAttribute('aC',new T.BufferAttribute(m.C,4,true));G.setIndex(new T.BufferAttribute(m.X,1));
 const c=[0,1,2].map(i=>(m.lo[i]+m.hi[i])/2/m.S),r=Math.hypot(...[0,1,2].map(i=>(m.hi[i]-m.lo[i])/2))/m.S+9/m.S;G.boundingSphere=new T.Sphere(new T.Vector3(...c),r);G.boundingBox=new T.Box3(new T.Vector3(...m.lo).divideScalar(m.S),new T.Vector3(...m.hi).divideScalar(m.S));return SLIM.free(G)};
const by=new Map(),E=LIST.L.filter(e=>e.n!=='neftch').map(e=>{let lo=1e9,hi=-1e9;for(let i=0;i<12;i++){const a=i/12*6.283,x=e.x+(e.lo[0]+e.hi[0])/2+Math.cos(a)*(e.hi[0]-e.lo[0])*.38,z=e.z+(e.lo[2]+e.hi[2])/2+Math.sin(a)*(e.hi[2]-e.lo[2])*.38,h=H(x,z);lo=Math.min(lo,h);hi=Math.max(hi,h)}
 const o={n:e.n,x:e.x,z:e.z,y:e.y!==undefined?e.y:/crescent|deniz|gov|carpet|hac|maiden/.test(e.n)?H(e.x,e.z):lo+(hi-lo)*.55,r:Math.max(e.hi[0]-e.lo[0],e.hi[2]-e.lo[2])/2,h:e.hi[1],f:e.f,p:e.p,q:e.q,near:null,far:null,st:0};by.set(e.n,o);return o});
const place=(e,m)=>{const o=new T.Mesh(geo(m),mat);o.position.set(e.x,e.y,e.z);o.scale.setScalar(m.S);o.updateMatrix();o.matrixAutoUpdate=false;o.receiveShadow=true;g.add(o);return o};
const base=new URL('.',location.href).href,W=[];let id=0,busy=0;const jobs=new Map(),q=[];
const worker=()=>{const w=new Worker('lmw.js');w.onmessage=e=>{const j=jobs.get(e.data.id);if(j)j(e.data)};w.onerror=()=>{for(const [k,j] of jobs)j({id:k,err:1})};return w};
const ask=(u,at,cb,key,raw)=>{const i=++id;W.length||W.push(worker());let n=0;jobs.set(i,r=>{if(r.err||++n===at.length)jobs.delete(i);cb(r)});W[0].postMessage({id:i,u,at,base,key,raw})};
const st={left:0,ready:false};const E0=E.filter(e=>e.q===undefined),PQ=[];for(const e of E)if(e.q!==undefined)(PQ[e.q]||(PQ[e.q]={l:[],s:0})).l.push(e);
/* a computer takes all the known houses at once; a phone only those near enough to be seen, and lets go of those left behind */
const PHN=GFXP.phone&&!REG,seen=e=>(e.h>90?2600:e.h>42?1400:e.h>24?800:560)*[.6,.85,1][GFXP.lvl];let fb=0;const roam=(x,z)=>{let b=null,bd=1e9;for(const e of E0){const d=Math.hypot(e.x-x,e.z-z)-e.r,l=seen(e);if(e.far){if(d>l*1.2+160){g.remove(e.far);e.far.geometry.dispose();e.far=null;e.fs=0}}else if(!e.fs&&d<l&&d<bd){bd=d;b=e}}if(b&&fb<2){fb++;b.fs=1;ask('m/lm/f/'+b.n+'.bin',[0],r=>{fb--;if(r.err){setTimeout(()=>{b.fs=0},6000);return}b.far=place(b,r.m);b.far.visible=!b.near;b.far.castShadow=false},'',1)}};
if(PHN)st.ready=true;else st.left=E0.length;if(!PHN)ask(REG+'lm/far.json',E0.map(e=>e.f[0]),r=>{if(r.err){st.err=r.err;return}const e=by.get(r.m.n);e.far=place(e,r.m);e.far.visible=!e.near;e.far.castShadow=KINO.on;if(!--st.left)st.ready=true},'far');
const RN=GFXP.lmd,FL=touch?2200:4200;
const HN=touch?[0,45,75][GFXP.lvl]:150,HF=touch?[300,380,480][GFXP.lvl]:720;
 
const parts=(x,z)=>{for(let i=0;i<PQ.length;i++){const p=PQ[i];if(!p||p.s)continue;let d=1e9;for(const e of p.l)d=Math.min(d,Math.hypot(e.x-x,e.z-z));if(d>HF+(touch?200:450))continue;p.s=1;ask(REG+'lm/hfar'+i+'.json',p.l.map(e=>e.f[0]),r=>{if(r.err){setTimeout(()=>{p.s=0},8000);return}const e=by.get(r.m.n);e.far=place(e,r.m);e.far.visible=!e.near;e.far.castShadow=KINO.on},'far');return}};
const update=(x,z)=>{if(PHN)roam(x,z);if(st.ready)parts(x,z);let best=null,bd=1e9;for(const e of E){const hh=e.q!==undefined,d=Math.max(0,Math.hypot(e.x-x,e.z-z)-e.r),lim=hh?HN:RN?RN+Math.min(e.h,130)*(touch?.5:1.2):0;
  if(!e.st&&d<lim&&d<bd){bd=d;best=e}else if(e.near&&d>lim+(hh?40:160)){g.remove(e.near);e.near.geometry.dispose();e.near=null;e.st=0}
  if(e.far)e.far.visible=!e.near&&(hh?d<HF:e.h>42||d<FL)}
 if(best&&busy<2&&st.ready){const e=best;e.st=1;busy++;ask(REG+'lm/near'+e.p+'.json',[0],r=>{busy--;if(r.err){e.st=-1;setTimeout(()=>{e.st=0},8000);return}e.near=place(e,r.m);e.near.castShadow=true;e.st=2;if(e.far)e.far.visible=false},e.n)}};
return{update,st,E,by,mat,group:g,idle:()=>st.ready&&!busy&&!PQ.some(p=>p&&p.s&&p.l.some(e=>!e.far))}};
