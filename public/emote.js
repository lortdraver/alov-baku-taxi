 
const buildEmote=({T,S,city,hero,folk,LIFE,snd,$,toast,isFoot,busy,loadE,night,touch})=>{
 
const Q=[['Салам',5,2.6,8],['Танец',11,60,14],['Медленный танец',12,60,13],['Лезгинка',13,60,13],['Дурачиться',14,40,10],['Хлопать',15,5,13],['Ура!',16,4,13],['Не знаю',17,3,2],['Смех',21,4.5,10],['Селфи',18,7,0],['Звонок',19,16,0],['Потянуться',20,5,0],['На корточки',9,90,0],['Пить чай',10,5,0]];
const SAY={dance:[['Afərin! Oyna, qaqa!','Молодец! Танцуй, брат!'],['Ay maşallah!','Ай, машаллах!'],['Əla oynayır!','Классно танцует!'],['Çal-çağır!','Гуляем!']],silly:[['Ha-ha! Bu nədir?','Ха-ха! Это что?'],['Qaqa, sən artistsən!','Брат, ты артист!']],hello:[['Salam!','Салам!'],['Salam, necəsən?','Салам, как ты?']],selfie:[['Məni də çək!','И меня сними!'],['Gözəl alındı?','Красиво вышло?']]};
const pick=l=>l[Math.floor(Math.random()*l.length)];let on=null,left=0,rt=0,mt=0,mi=0,tip=0,tipT=0,known=new Set();
const ph=new T.Mesh((()=>{const g=new T.BoxGeometry(.012,.155,.074);return g})(),new T.MeshPhongMaterial({color:0x14171b,shininess:90,specular:0x667788}));ph.matrixAutoUpdate=false;ph.visible=false;S.add(ph);const PM=new T.Matrix4(),PO=new T.Matrix4().makeRotationX(.35);PO.setPosition(-.02,-.05,.0);
const learn=async()=>{const b=hero.body,n=LIFE.SK[LIFE.skin][1];if(b.more)return true;try{b.learn(await loadE(n));return true}catch(e){return false}};
const stop=()=>{if(!on)return;on=null;hero.emo=0;hero.gesture(-1);ph.visible=false};
const go=async q=>{if(!isFoot()||busy())return;if(q[1]>10&&!(await learn())){toast('Движение не загрузилось');return}if(!isFoot()||busy())return;hero.v=0;hero.h=hero.yaw+(q[1]===18?.5:Math.PI-.35);hero.gesture(q[1],q[2]);on=[...q];hero.emo=q[1];left=q[2];rt=.6;mt=0;mi=0};
const panel=()=>{if(!isFoot()||busy())return;learn();LIFE.open({who:'Эмоции',az:'',ru:'',at:null,any:1,grid:1,life:20,opts:Q.map(q=>[q[0],()=>go(q)])})};
const b=document.createElement('button');b.id='bemo';b.textContent='Эмоции';b.hidden=true;b.onclick=panel;$('tools').insertBefore(b,$('bsound'));
addEventListener('keydown',e=>{if(e.code==='KeyB'&&!e.repeat&&!$('hud').hidden)panel()});
 
const BEAT={11:[[0,95,.16],[2,240,.07],[3,95,.12],[4,240,.07]],12:[[0,90,.13],[3,220,.06]],13:[[0,90,.19],[1,260,.08],[2,260,.09],[3,110,.17],[4,260,.09],[5,300,.08]],14:[[0,100,.14],[2,330,.07],[4,280,.08]]},STEP={11:.17,12:.25,13:.115,14:.15};
const tick=dt=>{const f=isFoot();b.hidden=!f||busy();city.PPL.DAYK.value=1-.82*night();if(!on){return}if(!f||busy()||hero.v>.7||hero.kn>0||hero.busy()<0&&left<on[2]-.5){stop();return}left-=dt;if(left<=0){stop();return}
 const g=on[1],dance=g>=11&&g<=14;if(BEAT[g]){mt-=dt;if(mt<0){mt+=STEP[g];for(const [i,fq,v] of BEAT[g])if(i===mi%6)snd.click(fq,v>.1?.13:.05,v,v>.1?'sine':'triangle');mi++}}
 if(g===18||g===19){hero.updateMatrixWorld();ph.visible=true;ph.matrix.copy(hero.matrixWorld).multiply(hero.hand(PM)).multiply(PO);if(g===18&&left<on[2]-2.2&&!on.shot){on.shot=1;LIFE.flash()}}else ph.visible=false;
 rt-=dt;if(rt<0&&(on[3]||g===18)){rt=1.1;let n=0;for(const c of folk){if(!c.s||c.fl||c.run>0||c.x>1e5)continue;const d=Math.hypot(c.x-hero.px,c.z-hero.pz);if(d>9)continue;n++;if(c.rx||Math.random()>.55)continue;const m=dance?(g===14?pick([10,10,14]):pick([13,13,14,10])):on[3];if(m)LIFE.react(c,m,dance?5+Math.random()*5:3);if(Math.random()<.35)LIFE.say(c,pick(dance?(g===14?SAY.silly:SAY.dance):g===18?SAY.selfie:g===5?SAY.hello:SAY.dance),2.6)}
  if(dance&&n>=3){tipT+=1.1;if(tipT>6&&tip<6){tipT=0;tip+=1;LIFE.pay(1,'за танец')}}}if(tip>0&&!dance)tip=Math.max(0,tip-dt*.02)};
return{tick,go,stop,panel,Q,get on(){return on}}};
