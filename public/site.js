 
if(!window.claude){const ID=(()=>{const a=crypto.getRandomValues(new Uint8Array(12));return[...a].map(v=>v.toString(16).padStart(2,'0')).join('')})();
let ws=null,up=false,want=false,delay=700,mine={},on=[],lk=[],peers=new Map(),tm=0,inst='';
const snap=()=>[...peers.values()],fire=(c={})=>{const m={peers:snap(),joined:[],left:[],updated:[],...c};for(const f of on)f(m)},link=v=>{if(up===v)return;up=v;for(const f of lk)f(v)};
const push=()=>{if(up&&ws.readyState===1)ws.send(JSON.stringify({p:mine.on===1?mine:null}))};
const open=()=>{if(ws&&ws.readyState<2)return;clearTimeout(tm);ws=new WebSocket((location.protocol==='https:'?'wss://':'ws://')+location.host+'/api/ws');const w=ws;w.binaryType='arraybuffer';const slow=setTimeout(()=>{if(w.readyState===0)w.close()},12000);
 w.onopen=()=>w.send(JSON.stringify({id:ID}));
 w.onmessage=e=>{if(typeof e.data!=='string'){const u=new Uint8Array(e.data);if(u.length>16){let k='';for(let i=0;i<12;i++)k+=String.fromCharCode(u[i]);hear(k,u.subarray(12))}return}let m;try{m=JSON.parse(e.data)}catch(_){return}if(m.hi){clearTimeout(slow);inst=m.hi;delay=700; const old=new Set(peers.keys());setTimeout(()=>{const l=[];for(const k of old){const q=peers.get(k);if(q&&performance.now()-q.t>5000){peers.delete(k);l.push(q)}}if(l.length)fire({left:l})},6000);link(true);push();return}
  if(m.l){const q=peers.get(m.l);if(q){peers.delete(m.l);fire({left:[q]})}return}if(m.i&&m.p&&typeof m.p==='object'){peers.set(m.i,{peer:m.i,kind:'viewer',sameTab:false,isMe:false,presence:m.p,t:performance.now()});fire()}};
 w.onclose=()=>{clearTimeout(slow);if(ws!==w)return;link(false);if(want){tm=setTimeout(open,delay);delay=Math.min(delay*1.8,15000)}};w.onerror=()=>{}};
const room={connected:()=>up,onConnection:f=>{lk.push(f);setTimeout(()=>f(up));want=true;open();return()=>{lk=lk.filter(q=>q!==f)}},onPeers:f=>{on.push(f);setTimeout(fire);return()=>{on=on.filter(q=>q!==f)}},presence:async p=>{for(const k in p)p[k]===null?delete mine[k]:mine[k]=p[k];if(mine.on===1){want=true;if(!up)open()}push();if(mine.on!==1){want=false;peers.clear()}},get inst(){return inst}};
let hear=()=>{};room.voice={send:u=>{if(up&&ws.readyState===1&&ws.bufferedAmount<32768)ws.send(u)},on:f=>{hear=f}};window.claude={use:async n=>n==='room'?room:null};window.SITE=room}
