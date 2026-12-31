# small building kit: metres, x east, y up, z south; a wall polygon runs so that (-dz,dx) points outward
import math,random
from math import sin,cos,pi,hypot,atan2,sqrt
TILE=[2.4,3,1,1.8,3,2.4,1,4,2,2,2.4,3,2.4,1,2,3]
ASH,OLD,GRC,GRAN,PLAS,ALU,CARP,ROOF,CLAY,MET,TRAV,CONC,STEP,WOOD,RUST,BRON=range(16)
W3=(255,255,255)
sub=lambda a,b:(a[0]-b[0],a[1]-b[1],a[2]-b[2])
cross=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(a):l=sqrt(a[0]**2+a[1]**2+a[2]**2) or 1;return(a[0]/l,a[1]/l,a[2]/l)
dist=lambda a,b:sqrt(sum((a[i]-b[i])**2 for i in range(3)))
class Mesh:
    def __init__(s):s.P=[];s.N=[];s.U=[];s.L=[];s.C=[];s.I=[]
    def poly(s,ps,lay,c=W3,uv=None,n=None):
        if n is None:
            n=(0,0,0)
            for i in range(1,len(ps)-1):q=cross(sub(ps[i],ps[0]),sub(ps[i+1],ps[0]));n=(n[0]+q[0],n[1]+q[1],n[2]+q[2])
            n=unit(n)
        if uv is None:
            t=TILE[lay] if lay<16 else 1
            if abs(n[1])>.75:uv=[(p[0]/t,p[2]/t) for p in ps]
            else:l=hypot(n[0],n[2]) or 1;ux,uz=n[2]/l,-n[0]/l;uv=[((p[0]*ux+p[2]*uz)/t,p[1]/t) for p in ps]
        k=len(s.P);s.P+=list(ps);s.N+=[n]*len(ps);s.U+=list(uv);s.L+=[lay]*len(ps);s.C+=[c]*len(ps)
        for i in range(1,len(ps)-1):s.I+=[k,k+i,k+i+1]
    def quad(s,a,b,c,d,lay,col=W3,uv=None,n=None):
        if lay<16 and s.split:
            l=max(dist(a,b),dist(d,c));h=max(dist(b,c),dist(a,d))
            if min(l,h)>2.4 and max(l,h)>6.5:
                nx=min(24,max(1,round(l/4.5)));ny=min(24,max(1,round(h/4.5)));mix=lambda p,q,t:tuple(p[i]+(q[i]-p[i])*t for i in range(len(p)))
                P=lambda Q,u,v:mix(mix(Q[0],Q[1],u),mix(Q[3],Q[2],u),v)
                for i in range(nx):
                    for j in range(ny):
                        K=[(i/nx,j/ny),((i+1)/nx,j/ny),((i+1)/nx,(j+1)/ny),(i/nx,(j+1)/ny)];s.poly([P([a,b,c,d],*k) for k in K],lay,col,[P(uv,*k) for k in K] if uv else None,n)
                return
        s.poly([a,b,c,d],lay,col,uv,n)
    split=True
class Model(Mesh):
    def __init__(s,name,ax,az,lod=0):super().__init__();s.name=name;s.ax=ax;s.az=az;s.lod=lod;s.mods={};s.mlist=[];s.inst=[];s.sol=[]
    def mod(s,key,f):
        if key not in s.mods:m=Mesh();m.split=False;f(m);s.mods[key]=len(s.mlist);s.mlist.append(m)
        return s.mods[key]
    def put(s,m,x,y,z,ang,sx=1,sy=1,c=W3):s.inst.append((m,x,y,z,ang,sx,sy,c))
area=lambda p:sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))/2
def orient(p):return [tuple(q) for q in (p[::-1] if area(p)>0 else p)]
def offset(p,d):
    r=[];n=len(p)
    for i in range(n):
        a,b,c=p[i-1],p[i],p[(i+1)%n];u=(b[0]-a[0],b[1]-a[1]);v=(c[0]-b[0],c[1]-b[1]);lu=hypot(*u) or 1;lv=hypot(*v) or 1
        n1=(-u[1]/lu,u[0]/lu);n2=(-v[1]/lv,v[0]/lv);k=max(1+n1[0]*n2[0]+n1[1]*n2[1],.35);r.append((b[0]+(n1[0]+n2[0])*d/k,b[1]+(n1[1]+n2[1])*d/k))
    return r
def rect(cx,cz,w,d,a=0):c,s=cos(a),sin(a);return orient([(cx+u*c+v*s,cz-u*s+v*c) for u,v in[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]])
def ear(p):
    V=list(range(len(p)));out=[];sg=1 if area(p)>0 else -1;g=0;cr=lambda a,b,c:((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))*sg
    while len(V)>3 and g<5000:
        g+=1
        for i in range(len(V)):
            A,B,C=V[i-1],V[i],V[(i+1)%len(V)];a,b,c=p[A],p[B],p[C]
            if cr(a,b,c)<=1e-9 or any(p[k] not in(a,b,c) and cr(a,b,p[k])>=-1e-9 and cr(b,c,p[k])>=-1e-9 and cr(c,a,p[k])>=-1e-9 for k in V if k not in(A,B,C)):continue
            out.append((A,B,C));V.pop(i);break
        else:V.pop(0)
    out.append(tuple(V));return out
def cap(M,p,y,lay=ROOF,c=(170,162,148),down=False):
    k=len(M.P);t=TILE[lay] if lay<16 else 1
    for a in p:M.P.append((a[0],y,a[1]));M.N.append((0,-1 if down else 1,0));M.U.append((a[0]/t,a[1]/t));M.L.append(lay);M.C.append(c)
    for a,b,d in ear(p):
        A,B,C=p[a],p[b],p[d];up=(B[1]-A[1])*(C[0]-A[0])-(B[0]-A[0])*(C[1]-A[1])>0;M.I+=[k+a,k+b,k+d] if up!=down else [k+a,k+d,k+b]
def ring(M,p,y0,y1,lay,c=W3):
    for i in range(len(p)):plain(M,p[i],p[(i+1)%len(p)],y0,y1-y0,lay,c)
def plain(M,a,b,y,h,lay,c=W3):M.quad((a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+h,b[1]),(a[0],y+h,a[1]),lay,c)
def mould(M,p,prof,lay,c=W3):
    R=[(offset(p,o),h) for o,h in prof]
    for (A,h0),(B,h1) in zip(R,R[1:]):
        for i in range(len(p)):j=(i+1)%len(p);M.quad((A[i][0],h0,A[i][1]),(A[j][0],h0,A[j][1]),(B[j][0],h1,B[j][1]),(B[i][0],h1,B[i][1]),lay,c)
def box(M,cx,y0,cz,w,h,d,a,lay,c=W3,bottom=False):
    p=rect(cx,cz,w,d,a);ring(M,p,y0,y0+h,lay,c);cap(M,p,y0+h,lay,c)
    if bottom:cap(M,p,y0,lay,c,True)
def lbox(M,s0,s1,h0,h1,o0,o1,lay,c=W3,f='fltb'):
    q=M.quad
    if 'f' in f:q((s0,h0,o1),(s1,h0,o1),(s1,h1,o1),(s0,h1,o1),lay,c)
    if 'l' in f:q((s0,h0,o0),(s0,h0,o1),(s0,h1,o1),(s0,h1,o0),lay,c);q((s1,h0,o1),(s1,h0,o0),(s1,h1,o0),(s1,h1,o1),lay,c)
    if 't' in f:q((s0,h1,o1),(s1,h1,o1),(s1,h1,o0),(s0,h1,o0),lay,c)
    if 'b' in f:q((s0,h0,o0),(s1,h0,o0),(s1,h0,o1),(s0,h0,o1),lay,c)
def glass(M,s0,s1,h0,h1,o,lay=22,nu=1,nv=1,c=W3):M.quad((s0,h0,o),(s1,h0,o),(s1,h1,o),(s0,h1,o),lay,c,[(.01,.01),(nu-.01,.01),(nu-.01,nv-.01),(.01,nv-.01)],(0,0,1))
def edges(p):
    for i in range(len(p)):a,b=p[i],p[(i+1)%len(p)];yield i,a,b,hypot(b[0]-a[0],b[1]-a[1]),atan2(-(b[1]-a[1]),b[0]-a[0])
def hole(M,w,h,s0,s1,h0,h1,mat,c,d=.25,arch=0,lod=0):
    """a wall w by h with one opening and its reveals; arch: rise of a round top"""
    uv=lambda s,y:(s/TILE[mat],y/TILE[mat]);n=(0,0,1);q=lambda a,b,e,g:M.quad((a,b,0),(e,b,0),(e,g,0),(a,g,0),mat,c,[uv(a,b),uv(e,b),uv(e,g),uv(a,g)],n) if e-a>.01 and g-b>.01 else 0
    q(0,0,w,h0);q(0,h0,s0,h);q(s1,h0,w,h);r=(s1-s0)/2;m=(s0+s1)/2
    if arch:
        k=4 if lod else 8;A=[(m-cos(pi*i/k)*r,h1+sin(pi*i/k)*r) for i in range(k+1)]
        for a,b in zip(A,A[1:]):
            M.quad((a[0],a[1],0),(b[0],b[1],0),(b[0],h,0),(a[0],h,0),mat,c,[uv(*a),uv(*b),uv(b[0],h),uv(a[0],h)],n);M.quad((a[0],a[1],-d),(b[0],b[1],-d),(b[0],b[1],0),(a[0],a[1],0),mat,c)
    else:q(s0,h1,s1,h);M.quad((s0,h1,-d),(s1,h1,-d),(s1,h1,0),(s0,h1,0),mat,c)
    M.quad((s0,h0,0),(s0,h0,-d),(s0,h1,-d),(s0,h1,0),mat,c);M.quad((s1,h0,-d),(s1,h0,0),(s1,h1,0),(s1,h1,-d),mat,c);M.quad((s0,h0,0),(s1,h0,0),(s1,h0,-d),(s0,h0,-d),mat,c)
    if arch:
        ps=[(s0,h0,-d),(s1,h0,-d)]+[(a[0],a[1],-d) for a in A[::-1]];M.poly(ps,22,W3,[((p[0]-s0)/(2*r)*.98+.01,(p[1]-h0)/(h1+r-h0)*.98+.01) for p in ps],n)
def frame(M,s0,s1,h0,h1,o,c,v=(.5,),hz=(),w=.07):
    q=lambda a,b,e,g:M.quad((a,b,o),(e,b,o),(e,g,o),(a,g,o),MET,c,None,(0,0,1));q(s0,h0,s0+w,h1);q(s1-w,h0,s1,h1);q(s0,h0,s1,h0+w);q(s0,h1-w,s1,h1)
    for k in v:x=s0+(s1-s0)*k;q(x-w/2,h0,x+w/2,h1)
    for k in hz:y=h0+(h1-h0)*k;q(s0,y-w/2,s1,y+w/2)
def row(M,a,b,y,w,pick):
    """equal bays along a wall; pick(i,n) -> number of the module, made w wide"""
    l=hypot(b[0]-a[0],b[1]-a[1]);n=max(1,round(l/w));an=atan2(-(b[1]-a[1]),b[0]-a[0])
    for i in range(n):M.put(pick(i,n),a[0]+(b[0]-a[0])*i/n,y,a[1]+(b[1]-a[1])*i/n,an,l/n/w,1)
    return n
def word(M,s,a,b,y,h,lay,c,o=.25,t=.5,dep=.14,gap=1):
    """letters of a real typeface, cut out and set on the wall a-b at height y"""
    from glyphs import G
    W=sum(G[k][0]*h*gap for k in s);l=hypot(b[0]-a[0],b[1]-a[1]);ux,uz=(b[0]-a[0])/l,(b[1]-a[1])/l;nx,nz=-uz,ux;an=atan2(-uz,ux);x=l*t-W/2
    for k in s:
        ad,V,T,E=G[k]
        def f(Q,V=V,T=T,E=E):
            Q.P+=[(p[0]*h,p[1]*h,dep) for p in V];Q.N+=[(0,0,1)]*len(V);Q.U+=[p for p in V];Q.L+=[lay]*len(V);Q.C+=[c]*len(V)
            for i in T:Q.I+=list(i)
            if not M.lod and h>=.6:
                for r in E:
                    for p,q in zip(r,r[1:]+r[:1]):Q.poly([(p[0]*h,p[1]*h,0),(q[0]*h,q[1]*h,0),(q[0]*h,q[1]*h,dep),(p[0]*h,p[1]*h,dep)],MET,(60,60,62))
        if V:M.put(M.mod(('w',k,h,lay,c),f),a[0]+ux*x+nx*o,y,a[1]+uz*x+nz*o,an)
        x+=ad*h*gap
