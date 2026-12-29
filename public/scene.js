 
const buildScenes=({city,LIFE,mem,ok,where,still})=>{const H=city.H;
 
const L=[['alov',-1990,2790,250,520,60,95,2.2,'Alov Qüllələri','Пламенные башни. Видно из любого двора, поэтому заблудиться в Баку трудно'],
['hac',1437,-1141,170,230,38,22,.9,'Heydər Əliyev Mərkəzi','Здание без единого прямого угла'],
['qala',-1080,2093,48,74,44,14,2.4,'Qız Qalası','Девичья башня. Восемь веков, и ни одного честного ответа, зачем её построили'],
['fevv',-1115,1560,70,95,26,3,1.9,'Fəvvarələr meydanı','Площадь фонтанов. Если ищешь знакомых, просто постой здесь'],
['olim',5898,-4994,235,330,95,22,.4,'Bakı Olimpiya Stadionu','Шестьдесят восемь тысяч мест, и все когда-то кричали одновременно'],
['bahr',205,-1369,150,190,55,8,.2,'Respublika Stadionu','Назван в честь судьи, который в 1966 году подтвердил тот самый гол'],
['dag',-1834,3137,130,150,46,8,1.4,'Şəhidlər Xiyabanı','Здесь говорят тише. Отсюда видно весь город'],
['goz',-1090,3349,95,120,18,34,.3,'Bakı Gözü','Колесо обозрения. Лучший вид на бухту после катера'],
['bulv',-505,1880,60,90,20,3,-.9,'Dənizkənarı Bulvar','Сюда приходят с шахматами, семечками и новостями']];
const seen=new Set((mem.get('sc')||'').split(','));let t=2;
const play=q=>{const [id,x,z,,R,h,th,a0,n,c]=q,g=H(x,z),P=(a,r,y)=>{const X=x+Math.cos(a)*r,Z=z+Math.sin(a)*r;return[X,Math.max(g+y,H(X,Z)+6),Z]};LIFE.film.run({shots:[{t:4.2,a:P(a0,R*1.15,h*1.25),b:P(a0+.35,R,h),l:[x,g+th*.7,z],m:[x,g+th,z],cap:n},{t:5,a:P(a0+1.2,R*.75,h*.6),b:P(a0+1.55,R*.62,h*.8),l:[x,g+th,z],m:[x,g+th*1.1,z],cap:c}]})};
return{L,play,tick:dt=>{t-=dt;if(t>0||still)return;t=.7;if(!ok())return;const w=where();for(const q of L)if(!seen.has(q[0])&&Math.hypot(w.x-q[1],w.z-q[2])<q[3]){seen.add(q[0]);mem.set('sc',[...seen].join(','));play(q);t=8;return}}}};
