/* The line between players. Everyone tells where he is, the others in the same company and territory hear it. Nothing is stored. */
import {createServer} from 'node:http';
import {createHash,randomUUID} from 'node:crypto';
import {WebSocketServer} from 'ws';
const INST=randomUUID().slice(0,8),MAX=60,all=new Map();/* id -> {ws,p,key,t,n} */
const server=createServer((q,r)=>{r.writeHead(200,{'content-type':'application/json','cache-control':'no-store'});r.end(JSON.stringify({ok:true,inst:INST,region:process.env.VERCEL_REGION||'',players:all.size}))});
const wss=new WebSocketServer({server,maxPayload:8192});
const say=(ws,m)=>{if(ws.readyState===1&&ws.bufferedAmount<262144)ws.send(m)};
const near=(me,m)=>{for(const [id,c] of all)if(c!==me&&c.key===me.key)say(c.ws,m)};
/* a piece of speech, 60 ms: to the whole company, or in the shared city to those within earshot. It is passed on and forgotten */
const FAR=60,voice=(me,id,raw)=>{if(raw.length<8||raw.length>600)return;const now=Date.now();if(now-(me.vt||0)>1000){me.vt=now;me.vn=0}if(++me.vn>22)return;const open=me.key[0]==='|',a=me.p&&me.p.s;if(open&&!Array.isArray(a))return;let m=null;for(const c of all.values()){if(c===me||c.key!==me.key||c.ws.readyState!==1||c.ws.bufferedAmount>24576)continue;if(open){const b=c.p&&c.p.s;if(!Array.isArray(b)||!(Math.hypot(a[0]-b[0],a[1]-b[1])<FAR))continue}m=m||Buffer.concat([Buffer.from(pub(id),'latin1'),raw]);c.ws.send(m)}};
wss.on('connection',ws=>{let id=null,me=null;ws.isAlive=true;ws.on('pong',()=>{ws.isAlive=true});ws.on('error',()=>{});
 ws.on('message',(raw,bin)=>{if(bin)return me&&me.key!==null?raw[0]===0x57&&raw[1]===0x31&&raw.length!==484?world(me,id,raw):voice(me,id,raw):undefined;let m;try{m=JSON.parse(raw)}catch{return}if(!m||typeof m!=='object')return;
  if(!id){if(typeof m.id!=='string'||!/^[a-z0-9]{12,32}$/.test(m.id))return ws.close(1008,'id');if(all.size>=MAX&&!all.has(m.id))return ws.close(1013,'full');id=m.id;const old=all.get(id);me={ws,p:null,key:null,t:Date.now(),n:0,id,seen:0,head:id,told:'',ride:old?old.ride:null,pc:m.k===1?1:0,et:0,en:0};all.set(id,me);if(old){old.key=null;old.ws.close(1000,'replaced')}say(ws,JSON.stringify({hi:INST,n:all.size,h:1,t:Date.now(),y:pub(id)}));return}
  /* fifty messages a second at the most: twelve about the place, the rest are deeds */const now=Date.now();if(now-me.t>1000){me.t=now;me.n=0}if(++me.n>50)return;
  /* still there? */if(m.h===1)return say(ws,'{"h":1}');
  if(m.e!==undefined||m.pk!==undefined||m.ride!==undefined)return raw.length<=1500&&me.key!==null&&deed(me,m);
  const p=m.p;if(p===null){if(me.key!==null)near(me,JSON.stringify({l:pub(id)}));me.key=null;me.p=null;off(me);return}if(!p||typeof p!=='object'||Array.isArray(p))return;
  const key=String(p.r||'').slice(0,12)+'|'+String(p.a||'').slice(0,4);if(key!==me.key){if(me.key!==null)near(me,JSON.stringify({l:pub(id)}));me.key=key;me.told='';if(me.ride&&!riding(me))off(me);const k0=PK.get(key);if(k0&&k0.length)say(ws,JSON.stringify({pks:k0.filter(q=>now-q[2]<GONE).map(q=>[q[0],q[1]])}));for(const [o,c] of all)if(c!==me&&c.key===key&&c.p)say(ws,JSON.stringify({i:pub(o),p:c.p}))}
  delete p.ri;if(me.ride)p.ri=[pub(me.ride.d),me.ride.n];me.p=p;me.seen=now;near(me,JSON.stringify({i:pub(id),p}))});
 ws.on('close',()=>{if(id)setTimeout(()=>gone2(id,me),3500)})});
/* others see a short label, never the id that could be used to take a player's place. The label is the same after a reconnect and on every copy of the server, so nobody is seen twice */
const PUB=new Map(),pub=id=>{let v=PUB.get(id);if(!v)PUB.set(id,v=createHash('sha256').update(id).digest('hex').slice(0,12));return v};
const gone2=(id,c)=>{if(all.get(id)!==c)return;all.delete(id);if(![...all.values()].some(o=>o.key===c.key))PK.delete(c.key);if(c.key!==null)near(c,JSON.stringify({l:pub(id)}));PUB.delete(id)};
/* ---- one world for those who are near each other ----
   One player in each group leads: his game moves passers-by, traffic, buses and cats, the others only draw them. Here it is decided who leads,
   what he tells goes to those he leads. */
const tell=(c,m)=>say(c.ws,JSON.stringify(m)),fin=Number.isFinite,at=c=>{const s=c.p&&c.p.s;return Array.isArray(s)&&fin(s[0])&&fin(s[1])?s:null},dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
const lead=()=>{const now=Date.now(),by=new Map();for(const c of all.values())if(c.key!==null&&c.p){const l=by.get(c.key);l?l.push(c):by.set(c.key,[c])}
 for(const l of by.values()){const heads=[],led=new Map(),is=c=>c.head===c.id&&c.has?1:0;
  /* who leads already goes first, then those on a computer: it can keep more people and cars */
  for(const c of [...l].sort((a,b)=>is(b)-is(a)||b.pc-a.pc)){const s=at(c);if(!s||c.p.z||now-c.seen>1800){c.head=c.id;c.has=0;continue}let b=null,d=1e9;for(const h of heads){const q=dist(at(h),s);if(q<(c.head===h.id?430:310)&&q<d){d=q;b=h}}if(b){c.head=b.id;c.has=0;led.get(b).push(pub(c.id))}else{c.head=c.id;heads.push(c);led.set(c,[])}}
  for(const c of l){const f=led.get(c)||[];if(led.has(c))c.has=f.length;const m=JSON.stringify({w:c.head===c.id?0:pub(c.head),f});if(m!==c.told){c.told=m;say(c.ws,m)}}
  for(const c of l)if(c.ride&&!riding(c))off(c,'gone')}};
setInterval(lead,700).unref();
const world=(me,id,raw)=>{let m=null;for(const c of all.values())if(c!==me&&c.key===me.key&&c.head===id&&c.ws.readyState===1&&c.ws.bufferedAmount<65536){m=m||Buffer.concat([Buffer.from(pub(id),'latin1'),raw]);c.ws.send(m)}};
/* a seat in someone's car: the server gives seats out, so two never sit in one */
const riding=c=>{const d=all.get(c.ride.d);return !!d&&d.key===c.key&&!!d.p&&!d.ride&&String(d.p.c)===c.ride.c},off=(c,why)=>{if(!c.ride)return;c.ride=null;tell(c,{ride:0,why:why||''})};
const sit=(me,l)=>{let d=null;for(const c of all.values())if(c.key===me.key&&c!==me&&pub(c.id)===l)d=c;const a=at(me),s=d&&at(d);if(!a||!s||d.ride||!fin(s[8])||!fin(s[9])||dist(a,[s[8],s[9]])>12)return tell(me,{ride:0,why:'far'});
 const max=d.p.c==='bus'?12:3,took=new Set();for(const c of all.values())if(c!==me&&c.ride&&c.ride.d===d.id)took.add(c.ride.n);let n=1;while(took.has(n))n++;if(n>max)return tell(me,{ride:0,why:'full'});
 for(const c of all.values())if(c.ride&&c.ride.d===me.id)off(c,'gone');me.ride={d:d.id,n,c:String(d.p.c)};tell(me,{ride:l,n})};
/* cars taken from the kerb: remembered for a quarter of an hour, so that those who come later do not see them either */
const PK=new Map(),GONE=9e5;
const take=(me,q)=>{if(!Array.isArray(q)||!fin(q[0])||!fin(q[1]))return;const now=Date.now(),x=q[0],z=q[1];let l=PK.get(me.key);if(!l)PK.set(me.key,l=[]);for(let i=l.length-1;i>=0;i--)if(now-l[i][2]>GONE)l.splice(i,1);if(l.some(o=>Math.abs(o[0]-x)<1&&Math.abs(o[1]-z)<1))return tell(me,{pk:[x,z],no:1});if(l.length>199)l.shift();l.push([x,z,now]);tell(me,{pk:[x,z],me:1});near(me,JSON.stringify({pk:[x,z]}))};
/* a deed: something one player did to the shared world. To the one named, or to all within earshot */
const deed=(me,m)=>{const now=Date.now();if(now-me.et>1000){me.et=now;me.en=0}if(++me.en>40)return;if(m.ride!==undefined)return m.ride===0?off(me):sit(me,m.ride);if(m.pk!==undefined)return take(me,m.pk);if(!Array.isArray(m.e)||typeof m.e[0]!=='string')return;
 const s=JSON.stringify({e:m.e,i:pub(me.id)}),a=at(me);for(const c of all.values()){if(c===me||c.key!==me.key)continue;if(typeof m.to==='string'?pub(c.id)===m.to:!!a&&!!at(c)&&dist(a,at(c))<650)say(c.ws,s)}};
setInterval(()=>{for(const c of all.values()){if(!c.ws.isAlive){c.ws.terminate();continue}c.ws.isAlive=false;try{c.ws.ping()}catch{}}},20000).unref();
export default server;
