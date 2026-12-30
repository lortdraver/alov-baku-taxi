 
const gun=async b=>{const h=new Uint8Array(b,0,2);if(h[0]!==31||h[1]!==139)return b;if(!self.DecompressionStream){importScripts('https://cdn.jsdelivr.net/npm/fflate@0.8.2/umd/index.js');return fflate.gunzipSync(new Uint8Array(b)).slice().buffer}
 return new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()};
const build=(buf,at)=>{const dv=new DataView(buf),hl=dv.getUint32(at+4,true),hd=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,at+8,hl)));let o=at+8+hl;const M=[];
 for(const [n,ni,w,s] of hd.m){const v=new Int16Array(buf,o,n*10),c=new Uint8Array(buf,o,n*20);o+=n*20;const I=w===2?new Uint16Array(buf,o,ni):new Uint32Array(buf,o,ni);o+=ni*w;if(o%4)o+=4-o%4;M.push({n,ni,v,c,I,s})}
 const ins=new Float32Array(buf,o,hd.i*8);let nv=M[0].n,nt=M[0].ni;for(let i=0;i<hd.i;i++){const m=M[1+ins[i*8+6]];nv+=m.n;nt+=m.ni}
 let S=M[0].s;const mx=Math.max(...hd.lo.map(Math.abs),...hd.hi.map(Math.abs))+12;S=Math.max(S,mx/32700);
 const V=new Int16Array(nv*8),C=new Uint8Array(nv*4),X=nv<65536?new Uint16Array(nt):new Uint32Array(nt);let a=0,t=0;
 const put=(m,x,y,z,an,sx,sy,ao,id)=>{const ca=Math.cos(an),sa=Math.sin(an),k=m.s/S,v=m.v,c=m.c,X0=x/S,Y0=y/S,Z0=z/S;
  for(let i=0;i<m.n;i++){const p=i*10,q=(a+i)*8,e=v[p]*k*sx,f=v[p+2]*k;V[q]=X0+e*ca+f*sa;V[q+1]=Y0+v[p+1]*k*sy;V[q+2]=Z0-e*sa+f*ca;V[q+3]=v[p+3];
   if(id){let nx=v[p+4]/32000,nz=v[p+5]/32000,ny=1-Math.abs(nx)-Math.abs(nz);if(ny<0){const u=nx;nx=(1-Math.abs(nz))*(u<0?-1:1);nz=(1-Math.abs(u))*(nz<0?-1:1)}let rx=nx*ca+nz*sa,rz=-nx*sa+nz*ca;const l=Math.abs(rx)+Math.abs(ny)+Math.abs(rz);rx/=l;rz/=l;if(ny<0){const u=rx;rx=(1-Math.abs(rz))*(u<0?-1:1);rz=(1-Math.abs(u))*(rz<0?-1:1)}V[q+4]=rx*32000;V[q+5]=rz*32000;
    const g=v[p+3]>19?256*((id*7)%97):0;V[q+6]=v[p+6]+g;V[q+7]=v[p+7]}else{V[q+4]=v[p+4];V[q+5]=v[p+5];V[q+6]=v[p+6];V[q+7]=v[p+7]}
   const h=p*2+16,j=(a+i)*4;C[j]=c[h];C[j+1]=c[h+1];C[j+2]=c[h+2];C[j+3]=Math.min(255,c[h+3]*ao)}
  for(let i=0;i<m.ni;i++)X[t+i]=m.I[i]+a;a+=m.n;t+=m.ni};
 put(M[0],0,0,0,0,1,1,1,0);for(let i=0;i<hd.i;i++){const k=i*8;put(M[1+ins[k+6]],ins[k],ins[k+1],ins[k+2],ins[k+3],ins[k+4],ins[k+5],ins[k+7],i+1)}
 return{n:hd.n,V,C,X,S,lo:hd.lo,hi:hd.hi}};
const parts=new Map(),part=u=>{let p=parts.get(u);if(!p){p=fetch(u).then(r=>{if(!r.ok)throw new Error(r.status);return r.json()});p.catch(()=>parts.delete(u));parts.set(u,p);if(parts.size>3)parts.delete(parts.keys().next().value)}return p};
onmessage=async e=>{const d=e.data;try{const u=new URL(d.u,d.base).href;if(d.raw){const r=await fetch(u);if(!r.ok)throw new Error(r.status);const m=build(await gun(await r.arrayBuffer()),0);postMessage({id:d.id,m},[m.V.buffer,m.C.buffer,m.X.buffer]);return}const j=await part(u),t=atob(j[d.key]);if(d.key==='far')parts.delete(u);const y=new Uint8Array(t.length);for(let i=0;i<y.length;i++)y[i]=t.charCodeAt(i);const b=await gun(y.buffer);for(const at of d.at||[0]){const m=build(b,at);postMessage({id:d.id,m},[m.V.buffer,m.C.buffer,m.X.buffer])}}catch(x){postMessage({id:d.id,err:String(x)})}};
