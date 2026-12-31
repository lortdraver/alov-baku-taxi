"""Модели из places_bl.py -> файлы игры: public/lm/near15.json, far.json, list.json и лёгкие копии для телефона public/m/lm/f.
   python places_pk.py   (ao собрать заранее: g++ -O3 -fopenmp ao.cpp -o ao). Можно запускать повторно: старые записи заменяются."""
import sys,os,json,gzip,base64
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);os.chdir(HERE)
import places_bl as B,nk,types
sys.modules.setdefault('nb',types.ModuleType('nb'));import pk
PUB=os.path.join(HERE,'..','..','public');P=15
# height of the ground floor above the sea, as the game has it there
Y=dict(metrotm=98.62,elmhall=117.2)
def model(H,name,lod):
    M=nk.Model(name,*H.at,lod);seen={}
    for l,n,V,f in B.tris(H):
        for p,uv,c in V:
            k=(f,tuple(round(v,3) for v in p),tuple(round(v,2) for v in n),tuple(round(v,3) for v in uv),c);i=seen.get(k)
            if i is None:i=seen[k]=len(M.P);M.P.append(p);M.N.append(n);M.U.append(uv);M.L.append(l);M.C.append(c)
            M.I.append(i)
    return M
# the shade is taken a little inside each face: its corners are often hidden behind a pilaster or a moulding, and the whole wall went black
_ao=pk.ao
def ao(P,N,I,mx):
    T=I.reshape(-1,3);c=P[T].mean(1);s=np.zeros_like(P);k=np.zeros(len(P))
    for j in range(3):np.add.at(s,T[:,j],c);np.add.at(k,T[:,j],1)
    return np.maximum(_ao((P*.55+s/np.maximum(k,1)[:,None]*.45).astype(np.float32),N,I,mx),.34)
pk.ao=ao
R=B.build();lj=json.load(open(PUB+'/lm/list.json'));raw=base64.b64decode(json.load(open(PUB+'/lm/far.json'))['far']);far=gzip.decompress(raw) if raw[:2]==b'\x1f\x8b' else raw
old=[e for e in lj['L'] if e['p']==P]
if old:far=far[:min(e['f'][0] for e in old)]
lj['L']=[e for e in lj['L'] if e['p']!=P];near={}
for n,(a,b) in R.items():
    M=model(a,n,0);hd,z=pk.pack(M);near[n]=base64.b64encode(gzip.compress(z,9,mtime=0)).decode();m=model(b,n,1);_,c=pk.pack(m);far+=b'\0'*(-len(far)%4);at=[len(far),len(c)];far+=c
    w,d,cx,cy=a.sol;import math;t=a.root.rotation_euler[2];S=[]
    for u,v in((-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)):u+=cx;v+=cy;S+=[round((u*math.cos(t)-v*math.sin(t))*10),round(-(u*math.sin(t)+v*math.cos(t))*10)]
    lj['L'].append(dict(n=n,x=hd['x'],z=hd['z'],lo=hd['lo'],hi=hd['hi'],sol=[S],f=at,p=P,y=Y[n]))
    os.makedirs(PUB+'/m/lm/f',exist_ok=True);open(PUB+'/m/lm/f/'+n+'.bin','wb').write(gzip.compress(c,9,mtime=0))
    print(n,'near tris',len(M.I)//3,'verts',len(M.P),len(near[n])//1000,'KB | far tris',len(m.I)//3,len(c)//1000,'KB',hd['lo'],hd['hi'])
json.dump(near,open(PUB+'/lm/near15.json','w'),separators=(',',':'));json.dump(dict(far=base64.b64encode(gzip.compress(far,9,mtime=0)).decode()),open(PUB+'/lm/far.json','w'),separators=(',',':'));json.dump(lj,open(PUB+'/lm/list.json','w'),separators=(',',':'),ensure_ascii=False)
