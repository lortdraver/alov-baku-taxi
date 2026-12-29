/* Собирает список песен радио. Папка в public/radio/ это станция, mp3 в ней это песни. */
import fs from 'node:fs';
const root=(process.argv[2]||'public')+'/radio',OLD=['klassik','hiphop','qaqa','bass','rep'],out={},dirs=fs.readdirSync(root,{withFileTypes:true}).filter(d=>d.isDirectory()&&!d.name.startsWith('.')).map(d=>d.name);
for(const s of new Set([...OLD,...dirs])){const d=root+'/'+s;out[s]=fs.existsSync(d)?fs.readdirSync(d).filter(f=>/\.(mp3|m4a|ogg|wav)$/i.test(f)).sort((a,b)=>a.localeCompare(b)):[]}
let set={};try{set=JSON.parse(fs.readFileSync(root+'/settings.json','utf8'))}catch(e){console.log('settings.json не прочитан, встроенные песни остаются:',e.message)}
out._new=dirs.filter(d=>!OLD.includes(d)&&out[d].length);out._off=OLD.filter(s=>set[s]===false);
fs.writeFileSync(root+'/list.json',JSON.stringify(out));console.log('radio',JSON.stringify(out));
