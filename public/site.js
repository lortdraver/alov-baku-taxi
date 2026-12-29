 
if(!window.claude){const ID=(()=>{const a=crypto.getRandomValues(new Uint8Array(12));return[...a].map(v=>v.toString(16).padStart(2,'0')).join('')})();
let ws=null,next=null,up=false,want=false,delay=40,mine={},on=[],lk=[],peers=new Map(),tm=0,inst='',beat=false,pend=0,last=0,swapT=0,tries=0;
const snap=()=>[...peers.values()],fire=(c={})=>{const m={peers:snap(),joined:[],left:[],updated:[],...c};for(const f of on)f(m)},link=v=>{if(up===v)return;up=v;for(const q of lk)q.f(v)},fail=code=>{for(const q of [...lk])q.e&&q.e({code})};
const push=()=>{if(up&&ws.readyState===1)ws.send(JSON.stringify({p:mine.on===1?mine:null}))};
const bye=w=>{try{w.close()}catch(_){}};
/* The host cuts every line after five minutes. A new one is opened a little earlier and takes over, so nobody freezes.
   With friends around, a line to another copy of the server would lose them: then it is tried again a few times. */
const LIFE=window.SITE_LIFE||240000,later=(ms=LIFE+Math.random()*LIFE/12)=>{clearTimeout(swapT);swapT=setTimeout(swap,ms)};
const swap=()=>{if(!up||!want||next)return;next=dial(false)};
const lost=(w,code)=>{if(next===w){next=null;if(up)later(LIFE/48);return}if(ws!==w)return;pend=0;if(next){ws=next;next=null;return}ws=null;clearTimeout(swapT);link(false);if(code===1013)fail('full');if(want){clearTimeout(tm);tm=setTimeout(open,delay);delay=Math.min(Math.max(700,delay*1.8),15000)}};
const dial=main=>{const w=new WebSocket((location.protocol==='https:'?'wss://':'ws://')+location.host+'/api/ws');w.binaryType='arraybuffer';const drop=()=>{lost(w);bye(w)},slow=setTimeout(drop,12000);
 w.onopen=()=>w.send(JSON.stringify({id:ID}));
 w.onmessage=e=>{if(w!==ws&&w!==next)return;if(w===ws)pend=0;if(typeof e.data!=='string'){const u=new Uint8Array(e.data);if(u.length>16){let k='';for(let i=0;i<12;i++)k+=String.fromCharCode(u[i]);hear(k,u.subarray(12))}return}let m;try{m=JSON.parse(e.data)}catch(_){return}if(m.hi){clearTimeout(slow);if(w===next){next=null;if(m.hi!==inst&&peers.size&&tries<4){tries++;bye(w);later(LIFE/48);return}const o=ws;ws=w;if(o)bye(o)}
   inst=m.hi;beat=m.h===1;pend=0;tries=0;delay=40;later();const old=new Set(peers.keys());setTimeout(()=>{const l=[];for(const k of old){const q=peers.get(k);if(q&&performance.now()-q.t>5000){peers.delete(k);l.push(q)}}if(l.length)fire({left:l})},6000);link(true);push();return}
  if(m.l){const q=peers.get(m.l);if(q){peers.delete(m.l);fire({left:[q]})}return}if(m.i&&m.p&&typeof m.p==='object'){peers.set(m.i,{peer:m.i,kind:'viewer',sameTab:false,isMe:false,presence:m.p,t:performance.now()});fire()}};
 w.onclose=e=>{clearTimeout(slow);lost(w,e.code)};w.onerror=()=>{};if(main)ws=w;return w};
const open=()=>{clearTimeout(tm);if(ws&&ws.readyState<2)return;dial(true)};
/* a line can die without a word (wifi to mobile): ask the server every four seconds, no answer in nine means it is gone */
setInterval(()=>{const n=performance.now(),slept=n-last>6500;last=n;if(!up||!beat||!ws)return;if(pend&&!slept){if(n-pend>9000){const w=ws;lost(w);bye(w)}return}pend=n;if(ws.readyState===1)ws.send('{"h":1}')},4000);
const wake=()=>{if(want&&!up&&!document.hidden){delay=40;open()}};addEventListener('online',wake);document.addEventListener('visibilitychange',wake);
const quit=()=>{want=false;clearTimeout(tm);clearTimeout(swapT);peers.clear();const w=ws,x=next;ws=next=null;link(false);if(w)bye(w);if(x)bye(x)};
const room={connected:()=>up,onConnection:(f,e)=>{const q={f,e};lk.push(q);setTimeout(()=>lk.includes(q)&&f(up));want=true;open();return()=>{lk=lk.filter(o=>o!==q)}},onPeers:f=>{on.push(f);setTimeout(fire);return()=>{on=on.filter(q=>q!==f)}},presence:async p=>{for(const k in p)p[k]===null?delete mine[k]:mine[k]=p[k];if(mine.on===1)want=true;push();if(mine.on!==1)quit()},get inst(){return inst}};
let hear=()=>{};room.voice={send:u=>{if(up&&ws.readyState===1&&ws.bufferedAmount<32768)ws.send(u)},on:f=>{hear=f}};window.claude={use:async n=>n==='room'?room:null};window.SITE=room}
