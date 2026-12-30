/* Two games in one: what a phone gets and what a computer gets. Everything that is heavy is decided here and nowhere else.
   NEW PLACES: build them once, then look at GFXP.phone: fewer segments, no small parts, a shorter distance. The phone's own smaller files lie in m/ and are made by tools/phone.py. */
const GFXP=(()=>{const get=k=>{try{return localStorage.getItem('alov-'+k)}catch(e){return null}},phone=matchMedia('(pointer:coarse)').matches;
/* a phone that was thrown out by its browser last time gets less this time */
const lean=phone?Math.min(2,(+get('lean')||0)+(get('run')==='1'?1:0)):0,weak=phone&&((navigator.deviceMemory||8)<=3||(navigator.hardwareConcurrency||8)<=4),own=get('gfx');
let lvl=own===null||own===''?phone?weak?0:1:2:+own||0;if(lean>1)lvl=0;else if(lean===1)lvl=Math.min(lvl,1);
/* far: how far quarters are drawn; near: small things; folk: passers-by at once; kinds: different people; cars: share of traffic; pix: sharpness; ms: smoothing of edges; lm: size of the wall pictures of the landmarks */
const PH=[{far:380,near:200,folk:34,kinds:6,cars:.6,pix:1,ms:0,lm:256,lmd:0,fac:256,gnd:256,total:9.2e6},{far:500,near:250,folk:52,kinds:8,cars:.8,pix:1.5,ms:0,lm:256,lmd:70,fac:384,gnd:384,total:9.8e6},{far:620,near:300,folk:70,kinds:12,cars:1,pix:2,ms:4,lm:256,lmd:180,fac:512,gnd:384,total:11e6}],
 PC=[{far:760,near:360,folk:130,kinds:18,cars:.8,pix:1.25,ms:2,lm:512,lmd:380,gnd:512,total:17.8e6},{far:900,near:430,folk:190,kinds:18,cars:1,pix:1.6,ms:4,lm:512,lmd:460,gnd:768,total:17.8e6},{far:900,near:430,folk:190,kinds:18,cars:1,pix:2,ms:4,lm:512,lmd:460,gnd:768,total:17.8e6}];
return Object.assign({phone,lvl,lean,dir:phone?'m/':''},(phone?PH:PC)[lvl]||(phone?PH:PC)[1])})();
