/* The line between players. Everyone tells where he is, the others in the same company and territory hear it. Nothing is stored. */
import {createServer} from 'node:http';
import {createHash,randomUUID} from 'node:crypto';
import {WebSocketServer} from 'ws';
const INST=randomUUID().slice(0,8),MAX=60,all=new Map();/* id -> {ws,p,key,t,n} */
const server=createServer((q,r)=>{r.writeHead(200,{'content-type':'application/json','cache-control':'no-store'});r.end(JSON.stringify({ok:true,inst:INST,region:process.env.VERCEL_REGION||'',players:all.size}))});
const wss=new WebSocketServer({server,maxPayload:4096});
const say=(ws,m)=>{if(ws.readyState===1&&ws.bufferedAmount<262144)ws.send(m)};
const near=(me,m)=>{for(const [id,c] of all)if(c!==me&&c.key===me.key)say(c.ws,m)};
/* a piece of speech, 60 ms: to the whole company, or in the shared city to those within earshot. It is passed on and forgotten */
const FAR=60,voice=(me,id,raw)=>{if(raw.length<8||raw.length>600)return;const now=Date.now();if(now-(me.vt||0)>1000){me.vt=now;me.vn=0}if(++me.vn>22)return;const open=me.key[0]==='|',a=me.p&&me.p.s;if(open&&!Array.isArray(a))return;let m=null;for(const c of all.values()){if(c===me||c.key!==me.key||c.ws.readyState!==1||c.ws.bufferedAmount>24576)continue;if(open){const b=c.p&&c.p.s;if(!Array.isArray(b)||!(Math.hypot(a[0]-b[0],a[1]-b[1])<FAR))continue}m=m||Buffer.concat([Buffer.from(pub(id),'latin1'),raw]);c.ws.send(m)}};
wss.on('connection',ws=>{let id=null,me=null;ws.isAlive=true;ws.on('pong',()=>{ws.isAlive=true});ws.on('error',()=>{});
 ws.on('message',(raw,bin)=>{if(bin)return me&&me.key!==null?voice(me,id,raw):undefined;let m;try{m=JSON.parse(raw)}catch{return}if(!m||typeof m!=='object')return;
  if(!id){if(typeof m.id!=='string'||!/^[a-z0-9]{12,32}$/.test(m.id))return ws.close(1008,'id');if(all.size>=MAX&&!all.has(m.id))return ws.close(1013,'full');id=m.id;const old=all.get(id);me={ws,p:null,key:null,t:Date.now(),n:0};all.set(id,me);if(old){old.key=null;old.ws.close(1000,'replaced')}say(ws,JSON.stringify({hi:INST,n:all.size,h:1}));return}
  /* thirty messages a second at the most */const now=Date.now();if(now-me.t>1000){me.t=now;me.n=0}if(++me.n>30)return;
  /* still there? */if(m.h===1)return say(ws,'{"h":1}');
  const p=m.p;if(p===null){if(me.key!==null)near(me,JSON.stringify({l:pub(id)}));me.key=null;me.p=null;return}if(!p||typeof p!=='object'||Array.isArray(p))return;
  const key=String(p.r||'').slice(0,12)+'|'+String(p.a||'').slice(0,4);if(key!==me.key){if(me.key!==null)near(me,JSON.stringify({l:pub(id)}));me.key=key;for(const [o,c] of all)if(c!==me&&c.key===key&&c.p)say(ws,JSON.stringify({i:pub(o),p:c.p}))}
  me.p=p;near(me,JSON.stringify({i:pub(id),p}))});
 ws.on('close',()=>{if(id)setTimeout(()=>gone2(id,me),3500)})});
/* others see a short label, never the id that could be used to take a player's place. The label is the same after a reconnect and on every copy of the server, so nobody is seen twice */
const PUB=new Map(),pub=id=>{let v=PUB.get(id);if(!v)PUB.set(id,v=createHash('sha256').update(id).digest('hex').slice(0,12));return v};
const gone2=(id,c)=>{if(all.get(id)!==c)return;all.delete(id);if(c.key!==null)near(c,JSON.stringify({l:pub(id)}));PUB.delete(id)};
setInterval(()=>{for(const c of all.values()){if(!c.ws.isAlive){c.ws.terminate();continue}c.ws.isAlive=false;try{c.ws.ping()}catch{}}},20000).unref();
export default server;
