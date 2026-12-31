"""Packs pb.py (Port Baku, Crescent, the old house) into public/lm: near17.json; the five plain models they replace go away"""
import json,gzip,base64,subprocess,sys
import pb
import pk,numpy as np
from pk import pack
FL=[0];_ao=pk.ao
pk.ao=lambda *a:np.maximum(_ao(*a),FL[0])
G='/home/claude/alov-baku-taxi';PUB=G+'/public/lm';BASE='df7cf83';OUT=('crescent','crmall','portm','port1','port2','city1')
Y=json.load(open('/home/claude/nbf/y15.json'))
old=lambda f:json.loads(subprocess.check_output(['git','-C',G,'show',BASE+':public/lm/'+f]));L=old('list.json');far=base64.b64decode(old('far.json')['far']);far=gzip.decompress(far) if far[:2]==b'\x1f\x8b' else far
L['L']=[e for e in L['L'] if e['n'] not in OUT];keep=b''
for e in sorted((e for e in L['L'] if 'q' not in e and 'f' in e),key=lambda e:e['f'][0]):a,n=e['f'];keep+=b'\0'*(-len(keep)%4);e['f']=[len(keep),n];keep+=far[a:a+n]
far=keep;near={}
for n in pb.NAMES:
    FL[0]={'oldh':.72,'cmall':.62,'pbmall':.4,'cpark':.62,'ppark':.62}.get(n,.3);M=pb.make(n,0);hd,b=pack(M);z=gzip.compress(b,9,mtime=0);near[n]=base64.b64encode(z).decode();_,c=pack(pb.make(n,1));far+=b'\0'*(-len(far)%4);at=[len(far),len(c)];far+=c
    L['L'].append(dict(n=n,x=hd['x'],z=hd['z'],lo=hd['lo'],hi=hd['hi'],sol=[[round(v*10) for q in p for v in q] for p in M.sol],f=at,p=17,y=Y[n]));L['hid']+=[i for i in pb.SPEC[n][4] if i not in L['hid']];print(n,hd['lo'],hd['hi'],len(z)//1000,'KB',flush=True)
import pc
L['grn']=[list(g) for g in pc.GREEN]
json.dump(near,open(PUB+'/near17.json','w'),separators=(',',':'));json.dump(dict(far=base64.b64encode(gzip.compress(far,9,mtime=0)).decode()),open(PUB+'/far.json','w'),separators=(',',':'));json.dump(L,open(PUB+'/list.json','w'),separators=(',',':'),ensure_ascii=False)
