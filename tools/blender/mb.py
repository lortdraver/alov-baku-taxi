"""Bravo at Koroğlu, the metro halls and the ASAN xidmət centres of Baku, after street panoramas and satellite pictures.
Every house is built with its front to +z and its middle at 0,0; make() turns it to its street."""
from nk import *
from nb import bay,rcol,shopbay,wall_glass
import nk
LAMP=30
def g2():
    from glyphs2 import G;return G
def word2(M,s,x,y,z,h,c,dep=.14,lay=LAMP,face=1):
    """rounded small letters, their middle at x, on a wall that looks to +z (or -z)"""
    G=g2();W=sum(G[k][0] for k in s)*h;a=0 if face>0 else pi;X=x-W/2*face
    for k in s:
        ad,V,T,E=G[k]
        def f(Q,V=V,T=T,E=E):
            Q.P+=[(p[0]*h,p[1]*h,dep) for p in V];Q.N+=[(0,0,1)]*len(V);Q.U+=[p for p in V];Q.L+=[lay]*len(V);Q.C+=[c]*len(V)
            for i in T:Q.I+=list(i)
            if not M.lod:
                for r in E:
                    for p,q in zip(r,r[1:]+r[:1]):Q.poly([(p[0]*h,p[1]*h,0),(q[0]*h,q[1]*h,0),(q[0]*h,q[1]*h,dep),(p[0]*h,p[1]*h,dep)],MET,tuple(int(v*.6) for v in c))
        if V:M.put(M.mod(('w2',k,h,c,lay),f),X,y,z,a)
        X+=ad*h*face
    return W
def word1(M,s,x,y,z,h,c,dep=.14,lay=LAMP):
    word(M,s,(x-60,z),(x+60,z),y,h,lay,c,0,.5,dep)
PET=[(230,72,140),(226,54,52),(244,130,38),(250,196,40),(120,188,66),(38,160,110),(48,166,222),(112,88,180)]
def flower(M,x,y,z,r,a=0):
    """our own eight-petalled flower of colours, a white heart"""
    def f(Q):
        n=6 if M.lod else 12
        for i,c in enumerate(PET):
            t=2*pi*i/8+pi/8;ux,uy=cos(t),sin(t);P=[]
            for k in range(n):v=2*pi*k/n;p,q=.62+.36*cos(v),.235*sin(v)*(1.12+.25*cos(v));P.append(((ux*p-uy*q)*r,(uy*p+ux*q)*r,.12+.012*(i%2)))
            Q.poly(P,LAMP,c,[(0,0)]*n,(0,0,1))
        Q.poly([(cos(2*pi*k/n)*r*.2,sin(2*pi*k/n)*r*.2,.15) for k in range(n)],LAMP,(255,255,255),[(0,0)]*n,(0,0,1))
    M.put(M.mod(('fl',r),f),x,y,z,a)
def asan(M,x,y,z,h,c=(255,255,255),stack=False):
    """the sign: asan, the flower, xidmət"""
    G=g2();a=sum(G[k][0] for k in 'asan')*h;b=sum(G[k][0] for k in 'xidmət')*h;r=h*.95;g=h*.45;W=a+b+2*r+2*g;s=x-W/2
    word2(M,'asan',s+a/2,y,z,h,c);flower(M,s+a+g+r,y+h*.42,z,r);word2(M,'xidmət',s+W-b/2,y,z,h,c);return W
def B(M,x0,x1,y0,y1,z0,z1,lay,c=W3,f='fltk'):
    lbox(M,x0,x1,y0,y1,z0,z1,lay,c,f)
    if 'k' in f:M.quad((x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0),lay,c)
def G_(M,x0,x1,y0,y1,z,lay,nu,nv,c=W3,back=False):
    M.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),lay,c,[(0,0),(nu,0),(nu,nv),(0,nv)],(0,0,1))
    if back:M.quad((x1,y0,z),(x0,y0,z),(x0,y1,z),(x1,y1,z),lay,c,[(0,0),(nu,0),(nu,nv),(0,nv)],(0,0,-1))
def both(M,ps,lay,c=W3,uv=None):M.poly(ps,lay,c,uv);M.poly(ps[::-1],lay,c,uv[::-1] if uv else None)
def surf(M,F,us,vs,lay,c,uv=None,flip=False,col=None):
    """a curved sheet given by F(u,v); normals from its own slope"""
    k=len(M.P);R,C=len(vs),len(us);e=1e-3
    for v in vs:
        for u in us:
            p=F(u,v);a=sub(F(u+e,v),F(u-e,v));b=sub(F(u,v+e),F(u,v-e));n=unit(cross(a,b));n=(-n[0],-n[1],-n[2]) if flip else n
            M.P.append(p);M.N.append(n);M.U.append(uv(u,v,p) if uv else (u,v));M.L.append(lay);M.C.append(col(u,v,p) if col else c)
    for j in range(R-1):
        for i in range(C-1):a,b,d,g=k+j*C+i,k+j*C+i+1,k+(j+1)*C+i+1,k+(j+1)*C+i;M.I+=[a,d,b,a,g,d] if flip else [a,b,d,a,d,g]
def lin(a,b,n):return [a+(b-a)*i/n for i in range(n+1)]
def pave(M,x0,x1,z0,z1,y=.1,lay=GRAN,c=(196,190,180)):M.quad((x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0),lay,c)
def steps(M,x0,x1,z0,y1,n,d=.34,lay=GRAN,c=(170,166,160)):
    """steps before a front at z0, the top at y1"""
    for i in range(n):y=y1*(n-i)/n;B(M,x0-(i*.0),x1,-1.2 if i==n-1 else y1*(n-i-1)/n-.02,y,z0+d*i,z0+d*(i+1),lay,c,'flt')
def doors(M,x0,x1,h,z,n,lay=23,fr=(60,62,64),y=0):
    G_(M,x0,x1,y,y+h,z,lay,n,1)
    if M.lod:return
    for i in range(n+1):x=x0+(x1-x0)*i/n;B(M,x-.05,x+.05,y,y+h,z,z+.1,MET,fr,'fl')
    B(M,x0,x1,y+h-.09,y+h+.06,z,z+.12,MET,fr,'fltb');B(M,x0,x1,y+2.35,y+2.43,z,z+.1,MET,fr,'ftb')
def flagpole(M,x,z,h,cols):
    rcol(M,(x,z),0,h,.055,MET,(214,216,218),6);k=[(x,h-.15),(x,h-1.75)]
    n=len(cols)
    for i,c in enumerate(cols):
        y1=h-.15-1.6*i/n;y0=h-.15-1.6*(i+1)/n
        both(M,[(x+.05,y0,z),(x+1.2,y0-.12,z+.22),(x+2.3,y0-.1,z+.02),(x+2.3,y1-.1,z+.02),(x+1.2,y1-.12,z+.22),(x+.05,y1,z)],PLAS,c)
AZ=[(0,150,200),(222,40,56),(60,160,74)];AF=[(255,255,255)]
def bush(M,x,z,r,h,y=0,c=(86,112,60)):
    n=5 if M.lod else 8;K=[(0,.55),(.35,1),(.7,.8),(.95,.3)]
    for (a,ra),(b,rb) in zip(K,K[1:]):
        for i in range(n):
            t,u=2*pi*i/n,2*pi*(i+1)/n;w=lambda t:r*(1+.16*sin(t*3+x));P=[(x+cos(u)*w(u)*ra,y+a*h,z+sin(u)*w(u)*ra),(x+cos(t)*w(t)*ra,y+a*h,z+sin(t)*w(t)*ra),(x+cos(t)*w(t)*rb,y+b*h,z+sin(t)*w(t)*rb),(x+cos(u)*w(u)*rb,y+b*h,z+sin(u)*w(u)*rb)];M.quad(*P,ROOF,tuple(int(v*(.8+.25*b)) for v in c))
    M.poly([(x+cos(-2*pi*i/n)*r*.3,y+h*.95,z+sin(-2*pi*i/n)*r*.3) for i in range(n)],ROOF,c)
def tree(M,x,z,h,r,y=0,c=(112,128,88),tr=(110,92,70)):
    rcol(M,(x,z),y,y+h*.6,.11,CONC,tr,5)
    for a,b,q,s in((0,0,.62,1),(.5,.4,.52,.72),(-.55,.25,.56,.7),(.05,-.55,.5,.72)):bush(M,x+a*r,z+b*r,r*s*.8,h*.42,y+h*q*.9,c)
def solid(M,x0,x1,z0,z1):M.sol.append(orient([(x0,z0),(x1,z0),(x1,z1),(x0,z1)]))
def walls(M,P,skip=()):
    for i,a,b,l,an in edges(P):
        if i not in skip:yield i,a,b,l,an
def hiproof(M,x0,x1,z0,z1,y,h,c=(126,130,134),o=.7):
    x0-=o;x1+=o;z0-=o;z1+=o;w=min(x1-x0,z1-z0)/2;a,b=((x0+w,(z0+z1)/2),(x1-w,(z0+z1)/2)) if x1-x0>z1-z0 else (((x0+x1)/2,z0+w),((x0+x1)/2,z1-w));A=(a[0],y+h,a[1]);C=(b[0],y+h,b[1]);p,q,r,s=(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)
    if x1-x0>z1-z0:M.quad(p,q,C,A,ALU,c);M.poly([q,r,C],ALU,c);M.quad(r,s,A,C,ALU,c);M.poly([s,p,A],ALU,c)
    else:M.poly([p,q,C],ALU,c);M.quad(q,r,A,C,ALU,c);M.poly([r,s,A],ALU,c);M.quad(s,p,C,A,ALU,c)
    M.quad((x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1),PLAS,(220,214,202));B(M,x0,x1,y-.02,y+.25,z0,z1,PLAS,(236,230,218),'flk')

# ================================================================ Bravo, Koroğlu
RED=(30,190,84);DGR=(10,130,58)
def bravo(M):
    """front to Heydər Əliyev avenue; 130 m of roof, 103 m of house, 52 m of canopy depth, 88 m of hall behind"""
    lod=M.lod;X0,X1=-65,65;Zf,Zb=70,-70;Zw=22;WH=(246,247,248);LG=(206,208,216);DK=(34,35,38);SF=(196,222,200);HH=11.5
    # the hall behind and its smooth pale wall
    bx0,bx1=-49,54;P=orient([(bx0,Zb),(bx1,Zb),(bx1,Zw),(bx0,Zw)])
    for i,a,b,l,an in edges(P):
        front=a[1]==Zw and b[1]==Zw
        if front:continue
        plain(M,a,b,-3,4.2,GRAN,(120,120,124));plain(M,a,b,1.2,HH-1.2,ALU,(214,216,222))
        if not lod:
            n=int(l/8)
            for k in range(1,n):p=(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n);box(M,p[0],1.2,p[1],.18,HH-1.2,.18,an,MET,(180,184,190))
    cap(M,P,HH,ROOF,(196,198,200));mould(M,P,[(.0,HH-.5),(.25,HH-.4),(.25,HH+.5),(-.3,HH+.5),(-.3,HH)],ALU,WH)
    if not lod:
        for i in range(5):
            for j in range(3):x=-36+i*18;z=-54+j*22;box(M,x,HH,z,4.4,1.7,2.6,0,ALU,(188,192,196));box(M,x+5.2,HH,z,1.6,1.1,1.6,0,MET,(150,156,160))
        for j in range(4):B(M,-30,36,HH+.05,HH+.5,-62+j*20,-59.5+j*20,24,(150,170,180),'fltk')
    # front wall: lavender grey, rounded arched cut-outs with glass at both ends, a low strip of glass
    y0,y1=0,10.2;segs=[(-46,-30),(30,47)]
    def arch(x0,x1,h,z):
        n=6 if lod else 14;r=(x1-x0)/2;m=(x0+x1)/2;A=[(m-cos(pi*i/n)*r,h+sin(pi*i/n)*r*.42) for i in range(n+1)];return A
    def wal(x0,x1):M.quad((x0,3.1,Zw),(x1,3.1,Zw),(x1,y1,Zw),(x0,y1,Zw),ALU,LG,None,(0,0,1));G_(M,x0,x1,0,3.1,Zw-.35,22,round((x1-x0)/1.6),1);M.quad((x0,3.1,Zw-.35),(x1,3.1,Zw-.35),(x1,3.1,Zw),(x0,3.1,Zw),ALU,LG)
    e=[(bx0,-46),(-30,30),(47,bx1)]
    for a,b in e:
        for k in range(max(1,round((b-a)/15))):n=max(1,round((b-a)/15));wal(a+(b-a)*k/n,a+(b-a)*(k+1)/n)
    for a,b in segs:
        A=arch(a,b,4.6,Zw)
        for p,q in zip(A,A[1:]):M.quad((p[0],p[1],Zw),(q[0],q[1],Zw),(q[0],y1,Zw),(p[0],y1,Zw),ALU,LG,None,(0,0,1));M.quad((p[0],p[1],Zw-1.6),(q[0],q[1],Zw-1.6),(q[0],q[1],Zw),(p[0],p[1],Zw),ALU,WH)
        for x,s in((a,1),(b,-1)):v=[(x,0,Zw),(x,0,Zw-1.6),(x,4.6,Zw-1.6),(x,4.6,Zw)];M.quad(*(v if s>0 else v[::-1]),ALU,WH)
        ps=[(a,0,Zw-1.6),(b,0,Zw-1.6)]+[(p[0],p[1],Zw-1.6) for p in A[::-1]];M.poly(ps,23,W3,[((p[0]-a)/1.7,p[1]/2.1) for p in ps],(0,0,1))
        if not lod:
            for k in range(1,9):
                x=a+(b-a)*k/9;h=4.6+sqrt(max(0,1-((x-(a+b)/2)/((b-a)/2))**2))*(b-a)/2*.42;B(M,x-.05,x+.05,0,h,Zw-1.6,Zw-1.45,MET,(236,238,240),'fl')
            for y in(2.5,5):B(M,a,b,y,y+.09,Zw-1.6,Zw-1.46,MET,(236,238,240),'ftb')
        doors(M,(a+b)/2-3.4,(a+b)/2+3.4,2.7,Zw-1.4,4)
    # the white ribbon: up out of the ground on the right, round the corner, over the top and out into a long thin wing on the left
    T=1.5
    def rib(s):
        """outer line (x,y) with thickness; s from 0 at the ground right to 1 at the tip left"""
        L=[(0,(X1-2.5,-1.5),2.6),(.1,(X1-.6,3),2.5),(.2,(X1-1.8,8.6),2.3),(.27,(X1-5.4,12.2),2.1),(.34,(X1-11,14),1.9),(.5,(24,15),1.7),(.7,(-14,15.6),1.4),(.88,(-48,15.7),1.0),(1,(X0-6,15.3),.5)]
        for (a,p,t),(b,q,u) in zip(L,L[1:]):
            if s<=b:k=(s-a)/(b-a);k2=k;return(p[0]+(q[0]-p[0])*k2,p[1]+(q[1]-p[1])*k2,t+(u-t)*k)
        return(*L[-1][1],L[-1][2])
    import numpy as np
    S=np.linspace(0,1,13 if lod else 61);pt=[rib(float(s)) for s in S]
    for _ in range(0 if lod else 5):pt=[pt[0]]+[tuple((pt[i-1][k]+2*pt[i][k]+pt[i+1][k])/4 for k in range(3)) for i in range(1,len(pt)-1)]+[pt[-1]]
    nn=[]
    for i in range(len(pt)):
        a,b=pt[max(0,i-1)],pt[min(len(pt)-1,i+1)];l=hypot(b[0]-a[0],b[1]-a[1]);nn.append((-(b[1]-a[1])/l*-1,-(b[0]-a[0])/l) if False else ((b[1]-a[1])/l,-(b[0]-a[0])/l))
    # n points outward (right/up)
    zf=lambda i:Zf-2-max(0,(pt[i][0]+20))*.0;zb=Zw-9
    zfa=[Zf-6+6*sin(pi*min(1,max(0,(p[0]+70)/140))) for p in pt]
    def inn(i):p,n=pt[i],nn[i];return(p[0]-n[0]*p[2],p[1]-n[1]*p[2])
    for i in range(len(pt)-1):
        p,q=pt[i],pt[i+1];a,b=inn(i),inn(i+1);zA,zB=zfa[i],zfa[i+1]
        M.quad((p[0],p[1],zA),(p[0],p[1],zb),(q[0],q[1],zb),(q[0],q[1],zB),ALU,WH)
        M.quad((a[0],a[1],zA),(p[0],p[1],zA),(q[0],q[1],zB),(b[0],b[1],zB),PLAS,WH)
        M.quad((p[0],p[1],zb),(a[0],a[1],zb),(b[0],b[1],zb),(q[0],q[1],zb),PLAS,WH)
        nz=5 if lod else 9
        for k in range(nz):
            u,v=k/nz,(k+1)/nz;f=lambda c,zz,t:(c[0],c[1],zz+(zb-zz)*t);M.quad(f(a,zA,v),f(a,zA,u),f(b,zB,u),f(b,zB,v),PLAS,SF if a[1]>2 else (150,196,160))
    # lines of light in the soffit, purple and green
    if not lod:
        for k,z in enumerate((30,38,46,54)):
            for i in range(18,54,3):
                a,b=inn(i),inn(i+1);c=(96,214,96) if (i//3+k)%3 else (214,244,120);M.quad((b[0],b[1]-.05,z),(b[0],b[1]-.05,z+.35),(a[0],a[1]-.05,z+.35),(a[0],a[1]-.05,z),LAMP,c)
    # the black struts: big V's and a long beam
    def strut(a,b,w,c=DK):
        d=unit(sub(b,a));s=unit(cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0)));t=cross(s,d);K=[(-1,-1),(1,-1),(1,1),(-1,1)];f=lambda p,k:tuple(p[i]+(s[i]*k[0]+t[i]*k[1])*w/2 for i in range(3))
        for i in range(4):k,q=K[i],K[(i+1)%4];M.quad(f(a,k),f(a,q),f(b,q),f(b,k),MET if c==DK else PLAS,c)
    for x in(-42,-14,14):
        for z in((52,) if lod else (52,34)):
            strut((x,-.5,z),(x-9,13.8,z),.75);strut((x,-.5,z),(x+9,13.3,z),.75);M.sol.append(rect(x,z,1.3,1.3))
    for z in(52,34):strut((-58,14.0,z),(38,13.3,z),.62)
    if not lod:
        for x in(-50,-32,-23,-5,4,22):strut((x,13.3,34),(x,13.3,60),.4)
    # honeycomb of red hexagons with our own white hexagon and the name
    hx0,hx1,hz=24.5,58,Zw+20;s=1.35;W=s*1.5;Hh=s*sqrt(3)
    def comb(Q):
        n=6
        for k in range(6):
            t,u=pi/3*k,pi/3*(k+1);r1=s*.98;r0=s*.80;a,b,c,d=(cos(t)*r0,sin(t)*r0),(cos(u)*r0,sin(u)*r0),(cos(u)*r1,sin(u)*r1),(cos(t)*r1,sin(t)*r1)
            Q.quad((a[0],a[1],.16),(d[0],d[1],.16),(c[0],c[1],.16),(b[0],b[1],.16),LAMP,RED);Q.quad((b[0],b[1],-.16),(c[0],c[1],-.16),(d[0],d[1],-.16),(a[0],a[1],-.16),MET,RED)
            if not lod:Q.quad((a[0],a[1],-.16),(a[0],a[1],.16),(b[0],b[1],.16),(b[0],b[1],-.16),MET,DGR)
    if not lod:
        cm=M.mod('comb',comb)
        for i in range(int((hx1-hx0)/W)+1):
            for j in range(6):
                x=hx0+i*W;y=1.4+j*Hh+(Hh/2 if i%2 else 0)
                if y<12.2 and not(43-6.2<x<43+6.2 and 2.6<y<10.8):M.put(cm,x,y,hz,0)
    else:B(M,hx0,hx1,.5,12.5,hz-.1,hz+.1,MET,DGR,'fk')
    B(M,hx0-1,hx1+1,0,.5,hz-.4,hz+.4,MET,DK);B(M,hx0-1,hx1+1,12.6,13.0,hz-.3,hz+.3,MET,DK,'fltbk');M.sol.append(orient([(hx0,hz-.4),(hx1,hz-.4),(hx1,hz+.4),(hx0,hz+.4)]))
    hexa=lambda r,z,c,l=LAMP:M.poly([(43+cos(pi/3*k)*r,6.7+sin(pi/3*k)*r,z) for k in range(6)],l,c,[(0,0)]*6,(0,0,1))
    hexa(5.7,hz+.2,(255,255,255));hexa(5.1,hz+.26,RED);word1(M,'BRAVO',43,5.95,hz+.28,1.55,(255,255,255))
    # the white tree through the roof
    x,z=-56,48;C=(250,250,250);top=47
    rcol(M,(x,z),-1,23,1.25,PLAS,C,20);[rcol(M,(x,z),a,a+1.5,.8,PLAS,C,14) for a in(23,24.5,26,27.5,29,30.5,32,33.5)];rcol(M,(x,z),45.6,top,.34,PLAS,C,10);M.sol.append(rect(x,z,2.8,2.8))
    nb_=6 if lod else 12
    for k in range(nb_):
        t=2*pi*k/nb_;u=t+2*pi/nb_;p=(x+cos(t)*8,24+.9*(k%2),z+sin(t)*8);q=(x+cos(u)*8,24+.9*((k+1)%2),z+sin(u)*8);a0=(x+cos(t)*1.6,16.6,z+sin(t)*1.6);md=lambda e:tuple(a0[i]+(p[i]-a0[i])*e for i in range(3));[strut(md(e/3),md((e+1)/3),.46,C) for e in range(3)]
        if not lod:strut(p,q,.26,C);strut((x+cos(t)*1.6,22.6,z+sin(t)*1.6),p,.2,C)
    # the great lit hexagon with the name, seen from both ways of the avenue
    cy,rr,dp=39.2,6.2,.85;H6=lambda r,zz,sg=1:[(x+cos(pi/3*k*sg)*r,cy+sin(pi/3*k*sg)*r,zz) for k in range(6)]
    for sg in(1,-1):
        for r,e,c in((rr,0,(255,255,255)),(rr*.91,.05,RED)):M.poly(H6(r,z+sg*(dp+e),sg),LAMP,c,[(0,0)]*6,(0,0,sg))
        F=Model('t',0,0,lod);word1(F,'BRAVO',0,-.95,0,1.9,(255,255,255));graft(M,F,x,cy,z+sg*(dp+.08),0 if sg>0 else pi)
    for k in range(6):
        a,b=pi/3*k,pi/3*(k+1);M.quad((x+cos(a)*rr,cy+sin(a)*rr,z+dp),(x+cos(a)*rr,cy+sin(a)*rr,z-dp),(x+cos(b)*rr,cy+sin(b)*rr,z-dp),(x+cos(b)*rr,cy+sin(b)*rr,z+dp),PLAS,(250,250,250))
    # paving under the roof, trolleys' shelter, firs and lawn along the avenue
    pave(M,bx0-8,62,Zw-.2,60,.12,GRAN,(186,186,190))
    if not lod:
        for x in(-24,-2):B(M,x,x+9,2.4,2.55,26,29,MET,(230,232,234),'fltbk');[rcol(M,(a,b),0,2.4,.06,MET,(120,124,128),6) for a in(x+.2,x+8.8) for b in(26.2,28.8)];B(M,x+.4,x+8.6,.1,1.0,26.6,28.4,MET,RED,'fltk')
    M.sol+=[P]

# ================================================================ metro
def nameboard(M,s,x,y,z,h=.6,c=(255,255,255)):word1(M,s,x,y,z,h,c)
MC=[(228,0,43),(243,146,0),(122,184,0),(0,133,202)]
def mm(M,x,y,z,h,dep=.16):
    """a coloured zigzag M"""
    P=[(-.62,-.45),(-.31,.45),(0,-.3),(.31,.45),(.62,-.45)]
    for i in range(4):
        a,b=P[i],P[i+1];d=hypot(b[0]-a[0],b[1]-a[1]);nx,ny=-(b[1]-a[1])/d*.11,(b[0]-a[0])/d*.11
        q=[(x+(a[0]-nx)*h,y+(a[1]-ny)*h),(x+(b[0]-nx)*h,y+(b[1]-ny)*h),(x+(b[0]+nx)*h,y+(b[1]+ny)*h),(x+(a[0]+nx)*h,y+(a[1]+ny)*h)]
        if area([(p[0],p[1]) for p in q])<0:q=q[::-1]
        M.poly([(p[0],p[1],z+dep) for p in q],LAMP,MC[i],[(0,0)]*4,(0,0,1))
def pylon(M,x,z,h=4.6):
    rcol(M,(x,z),0,h-1.1,.09,MET,(206,210,214),10);n=10 if M.lod else 20
    for s in(1,-1):M.poly([(x+cos(2*pi*k/n*s)*.75,h-.5+sin(2*pi*k/n*s)*.75,z+.16*s) for k in range(n)],LAMP,(236,238,240),[(0,0)]*n,(0,0,s))
    for k in range(n):a,b=2*pi*k/n,2*pi*(k+1)/n;M.quad((x+cos(a)*.8,h-.5+sin(a)*.8,z+.2),(x+cos(a)*.8,h-.5+sin(a)*.8,z-.2),(x+cos(b)*.8,h-.5+sin(b)*.8,z-.2),(x+cos(b)*.8,h-.5+sin(b)*.8,z+.2),MET,(198,202,206))
    mm(M,x,h-.38,z+.02,.62);word2(M,'metro',x,h-.98,z+.06,.2,(50,54,60));M.sol.append(rect(x,z,.5,.5))
def may28(M):
    lod=M.lod;c=(247,232,205);d=(234,216,184);JD=(58,51,44);v=lambda a,b,t:tuple(a[i]+(b[i]-a[i])*t for i in range(3))
    Ra,Rb,Rc,Rt=(-37,8.5,-22),(31,9.5,-22),(31,10.5,22),(-41,17.5,31);Ua,Ub,Uc,Ut=(-28,4.7,-15),(25,4.7,-15),(25,4.7,13),(-15,4.7,10)
    def fold(a,b,p,q,n,m,k):
        """sheets of stone between the lower edge a-b and the upper q-p, with dark open joints"""
        for i in range(n):
            t0,t1=i/n,(i+1)/n-.014;A,B2,C2,D=v(a,q,t0),v(b,p,t0),v(b,p,t1),v(a,q,t1)
            for j in range(m):
                s0,s1=j/m,(j+1)/m;M.quad(v(A,B2,s0),v(A,B2,s1),v(D,C2,s1),v(D,C2,s0),TRAV,tuple(int(e*(.95+.05*((i*3+j*5)%3)/2)) for e in k),[(s0*14,t0*3),(s1*14,t0*3),(s1*14,t1*3),(s0*14,t1*3)])
            M.quad(D,C2,v(b,p,(i+1)/n),v(a,q,(i+1)/n),MET,JD)
    n=4 if lod else 9;m=1 if lod else 7
    fold(Ut,Uc,Rc,Rt,n,m,c);fold(Ua,Ut,Rt,Ra,n,m,d);fold(Uc,Ub,Rb,Rc,n,m,d);fold(Ub,Ua,Ra,Rb,n,m,c)
    M.quad(Rt,Rc,Rb,Ra,ROOF,(206,196,178));M.quad(Ua,Ub,Uc,Ut,WOOD,(150,120,96))
    # the hall: dark brown wall, green glass doors
    B(M,-23,22,-2,4.7,-13,9.5,GRAN,(74,54,44),'flk')
    for x in lin(-6,19,4)[:-1]:G_(M,x+.25,x+6,0,4.2,9.56,21,4,2);[doors(M,x+.9,x+5.4,2.6,9.62,3,21,(40,72,66))]
    G_(M,-23,-12,0,4.4,9.56,21,7,2)
    if not lod:
        for x in lin(-23,22,15):B(M,x-.07,x+.07,0,4.7,9.5,9.75,MET,(48,44,40),'fl')
        for x in lin(-6,19,4)[:-1]:[B(M,x+1+k*1.3,x+1.6+k*1.3,4.5,4.62,10.2,10.5,LAMP,(255,240,205),'fb') for k in range(4)]
    # the leaning leg with the name
    a,b,p,q=(-20,-.5,12.9),(-11,-.5,12.9),(-8.2,4.9,13.4),(-22.4,4.9,13.4);z2=6.8;f=lambda k:(k[0],k[1],z2)
    M.quad(a,b,p,q,TRAV,c);M.quad(f(b),f(a),f(q),f(p),TRAV,d);M.quad(b,f(b),f(p),p,TRAV,d);M.quad(f(a),a,q,f(q),TRAV,d);word1(M,'28 MAY',-15.3,3.35,13.3,.78,(92,74,54),.16);mm(M,-15.3,2.35,13.2,1.0);word2(M,'metro',-15.3,1.2,13.12,.5,(66,56,46))
    steps(M,-26,24,13.4,.36,2,.5);pave(M,-26,24,9.4,13.4,.36,GRAN,(196,186,170))
    for x,z in((8,24),(16,26),(24,24),(-30,27),(-37,20)):
        n=10;rcol(M,(x,z),-.3,1.05,1.05,RUST,(150,92,66),n);M.poly([(x+cos(-2*pi*k/n)*1.0,1.0,z+sin(-2*pi*k/n)*1.0) for k in range(n)],ROOF,(92,72,54));tree(M,x,z,4.4,1.5,1.0);M.sol.append(rect(x,z,2,2))
    if not lod:
        for x in(-3,1.5):B(M,x,x+3.6,-.3,.45,17,19,GRAN,(180,170,156),'flkt');[bush(M,x+.5+k*.55,18+.3*(k%2),.36,.55,.42,[(214,70,70),(236,190,60),(90,130,70)][k%3]) for k in range(6)]
    solid(M,-23,22,-13,9.5);solid(M,-20,-11,6.8,12.9)
def pyramid(M):
    """Koroğlu: a slanting pyramid of green glass on a paved square"""
    lod=M.lod;o=(5766,-3982);w=lambda x,z,y=0:(x-o[0],y,z-o[1]);Wc,N,S,A=w(5736,-3980),w(5795.3,-4006),w(5769,-3955.5),w(5782.5,-3987,13)
    v=lambda a,b,t:tuple(a[i]+(b[i]-a[i])*t for i in range(3));GL=(170,205,196);FR=(222,232,230);Y=.45;up=lambda p:(p[0],Y,p[2]);Wc,N,S=up(Wc),up(N),up(S)
    def face(a,b,t,hole=None):
        l=dist(a,b);q=unit(sub(b,a));h=sub(t,a);u=sum(h[i]*q[i] for i in range(3));e=sub(h,tuple(q[i]*u for i in range(3)));H=sqrt(sum(k*k for k in e));up_=unit(e);P=lambda s,y:tuple(a[i]+q[i]*s+up_[i]*y for i in range(3));n=unit(cross(q,up_))
        if n[1]<0:raise ValueError
        M.poly([a,b,t],21,GL,[(0,0),(l/1.7,0),(u/1.7,H/1.7)],n);L=lambda y:(u*y/H,l+(u-l)*y/H)
        off=lambda p,k=.05:tuple(p[i]+n[i]*k for i in range(3))
        def bar(p,r,wd):
            d=unit(sub(r,p));s=cross(n,d);M.quad(*[off(tuple(c[i]+s[i]*wd*g for i in range(3))) for c,g in((p,-1),(r,-1),(r,1),(p,1))][::1],MET,FR)
        if not lod:
            y=1.7
            while y<H-.6:s0,s1=L(y);bar(P(s0,y),P(s1,y),.035);y+=1.7
            s=1.7
            while s<l:
                yy=H*s/u if s<u else H*(l-s)/(l-u);bar(P(s,0),P(s,yy),.035);s+=1.7
        for p,r in((a,b),(b,t),(t,a)):bar(p,r,.13)
        return P,l,u,H,n
    face(Wc,S,A);face(N,Wc,A);P,l,u,H,n=face(S,N,A)
    # the steep side to the bus square: portal with doors and the name
    an=atan2(n[0],n[2]);m=v(S,N,.52);F=Model('t',0,0,lod)
    B(F,-5.2,5.2,-.4,4.0,-2,1.8,ALU,(226,232,231),'flt');G_(F,-4.7,4.7,.0,3.2,1.83,21,6,2,(200,220,214));doors(F,-4.2,4.2,2.6,1.86,6,23,(90,104,102));B(F,-5.6,5.6,4.0,4.35,-2,2.6,ALU,(236,240,239),'fltb');B(F,-5.0,5.0,4.35,5.55,1.7,1.95,MET,(24,66,60),'fltk');word1(F,'KOROĞLU',.9,4.62,1.97,.66,(255,255,255));mm(F,-3.9,4.95,1.9,.72)
    graft(M,F,m[0],Y-.2,m[2],an)
    # the square: pale stone, a low plinth, steps to the buses
    Q=orient([(w(x,z)[0],w(x,z)[2]) for x,z in((5736.6,-3978.2),(5754.3,-3944),(5811.2,-3971.4),(5795.3,-4006))]);Q=offset(Q,1.2);cap(M,Q,Y,GRC,(214,210,202));ring(M,Q,-2,Y,GRAN,(168,164,158))
    if not lod:
        for (a,b) in zip(Q,Q[1:]+Q[:1]):
            pass
        for x,z in((5806,-3990),(5800,-3978),(5790,-3966)):p=w(x,z);box(M,p[0],Y,p[2],5,.5,1.6,.45,GRAN,(182,176,168));[bush(M,p[0]+k*1.2,p[2]-k*.5,.6,.8,Y+.4,(70,104,56)) for k in(-1.4,0,1.4)]
    p=w(5803,-3984);pylon(M,p[0],p[2],5.2);M.sol.append(orient([(k[0],k[2]) for k in(Wc,N,S)]))
def graft(M,F,x,y,z,a):
    """put a finished piece into another model, turned by a"""
    c,s=cos(a),sin(a);t=lambda p:(x+p[0]*c+p[2]*s,y+p[1],z-p[0]*s+p[2]*c);r=lambda n:(n[0]*c+n[2]*s,n[1],-n[0]*s+n[2]*c);k=len(M.P);M.P+=[t(p) for p in F.P];M.N+=[r(n) for n in F.N];M.U+=F.U;M.L+=F.L;M.C+=F.C;M.I+=[i+k for i in F.I];mp={}
    for key,i in F.mods.items():
        if key not in M.mods:M.mods[key]=len(M.mlist);M.mlist.append(F.mlist[i])
        mp[i]=M.mods[key]
    for (m,X,Y,Z,g,sx,sy,col) in F.inst:p=t((X,Y,Z));M.inst.append((mp[m],*p,g+a,sx,sy,col))
    M.sol+=[[(x+p[0]*c+p[1]*s,z-p[0]*s+p[1]*c) for p in q] for q in F.sol]
def elm(M):
    """Elmlər Akademiyası: a hanging block of narrow arched windows, a loggia of slender columns, five pointed arches"""
    lod=M.lod;W=44;D=26;st=(240,216,160);s2=(226,200,146);gr=(112,108,104);zf=D/2;y1=8.2;y2=17.6;y3=21.2
    # lower storey: granite piers, pointed arches, doors behind
    n=5;bw=W/n;B(M,-W/2,W/2,-2,y1,-zf,zf-4.4,ASH,st,'lk');G_(M,-W/2,W/2,0,y1-.4,zf-4.38,22,26,4)
    for i in range(n):
        x0=-W/2+bw*i;m=x0+bw/2;r=bw/2-1.25;k=4 if lod else 9;hs=3.9
        RR=1.75*r;tm=math.acos(1-r/RR);A=[(m-r+RR*(1-cos(tm*t/k)),hs+(y1-1.0-hs)*sin(tm*t/k)/sin(tm)) for t in range(k+1)];A+=[(2*m-p[0],p[1]) for p in A[-2::-1]]
        for z,nz in((zf,1),(zf-1.3,-1)):
            for p,q in zip(A,A[1:]):
                V=[(p[0],p[1],z),(q[0],q[1],z),(q[0],y1,z),(p[0],y1,z)];M.quad(*(V if nz>0 else V[::-1]),ASH,st)
        for p,q in zip(A,A[1:]):M.quad((p[0],p[1],zf-1.3),(q[0],q[1],zf-1.3),(q[0],q[1],zf),(p[0],p[1],zf),ASH,s2)
        for a,b in((x0,m-r),(m+r,x0+bw)):B(M,a,b,-2,y1,zf-1.3,zf,ASH,st,'flk')
        if not lod:mould_arch(M,A,zf,.32,s2)
        doors(M,m-2.5,m+2.5,2.8,zf-4.3,4)
    for i in range(n+1):
        x=-W/2+bw*i;x=min(W/2-.95,max(-W/2+.95,x));B(M,x-.95,x+.95,-2,5.2,zf-.2,zf+.55,GRAN,gr,'flt')
        if not lod:[B(M,x-.95+k*.42+.08,x-.95+k*.42+.28,.4,5.0,zf+.55,zf+.7,GRAN,(132,128,122),'flt') for k in range(5)]
    M.quad((-W/2,y1-.4,zf-4.4),(W/2,y1-.4,zf-4.4),(W/2,y1-.4,zf),(-W/2,y1-.4,zf),PLAS,(226,216,196))
    # the overhanging block
    ov=1.7;X0,X1=-W/2-ov,W/2+ov;Z1=zf+ov;Z0=-zf-ov;lg=11.2;M.quad((X0,y1,Z0),(X1,y1,Z0),(X1,y1,Z1),(X0,y1,Z1),TRAV,s2)
    P=orient([(X0,Z0),(X1,Z0),(X1,Z1),(X0,Z1)]);bh=(y2-y1)/2;bm=bay(M,1.95,bh,.92,.75,2.35,ASH,st,.4,(96,78,60),0,(),(.62,),22)
    for i,a,b,l,an in edges(P):
        if a[1]==Z1 and b[1]==Z1:
            for u,v in((X0,-lg),(lg,X1)):
                for f in(0,1):row(M,(u,Z1),(v,Z1),y1+f*bh,1.95,lambda k,n:bm)
        else:
            for f in(0,1):row(M,a,b,y1+f*bh,1.95,lambda k,n:bm)
    # loggia
    ld=3.6;B(M,-lg,lg,y1,y1+.5,Z1-ld,Z1,ASH,s2,'ft');M.quad((-lg,y2-.9,Z1-ld),(lg,y2-.9,Z1-ld),(lg,y2-.9,Z1),(-lg,y2-.9,Z1),PLAS,(232,220,196));G_(M,-lg,lg,y1+.5,y2-.9,Z1-ld,22,14,4)
    for x,s in((-lg,1),(lg,-1)):V=[(x,y1,Z1),(x,y1,Z1-ld),(x,y2,Z1-ld),(x,y2,Z1)];M.quad(*(V if s>0 else V[::-1]),ASH,s2)
    nc=12;cw=2*lg/nc
    for i in range(nc):
        m=-lg+cw*(i+.5);r=cw/2-.16;k=3 if lod else 7;hs=y2-2.35;A=[(m-cos(pi*t/k)*r,hs+sin(pi*t/k)*r) for t in range(k+1)]
        for p,q in zip(A,A[1:]):M.quad((p[0],p[1],Z1),(q[0],q[1],Z1),(q[0],y2,Z1),(p[0],y2,Z1),ASH,st);M.quad((p[0],p[1],Z1-.5),(q[0],q[1],Z1-.5),(q[0],q[1],Z1),(p[0],p[1],Z1),ASH,s2)
        for a in(m-cw/2,m+r):M.quad((a,hs,Z1),(a+cw/2-r,hs,Z1),(a+cw/2-r,y2,Z1),(a,y2,Z1),ASH,st)
        if i:rcol(M,(m-cw/2,Z1-.28),y1+.5,hs,.17,PLAS,(246,232,200),10);B(M,m-cw/2-.26,m-cw/2+.26,hs-.3,hs,Z1-.52,Z1+.02,PLAS,(246,232,200),'fltb')
        if not lod:B(M,m-cw/2,m+cw/2,y1+.5,y1+1.45,Z1-.32,Z1-.2,CONC,(232,214,176),'fk')
    mould(M,P,[(0,y2),(.35,y2+.1),(.55,y2+.35),(.55,y2+.6),(-1,y2+.7)],PLAS,(244,228,188));mould(M,P,[(0,y1),(.18,y1+.05),(.18,y1+.35),(0,y1+.42)],PLAS,(244,228,188));cap(M,P,y2+.6,ROOF,(196,186,166));Q=offset(P,-3.2);ring(M,Q,y2+.6,y3,ASH,s2);mould(M,Q,[(0,y3-.2),(.35,y3),(.35,y3+.3),(-.4,y3+.3)],PLAS,(244,228,188));cap(M,Q,y3,ROOF,(190,182,166))
    word1(M,'ELMLƏR AKADEMİYASI',0,y1-.86,zf+.02,.5,(96,78,56));mm(M,-19.4,3.2,zf+.58,1.1)
    steps(M,-W/2-1,W/2+1,zf+.6,.0,1) if 0 else None;pave(M,-W/2-1.5,W/2+1.5,zf-4.4,zf+5,.12,GRAN,(190,182,168));solid(M,-W/2,W/2,-zf,zf-4.4)
    for i in range(n+1):x=min(W/2-.95,max(-W/2+.95,-W/2+bw*i));solid(M,x-1.1,x+1.1,zf-1.3,zf+.6)
def mould_arch(M,A,z,w,c):
    m=sum(p[0] for p in A)/len(A);y=A[0][1];O=[]
    for p in A:d=(p[0]-m,p[1]-y+.6);l=hypot(*d);O.append((p[0]+d[0]/l*w,p[1]+d[1]/l*w))
    for (a,b),(p,q) in zip(zip(A,A[1:]),zip(O,O[1:])):M.quad((a[0],a[1],z+.1),(b[0],b[1],z+.1),(q[0],q[1],z+.1),(p[0],p[1],z+.1),PLAS,c);M.quad((p[0],p[1],z+.1),(q[0],q[1],z+.1),(q[0],q[1],z),(p[0],p[1],z),PLAS,c)
def ici(M):
    """İçərişəhər: a low glass pyramid on a stone base and a tall portal on four round columns"""
    lod=M.lod;R=9.2;h=6.6;cz=-7.5;ST=(222,204,170);FR=(240,242,242);B(M,-R-.9,R+.9,-2,1.0,cz-R-.9,cz+R+.9,ASH,ST,'fltk');A=(0,1.0+h,cz);C=[(-R,1.0,cz+R),(R,1.0,cz+R),(R,1.0,cz-R),(-R,1.0,cz-R)];N=9
    for i in range(4):
        a,b=C[i],C[(i+1)%4];n=unit(cross(sub(b,a),sub(A,a)));M.poly([a,b,A],20,(210,225,226),[(0,0),(N,0),(N/2,N*.72)],n);v=lambda p,q,t:tuple(p[k]+(q[k]-p[k])*t for k in range(3));off=lambda p:tuple(p[k]+n[k]*.05 for k in range(3))
        def bar(p,q,w):
            if dist(p,q)<.1:return
            s=cross(n,unit(sub(q,p)));M.quad(*[off(tuple(c[k]+s[k]*w*g for k in range(3))) for c,g in((p,-1),(q,-1),(q,1),(p,1))],MET,FR)
        if not lod:
            m=N+1
            for k in range(1,m):t=k/m;bar(v(a,A,t),v(b,A,t),.045);bar(v(a,b,t),v(a,A,t) if 0 else v(b,A,1-t),.04);bar(v(a,b,t),v(a,A,t),.04)
        bar(a,A,.14);bar(a,b,.14)
    # portal: flat roof, ornamental ceiling, name band
    y=6.9;x=6.4;z0,z1=-1.0,8.2;B(M,-x,x,y,y+1.15,z0,z1,PLAS,(238,234,224),'fltk');M.quad((-x,y,z0),(x,y,z0),(x,y,z1),(-x,y,z1),CARP,(216,214,206))
    for a in(-x+.9,x-.9):
        for b in(z1-1,z0+1.4):rcol(M,(a,b),-.3,y,.34,ALU,(206,210,212),14);rcol(M,(a,b),-.3,.35,.46,GRAN,(120,116,112),14);M.sol.append(rect(a,b,.8,.8))
    B(M,-x+.3,x-.3,y+.16,y+1.0,z1,z1+.05,MET,(40,52,62),'f');word1(M,'İÇƏRİŞƏHƏR',.9,y+.33,z1+.06,.52,(255,255,255));mm(M,-5.0,y+.58,z1+.02,.62)
    B(M,-x+.6,x-.6,0,y,z0-.4,z0,GRAN,(92,82,74),'f');G_(M,-x+1,x-1,0,5.6,z0+.05,20,8,3,(210,225,226));doors(M,-3.9,3.9,2.7,z0+.1,6,23,(200,204,206))
    if not lod:
        for a in lin(-4.6,4.6,4):[B(M,a-.18,a+.18,y-.06,y-.02,b-.18,b+.18,LAMP,(255,238,200),'b') for b in(1.5,4,6.5)]
    pave(M,-12,12,-1,13,.1,GRC,(214,206,192));pylon(M,9.8,6.5,4.8);solid(M,-R-.9,R+.9,cz-R-.9,cz+R+.9)
def nizami(M):
    """Nizami: one low storey, a wide white ribbed canopy on square marble pillars, dark glass, marble portals with carved arches"""
    lod=M.lod;W=30;D=16;h=5.6;MB=(232,226,216);WH=(236,238,240);z=D/2-4.2
    B(M,-W/2,W/2,-2,h,-D/2,z,TRAV,MB,'flk');x0,x1=-W/2-1.4,W/2+1.4;zt=D/2;y=h;T=1.65
    # ribbed white edge
    for a,b,n in(((x0,zt),(x1,zt),66),((x1,zt),(x1,-D/2-1),40),((x1,-D/2-1),(x0,-D/2-1),66),((x0,-D/2-1),(x0,zt),40)):
        l=hypot(b[0]-a[0],b[1]-a[1]);an=atan2(-(b[1]-a[1]),b[0]-a[0]);plain(M,a,b,y,T,PLAS,WH)
        if not lod:
            def rib(Q):lbox(Q,-.11,.11,0,T,0,.22,PLAS,WH,'fltb')
            r=M.mod('rib',rib)
            for k in range(n):t=(k+.5)/n;M.put(r,a[0]+(b[0]-a[0])*t,y,a[1]+(b[1]-a[1])*t,an)
    cap(M,orient([(x0,-D/2-1),(x1,-D/2-1),(x1,zt),(x0,zt)]),y+T,ROOF,(206,206,202));M.quad((x0,y,-D/2-1),(x1,y,-D/2-1),(x1,y,zt),(x0,y,zt),PLAS,(214,212,206));B(M,-6,7,y+T,y+T+1.7,-D/2+1,1,TRAV,(214,206,192),'fltk')
    for x in(-11.2,-3.8,3.8,11.2):B(M,x-.5,x+.5,-1,h,zt-1.7,zt-.7,GRAN,(196,178,156),'flk');solid(M,x-.5,x+.5,zt-1.7,zt-.7)
    for a,b in((-11,-5.2),(-2.6,2.6),(5.2,11)):
        G_(M,a,b,0,h-.3,z+.05,24,round((b-a)/.9),4,(150,154,160));doors(M,a+.5,b-.5,2.6,z+.1,4,23,(66,60,54))
        if not lod:[B(M,a+(b-a)*k/6-.04,a+(b-a)*k/6+.04,0,h-.3,z+.05,z+.2,MET,(66,60,54),'fl') for k in range(7)]
    for m in(-3.9,3.9,13,-13):
        k=3 if lod else 8;r=1.0;A=[(m-r,1.0),(m+r,1.0)]+[(m+cos(pi*t/k)*r,3.6+sin(pi*t/k)*r*1.15) for t in range(k+1)];M.poly([(p[0],p[1],z+.12) for p in A],PLAS,(250,248,242),None,(0,0,1));A2=[(m-r*.72,1.4),(m+r*.72,1.4)]+[(m+cos(pi*t/k)*r*.72,3.5+sin(pi*t/k)*r*.8) for t in range(k+1)];M.poly([(p[0],p[1],z+.16) for p in A2],CARP,(226,218,196),None,(0,0,1))
    word1(M,'BAKI METROPOLİTENİ',-7.2,y+.62,zt+.34,.5,(92,96,100));mm(M,1.2,y+.85,zt+.3,.85);word1(M,'NİZAMİ STANSİYASI',8.8,y+.62,zt+.34,.5,(92,96,100))
    steps(M,-W/2,W/2,zt-.3,.45,3,.4,GRAN,(182,176,168));pave(M,-W/2,W/2,z,zt-.3,.45,GRAN,(196,190,182));solid(M,-W/2,W/2,-D/2,z)
def xetai(M):
    """Şah İsmayıl Xətai: stone box, three openings behind dark carved screens, a flaring crown of wooden slats"""
    lod=M.lod;W=18.6;D=13;h=6.6;zf=D/2;ST=(222,204,184);WD=(172,104,66);BZ=(46,40,36);ops=[(-6.3,-2.2),(-1.9,2.1),(2.6,6.4)]
    B(M,-W/2,W/2,-2,h,-zf,zf-1.2,TRAV,ST,'lk')
    xs=[-W/2]+[v for o in ops for v in o]+[W/2]
    for i in range(0,8,2):B(M,xs[i],xs[i+1],-2,h,zf-1.2,zf,TRAV,ST,'fl')
    for i,(a,b) in enumerate(ops):
        B(M,a,b,5.7,h,zf-1.2,zf,TRAV,ST,'fb');G_(M,a,b,0,5.7,zf-1.0,24,5,6,(190,180,168))
        if not lod:
            # a screen of small stars between bars
            def scr(Q,w=b-a):
                n=round(w/.52);m=11
                for k in range(n+1):x=w*k/n;Q.quad((x-.03,0,0),(x+.03,0,0),(x+.03,5.7,0),(x-.03,5.7,0),MET,BZ)
                for j in range(m+1):y=5.7*j/m;Q.quad((0,y-.03,0),(w,y-.03,0),(w,y+.03,0),(0,y+.03,0),MET,BZ)
                for k in range(n):
                    for j in range(m):
                        cx,cy=w*(k+.5)/n,5.7*(j+.5)/m
                        if (k+j)%2==0:Q.quad((cx-.17,cy,.01),(cx,cy-.17,.01),(cx+.17,cy,.01),(cx,cy+.17,.01),MET,(120,96,66))
            y0=2.75 if i==1 else 0;M.put(M.mod(('scr',i),scr),a,y0,zf-.45,0,1,(5.7-y0)/5.7)
    doors(M,-1.8,2.0,2.6,zf-.4,4,23,(70,60,52));B(M,-1.9,2.1,2.6,2.8,zf-1,zf+.1,MET,BZ,'ftb');M.poly([(.1+cos(2*pi*k/12)*.32,3.4+sin(2*pi*k/12)*.32,zf+.02) for k in range(12)],LAMP,(60,150,230),[(0,0)]*12,(0,0,1))
    # the crown: slats leaning outward on all sides
    o0,o1,y0,y1=.35,2.5,h-.05,h+2.35;R0=orient([(-W/2-o0,-zf-o0),(W/2+o0,-zf-o0),(W/2+o0,zf+o0),(-W/2-o0,zf+o0)]);R1=offset(R0,o1-o0+.0)
    for i in range(4):
        a,b,c,d=R0[i],R0[(i+1)%4],R1[(i+1)%4],R1[i];n=(12 if lod else 60) if i%2==[k for k in range(4) if abs(R0[k][1]-R0[(k+1)%4][1])<.1][0]%2 else (9 if lod else 44);n=n
        for k in range(n):
            t0,t1=(k+.0)/n,(k+.82)/n;mx=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t);p,q,r,s=mx(a,b,t0),mx(a,b,t1),mx(d,c,t1),mx(d,c,t0);cc=tuple(int(v*(.86+.14*((k*7)%5)/4)) for v in WD);M.quad((p[0],y0,p[1]),(q[0],y0,q[1]),(r[0],y1,r[1]),(s[0],y1,s[1]),CONC,cc)
        M.quad((a[0]*.99,y0,a[1]*.99),(b[0]*.99,y0,b[1]*.99),(c[0]*.985,y1,c[1]*.985),(d[0]*.985,y1,d[1]*.985),MET,(66,44,32));M.quad((d[0],y1-.02,d[1]),(c[0],y1-.02,c[1]),(c[0],y1+.55,c[1]),(d[0],y1+.55,d[1]),CONC,tuple(int(v*.92) for v in WD))
        if not lod and i<4:
            for k in range(9):t=(k+.5)/9;u=.25+.5*((k*5)%4)/3;p=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t);q=(d[0]+(c[0]-d[0])*t,d[1]+(c[1]-d[1])*t);g=lambda e:(p[0]+(q[0]-p[0])*e,y0+(y1-y0)*e-.05,p[1]+(q[1]-p[1])*e);A,B_=g(u-.18),g(u+.18);l=hypot(b[0]-a[0],b[1]-a[1]);dx,dz=(b[0]-a[0])/l*.05,(b[1]-a[1])/l*.05;M.quad((A[0]-dx,A[1],A[2]-dz),(A[0]+dx,A[1],A[2]+dz),(B_[0]+dx,B_[1],B_[2]+dz),(B_[0]-dx,B_[1],B_[2]-dz),LAMP,(255,226,176))
    cap(M,R1,y1+.5,ROOF,(150,140,130));word1(M,'XƏTAİ',7.9,4.6,zf+.02,.34,(110,84,62),.06);mm(M,7.9,5.4,zf+.0,.5);steps(M,-W/2,W/2,zf,.3,2,.4,GRAN,(180,172,164));pave(M,-W/2,W/2,zf-1.2,zf,.3,GRAN,(196,186,176));solid(M,-W/2,W/2,-zf,zf-.4)
def noy8(M):
    """8 Noyabr: a shell of steel and dark glass over the stairs, a glass canopy over the lift, white balls of the vents"""
    lod=M.lod;L=17;R=5.1;H=5.6;DK=(150,164,172);n=8 if lod else 18;hh=lambda v:(1 if v<.45 else 1-.86*((v-.45)/.55)**2.1)
    def F(u,v):t=pi*u;k=hh(max(0,min(1,v)));return(-cos(t)*R*(.72+.28*k),1.0+sin(t)**.9*(H-1.0)*k,L/2-L*v) if 0<u<1 else (-cos(t)*R*(.72+.28*k),1.0,L/2-L*v)
    surf(M,F,[.001+.998*i/n for i in range(n+1)],lin(0,1,5 if lod else 11),24,(210,225,235),lambda u,v,p:(u*9,v*10));surf(M,F,[.001+.998*i/n for i in range(n+1)],lin(0,1,5 if lod else 11),24,(160,170,180),lambda u,v,p:(u*9,v*10),True)
    if not lod:
        for j in range(12):
            v=j/11.0
            for i in range(n):
                a,b=F(.001+.998*i/n,v),F(.001+.998*(i+1)/n,v);e=lambda p,s:(p[0]*1.012,1+(p[1]-1)*1.012+.03,p[2]+s);M.quad(e(a,.09),e(b,.09),e(b,-.09),e(a,-.09),MET,(196,202,206))
        for i in range(1,n,3):
            for j in range(11):a,b=F(.001+.998*i/n,j/11),F(.001+.998*i/n,(j+1)/11);M.quad((a[0]*1.01-.04,a[1]+.05,a[2]),(a[0]*1.01+.04,a[1]+.05,a[2]),(b[0]*1.01+.04,b[1]+.05,b[2]),(b[0]*1.01-.04,b[1]+.05,b[2]),MET,(196,202,206))
    # mouth: a rim of wood and stone, steps going down
    for i in range(n):
        a,b=F(.001+.998*i/n,0),F(.001+.998*(i+1)/n,0);k=1.09;f=lambda p,s,z:(p[0]*s,1+(p[1]-1)*s,z);M.quad(f(a,1,L/2+.3),f(b,1,L/2+.3),f(b,k,L/2+.3),f(a,k,L/2+.3),WOOD,(190,160,140));M.quad(f(a,k,L/2+.3),f(b,k,L/2+.3),f(b,k,L/2-.4),f(a,k,L/2-.4),MET,(120,96,80))
    for s in(-1,1):a,b=sorted((s*R*.99,s*(R+.55)));B(M,a,b,-2,1.05,-L/2,L/2+.5,CONC,(196,196,192),'fltk');solid(M,a,b,-L/2,L/2+.5)
    B(M,-R*.8,R*.8,-2,1.05,-L/2-.4,-L/2+.3,CONC,(196,196,192),'fltk');solid(M,-R,R,-L/2-.4,L/2-6);G_(M,-R+.2,R-.2,0,4.6,L/2-6,23,8,2,(190,196,200))
    M.quad((-R,.06,L/2+.4),(R,.06,L/2+.4),(R,.06,L/2-6),(-R,.06,L/2-6),GRAN,(150,150,150));word1(M,'8 NOYABR',.7,3.55,L/2-5.95,.5,(255,255,255));mm(M,-2.6,3.8,L/2-5.95,.6);pylon(M,R+2.2,L/2+1.5,4.8)
    # lift canopy and the balls along the street (street runs to the right-back)
    for (x,z,r),dy in zip(NB,(-1.7,-3.1,-4.6)):  # each ball stands on its own ground: the street runs downhill
        k=10 if lod else 20;K=[(0,.96),(.12,1),(.4,.93),(.7,.72),(.9,.42),(1,.04)]
        top=lambda u,v:(x+cos(2*pi*u)*r*sin(max(.02,pi*.62*v)),dy+.2+r*.368+r*cos(pi*.62*v),z+sin(2*pi*u)*r*sin(max(.02,pi*.62*v)));surf(M,top,lin(0,1,k),lin(0,1,5 if lod else 9),ALU,(240,240,236),lambda u,v,p:(u*6,v*3))
        rcol(M,(x,z),dy-1,dy+.35,r*1.08,CONC,(170,170,166),k);M.sol.append(rect(x,z,r*1.7,r*1.7))
def _nb():
    a=atan2(-.58,.81);o=(-2550.5,-1957.8);R=[]
    for x,z,r in((-2538.4,-1936,2.9),(-2524,-1925,2.7),(-2504,-1911,2.9)):dx,dz=x-o[0],z-o[1];R.append((dx*cos(a)-dz*sin(a),dx*sin(a)+dz*cos(a),r))
    return R
NB=_nb()

# ================================================================ ASAN xidmət
def asan1(M):
    """№1: twelve storeys of swelling green mirror glass on a floor of pale stone"""
    lod=M.lod;W=57;D=38;g=5.6;fl=11;fh=3.55;H=g+fl*fh;ST=(236,222,194);zf=D/2-2.4;xw=W/2-6
    # curved front in three swells, each floor bulging a little
    def F(u,v):x=-xw+2*xw*u;f=v*fl;b=.32*sin(pi*(f-int(f)))+0;return(x,g+v*(H-g),zf+1.0+2.6*sin(pi*((u*3)%1))**.8+b)
    nu=12 if lod else 48
    for j in range(fl):
        y0=g+j*fh;gh=2.55
        us=lin(0,1,nu)
        for a,b in zip(us,us[1:]):
            q=lambda u:(-xw+2*xw*u,zf+1.0+2.6*max(0,sin(pi*((u*3)%1.0000001)))**.8);p,r=q(a),q(b);nrm=unit((-(r[1]-p[1]),.0,r[0]-p[0]));k=.38
            m=[(0,0),(gh*.5,k),(gh,0)] if not lod else [(0,0),(gh,0)]
            for (h0,o0),(h1,o1) in zip(m,m[1:]):M.quad((p[0],y0+.95+h0,p[1]+o0),(r[0],y0+.95+h0,r[1]+o0),(r[0],y0+.95+h1,r[1]+o1),(p[0],y0+.95+h1,p[1]+o1),21,(172,224,196),[(a*36,j+h0/gh),(b*36,j+h0/gh),(b*36,j+h1/gh),(a*36,j+h1/gh)])
            M.quad((p[0],y0-.05,p[1]+.08),(r[0],y0-.05,r[1]+.08),(r[0],y0+.95,r[1]+.08),(p[0],y0+.95,p[1]+.08),ALU,(46,58,56))
    us=lin(0,1,nu)
    for y,dn in((H+.1,False),(g-.02,True)):
        for a,b in zip(us,us[1:]):
            q=lambda u:(-xw+2*xw*u,zf+1.2+2.6*max(0,sin(pi*((u*3)%1.0000001)))**.8);p,r=q(a),q(b);V=[(p[0],y,p[1]),(r[0],y,r[1]),(r[0],y,zf-1),(p[0],y,zf-1)];M.quad(*(V[::-1] if dn else V),ROOF if not dn else PLAS,(196,196,192))
    # stone shoulders and the sides
    for x0,x1 in((-W/2,-xw),(xw,W/2)):
        for j in range(fl):M.put(bay(M,6,fh,2.2,.7,2.1,ASH,ST,0,(70,84,80),1,(.5,),(),21),x0,g+j*fh,zf+1.6,0,(x1-x0)/6)
        B(M,x0,x1,g,H+1.2,zf,zf+1.55,ASH,ST,'lt')
    P=orient([(-W/2,-D/2),(W/2,-D/2),(W/2,zf),(-W/2,zf)])
    for i,a,b,l,an in edges(P):
        if a[1]==zf and b[1]==zf:continue
        for j in range(fl):row(M,a,b,g+j*fh,3.6,lambda k,n:bay(M,3.6,fh,2.5,.8,2.0,ASH,ST,0,(70,84,80),0,(.5,),(),21))
        plain(M,a,b,-3,g+3,RUST,(222,206,176))
    cap(M,P,H,ROOF,(186,186,182));mould(M,P,[(0,H-.1),(.35,H+.2),(.35,H+1.1),(-.35,H+1.2),(-.35,H)],PLAS,(232,222,200));B(M,-12,12,H,H+4.2,-10,4,ALU,(170,178,176),'fltk')
    if not lod:[box(M,x,H,-6+3*(k%2),3,1.8,2.2,0,ALU,(180,184,186)) for k,x in enumerate((-22,-17,17,22))]
    # ground floor: big windows between stone piers, steps, portal with curved parapets
    z=zf+2.2;n=9;bw=W/n
    for i in range(n):
        x=-W/2+bw*i
        if i==4:continue
        M.put(shopbay(M,bw,g,ST,ASH,None,(66,74,72)),x,0,z,0)
    B(M,-W/2,W/2,-3,.02,zf,z+.02,GRAN,(120,114,106),'flt');B(M,-W/2-.3,W/2+.3,g-.5,g+.05,zf,z+.5,PLAS,(240,228,202),'fltb');B(M,-W/2,W/2,0,g,zf,z-.4,ASH,ST,'l')
    x0,x1=-bw/2,bw/2;doors(M,x0+.5,x1-.5,3.0,z-.6,4,23,(70,80,78),.6);G_(M,x0+.3,x1-.3,3.6,g-.5,z-.62,23,4,1);[B(M,a,b,0,g+.1,z-.8,z+1.6,ASH,(244,232,206),'fltk') for a,b in((x0-.5,x0+.35),(x1-.35,x1+.5))]
    B(M,x0-4.6,x1+4.6,g+.1,g+2.35,z+1.0,z+1.35,ALU,(24,110,168),'fltbk');asan(M,0,g+.75,z+1.36,1.05);B(M,x0-.5,x1+.5,g+.0,g+.12,z,z+1.4,PLAS,(236,226,204),'b')
    steps(M,x0,x1,z,.6,4,.42,GRAN,(184,176,164));pave(M,x0,x1,z-.7,z,.6,GRAN,(196,188,176))
    for s in(-1,1):
        k=4 if lod else 9;pr=None
        for q in range(k+1):
            t=q/k*pi/2;p=(s*(x1+.2+3.2*(1-cos(t))),z+2.0*sin(t)+.4*q/k)
            if pr:a,b=(pr,p) if s<0 else (p,pr);a,b=(b,a);[M.quad((u[0],-1,u[1]),(w[0],-1,w[1]),(w[0],1.1,w[1]),(u[0],1.1,u[1]),ASH,ST) for u,w in((a,b),(b,a))];M.quad((a[0],1.1,a[1]),(b[0],1.1,b[1]),(b[0],1.1,b[1]-.3),(a[0],1.1,a[1]-.3),PLAS,(244,232,206))
            pr=p
    for i,x in enumerate((-21,-17.5,17.5,21)):flagpole(M,x,z+4.5,9,AZ if i%2==0 else AF)
    solid(M,-W/2,W/2,-D/2,z)
def asan2(M):
    """№2, the AMAY house: pale limestone, arched and pointed windows, bay windows on the corners, a light-blue sign over the doors"""
    lod=M.lod;W=134;D=140;g=5.4;fl=7;fh=3.5;H=g+fl*fh;ST=(238,220,182);S2=(248,236,206);z=D/2;P=orient([(-W/2,-D/2),(W/2,-D/2),(W/2,z),(-W/2,z)]);w=4.2
    wn=bay(M,w,fh,1.7,.8,2.0,ASH,ST,0,(240,236,226),1);ar=bay(M,w,fh,1.7,.7,1.35,ASH,ST,.8,(240,236,226),0);tw=bay(M,w,fh,2.6,.7,2.1,ASH,ST,0,(240,236,226),1,(.33,.67))
    def balc(Q):
        hole(Q,w,fh,.9,w-.9,.1,2.6,ASH,ST,.28);glass(Q,.9,w-.9,.1,2.6,-.28,22,2,1);lbox(Q,.5,w-.5,-.2,.0,0,1.05,PLAS,S2,'fltb')
        if not lod:
            frame(Q,.9,w-.9,.1,2.6,-.2,(240,236,226),(.5,),(.75,))
            for k in range(9):x=.6+k*(w-1.2)/8;Q.quad((x-.03,0,1.0),(x+.03,0,1.0),(x+.03,.95,1.0),(x-.03,.95,1.0),MET,(60,54,48))
            lbox(Q,.5,w-.5,.95,1.02,.97,1.03,MET,(60,54,48),'ftb')
    bl=M.mod('balc2',balc)
    for i,a,b,l,an in edges(P):
        fr=a[1]==z and b[1]==z
        for f in range(fl):
            row(M,a,b,g+f*fh,w,lambda k,n:(ar if f==fl-1 else tw if k%8 in(3,4) else bl if (k%8 in(1,6) and f%2==1) else wn))
        plain(M,a,b,-3,3.0,GRAN,(150,132,112))
        if fr:row(M,a,b,0,w,lambda k,n:shopbay(M,w,g,ST,ASH,None,(60,58,56)))
        else:row(M,a,b,0,w,lambda k,n:bay(M,w,g,2.6,1.2,2.9,RUST,(226,206,168),.7))
        if not lod:
            for k in range(0,round(l/w)+1,4):p=(a[0]+(b[0]-a[0])*k*w/l,a[1]+(b[1]-a[1])*k*w/l) if k*w<l else b;box(M,p[0],0,p[1],.9,H,.7,an,ASH,S2)
    for y in(g-.1,g+2*fh,g+(fl-1)*fh):mould(M,P,[(0,y-.2),(.4,y),(.4,y+.18),(0,y+.3)],PLAS,S2)
    mould(M,P,[(0,H-.3),(.9,H+.2),(.9,H+.55),(-.4,H+.7)],PLAS,S2);cap(M,P,H+.5,ROOF,(190,182,166));Q=offset(P,-14);ring(M,Q,H+.5,H+3.8,ASH,S2);cap(M,Q,H+3.8,ROOF,(180,176,168));R=offset(P,-38);ring(M,R,H+3.8,H+5.4,24,(160,180,190));cap(M,R,H+5.4,24,(170,190,200))
    for sx in(-1,1):  # round corner bays with a small spire
        x,zc=sx*W/2,z;n=8 if lod else 16;rr=3.4
        for k in range(n):
            a,b=2*pi*k/n,2*pi*(k+1)/n;p,q=(x+cos(b)*rr,zc+sin(b)*rr),(x+cos(a)*rr,zc+sin(a)*rr)
            for f in range(fl):M.quad((p[0],g+f*fh,p[1]),(q[0],g+f*fh,q[1]),(q[0],g+f*fh+.9,q[1]),(p[0],g+f*fh+.9,p[1]),ASH,S2);M.quad((p[0],g+f*fh+.9,p[1]),(q[0],g+f*fh+.9,q[1]),(q[0],g+(f+1)*fh,q[1]),(p[0],g+(f+1)*fh,p[1]),22,W3,[(k,0),(k+1,0),(k+1,1),(k,1)])
            M.quad((p[0],-1,p[1]),(q[0],-1,q[1]),(q[0],g,q[1]),(p[0],g,p[1]),RUST,(232,212,172));M.poly([(p[0]+(p[0]-x)*.15,H,p[1]+(p[1]-zc)*.15),(q[0]+(q[0]-x)*.15,H,q[1]+(q[1]-zc)*.15),(x,H+6,zc)],ALU,(120,126,130))
        solid(M,x-3,x+3,zc-3,zc+3)
    # the entrance at the right end, as seen from the street
    e=44;zz=z;B(M,e-5.5,e-3.9,0,8.4,zz,zz+1.8,PLAS,(250,248,242),'fltk');B(M,e+3.9,e+5.5,0,8.4,zz,zz+1.8,PLAS,(250,248,242),'fltk');B(M,e-5.9,e+5.9,6.6,8.8,zz,zz+2.3,PLAS,(250,248,242),'fltbk');doors(M,e-3.6,e+3.6,3.2,zz+.35,5,23,(70,72,74),.45);G_(M,e-3.8,e+3.8,3.65,6.6,zz+.33,23,5,2);steps(M,e-3.9,e+3.9,zz+1.6,.45,3,.4);pave(M,e-3.9,e+3.9,zz,zz+1.6,.45)
    y=g+2*fh+.55;B(M,e-13,e+13,y,y+2.75,zz+.35,zz+.8,ALU,(104,190,232),'fltbk');asan(M,e,y+.72,zz+.82,1.5);B(M,e-9,e+9,.0,.0,zz,zz,PLAS) if 0 else None
    for i,x in enumerate((e-9,e+9)):flagpole(M,x,zz+4,8,AZ if i==0 else AF)
    M.sol.append(P)
def hipped(M,W,D,fl,st,ent,sg,roofs,side=True,gh=4.2,fh=3.4,rc=(122,128,134),sw=11,deep=-3):
    """a house of pale stone under grey hipped roofs with the usual ASAN entrance"""
    lod=M.lod;z=D/2;H=gh+(fl-1)*fh;P=orient([(-W/2,-z),(W/2,-z),(W/2,z),(-W/2,z)]);w=3.3;S2=(250,240,216)
    a1=bay(M,w,fh,1.75,.75,2.05,ASH,st,0,(236,234,228),1);a2=bay(M,w,fh,1.75,.75,1.4,ASH,st,.8,(236,234,228),0);gr=bay(M,w,gh,2.1,.9,2.6,RUST,st,0,(66,72,78),0,(.5,),(.7,),23)
    for i,a,b,l,an in edges(P):
        row(M,a,b,0,w,lambda k,n:gr)
        for f in range(1,fl):row(M,a,b,gh+(f-1)*fh,w,lambda k,n:a2 if f==fl-1 else a1)
        plain(M,a,b,deep,.02-deep,GRAN,(130,122,112))
        if not lod:
            n=max(1,round(l/w))
            for k in range(0,n+1,3):p=(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n);box(M,p[0],gh,p[1],.55,H-gh,.36,an,ASH,S2)
    mould(M,P,[(0,gh-.15),(.25,gh),(.25,gh+.2),(0,gh+.3)],PLAS,S2);mould(M,P,[(0,H-.2),(.55,H+.15),(.55,H+.35),(0,H+.4)],PLAS,S2);cap(M,P,H,ROOF,(180,174,164))
    for x0,x1 in roofs:hiproof(M,x0,x1,-z,z,H+.3,3.6,rc)
    # portal of glass and white metal, light-blue board
    x=ent;B(M,x-4.4,x+4.4,0,gh+.35,z,z+2.2,ALU,(240,243,245),'ltk');G_(M,x-4.2,x+4.2,.35,gh+.2,z+2.21,23,6,2);doors(M,x-2.6,x+2.6,2.7,z+2.24,4,23,(210,214,218),.35);B(M,x-4.4,x-4.15,0,gh+.35,z+2,z+2.4,ALU,(240,243,245),'fl');B(M,x+4.15,x+4.4,0,gh+.35,z+2,z+2.4,ALU,(240,243,245),'fl');B(M,x-sw,x+sw,gh+.35,gh+2.55,z+.4,z+2.75,ALU,(28,130,196),'fltbk')
    asan(M,x,gh+.95,z+2.77,1.2);steps(M,x-4.4,x+4.4,z+2.4,.35,2,.4);[flagpole(M,x+s*(sw+1)+(0 if s>0 else -1.4),z+4.6,8,AZ if i==0 else AF) for i,s in enumerate((-1,1))]
    if not lod:
        for k in range(int(W/7)):
            q=-W/2+4+k*7
            if abs(q-x)>7:B(M,q-1.4,q+1.4,-.4,.45,z+1.2,z+2.2,GRAN,(176,168,156),'fltk');[bush(M,q-.9+.9*j,z+1.7,.42,.7,.4) for j in range(3)]
    M.sol.append(P);solid(M,x-4.4,x+4.4,z,z+2.4)
def asan3(M):hipped(M,78,23,4,(250,234,202),6,None,[(-39,-7),(5,39)],deep=-26)
def asan4(M):hipped(M,34,36,3,(248,236,212),0,None,[(-17,17)],rc=(110,116,122),sw=9.5)
def asan5(M):
    """№5, BMS Plaza: a long two-storey stone front with arched windows, a dark band with the name, two white towers with blue glass"""
    lod=M.lod;W=98;D=30;z=D/2+5;g=9.6;WH=(244,244,242);ST=(240,232,214);BL=(170,205,235)
    P=orient([(-W/2,-D/2),(W/2,-D/2),(W/2,z),(-W/2,z)]);w=5.4
    def big(Q):
        hole(Q,w,7.2,.9,w-.9,.35,4.4,TRAV,ST,.45,1,lod)
        if not lod:frame(Q,.9,w-.9,.35,4.4,-.36,(70,74,80),(.33,.67),(.62,));lbox(Q,0,.55,0,7.2,0,.22,TRAV,(250,244,230),'fl');lbox(Q,.55,w,4.36,4.5,0,.12,PLAS,(250,244,230),'ftb')
    b=M.mod('big5',big)
    for i,a,c,l,an in edges(P):row(M,a,c,0,w,lambda k,n:b);plain(M,a,c,-3,3,GRAN,(130,126,120));plain(M,a,c,7.2,g-7.2,ALU,(58,62,70))
    if not lod:
        for k in range(8):y=7.35+k*.28;mould(M,P,[(.02,y),(.16,y+.03),(.16,y+.13),(.02,y+.15)],MET,(84,90,100))
    mould(M,P,[(0,7.0),(.35,7.1),(.35,7.25),(0,7.3)],PLAS,(250,246,236));mould(M,P,[(0,g-.05),(.5,g),(.5,g+.45),(-.3,g+.5),(-.3,g)],PLAS,(250,246,236));cap(M,P,g,ROOF,(196,194,188))
    asan(M,-4,7.62,z+.2,1.25);B(M,26,34,.0,7.1,z+.1,z+.5,24,(120,124,132),'fltk')
    # two towers
    fl=18;fh=3.3
    for sx in(-1,1):
        x0,x1=(sx*W/2-(32 if sx>0 else 0),sx*W/2+(0 if sx>0 else 32));x0+=1.2;x1-=1.2;T=orient([(x0,-D/2+1),(x1,-D/2+1),(x1,D/2),(x0,D/2)]);H=g+fl*fh
        tb=bay(M,3.5,fh,1.6,.8,1.9,PLAS,WH,0,(120,130,140),0,(.5,),(),22)
        def gl(Q):glass(Q,.12,3.38,0,fh-.55,.1,20,2,1,(220,235,250));lbox(Q,0,3.5,fh-.55,fh,0,.16,ALU,(70,110,160),'f');lbox(Q,0,.12,0,fh,0,.2,PLAS,WH,'fl');lbox(Q,3.38,3.5,0,fh,0,.2,PLAS,WH,'fl')
        gm=M.mod('gl5',gl)
        for i,a,c,l,an in edges(T):
            for f in range(fl):row(M,a,c,g+f*fh,3.5,lambda k,n:gm if (k in(n//2-1,n//2,n//2-(0 if n%2 else 1)) or k in(1,n-2) and l>28) else tb)
        mould(M,T,[(0,H-.1),(.5,H+.2),(.5,H+1),(-.3,H+1.1),(-.3,H)],PLAS,(250,250,248));cap(M,T,H,ROOF,(190,190,188));m=(x0+x1)/2;B(M,m-6,m+6,H,H+5,-7,6,PLAS,WH,'fltk');B(M,m-6.3,m+6.3,H+5,H+5.4,-7.3,6.3,PLAS,(230,232,234),'fltbk')
    # entrance
    x=-4;doors(M,x-3.4,x+3.4,3,z+.25,5,23,(66,70,76));B(M,x-5,x+5,3.6,3.95,z,z+3.2,ALU,(238,240,242),'fltbk');[rcol(M,(x+s*4.5,z+2.8),0,3.6,.12,MET,(200,204,208),8) for s in(-1,1)];[flagpole(M,x+s*18,z+4,9,AZ if i==0 else AF) for i,s in enumerate((-1,1))];M.sol.append(P)
def asan6(M):
    """№6 in Heydər Əliyev park, Əhmədli: leaning white facets cut by dark slits and a round glass prow with fins"""
    lod=M.lod;W=54;D=23;H=13;z=D/2;WH=(238,240,241);G2=(214,218,222);DK=(40,44,50)
    P=orient([(-W/2,-z),(W/2,-z),(W/2,z),(-W/2,z)])
    # facets of the front: x at foot, x at top, lean out at foot and top
    X=[(-27,-27,0,2.4),(-19.5,-17,1.8,0),(-12,-13.5,0,2.2),(-5,-3,1.6,.2)];Y1=[H+1.6,H+.2,H+2.2,H+.6]
    def facet(i,j,s=.4):
        a,b=X[i],X[j];p,q,r,t=(a[0]+s,-5,z+a[2]),(b[0]-s,-5,z+b[2]),(b[1]-s,Y1[j],z+b[3]),(a[1]+s,Y1[i],z+a[3]);n=1 if lod else 5;m=1 if lod else 4;v=lambda u,w:tuple((p[k]*(1-u)+q[k]*u)*(1-w)+(t[k]*(1-u)+r[k]*u)*w for k in range(3))
        for c in range(n):
            for d in range(m):e=.02 if not lod else 0;M.quad(v(c/n+e*.5,d/m+e*.4),v((c+1)/n-e*.5,d/m+e*.4),v((c+1)/n-e*.5,(d+1)/m-e*.4),v(c/n+e*.5,(d+1)/m-e*.4),PLAS,WH if (i+c)%2 else (232,235,237))
        q0=lambda k:(k[0],k[1],k[2]-.12);M.quad(q0(p),q0(q),q0(r),q0(t),MET,(150,154,158));M.quad((p[0]-s*2,p[1],z-.2),p,t,(t[0]-s*2,t[1],z-.2),24,(120,130,140));M.quad(q,(q[0]+s*2,q[1],z-.2),(r[0]+s*2,r[1],z-.2),r,24,(120,130,140))
    [facet(i,i+1) for i in range(3)]
    G_(M,-W/2,W/2,0,H,z-.25,24,40,6,(130,140,150))
    if not lod:
        for x0,x1,y in((-24,-20.5,4),(-17.5,-14,7.6),(-10.6,-7,3.4),(-23,-19,9.4)):B(M,x0,x1,y,y+.7,z+.4,z+2.35,24,(90,96,104),'fltb')
    # round prow
    cx,rz=11,7.4;rx=14.5;n=12 if lod else 34;A=[(cx-cos(pi*k/n)*rx,z-1+sin(pi*k/n)*rz) for k in range(n+1)]
    for k,(a,b) in enumerate(zip(A,A[1:])):
        for f in range(3):y=.2+f*4.1;M.quad((a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+3.5,b[1]),(a[0],y+3.5,a[1]),20,(214,230,238),[(k,f*2),(k+1,f*2),(k+1,f*2+2),(k,f*2+2)]);M.quad((a[0],y+3.5,a[1]),(b[0],y+3.5,b[1]),(b[0],y+4.1,b[1]),(a[0],y+4.1,a[1]),PLAS,WH)
        M.quad((a[0],-5,a[1]),(b[0],-5,b[1]),(b[0],.2,b[1]),(a[0],.2,a[1]),GRAN,(140,140,140))
        o=lambda p,s:(cx+(p[0]-cx)*s,z-1+(p[1]-z+1)*s);p,q=o(a,1.13),o(b,1.13);M.quad((p[0],H-.1,p[1]),(q[0],H-.1,q[1]),(q[0],H+1.1,q[1]),(p[0],H+1.1,p[1]),ALU,WH);M.quad((a[0],H-.1,a[1]),(b[0],H-.1,b[1]),(q[0],H-.1,q[1]),(p[0],H-.1,p[1]),ALU,G2);M.quad((p[0],H+1.1,p[1]),(q[0],H+1.1,q[1]),(b[0],H+1.1,z-4),(a[0],H+1.1,z-4),ROOF,(206,208,208))
        if not lod and k%2==0 and 1<k<n-1:
            p,q=o(a,1.0),o(a,1.1);d=.05;M.quad((p[0]-d,.2,p[1]),(q[0]-d,.2,q[1]),(q[0]-d,H-.1,q[1]),(p[0]-d,H-.1,p[1]),ALU,WH);M.quad((q[0]+d,.2,q[1]),(p[0]+d,.2,p[1]),(p[0]+d,H-.1,p[1]),(q[0]+d,H-.1,q[1]),ALU,WH);M.quad((q[0]-d,.2,q[1]),(q[0]+d,.2,q[1]),(q[0]+d,H-.1,q[1]),(q[0]-d,H-.1,q[1]),ALU,WH)
    for i,a,b,l,an in edges(P):
        if a[1]==z and b[1]==z:continue
        for f in range(3):y=f*H/3;row(M,a,b,y,4.6,lambda k,n:bay(M,4.6,H/3,3.6,.9,2.2,PLAS,WH,0,(70,74,80),0,(.5,),(),22))
        plain(M,a,b,-7,7.02,GRAN,(140,140,140))
    cap(M,P,H,ROOF,(200,202,202));mould(M,P,[(0,H-.05),(.2,H),(.2,H+.8),(-.3,H+.8),(-.3,H)],PLAS,WH)
    x=cx;doors(M,x-2.8,x+2.8,2.9,z+rz-1.02+.1,4,23,(200,204,208),.2);B(M,x-4.6,x+4.6,3.3,3.6,z+rz-2,z+rz+2.2,ALU,WH,'fltbk');asan(M,x,3.95,z+rz+.1,.75,(255,255,255));B(M,x-5,x+5,3.7,5.0,z+rz-.4,z+rz+.08,ALU,(28,130,196),'fltk')
    pave(M,-W/2,W/2,z,z+13,.12,GRC,(206,204,198));steps(M,x-5,x+5,z+rz-1,.2,1,.6)
    if not lod:
        for a in lin(-26,26,13):rcol(M,(a,z+13),0,1.05,.035,MET,(210,214,216),6)
        B(M,-26,26,1.0,1.06,z+12.97,z+13.03,MET,(210,214,216),'fltbk')
    [flagpole(M,-3+i*3,z+9,8,AZ if i==0 else AF) for i in(0,1)];M.sol+=[P,orient([(a[0],a[1]) for a in A[::max(1,n//6)]])]
def asan7(M):
    """№7 in the ASAN Həyat complex: five floors of white ribbons that swim round a corner, glass between them; outline by satellite"""
    lod=M.lod;o=(640,400);s=.2275;R=[(500,90),(528,108),(547,134),(543,165),(531,190),(545,206),(568,222),(584,252),(602,285),(632,312),(665,333),(688,352),(684,378),(668,402),(646,424),(645,450),(660,478),(650,500),(618,512),(560,518),(520,520),(480,522),(430,540),(385,555),(348,553),(328,532),(330,505)];Bk=[(75,585),(75,520),(330,440),(468,398),(440,250),(428,195),(440,95)]
    q=[((x-o[0])*s,(z-o[1])*s) for x,z in R]
    def smooth(p,n):
        r=[p[0]]
        for i in range(len(p)-1):
            a,b,c,d=p[max(0,i-1)],p[i],p[i+1],p[min(len(p)-1,i+2)]
            for k in range(1,n+1):t=k/n;r.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
        return r
    C=smooth(q,1 if lod else 4);bk=[((x-o[0])*s,(z-o[1])*s) for x,z in Bk];fl=5;fh=4.0;WH=(246,247,247);N=len(C)
    nr=[]
    for i in range(N):a,b=C[max(0,i-1)],C[min(N-1,i+1)];l=hypot(b[0]-a[0],b[1]-a[1]);nr.append(((b[1]-a[1])/l,-(b[0]-a[0])/l))
    cc=(sum(p[0] for p in C)/N,sum(p[1] for p in C)/N)
    ln=[0]
    for a,b in zip(C,C[1:]):ln.append(ln[-1]+hypot(b[0]-a[0],b[1]-a[1]))
    sg=1 if nr[N//2][0]>0 else -1;nr=[(a*sg,b*sg) for a,b in nr]
    off=lambda i,d:(C[i][0]+nr[i][0]*d,C[i][1]+nr[i][1]*d)
    def wq(p,r,y0,y1,lay,c,uv=None):
        V=[(p[0],y0,p[1]),(r[0],y0,r[1]),(r[0],y1,r[1]),(p[0],y1,p[1])]
        M.quad(*V,lay,c,uv) if (r[0]-p[0])*-0+1 and FL else M.quad(V[1],V[0],V[3],V[2],lay,c,[uv[1],uv[0],uv[3],uv[2]] if uv else None)
    t=N//2;p,r=C[t],C[t+1];FL=(-(r[1]-p[1]))*nr[t][0]+(r[0]-p[0])*nr[t][1]>0
    for f in range(fl):
        y=f*fh
        for i in range(N-1):
            a,b=off(i,-1.1),off(i+1,-1.1);wq(a,b,y+.0,y+3.2,20 if f else 23,(226,236,240),[(ln[i]/1.6,f*1.0),(ln[i+1]/1.6,f),(ln[i+1]/1.6,f+1),(ln[i]/1.6,f+1)])
            w=lambda i:.5+1.0*sin(ln[i]*.085+f*1.25)+.3*sin(ln[i]*.21+f*2.3);p,r=off(i,w(i)),off(i+1,w(i+1));h=.8;wq(p,r,y+3.05,y+3.05+h,PLAS,WH)
            for yy,d in((y+3.05+h,1),(y+3.05,-1)):
                V=[(a[0],yy,a[1]),(b[0],yy,b[1]),(r[0],yy,r[1]),(p[0],yy,p[1])];n=cross(sub(V[1],V[0]),sub(V[3],V[0]));V=V if n[1]*d>0 else V[::-1];M.quad(*V,PLAS,WH if d>0 else (222,224,224))
    H=fl*fh;top=[off(i,-1.1) for i in range(N)]+bk;top=orient(top);cap(M,top,H-.2,ROOF,(228,230,230))
    ed=[C[-1]]+bk+[C[0]]
    for a,b in zip(ed,ed[1:]):
        l=hypot(b[0]-a[0],b[1]-a[1]);u=((b[0]-a[0])/l,(b[1]-a[1])/l);m=((a[0]+b[0])/2-u[1]*.4,(a[1]+b[1])/2+u[0]*.4);ins=pip(m,top);A,B_=(a,b) if not ins else (b,a);nf=max(1,round(l/4.2))
        for f in range(fl):row(M,A,B_,f*fh,4.2,lambda k,n:bay(M,4.2,fh,3.4,.7,2.5,ALU,(236,238,240),0,(90,96,102),0,(.5,),(),22))
        plain(M,A,B_,-3,3.02,GRAN,(150,150,150))
    for i in range(N-1):wq(off(i,-1.0),off(i+1,-1.0),-3,.12,GRAN,(150,150,150))
    # sun panels on the roof
    if not lod:
        for (x,z,a) in [(470,330,.26),(490,290,.26),(500,340,.26),(520,390,.26),(480,240,.26),(500,200,.26),(430,430,.26),(370,450,.26),(300,475,.26),(230,495,.26)]:
            px,pz=(x-o[0])*s,(z-o[1])*s;box(M,px,H-.1,pz,7.5,.35,4.6,a,24,(110,130,180))
    # name on the prow towards the crossing, doors under it
    i=min(range(N),key=lambda i:abs(C[i][0]-(646-640)*s)+abs(C[i][1]-(436-400)*s));F=Model('t',0,0,lod);asan(F,0,0,0,1.5,(30,120,190));dr=Model('t',0,0,lod);B(dr,-4.2,4.2,0,3.1,-1,.6,ALU,WH,'fltk');doors(dr,-3,3,2.7,.65,4,23,(200,204,208))
    k=min(range(N),key=lambda i:hypot(C[i][0]-(676-640)*s,C[i][1]-(392-400)*s));p=off(k,2.6);an=atan2(.93,.36);graft(M,F,p[0],H+.75,p[1],an);p=off(k,-.6);graft(M,dr,p[0],.1,p[1],an)
    p=off(k,1.2);Z=Model('t',0,0,lod);B(Z,-9.5,9.5,.0,.18,-.5,.5,MET,(210,214,216),'fltbk');[B(Z,x-.08,x+.08,-1.4,.0,-.1,.1,MET,(210,214,216),'flk') for x in lin(-8,8,5)];p=off(k,2.5);graft(M,Z,p[0],H+.5,p[1],an)
    M.sol.append(top[::3] if len(top)>40 else top)
def pip(p,P):
    k=False
    for a,b in zip(P,P[1:]+P[:1]):
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]:k=not k
    return k
T_=lambda nx,nz:atan2(nx,nz)
# name: builder, x, z, turn (front looks along (sin,cos)), houses of the map that go away
SPEC={'bravo':(bravo,5440.7,-3696,T_(-.565,-.825),[7738]),'may28':(may28,-100.9,560.8,.362,[]),'mkor':(pyramid,5768,-3982,0,[]),'melm':(elm,-2920,1092,1.67,[]),'mici':(ici,-1585.2,2107.7,.3,[]),
 'mniz':(nizami,-1722.5,591.5,T_(.95,-.3),[10165]),'mxet':(xetai,1857.5,184,T_(.12,.99),[]),'mnoy':(noy8,-2548.5,-1957.8,T_(-.58,.81)+.12,[]),
 'asan1':(asan1,-1278,-1536,T_(-.295,-.955),[9010]),'asan2':(asan2,2432.6,569,T_(.179,.984),[443]),'asan3':(asan3,-3894,668,T_(.993,-.117),[4310]),'asan4':(asan4,10094,-4022,T_(-.36,-.93),[]),
 'asan5':(asan5,4936.7,-3640,T_(.516,.857),[3792,3794,3796]),'asan6':(asan6,8979.5,754,T_(1,0),[17893]),'asan7':(asan7,496,-3160,0,[])}
def make(n,lod):
    f,x,z,a,_=SPEC[n];M=Model(n,x,z,lod);f(M)
    if n=='mniz':  # the lot on the square is 22 m wide
        k=.76;M.P=[(p[0]*k,p[1],p[2]) for p in M.P];M.inst=[(q[0],q[1]*k,*q[2:5],q[5]*(k if abs(sin(q[4]))<.5 else 1),*q[6:]) for q in M.inst];M.sol=[[(p[0]*k,p[1]) for p in q] for q in M.sol]
    if a:
        F=M;M=Model(n,x,z,lod);graft(M,F,0,0,0,a)
    return M
NAMES=list(SPEC)
if __name__=='__main__':
    import sys
    for n in sys.argv[1:] or NAMES:
        for l in(0,1):M=make(n,l);print(n,l,len(M.I)//3,sum(len(M.mlist[q[0]].I)//3 for q in M.inst),[len(q) for q in M.sol][:4])
