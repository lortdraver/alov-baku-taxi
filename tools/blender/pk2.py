"""Packs mb.py (Bravo, metro halls, ASAN centres) into public/lm: near16.json, and their light twins into far.json"""
import json,gzip,base64,subprocess,sys
import mb
from pk import pack
G='/home/claude/alov-baku-taxi';PUB=G+'/public/lm';BASE='ce77405'
Y=json.load(open('/home/claude/nbf/y15.json'))
old=lambda f:json.loads(subprocess.check_output(['git','-C',G,'show',BASE+':public/lm/'+f]));L=old('list.json');far=base64.b64decode(old('far.json')['far']);far=gzip.decompress(far) if far[:2]==b'\x1f\x8b' else far;near={}
for n in mb.NAMES:
    M=mb.make(n,0);hd,b=pack(M);z=gzip.compress(b,9,mtime=0);near[n]=base64.b64encode(z).decode();_,c=pack(mb.make(n,1));far+=b'\0'*(-len(far)%4);at=[len(far),len(c)];far+=c
    L['L'].append(dict(n=n,x=hd['x'],z=hd['z'],lo=hd['lo'],hi=hd['hi'],sol=[[round(v*10) for q in p for v in q] for p in M.sol],f=at,p=16,**({'y':Y[n]} if n in Y else {})));L['hid']+=mb.SPEC[n][4];print(n,hd['lo'],hd['hi'],len(z)//1000,'KB',flush=True)
json.dump(near,open(PUB+'/near16.json','w'),separators=(',',':'));json.dump(dict(far=base64.b64encode(gzip.compress(far,9,mtime=0)).decode()),open(PUB+'/far.json','w'),separators=(',',':'));json.dump(L,open(PUB+'/list.json','w'),separators=(',',':'),ensure_ascii=False)
