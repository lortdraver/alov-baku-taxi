 
let BRT=performance.now();const BRC=new MessageChannel(),BRQ=[];BRC.port1.onmessage=()=>{BRT=performance.now();const f=BRQ.shift();f&&f()};
const BR=()=>performance.now()-BRT>45,BRK=()=>new Promise(r=>{BRQ.push(r);BRC.port2.postMessage(0)});
 
const SLIM=(()=>{
const drop=function(){this.array=null;this.onUploadCallback=()=>{}};
 
const small=(T,a,K,f)=>{const n=a.count,s=a.array,o=new K(n*4);for(let i=0;i<n;i++)for(let k=0;k<3;k++)o[i*4+k]=Math.round(s[i*3+k]*f);return new T.InterleavedBufferAttribute(new T.InterleavedBuffer(o,4),3,0,true)};
const plain=a=>a&&!a.isInterleavedBufferAttribute&&a.itemSize===3&&a.array instanceof Float32Array&&a.version===0;
const pack=(T,g)=>{const n=g.attributes.normal,c=g.attributes.color;if(plain(n))g.setAttribute('normal',small(T,n,Int8Array,127));if(plain(c)){const s=c.array;let ok=true;for(let i=0;i<s.length;i++)if(s[i]>1||s[i]<0){ok=false;break}if(ok)g.setAttribute('color',small(T,c,Uint8Array,255))}return g};
const free=g=>{if(!g.boundingSphere)g.computeBoundingSphere();if(!g.boundingBox)g.computeBoundingBox();for(const k in g.attributes){const a=g.attributes[k],b=a.isInterleavedBufferAttribute?a.data:a;if(b.usage===35044)b.onUploadCallback=drop}if(g.index)g.index.onUploadCallback=drop;g.slim=1;return g};
 
const tex=t=>{t.onUpdate=()=>{const i=t.image;t.onUpdate=null;if(!i)return;if(i.data)t.image={data:null,width:i.width,height:i.height,depth:i.depth};else if(i.getContext){t.image={width:i.width,height:i.height};i.width=i.height=0}else t.image={width:i.width,height:i.height}};return t};
return{geo:(T,g)=>free(pack(T,g)),free,tex,
 sweep(T,root,skip){root.traverse(o=>{const g=o.geometry;if(!g||g.slim||!o.isMesh||o.isInstancedMesh||o.isSkinnedMesh||!g.attributes.position||g.attributes.position.count<1500||!g.attributes.position.array)return;for(let p=o;p;p=p.parent)if(skip.includes(p))return;for(const k in g.attributes){const a=g.attributes[k],b=a.data||a;if(b.version>0||b.usage!==35044)return}free(pack(T,g))})}}})();
