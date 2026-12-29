/* Собирает список песен радио. Папка в public/radio/ это станция, mp3 в ней это песни. */
import fs from 'node:fs';
const root=(process.argv[2]||'public')+'/radio',OLD=['klassik','hiphop','qaqa','bass','rep'],out={},dirs=fs.readdirSync(root,{withFileTypes:true}).filter(d=>d.isDirectory()&&!d.name.startsWith('.')).map(d=>d.name);
for(const s of new Set([...OLD,...dirs])){const d=root+'/'+s;out[s]=fs.existsSync(d)?fs.readdirSync(d).filter(f=>/\.(mp3|m4a|ogg|wav)$/i.test(f)).sort((a,b)=>a.localeCompare(b)):[]}
let set={};try{set=JSON.parse(fs.readFileSync(root+'/settings.json','utf8'))}catch(e){console.log('settings.json не прочитан, встроенные песни остаются:',e.message)}
out._new=dirs.filter(d=>!OLD.includes(d)&&out[d].length);out._off=OLD.filter(s=>set[s]===false);
/* длина каждой песни: по ней и по часам сервера все слышат одно и то же место */
const RATE={3:[0,32,40,48,56,64,80,96,112,128,160,192,224,256,320],2:[0,8,16,24,32,40,48,56,64,80,96,112,128,144,160]},HZ={3:[44100,48000,32000],2:[22050,24000,16000],0:[11025,12000,8000]};
const secs=f=>{let b;try{b=fs.readFileSync(f)}catch{return 0}let p=0,s=0;if(b.toString('latin1',0,3)==='ID3')p=10+((b[6]&127)<<21|(b[7]&127)<<14|(b[8]&127)<<7|b[9]&127);while(p+4<b.length){const v=b[p+1]>>3&3,k=b[p+2]>>4,h=b[p+2]>>2&3;if(b[p]!==255||(b[p+1]&224)!==224||(b[p+1]>>1&3)!==1||v===1||!k||k===15||h===3){p++;continue}const hz=HZ[v][h],n=v===3?1152:576;p+=Math.floor(n/8*RATE[v===3?3:2][k]*1000/hz)+(b[p+2]>>1&1);s+=n/hz}return Math.round(s*100)/100};
out._dur={};for(const s in out)if(Array.isArray(out[s])&&s[0]!=='_')for(const f of out[s]){const d=/\.mp3$/i.test(f)?secs(root+'/'+s+'/'+f):0;if(d>3)out._dur[s+'/'+f]=d}
for(const f of ['k1','k2','k3','k4','h1','h2','q1','q2','b1','b2','r1','r2']){const d=secs(root+'/../snd/'+f+'.mp3');if(d>3)out._dur[f]=d}
fs.writeFileSync(root+'/list.json',JSON.stringify(out));console.log('radio',JSON.stringify(out));
