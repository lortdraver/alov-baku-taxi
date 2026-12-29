 
const STATIONS=[
 {id:'klassik',n:'Klassik',c:'#e0b45c',t:[['k1','Qarabağ şikəstəsi'],['k2','Xumar oldum, Cabbar Qaryağdıoğlu'],['k3','Naz eləmə'],['k4','Uzundərə']]},
 {id:'hiphop',n:'Hip-hop',c:'#6fc3ff',t:[['h1','Köhnə həyət'],['h2','Gecə növbəsi']]},
 {id:'qaqa',n:'Qaqa mahnıları',c:'#ff7a5c',t:[['q1','Qardaş yolu'],['q2','Ana məktubu']]},
 {id:'bass',n:'Az Bass',c:'#c58bff',t:[['b1','Zurna 808'],['b2','Qarmon low']]},
 {id:'rep',n:'Rep',c:'#8be38b',t:[['r1','Sovetski'],['r2','Montin']]}];
 
 
const title=n=>n.replace(/\.[^.]+$/,'').replace(/\s*\(\d+\)$/,'').replace(/[_+]+/g,' ').replace(/\s*-?\s*BiG\.AZ\s*$/i,'').replace(/^mp3indirdur-/i,'').replace(/\(\s*(freemusics|Azeri Music)\)?/ig,'').replace(/\s+\)/g,'').replace(/^([^ ]+)$/,m=>m.replace(/-/g,' ')).replace(/\s+/g,' ').trim();
const RADIO=fetch('radio/list.json').then(r=>r.ok?r.json():{}).then(l=>{ for(const id of l._new||[])if(!STATIONS.some(s=>s.id===id))STATIONS.push({id,n:id,c:['#ffb35c','#7fe0c0','#ff8fb0','#a9c4ff','#e6e07a'][STATIONS.length%5],t:[]});for(const s of STATIONS)if((l._off||[]).includes(s.id))s.t=[];for(const s of STATIONS){const seen=new Set(),f=(l[s.id]||[]).map(n=>Array.isArray(n)?['radio/'+n[0],n[1]]:['radio/'+encodeURIComponent(s.id)+'/'+encodeURIComponent(n),title(n)]).filter(([,t])=>!seen.has(t)&&seen.add(t));if(f.length)s.t=l.only?f:f.concat(s.t)}}).catch(()=>{});
const buildSound=({me,hero,city,foc,isFoot,mem,wheelAt,mosque})=>{
let sw=0,li=0,ac=null,on=false,out,buf={},loops={},eng=null,car=0;const B=new Map(),LOW=matchMedia('(pointer:coarse)').matches;const lv=(k,d)=>{const v=parseFloat(mem.get(k));return isFinite(v)?Math.max(0,Math.min(1.5,v)):d};let RV=lv('vrad',1),FV=lv('vfx',1),bus;
const get=n=>{if(!B.has(n))B.set(n,fetch('snd/'+n+'.mp3').then(r=>{if(!r.ok)throw Error(n);return r.arrayBuffer()}).then(a=>new Promise((ok,no)=>{const O=window.OfflineAudioContext||window.webkitOfflineAudioContext;let d=ac; if(LOW&&O)try{d=new O(1,1,24000)}catch(e){}d.decodeAudioData(a,ok,d===ac?no:()=>no())})).then(b=>buf[n]=b).catch(()=>null));return B.get(n)};
const lp=n=>{const o={g:null,v:0};loops[n]=o;get(n).then(b=>{if(!b||o.dead)return;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;s.loop=true; s.loopStart=.05;s.loopEnd=b.duration-.06;g.gain.value=0;s.connect(g);g.connect(out);s.start(0,Math.random()*b.duration*.8);o.g=g;o.s=s});return o};
 
const ESET={fe:['m5_0','fe_1','fe_2','bl_m5'],m5:['m5_0','m5_1','m5_2','bl_m5'],e3:['e3_0','m5_1','m5_2','bl_e3'],w1:['w1_0','w1_1','hy_2','bl_e3'],hy:['hy_0','hy_1','hy_2','bl_hy'],la:['e3_0','la_0','la_1','bl_e3']},EN={k:null,l:[],r:0,p:false,t:9,q:1,b:'bl_m5'};
const setEng=k=>{for(const l of EN.l){if(l.g)l.g.gain.setTargetAtTime(0,ac.currentTime,.05);const s=l.s;l.dead=true;if(s)setTimeout(()=>{try{s.stop()}catch(e){}},400)}EN.k=k;const e=ESET[k];EN.l=e?e.slice(0,3).map(n=>lp('en_'+n)):[lp('boat')];if(!e){EN.l=[EN.l[0],EN.l[0],EN.l[0]]}EN.b=e?e[3]:'bl_e3'};
const init=()=>{ac=new (window.AudioContext||window.webkitAudioContext)();const c=ac.createDynamicsCompressor();c.threshold.value=-14;c.ratio.value=4;bus=ac.createDynamicsCompressor();bus.threshold.value=-3;bus.ratio.value=16;bus.attack.value=.003;bus.connect(ac.destination);c.connect(bus);out=ac.createGain();out.gain.value=FV;out.connect(c);for(const n of ['city','birds','gulls','crowd','kids','fount','waves','rain','wind','tyre','rtile','rgrass','skid','scrape'])lp(n);['horn1','horn2','horn3','horn4','cat1','cat2','step1','step2','step3','step4','stepg1','stepg2','stepg3','stepg4','pass','crash','bump','clang','glassb','glassc','thud','door','start','bl_m5','bl_e3','bl_hy'].forEach(get);
 rg=ac.createGain();rf=ac.createBiquadFilter();rf.type='lowpass';rf.frequency.value=12000;rf.connect(rg);rg.connect(bus);ac.createMediaElementSource(au).connect(rf)};
 
const hit=(n,x,z,v=1,rate=1)=>{if(!on||!ac)return;const go=b=>{if(!b)return;const W=foc(),dx=x===undefined?0:x-W.x,dz=x===undefined?0:z-W.z,d=Math.hypot(dx,dz),k=v/(1+(d/9)**1.4);if(k<.015)return;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;s.playbackRate.value=rate;g.gain.value=k;s.connect(g);if(ac.createStereoPanner&&d>1){const p=ac.createStereoPanner(),h=isFoot()?hero.yaw:me.h;p.pan.value=Math.max(-.85,Math.min(.85,(dx*Math.sin(h)+dz*Math.cos(h))/d));g.connect(p);p.connect(out)}else g.connect(out);s.start();return s};return buf[n]?go(buf[n]):void get(n).then(go)};
 
const click=(f,l=.05,v=.12,t='triangle',at=0)=>{if(!on||!ac)return;const o=ac.createOscillator(),g=ac.createGain(),q=ac.currentTime+at;o.type=t;o.frequency.setValueAtTime(f,q);g.gain.setValueAtTime(v,q);g.gain.exponentialRampToValueAtTime(.0008,q+l);o.connect(g);g.connect(out);o.start(q);o.stop(q+l+.02)};
 
const au=new Audio();au.preload='none';let rg,rf,st=-1,ti=0,mine=STATIONS.map(()=>[]),onSong=()=>{},url=null;
const DB=new Promise(ok=>{try{const r=indexedDB.open('alov-radio',1);r.onupgradeneeded=()=>r.result.createObjectStore('t',{keyPath:'id',autoIncrement:true});r.onsuccess=()=>ok(r.result);r.onerror=()=>ok(null)}catch(e){ok(null)}});
const load=DB.then(d=>d&&new Promise(ok=>{const q=d.transaction('t').objectStore('t').getAll();q.onsuccess=()=>{for(const r of q.result){const k=STATIONS.findIndex(s=>s.id===r.st);if(k>=0)mine[k].push(r)}ok()};q.onerror=()=>ok()}));
const list=k=>[...mine[k].map(r=>({blob:r.blob,n:r.name})),...STATIONS[k].t.map(([f,n])=>({u:f.includes('/')?f:'snd/'+f+'.mp3',n}))];
const playT=()=>{if(st<0||!on)return;const l=list(st);if(!l.length)return;ti=(ti%l.length+l.length)%l.length;const t=l[ti];if(url){URL.revokeObjectURL(url);url=null}au.src=t.blob?url=URL.createObjectURL(t.blob):t.u;au.play().catch(()=>{});onSong(STATIONS[st],t.n)};
au.onended=()=>{ti++;playT()};let bad=0;au.onerror=()=>{if(st>=0&&bad++<4){ti++;setTimeout(playT,300)}};au.onplaying=()=>bad=0;
const tune=k=>{st=k;mem.set('radio',k);if(k<0){au.pause();return}const n=list(k).length;ti=Math.floor(Math.random()*n);if(!isFoot())playT()};
 
const PLS=[],places=(o,W,t)=>{const m={};for(const p of PLS){const d=Math.hypot(p.x-W.x,p.z-W.z);if(d>p.r||p.nt&&!o.night||p.day&&o.night)continue;m[p.n]=Math.max(m[p.n]||0,p.v*(1-d/p.r)**1.6)}for(const p of PLS)api.vol(p.n,(m[p.n]||0)*(isFoot()?1:.5)*(api.under?0:1),.4)};
const api={ level(k,v){if(v===undefined)return k==='radio'?RV:FV;mem.set(k==='radio'?'vrad':'vfx',v);if(k==='radio')RV=v;else{FV=v;if(out)out.gain.setTargetAtTime(v,ac.currentTime,.05)}},vol(n,v,k){if(!ac)return;const l=loops[n]||(v>.003?lp(n):null);if(l&&l.g&&Math.abs(l.v-v)>.003){l.v=v;l.g.gain.setTargetAtTime(v,ac.currentTime,k||.1)}},place(n,x,z,r,v,f){PLS.push({n,x,z,r,v,...f})},STATIONS,mine,get on(){return on},get ac(){return ac},get out(){return out},hit,click,get,buf,get station(){return st},set onSong(f){onSong=f},
 pauseR(){au.pause()},
 set(v){on=v;if(v&&!ac){try{init()}catch(e){on=false;return}}if(!ac)return;v?ac.resume():ac.suspend();if(!v)au.pause();else if(st>=0&&!isFoot())playT()},
 next(){let k=st+1;while(k<STATIONS.length&&!list(k).length)k++;tune(k>=STATIONS.length?-1:k);return st},tune,song(){ti++;playT()},
 async add(k,files){await load;const d=await DB;let n=0;for(const f of files){if(!/^audio\//.test(f.type)&&!/\.(mp3|m4a|ogg|wav|flac|aac|opus)$/i.test(f.name))continue;const r={st:STATIONS[k].id,name:f.name.replace(/\.[^.]+$/,'').slice(0,60),blob:f};mine[k].unshift(r);n++;if(d)try{const q=d.transaction('t','readwrite').objectStore('t').add(r);q.onsuccess=()=>r.id=q.result;q.onerror=e=>e.preventDefault()}catch(e){}}if(st===k){ti=0;playT()}return n},
 async drop(k){const d=await DB;for(const r of mine[k])if(d&&r.id)try{d.transaction('t','readwrite').objectStore('t').delete(r.id)}catch(e){}mine[k].length=0},
  
 under:false,
 tick(dt,o){if(!on||!ac)return;const W=foc(),foot=isFoot(),t=ac.currentTime,S=(n,v)=>{const l=loops[n];if(l&&l.g&&Math.abs(l.v-v)>.004){l.v=v;l.g.gain.setTargetAtTime(v,t,.5)}};
  car+=dt;if(car>.4){car=0;places(o,W,t);const u=api.under?0:1,z=o.zone,k=foot?1:.42;S('city',u*k*z.road*.75);S('birds',u*k*z.park*.7*(o.night?.25:1));S('crowd',u*k*z.folk*.7);S('kids',u*k*z.kids*.4*(o.night?0:1));S('fount',u*k*z.fount);S('gulls',u*k*z.sea*.16*(o.night?.2:1));S('waves',u*k*z.sea*.3);S('rain',u*(foot?.75:.5)*Math.min(1,(o.rain||0)*1.3));S('wind',u*k*(.07+.3*z.sea+.25*Math.min(1,Math.max(0,(o.high||0)-40)/120)+.2*(o.rain||0)))}
   
  if(foot&&hero.v>.5&&!o.auto){sw+=hero.v*dt;const L=hero.v>3.6?1.25:.76;if(sw>L){sw=0;let i=0;do i=1+Math.floor(Math.random()*4);while(i===li);li=i;hit((o.sf==='grass'?'stepg':'step')+i,undefined,undefined,hero.v>3.6?.34:.2,.92+Math.random()*.2)}}{const q=foot||api.under||o.boat?0:Math.min(1,Math.abs(o.v)/24),sf=o.sf||'asph';for(const [n,k] of [['tyre','asph'],['rtile','tile'],['rgrass','grass']]){api.vol(n,sf===k?(k==='asph'?q*q*.55*(1+(o.rain||0)*.8):Math.pow(q,.7)*.75):0,.07);const l=loops[n];if(l&&l.s)l.s.playbackRate.setTargetAtTime((k==='asph'?.75:.6)+q*(k==='tile'?.95:.6),t,.1)}}
   
  {const v=Math.abs(o.v),want=o.boat?'boat':o.car||'m5';if(EN.k!==want)setEng(want);const live=(!foot||o.auto)&&!api.under&&!o.off,far=foot?1/(1+Math.hypot(hero.px-me.x,hero.pz-me.z)/6):1,L=[0,9,17,27,39,58,99];let q=1;while(v>L[q])q++;const fr=(v-L[q-1])/(L[q]-L[q-1]),aim=v<.6&&!o.gas?0:o.gas?Math.min(1,(q===1?.2:.36)+fr*.6):.08+fr*.36;
   if(o.gas&&!EN.p&&live&&v<5&&EN.t>.5){EN.t=0;hit(EN.b,undefined,undefined,foot?.2:.62,.94+Math.random()*.12);EN.r=Math.max(EN.r,.5)}EN.p=o.gas;EN.t+=dt;EN.r+=(aim-EN.r)*Math.min(1,dt*(aim>EN.r?5.5:2.3));if(q!==EN.q){if(q>EN.q&&o.gas&&q>1)EN.r*=.8;EN.q=q}
   const r=Math.max(0,Math.min(1,EN.r+(v<.6&&!o.gas?Math.sin(t*7.1)*.006:0))),B=[0,.42,.85],duck=EN.t<.9&&v<5?.35+.65*EN.t/.9:1,load=(o.gas?1:.62)*(.55+.45*Math.min(1,r*1.6));for(let k=0;k<3;k++){const l=EN.l[k];if(!l||!l.g)continue;const w=k===0?Math.max(0,1-r/.42):k===1?r<.42?r/.42:Math.max(0,1-(r-.42)/.43):Math.max(0,Math.min(1,(r-.42)/.43));l.g.gain.setTargetAtTime(live?far*Math.sqrt(w)*load*duck*.5:0,t,.05);l.s.playbackRate.setTargetAtTime(Math.max(.6,Math.min(1.9,(1+2.6*r)/(1+2.6*B[k]))),t,.04)}
   const sl=!foot&&o.skid&&v>3?Math.min(1,o.skid):0;api.vol('skid',sl*.42*(o.sf==='asph'?1:.12),.05);api.vol('scrape',!foot&&o.scr>0?Math.min(.5,v/14):0,.04)}
  if(st>=0){const d=foot?Math.hypot(hero.px-me.x,hero.pz-me.z):0,vol=RV*(api.under?0:foot?Math.max(.16,.7*(1-d/45)):1.05);rg.gain.setTargetAtTime(vol,t,.2);rf.frequency.setTargetAtTime(foot?(d<4?2600:1300):14000,t,.2);if(vol<=0&&!au.paused&&d>40)au.pause();else if(vol>0&&au.paused&&au.src)au.play().catch(()=>{});else if(vol>0&&!au.src)playT()}}};
return api};
