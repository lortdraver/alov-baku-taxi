"""Where the plants of the modelled places stand: public/lm/leaf.json, for the setting «Кино» (it grows real foliage there)"""
import json,sys,math
import mb,pb,pc
OUT=[];CUR=[None]
Y=json.load(open('/home/claude/nbf/y15.json'))
def wrap(mod,name,kind,pick):
    f=getattr(mod,name,None)
    if f is None:return
    def g(M,*a,**k):
        if not getattr(M,'lod',0):
            q=pick(*a,**k)
            if q:OUT.append([M,kind]+q)
        return f(M,*a,**k)
    setattr(mod,name,g)
def bu(x,z,r,h,y=0,c=(86,112,60)):return[x,y,z,max(r,h*.8),*c]
def tr(x,z,h,r,y=0,c=(112,128,88),tr=0):return[x,y,z,h,r,0,0]
def cy(x,z,h,y=0):return[x,y,z,h,.8,0,0]
def cl(x,y,z,r,c,k=0):return[x,y,z,r,*c]
for m in(mb,pb,pc):
    wrap(m,'bush',1,bu) if 'bush' in m.__dict__ else 0

    wrap(m,'cypress',2,cy) if 'cypress' in m.__dict__ else 0
    wrap(m,'clump',0,cl) if 'clump' in m.__dict__ else 0
if __name__=='__main__':
    o={}
    for mod,n in [(pb,n) for n in pb.NAMES]+[(mb,n) for n in mb.NAMES]:
        a=len(OUT);M=mod.make(n,0);A=mod.SPEC[n][3] or 0;c,k=math.cos(A),math.sin(A);new=[[n,q[1],q[2]*c+q[4]*k,q[3],-q[2]*k+q[4]*c]+q[5:] for q in OUT[a:]];print(n,len(OUT)-a,'->',len(new),flush=True);OUT[a:]=new
    for q in OUT:o.setdefault(q[0],[]).append([round(v,2) for v in q[1:]])
    json.dump(o,open('/home/claude/alov-baku-taxi/public/lm/leaf.json','w'),separators=(',',':'))
