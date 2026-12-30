"""Лёгкий набор файлов для телефона: public/m/. Запускать каждый раз, когда меняются public/tex, public/lm/*.jpg, public/ppl/*.webp или public/cars.json:
   python3 tools/phone.py   (нужен Pillow)
Телефон берёт файлы отсюда, компьютер — обычные. Кто что берёт, решает public/gfx.js."""
import json,os,glob
from PIL import Image
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
def small(src,k,q):
    d=os.path.join(P,'m',src);os.makedirs(os.path.dirname(d),exist_ok=True);im=Image.open(os.path.join(P,src));im=im.resize((max(1,int(im.width*k)),max(1,int(im.height*k))),Image.LANCZOS)
    if src.endswith('.jpg'):im.convert('RGB').save(d,quality=q,optimize=True,progressive=True)
    elif src.endswith('.webp'):im.save(d,quality=q,method=6)
    else:im.save(d,optimize=True)
for f in sorted(glob.glob(P+'/tex/*')):small('tex/'+os.path.basename(f),.5,80)
for f in sorted(glob.glob(P+'/ppl/*.webp')):small('ppl/'+os.path.basename(f),.5,82)
small('lm/c.jpg',.5,82);small('lm/n.jpg',.5,82)
C=json.load(open(P+'/cars.json'));o={}
for k,c in C.items():
    c=dict(c)
    # средней модели нет у одной машины: ей оставлена подробная
    if 'm' in c:c.pop('b');c.pop('w',None)
    elif len(json.dumps(c['b']))<60000:c.pop('w',None)
    o[k]=c
json.dump(o,open(P+'/m/cars.json','w'),separators=(',',':'))
n=lambda d:sum(os.path.getsize(os.path.join(r,f)) for r,_,l in os.walk(d) for f in l)
print('m/',round(n(P+'/m')/1e6,1),'МБ')
# известные здания: одна большая посылка разрезана по одному файлу на здание, чтобы телефон брал только ближние
import base64,gzip
L=[e for e in json.load(open(P+'/lm/list.json'))['L'] if 'q' not in e];b=base64.b64decode(json.load(open(P+'/lm/far.json'))['far']);b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b
L.sort(key=lambda e:e['f'][0]);os.makedirs(P+'/m/lm/f',exist_ok=True)
for i,e in enumerate(L):
    z=L[i+1]['f'][0] if i+1<len(L) else len(b)
    open(f"{P}/m/lm/f/{e['n']}.bin",'wb').write(gzip.compress(b[e['f'][0]:z],9,mtime=0))
print('зданий',len(L),round(n(P+'/m/lm/f')/1e6,1),'МБ')
