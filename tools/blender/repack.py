"""Пересобирает отдельные модели из mb.py, не трогая остальные: python3 repack.py asan6 mnoy
   (ao собрать заранее: g++ -O3 -fopenmp ao.cpp -o ao). Меняет near16.json, far.json, list.json и копии для телефона m/lm/f."""
import sys,os,json,gzip,base64
import mb
from pk import pack
PUB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','public');L=json.load(open(PUB+'/lm/list.json'));N=json.load(open(PUB+'/lm/near16.json'));raw=base64.b64decode(json.load(open(PUB+'/lm/far.json'))['far']);far=gzip.decompress(raw) if raw[:2]==b'\x1f\x8b' else raw
E={e['n']:e for e in L['L']};new={}
for n in sys.argv[1:]:
    M=mb.make(n,0);hd,b=pack(M);o=gzip.decompress(base64.b64decode(N[n]));print(n,'near',len(o),'->',len(b),E[n]['lo'],hd['lo'],E[n]['hi'],hd['hi']);N[n]=base64.b64encode(gzip.compress(b,9,mtime=0)).decode();_,c=pack(mb.make(n,1));new[n]=c;E[n].update(lo=hd['lo'],hi=hd['hi'],sol=[[round(v*10) for q in p for v in q] for p in M.sol]);open(PUB+'/m/lm/f/'+n+'.bin','wb').write(gzip.compress(c,9,mtime=0))
out=b''
for e in sorted((e for e in L['L'] if 'q' not in e),key=lambda e:e['f'][0]):
    a,k=e['f'];c=new.get(e['n'],far[a:a+k]);out+=b'\0'*(-len(out)%4);e['f']=[len(out),len(c)];out+=c
json.dump(N,open(PUB+'/lm/near16.json','w'),separators=(',',':'));json.dump(dict(far=base64.b64encode(gzip.compress(out,9,mtime=0)).decode()),open(PUB+'/lm/far.json','w'),separators=(',',':'));json.dump(L,open(PUB+'/lm/list.json','w'),separators=(',',':'),ensure_ascii=False);print(len(far),len(out))
