/* Собирает список песен радио: что лежит в public/radio/<станция>/, то и играет в игре */
import fs from 'node:fs';
const root=(process.argv[2]||'public')+'/radio',out={};
for(const s of ['klassik','hiphop','qaqa','bass','rep']){const d=root+'/'+s;out[s]=fs.existsSync(d)?fs.readdirSync(d).filter(f=>/\.(mp3|m4a|ogg|wav)$/i.test(f)).sort((a,b)=>a.localeCompare(b)):[]}
fs.writeFileSync(root+'/list.json',JSON.stringify(out));console.log('radio',JSON.stringify(out));
