/* «Кино»: the look for a computer with a real graphics card. Everything here is counted by the card, pixel by pixel:
   three nested shadow maps with a soft edge that widens with distance, light that bounces from lit surfaces, reflections of what is on the screen,
   air, smoothing over time, exposure that adapts like an eye. Switched on by the setting «Кино»; the phone and the weaker settings never see this file's work. */
const KINO={on:false,sun:null,L:[],hs:null,hm:null,hk:{value:0},hc:null,f:0,
/* ---- before any shader is built ---- */
patch(T){KINO.on=true;KINO.hs={value:null};KINO.hm={value:new T.Matrix4()};KINO.hc={value:new T.Vector3()};const C=T.ShaderChunk;
 C.shadowmap_pars_fragment+=`
#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS == 3
float kinoN(){return fract(52.9829189*fract(dot(gl_FragCoord.xy+directionalLightShadows[0].shadowRadius*vec2(5.588,3.317),vec2(.06711056,.00583715))));}
float kinoPcf(sampler2D m,vec3 c,float half_,float tex,float j,float rmax){
 float b=0.,n=0.,s=rmax/(2.*half_);
 for(int i=0;i<6;i++){float r=sqrt((float(i)+j)/6.),a=float(i)*2.39996+j*6.2832;float d=unpackRGBAToDepth(texture2D(m,c.xy+vec2(cos(a),sin(a))*r*s));if(d<c.z){b+=d;n+=1.;}}
 if(n<.5)return 1.;
 float pen=clamp((c.z-b/n)*890.*.02,tex*1.1,rmax)/(2.*half_),o=0.;
 for(int i=0;i<12;i++){float r=sqrt((float(i)+j)/12.),a=float(i)*2.39996+j*6.2832+1.3;o+=step(c.z,unpackRGBAToDepth(texture2D(m,c.xy+vec2(cos(a),sin(a))*r*pen)));}
 return o/12.;}
float kinoShadow(){float j=kinoN();
 vec3 c=vDirectionalShadowCoord[0].xyz/vDirectionalShadowCoord[0].w;vec2 e=abs(c.xy-.5);if(max(e.x,e.y)<.485-.05*j&&c.z<1.){c.z+=directionalLightShadows[0].shadowBias;return kinoPcf(directionalShadowMap[0],c,KN0,KN0*2./2048.,j,.55);}
 c=vDirectionalShadowCoord[1].xyz/vDirectionalShadowCoord[1].w;e=abs(c.xy-.5);if(max(e.x,e.y)<.485-.05*j&&c.z<1.){c.z+=directionalLightShadows[1].shadowBias;return kinoPcf(directionalShadowMap[1],c,KN1,KN1*2./2048.,j,1.6);}
 c=vDirectionalShadowCoord[2].xyz/vDirectionalShadowCoord[2].w;e=abs(c.xy-.5);float m=max(e.x,e.y);if(m<.495&&c.z<1.){c.z+=directionalLightShadows[2].shadowBias;return mix(kinoPcf(directionalShadowMap[2],c,KN2,KN2*2./4096.,j,2.6),1.,smoothstep(.44,.495,m));}
 return 1.;}
#endif
`.replace(/KN0/g,KINO.R[0].toFixed(1)).replace(/KN1/g,KINO.R[1].toFixed(1)).replace(/KN2/g,KINO.R[2].toFixed(1));
 const once=(k,a,b)=>{if(!C[k].includes(a))throw Error('kino '+k);C[k]=C[k].replace(a,b)};
 once('lights_fragment_begin','directionalLightShadow = directionalLightShadows[ i ];','#if NUM_DIR_LIGHT_SHADOWS == 3\n#if UNROLLED_LOOP_INDEX == 0\nif(receiveShadow&&directLight.visible)directLight.color*=kinoShadow();\n#endif\n#else\ndirectionalLightShadow = directionalLightShadows[ i ];');
 C.lights_fragment_begin=C.lights_fragment_begin.replace(/(vDirectionalShadowCoord\[ i \] \) : 1\.0;)/,'$1\n#endif');
 once('shadowmask_pars_fragment','DirectionalLightShadow directionalLight;','#if NUM_DIR_LIGHT_SHADOWS == 3\nif(receiveShadow)shadow*=kinoShadow();\n#else\nDirectionalLightShadow directionalLight;');
 C.shadowmask_pars_fragment=C.shadowmask_pars_fragment.replace(/(vDirectionalShadowCoord\[ i \] \) : 1\.0;\s*\}\s*#pragma unroll_loop_end)/,'$1\n#endif');
 /* a whole quarter of small things is skipped when none of it can be seen: less work for the processor */
 const f=T.Frustum.prototype,io=f.intersectsObject;f.intersectsObject=function(o){return o.cullS?this.intersectsSphere(o.cullS):io.call(this,o)}},
/* a crown of small twigs gathered on boughs, instead of a few wide pictures of leaves */
crown(R,H0,cell,sz,n,seed,sq,k){let s=seed*37+11;const r=()=>(s=(s*16807)%2147483647)/2147483647,o=[],L=n>20?11:5,m=Math.round(n*(n>20?3.4:3)),c=sz*(k||.44);for(let i=0;i<5;i++)r();const B=[];for(let i=0;i<L;i++){const y=1-2*(i+.5)/L,a=i*2.4+seed,q=Math.sqrt(1-y*y),d=R*(.50+.16*r());B.push([Math.cos(a)*q*d,y*d*sq,Math.sin(a)*q*d,R*(.42+.16*r())])}
 for(let i=0;i<m;i++){const b=B[i%L],y=1-2*r(),a=r()*6.283,q=Math.sqrt(1-y*y),d=b[3]*(.55+.6*Math.sqrt(r())),dx=Math.cos(a)*q,dz=Math.sin(a)*q,g=c*(.75+r()*.5);o.push([b[0]+dx*d,H0+b[1]+y*d*(.6+.4*sq),b[2]+dz*d,g,g,Math.atan2(dx+b[0]*.4,dz+b[2]*.4)+(r()-.5)*1.5,(r()-.5)*1.5-y*.6,cell,.92+r()*.16,b[0]*.22,H0+b[1]*.22,b[2]*.22,r()*6.283,R])}return o},
spire(h=1,f=1){let s=77;const r=()=>(s=(s*16807)%2147483647)/2147483647,o=[],n=110,e=h*(.35+.65*f);for(let i=0;i<n;i++){const t=Math.pow((i+.5)/n,1.15),w=(.150*(t<.12?.55+t*3.7:1)*Math.pow(1-t,.62)+.012)*h*f,a=i*2.4;o.push([Math.cos(a)*w,(.03+t*.95)*h,Math.sin(a)*w,(.15*(1-.5*t)+.03)*e,(.21*(1-.4*t))*e*1.1,a*-1+1.57+(r()-.5)*.9,-.25+(r()-.5)*.5,2,.85+r()*.3,0,(t*.95-.02)*h,0,(r()-.5)*.6,.2*h*f])}return o},
/* a fir: boughs in rings that grow shorter to the top and hang a little */
fir(){let s=31;const r=()=>(s=(s*16807)%2147483647)/2147483647,o=[],R=15;for(let i=0;i<R;i++){const t=i/(R-1),y=1.0+t*6.1,L=1.85*Math.pow(1-t,.8)+.22,n=Math.max(4,Math.round(11*(1-t*.55)));for(let k=0;k<n;k++){const a=k/n*6.283+i*1.3+(r()-.5)*.3,w=.85*(1-t*.45)+.15;for(const e of [0,1]){const d=L*.56,g=Math.max(.45,L*1.12);o.push([Math.cos(a)*d,y-d*.38+(r()-.5)*.2,Math.sin(a)*d,(e?.5:.82)*(1-t*.4),g,-a+1.57+(r()-.5)*.25,-1.02+(r()-.5)*.3+e*.28,2,.8+r()*.26,0,y-.6,0,(r()-.5)*.25,L])}}}return o},
/* a ball around everything one batch of small things covers, so that the batch can be skipped when it is out of sight */
sph(T,o){if(!o.isInstancedMesh||o.cullS||!o.count)return;const a=o.instanceMatrix.array;let x0=1e9,y0=1e9,z0=1e9,x1=-1e9,y1=-1e9,z1=-1e9,k=0;for(let i=0;i<o.count;i++){const j=i*16,s=Math.hypot(a[j],a[j+1],a[j+2]);if(!s)continue;k=Math.max(k,s,Math.hypot(a[j+4],a[j+5],a[j+6]),Math.hypot(a[j+8],a[j+9],a[j+10]));x0=Math.min(x0,a[j+12]);x1=Math.max(x1,a[j+12]);y0=Math.min(y0,a[j+13]);y1=Math.max(y1,a[j+13]);z0=Math.min(z0,a[j+14]);z1=Math.max(z1,a[j+14])}
 if(x1<x0)return;const g=o.geometry;if(!g.boundingSphere)g.computeBoundingSphere();const b=g.boundingSphere;o.updateWorldMatrix(true,false);o.cullS=new T.Sphere(new T.Vector3((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),Math.hypot(x1-x0,y1-y0,z1-z0)/2+(b.center.length()+b.radius)*k+16).applyMatrix4(o.matrixWorld);o.frustumCulled=true},
/* lacquer and glass of the player's own cars: sky and street lie on them */
lacquer(m,useSky,SKYF){if(m.kinoL)return;m.kinoL=1;const b=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{b&&b.call(m,s,r);useSky(s);s.vertexShader='varying vec3 vKw;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\n vKw=(modelMatrix*vec4(transformed,1.)).xyz;');
 s.fragmentShader='varying vec3 vKw;\n'+SKYF+s.fragmentShader.replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );',`{vec3 V=normalize(cameraPosition-vKw),N=normalize((vec4(normal,0.)*viewMatrix).xyz);if(dot(N,V)<0.)N=-N;vec3 R=reflect(-V,N);float f=.045+.955*pow(1.-max(dot(N,V),0.),5.);vec3 rc=mix(uHor*vec3(.30,.29,.28),skyAt(R),smoothstep(-.06,.05,R.y));vec4 q=ssr(vKw+N*.06,R,45.);rc=mix(rc,q.rgb,q.a);outgoingLight+=rc*f*smoothstep(.75,.2,roughnessFactor);}
 gl_FragColor = vec4( outgoingLight, diffuseColor.a );`)};m.customProgramCacheKey=()=>'kl'+(b?b.toString().length:0);m.envMapIntensity=.4;m.needsUpdate=true},
/* half the side of each shadow map, metres */R:[26,120,620],
/* reflections of what the last frame showed. Added to every material that knows the sky */
SSR:`uniform sampler2D uHs;uniform mat4 uHm;uniform float uHk;uniform vec3 uHc;
vec4 ssr(vec3 p,vec3 d,float mx){if(uHk<.5)return vec4(0.);float j=fract(52.9829189*fract(dot(gl_FragCoord.xy+uHk*vec2(5.588,3.317),vec2(.06711056,.00583715)))),t0=.0;bool was=false;
 for(int i=0;i<30;i++){float t=.25+mx*pow((float(i)+j)/30.,2.1);vec3 q=p+d*t;vec4 c=uHm*vec4(q,1.);if(c.w<.2)break;vec2 u=c.xy/c.w*.5+.5;if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)break;
  float D=texture2DLodEXT(uHs,u,0.).a,l=length(q-uHc);bool bh=l>D+.03;
  /* the ray went behind something: find the exact place, and take it only if it really touches the thing there */
  if(bh&&!was){float a=t0,b=t,g=0.;for(int k=0;k<6;k++){float m=(a+b)*.5;vec3 z=p+d*m;vec4 h=uHm*vec4(z,1.);vec2 w=h.xy/h.w*.5+.5;float e=length(z-uHc)-texture2DLodEXT(uHs,w,0.).a;if(e>.02){b=m;u=w;g=e;}else a=m;}
   if(g<.12+(b-a)*2.+l*.006&&g>0.){vec2 e=min(u,1.-u);return vec4(min(texture2DLodEXT(uHs,u,0.).rgb,vec3(12.)),smoothstep(0.,.10,min(e.x,e.y))*(1.-smoothstep(.75,1.,t/mx)));}}
  was=bh;t0=t;}
 return vec4(0.);}
`,
uni(u){u.uHs=KINO.hs;u.uHm=KINO.hm;u.uHk=KINO.hk;u.uHc=KINO.hc},
/* ---- three suns that shine as one: only the first gives light, the others lend their shadow maps ---- */
suns(T,S,sun){KINO.sun=sun;KINO.L=[sun];const setup=(l,i)=>{const h=KINO.R[i],c=l.shadow.camera;l.castShadow=true;c.left=c.bottom=-h;c.right=c.top=h;c.near=10;c.far=900;l.shadow.mapSize.set(i===2?4096:2048,i===2?4096:2048);l.shadow.bias=[-.00012,-.00028,-.0011][i];l.shadow.normalBias=[.035,.10,.45][i];l.shadow.autoUpdate=false;l.shadow.needsUpdate=true;c.updateProjectionMatrix()};
 setup(sun,0);for(const i of [1,2]){const l=new T.DirectionalLight(0x000000,1);S.add(l);S.add(l.target);setup(l,i);KINO.L.push(l)}
 KINO.q=new T.Quaternion();KINO.a=new T.Vector3();KINO.b=new T.Vector3();KINO.m=new T.Matrix4();KINO.last=KINO.L.map(()=>({x:1e9,z:1e9,s:new T.Vector3(),t:0}));
 const own=(o,k)=>{let v=o.intensity;Object.defineProperty(o,'intensity',{get:()=>v*k(),set:x=>{v=x}})};KINO.own=own},
/* each map follows the player in whole steps of its own grid, so that edges do not crawl. The far one is drawn anew only now and then */
shadows(x,y,z,h,v,dir){const f=KINO.f,a=KINO.a,b=KINO.b;KINO.L.forEach((l,i)=>{const r=KINO.R[i],q=KINO.last[i],k=[v?.55:.45,.42,.12][i]*r,cx=x+Math.cos(h)*k,cz=z-Math.sin(h)*k,moved=Math.hypot(cx-q.x,cz-q.z),turn=q.s.distanceToSquared(dir);
  if(i===1&&f%2&&moved<20||i===2&&moved<60&&turn<1e-5&&f-q.t<900)return;q.x=cx;q.z=cz;q.t=f;q.s.copy(dir);
  /* the grid of the map, seen from the sun */const px=2*r/l.shadow.mapSize.x;KINO.m.lookAt(dir,b.set(0,0,0),a.set(0,1,0));KINO.q.setFromRotationMatrix(KINO.m);a.set(cx,y,cz).applyQuaternion(KINO.q.clone().invert());a.x=Math.round(a.x/px)*px;a.y=Math.round(a.y/px)*px;a.applyQuaternion(KINO.q);
  l.target.position.copy(a);l.position.copy(a).addScaledVector(dir,430);l.target.updateMatrixWorld();l.updateMatrixWorld();l.shadow.needsUpdate=true});KINO.sun.shadow.radius=f%16+1},
/* ---- the passes ---- */
post(C){const {T,R,cam,sky,mk,pass,blank,rt0}=C;let W=0,H=0,small=null,gi=null,gb=null,comp=null,ha=null,hb=null,mb=null,ea=null,eb=null,first=2;const PJ=new T.Matrix4(),PI=new T.Matrix4(),VP=new T.Matrix4(),me=new T.Vector3(),md=new T.Vector3(),mp=new T.Vector3(1e9,0,0),cp=new T.Vector3();
 const N1='fract(52.9829189*fract(dot(gl_FragCoord.xy+fr*vec2(5.588,3.317),vec2(.06711056,.00583715))))';
 const box=mk({t:{value:null},p:{value:new T.Vector2()}},`uniform sampler2D t;uniform vec2 p;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++)c+=min(texture2D(t,v+p*vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.)).rgb,vec3(8.));gl_FragColor=vec4(c*.25,1.);}`);
 /* light from the neighbours: a red wall reddens the pavement under it */
 const bounce=mk({d:{value:null},s:{value:null},iP:{value:new T.Matrix4()},P:{value:new T.Matrix4()},p:{value:new T.Vector2()},fr:{value:0}},`uniform sampler2D d,s;uniform mat4 iP,P;uniform vec2 p;uniform float fr;
vec3 at(vec2 u){vec4 e=iP*vec4(u*2.-1.,texture2D(d,u).x*2.-1.,1.);return e.xyz/e.w;}
void main(){vec3 c=at(v);float D=-c.z;if(D>220.){gl_FragColor=vec4(0.,0.,0.,900.);return;}
 vec3 l=at(v-vec2(p.x,0.)),r=at(v+vec2(p.x,0.)),b=at(v-vec2(0.,p.y)),t=at(v+vec2(0.,p.y));vec3 dx=abs(l.z-c.z)<abs(r.z-c.z)?c-l:r-c,dy=abs(b.z-c.z)<abs(t.z-c.z)?c-b:t-c;vec3 n=normalize(cross(dx,dy));
 float j=${N1};vec3 o=vec3(0.);vec2 asp=vec2(P[0][0],P[1][1])*.5/D;float Rm=2.6+D*.06;
 for(int i=0;i<14;i++){float k=(float(i)+j)/14.,a=j*6.283+float(i)*2.39996;vec2 u=v+vec2(cos(a),sin(a))*max(Rm*k*k*asp+asp*.12,p*1.5);if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)continue;vec3 q=at(u)-c;float l2=dot(q,q)+.02,nl=max(dot(q,n)/sqrt(l2)-.03,0.);o+=texture2D(s,u).rgb*nl*k*Rm*Rm/(l2+Rm*Rm*.12);}
 gl_FragColor=vec4(o/14.*1.25,min(D,900.));}`);
 const mixP=mk({t:{value:null},d:{value:null},ao:{value:blank},g:{value:blank},a:{value:blank},iV:{value:new T.Matrix4()},iP:{value:new T.Matrix4()},cp:{value:cp},ka:{value:0},kg:{value:1},kh:{value:1},uSun:sky.uSun,uHor:sky.uHor,uZen:sky.uZen,uSunC:sky.uSunC,uNight:sky.uNight},`uniform sampler2D t,d,ao,g,a;uniform mat4 iV,iP;uniform vec3 cp,uSun,uHor,uZen,uSunC;uniform float ka,kg,kh,uNight;
void main(){vec3 c=texture2D(t,v).rgb;float z=texture2D(d,v).x;vec4 e=iP*vec4(v*2.-1.,z*2.-1.,1.);vec3 w=(iV*vec4(e.xyz/e.w,1.)).xyz,r=w-cp;float D=length(r);r/=D;bool sk=z>=.99999;
 if(!sk){float q=dot(c,vec3(.333)),o=mix(1.,texture2D(ao,v).r,1.-.4*smoothstep(.6,1.8,q));float mx=max(c.r,max(c.g,c.b));vec3 al=c/(mx+.12);
  c*=mix(vec3(o),vec3(1.),.16*(1.-o)*c/(mx+.01));c+=al*al*texture2D(g,v).rgb*kg;
  /* the air: blue leaves the light first, the sun warms the haze around itself */
  float hh=exp(-max(w.y-8.,0.)/420.);vec3 T=exp(-D*kh*hh*vec3(1.05,1.35,2.0)*.00015);float s=max(dot(r,uSun),0.);vec3 in_=mix(uHor,uZen,.18)*.92+uSunC*(pow(s,5.)*.30+pow(s,40.)*.45)*(1.-uNight);c=c*T+in_*(1.-T);}
 c+=texture2D(a,v).rgb*ka;gl_FragColor=vec4(max(c,0.),sk?30000.:D);}`);
 /* many slightly shifted frames make one smooth picture */
 const taa=mk({t:{value:null},h:{value:null},iV:{value:new T.Matrix4()},iP:{value:new T.Matrix4()},M:{value:new T.Matrix4()},cp:{value:cp},me:{value:me},md:{value:md},s:{value:new T.Vector2()},jt:{value:new T.Vector2()},k:{value:.1}},`uniform sampler2D t,h;uniform mat4 iV,iP,M;uniform vec3 cp,me,md;uniform vec2 s,jt;uniform float k;
vec3 Y(vec3 c){c/=1.+max(c.r,max(c.g,c.b));return vec3(dot(c,vec3(.25,.5,.25)),dot(c,vec3(.5,0.,-.5)),dot(c,vec3(-.25,.5,-.25)));}
vec3 Z(vec3 y){vec3 c=vec3(y.x+y.y-y.z,y.x+y.z,y.x-y.y-y.z);return max(c,0.)/max(1.-max(c.r,max(c.g,c.b)),.004);}
vec4 cr(vec2 u){vec2 p=u/s,q=floor(p-.5)+.5,f=p-q,a=f*(-.5+f*(1.-.5*f)),b=1.+f*f*(-2.5+1.5*f),c=f*(.5+f*(2.-1.5*f)),d=f*f*(-.5+.5*f),m=b+c;vec2 x=(q+c/m)*s,x0=(q-1.)*s,x3=(q+2.)*s;
 vec4 o=vec4(texture2D(h,vec2(x.x,x0.y)).rgb,1.)*m.x*a.y+vec4(texture2D(h,vec2(x0.x,x.y)).rgb,1.)*a.x*m.y+vec4(texture2D(h,x).rgb,1.)*m.x*m.y+vec4(texture2D(h,vec2(x3.x,x.y)).rgb,1.)*d.x*m.y+vec4(texture2D(h,vec2(x.x,x3.y)).rgb,1.)*m.x*d.y;return vec4(max(o.rgb/o.a,0.),1.);}
void main(){vec4 c0=texture2D(t,v);vec3 c=Y(c0.rgb),m1=c,m2=c*c;float D=c0.a;vec2 du=vec2(0.);
 for(int i=0;i<8;i++){vec2 o=i<4?vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.):vec2(i==4?-1.:i==5?1.:0.,i==6?-1.:i==7?1.:0.);vec4 q=texture2D(t,v+o*s);vec3 y=Y(q.rgb);m1+=y;m2+=y*y;if(q.a<D){D=q.a;du=o*s;}}
 m1/=9.;vec3 sg=sqrt(max(m2/9.-m1*m1,0.))*1.15+.0015;
 vec4 e=iP*vec4((v+du)*2.-1.,.5,1.);vec3 r=normalize((iV*vec4(e.xyz/e.w,0.)).xyz),w=cp+r*D;vec3 a=abs(w-me);if(max(a.x,a.z)<3.1&&a.y<2.4)w-=md;
 vec4 p=M*vec4(w,1.);vec2 u=p.xy/p.w*.5+.5-du;if(p.w<=0.||u.x<0.||u.y<0.||u.x>1.||u.y>1.||k>.99){gl_FragColor=c0;return;}
 vec3 y=Y(cr(u).rgb),dl=y-m1;vec3 n=abs(dl)/sg;float mm=max(n.x,max(n.y,n.z));if(mm>1.)y=m1+dl/mm;
 float px=length((u-v)/s),b=clamp(k+.0035*px,0.,.35);gl_FragColor=vec4(Z(mix(y,c,b)),c0.a);}`);
 const eye=mk({t:{value:null},o:{value:null},k:{value:1}},`uniform sampler2D t,o;uniform float k;void main(){float s=0.,w=0.;for(int i=0;i<12;i++)for(int j=0;j<8;j++){vec2 u=(vec2(float(i),float(j))+.5)/vec2(12.,8.);float g=1.-.6*length(u-vec2(.5,.45));s+=log(max(dot(texture2D(t,u).rgb,vec3(.2126,.7152,.0722)),.002))*g;w+=g;}gl_FragColor=vec4(vec3(mix(texture2D(o,vec2(.5)).r,exp(s/w),k)),1.);}`);
 const smear=mk({t:{value:null},iV:{value:new T.Matrix4()},iP:{value:new T.Matrix4()},M:{value:new T.Matrix4()},cp:{value:cp},me:{value:me},k:{value:.4},fr:{value:0}},`uniform sampler2D t;uniform mat4 iV,iP,M;uniform vec3 cp,me;uniform float k,fr;void main(){vec4 c=texture2D(t,v);vec4 e=iP*vec4(v*2.-1.,.5,1.);vec3 w=cp+normalize((iV*vec4(e.xyz/e.w,0.)).xyz)*c.a,a=abs(w-me);if(max(a.x,a.z)<3.3&&a.y<2.6){gl_FragColor=c;return;}
 vec4 p=M*vec4(w,1.);vec2 d=(v-(p.xy/p.w*.5+.5))*k;float l=length(d);if(l<.0012||p.w<=0.){gl_FragColor=c;return;}d*=min(1.,.03/l);float j=${N1}-.5,n=1.;vec3 o=c.rgb;for(int i=-4;i<4;i++){vec4 q=texture2D(t,clamp(v+d*(float(i)+.5+j)/8.,.001,.999));float g=step(3.5,q.a);o+=q.rgb*g;n+=g;}gl_FragColor=vec4(o/n,c.a);}`);
 const all=()=>[small,gi,gb,comp,ha,hb,mb,ea,eb];
 return{size(w,h){all().forEach(x=>x&&x.dispose());W=w;H=h;small=rt0(w/4,h/4);gi=rt0(w/2,h/2);gb=rt0(w/2,h/2);comp=rt0(w,h);ha=rt0(w,h);hb=rt0(w,h);mb=rt0(w,h);const q={minFilter:T.NearestFilter,magFilter:T.NearestFilter};ea=rt0(2,2,q);eb=rt0(2,2,q);first=2;KINO.hk.value=0},
 free(){all().forEach(x=>x&&x.dispose());small=gi=gb=comp=ha=hb=mb=ea=eb=null;KINO.hk.value=0;KINO.hs.value=blank},
 /* a shift of less than a pixel, another one each frame */
 before(){const f=++KINO.f,h=(i,b)=>{let r=0,k=1/b;while(i>0){r+=(i%b)*k;i=Math.floor(i/b);k/=b}return r},i=f%8+1;PJ.copy(cam.projectionMatrix);const e=cam.projectionMatrix.elements;e[8]+=(h(i,2)-.5)*2/W;e[9]+=(h(i,3)-.5)*2/H;cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert()},
 after(){cam.projectionMatrix.copy(PJ);cam.projectionMatrixInverse.copy(PI.copy(PJ).invert())},
 run(rt,o){const f=KINO.f,V=cam.matrixWorld,inv=PI.copy(cam.projectionMatrix).invert();cp.setFromMatrixPosition(V);const q=C.me();md.set(q.x,q.y,q.z).sub(mp);mp.set(q.x,q.y,q.z);me.copy(mp);if(md.lengthSq()>25)md.set(0,0,0);
  box.uniforms.t.value=rt.texture;box.uniforms.p.value.set(1/W,1/H);pass(box,small);
  {const u=bounce.uniforms;u.d.value=rt.depthTexture;u.s.value=small.texture;u.iP.value.copy(inv);u.P.value.copy(cam.projectionMatrix);u.p.value.set(1/gi.width,1/gi.height);u.fr.value=f%16;pass(bounce,gi);const b=C.vblur;b.uniforms.t.value=gi.texture;b.uniforms.p.value.set(1/gi.width,0);pass(b,gb);b.uniforms.t.value=gb.texture;b.uniforms.p.value.set(0,1/gi.height);pass(b,gi)}
  {const u=mixP.uniforms;u.t.value=rt.texture;u.d.value=rt.depthTexture;u.ao.value=o.ao||blank;u.g.value=gi.texture;u.a.value=o.vol||blank;u.ka.value=o.vol?1:0;u.iV.value.copy(V);u.iP.value.copy(inv);u.kg.value=o.kg;u.kh.value=o.kh;pass(mixP,comp)}
  /* past matrices are of the frame before; then this one becomes the past */
  {const u=taa.uniforms;u.t.value=comp.texture;u.h.value=ha.texture;u.iV.value.copy(V);u.iP.value.copy(PJ).invert();u.M.value.copy(VP);u.s.value.set(1/W,1/H);u.k.value=first>0?1:.09;pass(taa,hb)}
  let out=hb;const mv=cp.distanceTo(KINO.hc.value);if(!first&&mv>.02&&mv<6){const u=smear.uniforms;u.t.value=hb.texture;u.iV.value.copy(V);u.iP.value.copy(PJ).invert();u.M.value.copy(VP);u.k.value=o.mb;u.fr.value=f%16;pass(smear,mb);out=mb}
  {const u=eye.uniforms;u.t.value=small.texture;u.o.value=ea.texture;u.k.value=first>0?1:.035;pass(eye,eb);const x=ea;ea=eb;eb=x}
  VP.copy(PJ).multiply(cam.matrixWorldInverse);const x=ha;ha=hb;hb=x;KINO.hs.value=ha.texture;KINO.hm.value.copy(VP);KINO.hc.value.copy(cp);if(first>0)first--;KINO.hk.value=first>0?0:f%16+1;return{tex:out,eye:ea.texture}},
 cut(){first=2;KINO.hk.value=0}}}};
