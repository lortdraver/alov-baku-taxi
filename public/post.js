 
const buildPost=C=>{
const {T,R,S,cam,sun,sky,touch,city,where,wet,inside,heads,lite}=C;
const Q={2:{rf:.5,every:1,vol:.5,n:22,bl:6,la:10,far:520,an:14,os:.6},1:{rf:.36,every:touch?2:1,vol:.34,n:touch?9:14,bl:5,la:touch?5:8,far:touch?240:420,an:touch?7:10,os:touch?.4:.5}};
let lt=0,lv=0,q=Q[1],rt=null,rf=null,va=null,vb=null,oa=null,ob=null,mips=[],hdr=true,cut=0,fr=0,night=0;
const qs=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qm=new T.Mesh(new T.PlaneGeometry(2,2));qm.frustumCulled=false;qs.add(qm);
const VS='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',mk=(u,f,o)=>new T.ShaderMaterial(Object.assign({uniforms:u,vertexShader:VS,fragmentShader:'varying vec2 v;\n'+f,depthTest:false,depthWrite:false,toneMapped:false},o||{}));
const pass=(m,to)=>{qm.material=m;R.setRenderTarget(to);R.render(qs,qc)};
const blank=new T.DataTexture(new Uint8Array([0,0,0,255]),1,1,T.RGBAFormat);blank.needsUpdate=true;
 
const down=mk({t:{value:null},p:{value:new T.Vector2()},th:{value:1},f:{value:0}},`uniform sampler2D t;uniform vec2 p;uniform float th,f;
vec3 g(vec2 o){vec3 c=min(texture2D(t,v+o*p).rgb,vec3(24.));if(f>.5){float l=max(c.r,max(c.g,c.b)),k=clamp(l-th+.35,0.,.7);k=k*k/1.4;c*=max(k,l-th)/max(l,1e-4);c/=1.+max(c.r,max(c.g,c.b))*.25;}return c;}
void main(){vec3 c=g(vec2(0.))*.25+(g(vec2(-1.,-1.))+g(vec2(1.,-1.))+g(vec2(-1.,1.))+g(vec2(1.,1.)))*.125+(g(vec2(-2.,0.))+g(vec2(2.,0.))+g(vec2(0.,-2.))+g(vec2(0.,2.)))*.0625;gl_FragColor=vec4(c,1.);}`),
up=mk({t:{value:null},p:{value:new T.Vector2()},k:{value:1}},`uniform sampler2D t;uniform vec2 p;uniform float k;void main(){vec3 c=texture2D(t,v).rgb*.25;for(int i=0;i<4;i++){vec2 o=vec2(i<2?1.:-1.,(i==0||i==2)?1.:-1.);c+=texture2D(t,v+o*p).rgb*.125;c+=texture2D(t,v+(i<2?vec2(i==0?1.4:-1.4,0.):vec2(0.,i==2?1.4:-1.4))*p).rgb*.0625;}gl_FragColor=vec4(c*k,1.);}`,{blending:T.AdditiveBlending,transparent:true,blendSrc:T.OneFactor,blendDst:T.OneFactor});up.blending=T.CustomBlending;up.blendEquation=T.AddEquation;up.blendSrc=T.OneFactor;up.blendDst=T.OneFactor;
 
const LMAX=10,vol=mk({d:{value:null},sm:{value:blank},sM:{value:new T.Matrix4()},iP:{value:new T.Matrix4()},iV:{value:new T.Matrix4()},cp:{value:new T.Vector3()},sd:{value:new T.Vector3()},sc:{value:new T.Color()},k:{value:0},hz:{value:0},y0:{value:0},L:{value:Array.from({length:LMAX},()=>new T.Vector4())},lc:{value:new T.Color(1,.7,.38)},hp:{value:new T.Vector3()},hd:{value:new T.Vector3(1,0,0)},hk:{value:0},uNz:sky.uNz,uTime:sky.uTime},`#include <packing>
uniform sampler2D d,sm,uNz;uniform mat4 sM,iP,iV;uniform vec3 cp,sd,sc,lc,hp,hd;uniform float k,hz,y0,hk,uTime;uniform vec4 L[${LMAX}];
void main(){float z=texture2D(d,v).x;vec4 e=iP*vec4(v*2.-1.,z*2.-1.,1.);e/=e.w;vec3 w=(iV*e).xyz,r=w-cp;float D=length(r);r/=D;vec3 a=vec3(0.);float D0=D;
 if(k>0.||hk>0.){float T1=min(D,RANGE),st=T1/float(NS),j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));float c=dot(r,sd),g=.62,ph=(1.-g*g)/pow(1.+g*g-2.*g*c,1.5)*.08+.05,s=0.,h=0.;
  for(int i=0;i<NS;i++){float t=(float(i)+j)*st;vec3 p=cp+r*t;float dn=exp(-max(p.y-y0,0.)*.05)*(.55+.9*texture2D(uNz,p.xz/61.+vec2(p.y*.013+uTime*.004,uTime*.003)).r);
   if(k>0.){vec4 q=sM*vec4(p,1.);vec2 b=abs(q.xy-.5);float ed=1.-smoothstep(.4,.5,max(b.x,b.y));if(ed>0.&&q.z<1.)s+=dn*ed*step(q.z-.0012,unpackRGBAToDepth(texture2D(sm,q.xy)));}
   if(hk>0.){vec3 o=p-hp;float l=length(o),m=dot(o/l,hd);h+=dn*smoothstep(.88,.985,m)/(1.+l*l*.02)*(1.-smoothstep(30.,46.,l));}}
  a+=sc*s*st*ph*k+vec3(1.,.9,.72)*h*st*hk;}
 for(int i=0;i<${LMAX};i++){if(L[i].w<=0.)continue;vec3 o=cp-L[i].xyz;float b=dot(r,o),c2=dot(o,o),s=1./sqrt(max(c2-b*b,.09)),l=s*(atan((D0+b)*s)-atan(b*s));a+=lc*l*L[i].w*hz;}
 gl_FragColor=vec4(a,min(D,900.));}`),
vblur=mk({t:{value:null},p:{value:new T.Vector2()}},`uniform sampler2D t;uniform vec2 p;void main(){vec4 c=texture2D(t,v);vec3 s=c.rgb*.24;float w=.24;for(int i=-4;i<=4;i++){if(i==0)continue;vec4 q=texture2D(t,v+p*float(i));float k=exp(-float(i*i)/9.)*.24*exp(-abs(q.a-c.a)/(.6+c.a*.06));s+=q.rgb*k;w+=k;}gl_FragColor=vec4(s/w,c.a);}`);
 
const occ=mk({d:{value:null},iP:{value:new T.Matrix4()},P:{value:new T.Matrix4()},p:{value:new T.Vector2()},fr:{value:0}},`uniform sampler2D d;uniform mat4 iP,P;uniform vec2 p;uniform float fr;
vec3 at(vec2 u){vec4 e=iP*vec4(u*2.-1.,texture2D(d,u).x*2.-1.,1.);return e.xyz/e.w;}
void main(){vec3 c=at(v);float D=-c.z;if(D>260.){gl_FragColor=vec4(1.,1.,1.,900.);return;}
 vec3 l=at(v-vec2(p.x,0.)),r=at(v+vec2(p.x,0.)),b=at(v-vec2(0.,p.y)),t=at(v+vec2(0.,p.y));vec3 dx=abs(l.z-c.z)<abs(r.z-c.z)?c-l:r-c,dy=abs(b.z-c.z)<abs(t.z-c.z)?c-b:t-c;vec3 n=normalize(cross(dx,dy));
 float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.283,s=0.,w=0.;vec2 asp=vec2(P[0][0],P[1][1])*.5/D;
 for(int i=0;i<AN;i++){float k=(float(i)+.5)/float(AN),R=mix(.12,1.7+D*.012,k*k),a=j+float(i)*2.39996;vec2 o=vec2(cos(a),sin(a))*max(R*asp,p*1.5*(1.+float(i)*.5));vec3 q=at(v+o)-c;float l2=dot(q,q),h=max(0.,dot(q,n)/sqrt(l2+1e-5)-.09-.0006*D),f=1./(1.+l2/(R*R*1.6));s+=h*f;w+=1.;}
 float ao=clamp(1.-s/w*2.1,0.,1.);gl_FragColor=vec4(vec3(mix(ao*ao*.35+ao*.65,1.,smoothstep(150.,250.,D))),min(D,900.));}`);
 
const fin=mk({t:{value:null},b:{value:blank},a:{value:blank},ao:{value:blank},ok:{value:0},px:{value:new T.Vector2()},bk:{value:.1},ak:{value:0},ex:{value:1},sh:{value:new T.Color()},hi:{value:new T.Color()},sat:{value:1},con:{value:.2},vg:{value:.4},gr:{value:.02},tm:{value:0}},`uniform sampler2D t,b,a,ao;uniform float ok;uniform vec2 px;uniform vec3 sh,hi;uniform float bk,ak,ex,sat,con,vg,gr,tm;
vec3 fit(vec3 v){vec3 p=v*(v+.0245786)-.000090537,q=v*(.983729*v+.432951)+.238081;return p/q;}
vec3 aces(vec3 c){const mat3 I=mat3(vec3(.59719,.076,.0284),vec3(.35458,.90834,.13383),vec3(.04823,.01566,.83777)),O=mat3(vec3(1.60475,-.10208,-.00327),vec3(-.53108,1.10813,-.07276),vec3(-.07367,-.00605,1.07602));return clamp(O*fit(I*c),0.,1.);}
void main(){vec2 p=v-.5;float r2=dot(p,p);vec2 ca=p*r2*.0035;vec3 c=vec3(texture2D(t,v-ca).r,texture2D(t,v).g,texture2D(t,v+ca).b);
 vec3 n=texture2D(t,v+vec2(px.x,0.)).rgb+texture2D(t,v-vec2(px.x,0.)).rgb+texture2D(t,v+vec2(0.,px.y)).rgb+texture2D(t,v-vec2(0.,px.y)).rgb;c=max(c+clamp(c-n*.25,-.06,.06)*.35,0.);
 if(ok>0.){float o=texture2D(ao,v).r,q=dot(c,vec3(.333));o=mix(1.,o,ok*(1.-.45*smoothstep(.5,1.6,q)));c*=mix(vec3(o),vec3(1.),vec3(.10,.05,.0)*(1.-o));}
 c+=texture2D(a,v).rgb*ak;c=mix(c,c+texture2D(b,v).rgb,bk);c=aces(c*ex/.6);
 c=mix(c*12.92,1.055*pow(max(c,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,c));
 float l=dot(c,vec3(.2126,.7152,.0722));float mx=max(c.r,max(c.g,c.b)),mn=min(c.r,min(c.g,c.b));c=mix(vec3(l),c,1.+(sat-1.)*(1.-.6*(mx-mn)));
 c+=sh*(1.-smoothstep(0.,.55,l))+hi*smoothstep(.35,1.,l);c=mix(c,c*c*(3.-2.*c),con);c*=1.-r2*vg;
 float g=fract(sin(dot(gl_FragCoord.xy+tm,vec2(12.9898,78.233)))*43758.5453)-.5;c+=g*(gr*(1.-l*.7)+1./255.);gl_FragColor=vec4(clamp(c,0.,1.),1.);}`);
const GRADE=[{ex:.9,th:1.2,b:.42,sh:[.004,.006,.014],hi:[.012,.006,-.012],s:.9,c:.2,v:.36,k:.075,hz:0},{ex:1.32,th:.7,b:.9,sh:[-.004,.002,.024],hi:[.02,.008,-.012],s:.98,c:.18,v:.5,k:.08,hz:.0105},{ex:.98,th:.95,b:.72,sh:[.006,-.002,.018],hi:[.03,.008,-.026],s:.94,c:.18,v:.42,k:.2,hz:.003},{ex:1.4,th:.68,b:.95,sh:[-.008,.002,.02],hi:[.006,.006,.002],s:.96,c:.2,v:.55,k:.1,hz:.019}];
let G=GRADE[0];const time=i=>{G=GRADE[i]||GRADE[0];const u=fin.uniforms;u.ex.value=G.ex;u.sh.value.setRGB(...G.sh);u.hi.value.setRGB(...G.hi);u.sat.value=G.s;u.con.value=G.c;u.vg.value=G.v;night=i==1||i==3?1:0;lt=0};
const GB={sh:[0,0,0],hi:[0,0,0]},blend=(a,b,t,r,nt)=>{const A=GRADE[a],B=GRADE[b],W=GRADE[3],m=(x,y,z)=>{const v=x+(y-x)*t;return v+(z-v)*r*(nt?.9:.35)};for(const k of ['ex','th','b','s','c','v','k','hz'])GB[k]=m(A[k],B[k],W[k]);if(!nt&&r)GB.ex=A.ex+(B.ex-A.ex)*t+r*.22;for(let i=0;i<3;i++){GB.sh[i]=m(A.sh[i],B.sh[i],W.sh[i]);GB.hi[i]=m(A.hi[i],B.hi[i],W.hi[i])}G=GB;const u=fin.uniforms;u.ex.value=G.ex;u.sh.value.setRGB(...G.sh);u.hi.value.setRGB(...G.hi);u.sat.value=G.s;u.con.value=G.c;u.vg.value=G.v;const n=nt?1:0;if(n!==night){night=n;lt=0}};
 
const mc=new T.PerspectiveCamera(),mp=new T.Plane(),nv=new T.Vector3(0,1,0),v1=new T.Vector3(),v2=new T.Vector3(),v3=new T.Vector3(),rm=new T.Matrix4(),cl=new T.Vector4(),oq=new T.Vector4();
const mirror=(y,n,P)=>{cam.updateMatrixWorld();v1.setFromMatrixPosition(cam.matrixWorld);const hq=v3.copy(v1).sub(P).dot(n);if(hq<.05)return false;rm.extractRotation(cam.matrixWorld);mc.position.copy(v1).addScaledVector(n,-2*hq);v2.set(0,0,-1).applyMatrix4(rm).reflect(n).add(mc.position);mc.up.set(0,1,0).applyMatrix4(rm).reflect(n);mc.lookAt(v2);mc.near=cam.near;mc.far=cam.far;mc.updateMatrixWorld();mc.matrixWorldInverse.copy(mc.matrixWorld).invert();mc.projectionMatrix.copy(cam.projectionMatrix);sky.uRfP.value.set(n.x,n.y,n.z,-n.dot(P));
 const M=sky.uRfM.value;M.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1);M.multiply(mc.projectionMatrix).multiply(mc.matrixWorldInverse);
 mp.setFromNormalAndCoplanarPoint(n,v3.copy(P).addScaledVector(n,-.04)).applyMatrix4(mc.matrixWorldInverse);cl.set(mp.normal.x,mp.normal.y,mp.normal.z,mp.constant);const p=mc.projectionMatrix,e=p.elements;oq.set((Math.sign(cl.x)+e[8])/e[0],(Math.sign(cl.y)+e[9])/e[5],-1,(1+e[10])/e[14]);cl.multiplyScalar(2/cl.dot(oq));e[2]=cl.x;e[6]=cl.y;e[10]=cl.z+1;e[14]=cl.w;mc.projectionMatrixInverse.copy(p).invert();
 const hid=[],hide=o=>{if(o&&o.visible){o.visible=false;hid.push(o)}};for(const o of C.hide())hide(o);for(const c of city.chunks.values())if(Math.hypot(c.x-v1.x,c.z-v1.z)>q.far)hide(c.G);
 sky.uRfY.value.y=0;sky.uRf.value=blank;const au=R.shadowMap.autoUpdate;R.shadowMap.autoUpdate=false;R.setRenderTarget(rf);R.clear();R.render(S,mc);R.shadowMap.autoUpdate=au;for(const o of hid)o.visible=true;return true};
const gn=new T.Vector3(0,1,0),sn=new T.Vector3(0,1,0),sp=new T.Vector3();let pl=null,had=false;const lamps=[];
const near=()=>{const W=where();lamps.length=0;for(const c of city.chunks.values())if(c.lamps&&Math.hypot(c.x-W.x,c.z-W.z)<330)for(const p of c.lamps){const d=(p[0]-W.x)**2+(p[2]-W.z)**2;if(d<14400)lamps.push([d,p])}lamps.sort((a,b)=>a[0]-b[0]);lamps.length=Math.min(lamps.length,q.la);
 if(wet()){pl='g';return}pl=null;let b=80;for(const p of city.POOLS||[]){const d=Math.hypot(p[0]-W.x,p[1]-W.z)-p[3];if(d<b&&cam.position.y>p[2]){b=d;pl=p[2]}}if(pl===null&&cam.position.y<120){for(const c of city.coast){for(let i=0;i<c.length;i+=2)if(Math.hypot(c[i][0]-W.x,c[i][1]-W.z)<330){pl=0;break}if(pl!==null)break}}};
const rt0=(w,h,o)=>new T.WebGLRenderTarget(Math.max(2,Math.round(w)),Math.max(2,Math.round(h)),Object.assign({minFilter:T.LinearFilter,magFilter:T.LinearFilter,format:T.RGBAFormat,type:hdr?T.HalfFloatType:T.UnsignedByteType,depthBuffer:false},o||{}));
const free=()=>{for(const x of [rt,rf,va,vb,oa,ob,...mips])if(x){x.depthTexture&&x.depthTexture.dispose();x.dispose()}rt=rf=va=vb=oa=ob=null;mips=[];sky.uRf.value=blank;sky.uRfY.value.y=0;had=false};
const api={blend,get on(){return lv>0},get level(){return lv},time,get plane(){return pl},get lite(){return cut},cut(){cut++;free();this.size()},
 set(n){n=+n||0;const g2=R.capabilities.isWebGL2;hdr=g2&&!!(R.extensions.get('EXT_color_buffer_float')||R.extensions.get('EXT_color_buffer_half_float'));lv=g2&&hdr?n:0;q=Q[lv]||Q[1];R.toneMapping=lv?T.NoToneMapping:T.ACESFilmicToneMapping;vol.defines={NS:q.n,RANGE:'86.'};vol.needsUpdate=true;occ.defines={AN:q.an};occ.needsUpdate=true;S.traverse(o=>{if(o.material)[].concat(o.material).forEach(m=>m.needsUpdate=true)});this.size()},
 size(){free();if(!lv)return;const s=R.getDrawingBufferSize(new T.Vector2()),dt=new T.DepthTexture(s.x,s.y);dt.type=T.UnsignedIntType;dt.minFilter=dt.magFilter=T.NearestFilter;
  rt=new T[GFXP.ms?'WebGLMultisampleRenderTarget':'WebGLRenderTarget'](s.x,s.y,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,format:T.RGBAFormat,type:T.HalfFloatType,depthTexture:dt});rt.samples=GFXP.ms||0;if(cut<2)rf=rt0(s.x*q.rf,s.y*q.rf,{depthBuffer:true});if(cut<2){oa=rt0(s.x*q.os,s.y*q.os);ob=rt0(s.x*q.os,s.y*q.os)}if(cut<1){va=rt0(s.x*q.vol,s.y*q.vol);vb=rt0(s.x*q.vol,s.y*q.vol)}
  let w=s.x/2,h=s.y/2;for(let i=0;i<q.bl&&Math.min(w,h)>6;i++){mips.push(rt0(w,h));w/=2;h/=2}fin.uniforms.px.value.set(1/s.x,1/s.y)},
 draw(){const S0=inside()||S,out=S0===S;if(!lv||!rt){R.setRenderTarget(null);R.render(S0,cam);if(out)C.drawn();return}
  fr++;if(out&&--lt<0){lt=20;near()}
   if(out&&rf&&pl!==null){const y=pl==='g'?C.ground():pl;if(fr%q.every===0||!had){if(pl==='g'){const W=where(),h=city.H,e=14;gn.set(h(W.x-e,W.z)-h(W.x+e,W.z),2*e,h(W.x,W.z-e)-h(W.x,W.z+e)).normalize();sn.lerp(gn,had?.12:1).normalize();sp.set(W.x,y,W.z)}else{sn.copy(nv);sp.set(0,y,0)}had=mirror(y,sn,sp)?1:0}sky.uRf.value=had?rf.texture:blank;sky.uRfY.value.set(y,had?1:0)}else{sky.uRf.value=blank;sky.uRfY.value.y=0;had=false}
   R.setRenderTarget(rt);R.render(S0,cam);api.info=Object.assign({},R.info.render);if(out)C.drawn();
   const F=fin.uniforms;F.ak.value=0;F.a.value=blank;if(out&&va){const u=vol.uniforms,sh=sun.castShadow&&sun.shadow.map;u.d.value=rt.depthTexture;u.iP.value.copy(cam.projectionMatrixInverse);u.iV.value.copy(cam.matrixWorld);u.cp.value.setFromMatrixPosition(cam.matrixWorld);u.k.value=sh?G.k*.06:0;if(sh){u.sm.value=sun.shadow.map.texture;u.sM.value.copy(sun.shadow.matrix);u.sd.value.copy(sky.uSun.value);u.sc.value.copy(sun.color).multiplyScalar(sun.intensity)}u.hz.value=G.hz;const W=where();u.y0.value=city.H(W.x,W.z);for(let i=0;i<LMAX;i++){const p=lamps[i],o=u.L.value[i];p&&G.hz>.001?o.set(p[1][0],p[1][1],p[1][2],1-Math.min(1,p[0]/14400)**2):o.w=0}const hh=night?heads():null;u.hk.value=hh?.013:0;if(hh){u.hp.value.copy(hh.p);u.hd.value.copy(hh.d)}
   pass(vol,va);vblur.uniforms.t.value=va.texture;vblur.uniforms.p.value.set(1/va.width,0);pass(vblur,vb);vblur.uniforms.t.value=vb.texture;vblur.uniforms.p.value.set(0,1/va.height);pass(vblur,va);F.a.value=va.texture;F.ak.value=1}
  F.ok.value=0;F.ao.value=blank;if(oa){const u=occ.uniforms;u.d.value=rt.depthTexture;u.iP.value.copy(cam.projectionMatrixInverse);u.P.value.copy(cam.projectionMatrix);u.p.value.set(1/oa.width,1/oa.height);pass(occ,oa);vblur.uniforms.t.value=oa.texture;vblur.uniforms.p.value.set(1/oa.width,0);pass(vblur,ob);vblur.uniforms.t.value=ob.texture;vblur.uniforms.p.value.set(0,1/oa.height);pass(vblur,oa);F.ao.value=oa.texture;F.ok.value=1}
   let src=rt;for(let i=0;i<mips.length;i++){const u=down.uniforms;u.t.value=src.texture;u.p.value.set(1/src.width,1/src.height);u.th.value=out?G.th:1.02;u.f.value=i?0:1;pass(down,mips[i]);src=mips[i]}const ac=R.autoClear;R.autoClear=false;for(let i=mips.length-1;i>0;i--){up.uniforms.t.value=mips[i].texture;up.uniforms.p.value.set(1/mips[i].width,1/mips[i].height);up.uniforms.k.value=.85;pass(up,mips[i-1])}R.autoClear=ac;
   F.t.value=rt.texture;F.b.value=mips.length?mips[0].texture:blank;F.bk.value=out?G.b*.34:.16;F.tm.value=lite?0:fr%61;pass(fin,null)}};
return api};
