# glyphs of the signs, from an open font, triangulated
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
import glob
from nk import area,ear
f=['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
F=TTFont(f[0])
if 'fvar' in F:F=instantiateVariableFont(F,{a.axisTag:(800 if a.axisTag=='wght' else a.defaultValue) for a in F['fvar'].axes})
cm=F.getBestCmap();gs=F.getGlyphSet();em=getattr(F['OS/2'],'sCapHeight',0) or 1493
def cont(ch):
    p=DecomposingRecordingPen(gs);gs[cm[ord(ch)]].draw(p);R=[];c=[]
    for o,a in p.value:
        if o=='moveTo':c=[a[0]]
        elif o=='lineTo':c.append(a[0])
        elif o=='qCurveTo':
            P=list(a);s=c[-1]
            for i in range(len(P)-1):
                q=P[i];e=P[i+1] if i==len(P)-2 else ((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2)
                for k in(1,2,3) if len(P)<4 else (1,2):n=3 if len(P)<4 else 2;t=k/n;c.append(tuple((1-t)**2*s[j]+2*t*(1-t)*q[j]+t*t*e[j] for j in(0,1)))
                s=e
        elif o=='curveTo':
            s=c[-1]
            for k in(1,2,3,4):t=k/4;c.append(tuple((1-t)**3*s[j]+3*t*(1-t)**2*a[0][j]+3*t*t*(1-t)*a[1][j]+t**3*a[2][j] for j in(0,1)))
        elif o in('closePath','endPath'):
            q=[]
            for v in c:
                v=(round(v[0]/em,3),round(v[1]/em,3))
                if not q or v!=q[-1]:q.append(v)
            if q[0]==q[-1]:q.pop()
            if len(q)>2:R.append(q)
    return R
def inside(p,r):
    k=False
    for a,b in zip(r,r[1:]+r[:1]):
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]:k=not k
    return k
G={}
for ch in sorted(set("ORBİTA LC WAIKIKI McDonald's NEFTÇİLƏR TİCARƏT MƏRKƏZİ NEW YORKER KFC MIAMED QIZIL LOMBARD VTB BANK")):
    ad=gs[cm[ord(ch)]].width/em;R=cont(ch) if ch!=' ' else [];V=[];T=[];E=[]
    out=[r for r in R if sum(inside(r[0],q) for q in R if q is not r)%2==0]
    import itertools
    def bridge(poly,h,i,rank):
        H=h[i]
        def ok(j):
            a,b=H,poly[j]
            for s in (poly,h):
                for u,v in zip(s,s[1:]+s[:1]):
                    if b in(u,v) or a in(u,v):continue
                    o=lambda x,y,z:(y[0]-x[0])*(z[1]-x[1])-(y[1]-x[1])*(z[0]-x[0])
                    if o(a,b,u)*o(a,b,v)<=0 and o(u,v,a)*o(u,v,b)<=0:return False
            return True
        c=sorted([k for k in range(len(poly)) if ok(k)],key=lambda k:(poly[k][0]-H[0])**2+(poly[k][1]-H[1])**2)
        if rank>=len(c):return None
        j=c[rank];return poly[:j+1]+h[i:]+h[:i+1]+poly[j:]
    tar=lambda p,ts:sum(abs((p[t[1]][0]-p[t[0]][0])*(p[t[2]][1]-p[t[0]][1])-(p[t[1]][1]-p[t[0]][1])*(p[t[2]][0]-p[t[0]][0]))/2 for t in ts if len(t)==3)
    for r in out:
        r=r if area(r)>0 else r[::-1];E.append(r);hs=[h if area(h)<0 else h[::-1] for h in R if h not in out and inside(h[0],r)];E+=hs
        want=area(r)+sum(area(h) for h in hs);best=None
        for ch2 in itertools.product(range(4),repeat=2*len(hs)):
            p=list(r)
            for q,h in enumerate(hs):
                e=[max,min,max,min][ch2[2*q]];ax=[0,0,1,1][ch2[2*q]];i=e(range(len(h)),key=lambda k:h[k][ax]);p=bridge(p,h,i,ch2[2*q+1])
                if p is None:break
            if p is None:continue
            ts=[x for x in ear(p) if len(x)==3];d=abs(tar(p,ts)-want)
            if best is None or d<best[0]:best=(d,p,ts)
            if d<.004:break
        if best[0]>.004:print('rough',ch,best[0])
        k=len(V);V+=best[1];T+=[tuple(k+q for q in x) for x in best[2]]
    # face the front
    T=[t if (V[t[1]][0]-V[t[0]][0])*(V[t[2]][1]-V[t[0]][1])-(V[t[1]][1]-V[t[0]][1])*(V[t[2]][0]-V[t[0]][0])>0 else (t[0],t[2],t[1]) for t in T]
    G[ch]=(round(ad,3),V,T,E)
open('glyphs.py','w').write('G='+repr(G).replace(', ',','))
import os;print(len(G),os.path.getsize('glyphs.py'))
