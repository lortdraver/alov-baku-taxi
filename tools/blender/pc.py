"""What lies round Crescent Mall and Port Baku: Crescent Park with its great fountain, flower beds, shafts and flyover; the square and
the gardens of Port Baku. Drawn after satellite pictures and the panoramas of May 2026; plan points are pixels of those pictures."""
import json,random
from mb import *
from nb import slab,at,wall_glass
import os
_H=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else '.','hpark.json'))) if '__file__' in globals() else HPARK
def hy(x,z):
    h=_H['H'];u=max(0,min(len(h[0])-1.001,(x-580)/5));v=max(0,min(len(h)-1.001,(z-1040)/5));i,j=int(u),int(v);a,b=u-i,v-j
    return (h[j][i]*(1-a)+h[j][i+1]*a)*(1-b)+(h[j+1][i]*(1-a)+h[j+1][i+1]*a)*b
def road(x,z,r=0):
    R=_H['R'];o=False
    for dx,dz in((0,0),(r,0),(-r,0),(0,r),(0,-r)):
        i,j=round((x+dx-580)/2),round((z+dz-1040)/2);o|=0<=j<len(R) and 0<=i<len(R[0]) and R[j][i]=='1'
    return o
A=lambda x,y:(737.7+(x-708.5)*.24,1332.4+(y-425)*.24)
Bp=lambda x,y:(915.7+(x-708.5)*.24,1321.3+(y-425)*.24)
Cp=lambda x,y:(966.6+(x-708.5)*.24,1110.3+(y-425)*.24)
ca,sa=cos(.191),sin(.191)
def ml(u,v):return(827+u*ca+v*sa,1232-u*sa+v*ca)       # along Crescent Mall: u to the east, v to the lake
def lm_(x,z):dx,dz=x-827,z-1232;return(dx*ca-dz*sa,dx*sa+dz*ca)
CONC_=(176,176,174);SOIL=(150,132,104);GRS=(104,132,66)
LAKE=[(777.3,1351.8),(785.3,1345.3),(793.7,1339.3),(802.1,1344.1),(810.5,1342.2),(817.7,1343.6),(824.9,1337.4),(841.7,1334.0),(853.7,1329.7),(863.3,1327.8),(869.3,1330.2),(880.1,1326.1),(889.7,1324.2),(895.7,1328.5),(908.9,1324.9),(920.4,1329.2),(914.9,1339.3),(900.5,1351.3),(882.5,1360.4),(863.3,1365.7),(841.7,1368.3),(817.7,1366.7),(798.5,1362.8),(784.1,1358.0),(776.4,1357.1),(774.9,1354.2)]
WY=4.95
def smooth(P,k=2):
    for _ in range(k):P=[q for a,b in zip(P,P[1:]+P[:1]) for q in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]
    return P
def cat(P,k=4):
    """a smooth line through points"""
    O=[];n=len(P)
    for i in range(n-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(n-1,i+2)]
        for j in range(k):t=j/k;O.append(tuple(.5*((2*b[g])+(-a[g]+c[g])*t+(2*a[g]-5*b[g]+4*c[g]-d[g])*t*t+(-a[g]+3*b[g]-3*c[g]+d[g])*t**3) for g in range(len(b))))
    return O+[P[-1]]
def sides(P,w):
    L,R=[],[]
    for i in range(len(P)):a,b=P[max(0,i-1)],P[min(len(P)-1,i+1)];l=hypot(b[0]-a[0],b[1]-a[1]) or 1;nx,nz=-(b[1]-a[1])/l*w,(b[0]-a[0])/l*w;L.append((P[i][0]+nx,P[i][1]+nz));R.append((P[i][0]-nx,P[i][1]-nz))
    return L,R
class S_:
    """shift: world points into the model"""
    def __init__(s,M,ax,az):s.M,s.x,s.z=M,ax,az
    def v(s,x,y,z):return(x-s.x,y,z-s.z)
    def p(s,P):return[(x-s.x,z-s.z) for x,z in P]
    def ribbon(s,P,w,y,lay,c,step=0):
        L,R=sides(P,w)
        for i in range(len(P)-1):q=[L[i],L[i+1],R[i+1],R[i]];s.M.quad(*[s.v(a[0],hy(*a)+y,a[1]) for a in q],lay,c) if cross(sub(s.v(q[1][0],0,q[1][1]),s.v(q[0][0],0,q[0][1])),sub(s.v(q[2][0],0,q[2][1]),s.v(q[0][0],0,q[0][1])))[1]>0 else s.M.quad(*[s.v(a[0],hy(*a)+y,a[1]) for a in q[::-1]],lay,c)
    def flat(s,q,y,lay,c):
        q=[tuple(a) for a in q];n=cross(sub((q[1][0],0,q[1][1]),(q[0][0],0,q[0][1])),sub((q[2][0],0,q[2][1]),(q[0][0],0,q[0][1])))[1];q=q if n>0 else q[::-1];s.M.quad(*[s.v(a[0],hy(*a)+y,a[1]) for a in q],lay,c)
GREEN=[]   # trees that the game itself grows: kind (0 leaf tree, 1 cypress), x, z, size
FLO=[(236,238,232),(140,112,206),(232,204,84),(206,88,110),(170,190,120)]
def clump(M,x,y,z,r,c,k=0):
    def f(Q):
        n=5 if M.lod else 9;K=[(0,.7),(.5,1),(.9,.62)] if M.lod else [(0,.72),(.3,1),(.62,.92),(.88,.6)];rr=random.Random(c[0]+c[2]*3);J=[[1+rr.uniform(-.16,.16) for _ in range(n)] for _ in K];gr=(92,126,60)
        for j,((a,ra),(b,rb)) in enumerate(zip(K,K[1:])):
            for i in range(n):
                i2=(i+1)%n;t,u=2*pi*i/n,2*pi*(i+1)/n;g=rr.random();cc=tuple(int((v if g<.78 or M.lod else w)*(.66+.3*b+(0 if M.lod else rr.uniform(-.08,.08)))) for v,w in zip(c,gr));Q.quad((cos(u)*ra*J[j][i2],a,sin(u)*ra*J[j][i2]),(cos(t)*ra*J[j][i],a,sin(t)*ra*J[j][i]),(cos(t)*rb*J[j+1][i],b,sin(t)*rb*J[j+1][i]),(cos(u)*rb*J[j+1][i2],b,sin(u)*rb*J[j+1][i2]),PLAS,cc)
        e=K[-1];Q.poly([(cos(-2*pi*i/n)*e[1]*J[-1][-i%n],e[0],sin(-2*pi*i/n)*e[1]*J[-1][-i%n]) for i in range(n)],PLAS,c)
    M.put(M.mod(('cl',c),f),x,y,z,k,r,r*.75)
def props(M,x,y,z):
    if M.lod:return
    def f(Q):
        for i in range(3):t=2*pi*i/3;a,b,w=(cos(t)*.95,.02,sin(t)*.95),(cos(t)*.08,2.0,sin(t)*.08),.025;both(Q,[(a[0]-w,a[1],a[2]),(a[0]+w,a[1],a[2]),(b[0]+w,b[1],b[2]),(b[0]-w,b[1],b[2])],MET,(70,170,130))
    M.put(M.mod(('pr',),f),x,y,z,0)
def leafy(M,x,y,z,h,r,c=(112,140,70),prop=False,key=0):
    """a young tree: thin trunk, three clouds of leaves, green props as in the park"""
    def f(Q):
        n=5 if M.lod else 8
        for i in range(5):t,u=2*pi*i/5,2*pi*(i+1)/5;Q.quad((cos(u)*.07,0,sin(u)*.07),(cos(t)*.07,0,sin(t)*.07),(cos(t)*.05,h*.62,sin(t)*.05),(cos(u)*.05,h*.62,sin(u)*.05),CONC,(118,98,78))
        for ax,ay,az,s in((0,.6,0,.9),(.42,.5,.3,.66),(-.4,.54,-.25,.64),(.05,.76,-.1,.6),(-.3,.62,.42,.56),(.34,.66,-.4,.55)):
            K=[(0,.45),(.3,1),(.65,.88),(1,.25)]
            for (a,ra),(b,rb) in zip(K,K[1:]):
                for i in range(n):
                    t,u=2*pi*i/n+ax,2*pi*(i+1)/n+ax;w=lambda t:r*s*(1+.14*sin(t*3+ay*9));P=[(ax*r+cos(u)*w(u)*ra,h*ay+a*h*.4*s,az*r+sin(u)*w(u)*ra),(ax*r+cos(t)*w(t)*ra,h*ay+a*h*.4*s,az*r+sin(t)*w(t)*ra),(ax*r+cos(t)*w(t)*rb,h*ay+b*h*.4*s,az*r+sin(t)*w(t)*rb),(ax*r+cos(u)*w(u)*rb,h*ay+b*h*.4*s,az*r+sin(u)*w(u)*rb)];Q.quad(*P,ROOF,tuple(int(v*(.74+.3*b)) for v in c))
            Q.poly([(ax*r+cos(-2*pi*i/n)*r*s*.25,h*ay+h*.4*s,az*r+sin(-2*pi*i/n)*r*s*.25) for i in range(n)],ROOF,c)
        if prop and not M.lod:
            for i in range(3):t=2*pi*i/3;a,b=(cos(t)*.95,.02,sin(t)*.95),(cos(t)*.08,h*.45,sin(t)*.08);w=.025;both(Q,[(a[0]-w,a[1],a[2]),(a[0]+w,a[1],a[2]),(b[0]+w,b[1],b[2]),(b[0]-w,b[1],b[2])],MET,(70,170,130))
    M.put(M.mod(('lf',h,r,c,prop),f),x,y,z,key)
def cone(M,x,y,z,h,r=1.1,c=(66,98,62)):
    def f(Q):
        n=6 if M.lod else 9;K=[(0,.55),(.12,1),(.45,.72),(.8,.3),(1,.02)]
        for (a,ra),(b,rb) in zip(K,K[1:]):
            for i in range(n):t,u=2*pi*i/n,2*pi*(i+1)/n;w=lambda t:1+.1*sin(t*4);Q.quad((cos(u)*ra*w(u),a,sin(u)*ra*w(u)),(cos(t)*ra*w(t),a,sin(t)*ra*w(t)),(cos(t)*rb,b,sin(t)*rb),(cos(u)*rb,b,sin(u)*rb),ROOF,tuple(int(v*(.8+.25*b)) for v in c))
    M.put(M.mod(('cone',c),f),x,y,z,x,r,h)
def bed(M,S,P,h=.75,kind='mix',trees=2,seed=1,wall=CONC_):
    """a flower bed in a round-cornered basin of pale concrete"""
    P=smooth(orient(P),1 if M.lod else 2);P=orient(P);Q=orient(S.p(P));cx=sum(p[0] for p in P)/len(P);cz=sum(p[1] for p in P)/len(P);y=hy(cx,cz);ring(M,Q,y-.7,y+h,GRC,wall);I=offset(Q,-.34)
    for i in range(len(Q)):j=(i+1)%len(Q);a,b,c,d=Q[i],Q[j],I[j],I[i];M.quad((a[0],y+h,a[1]),(b[0],y+h,b[1]),(c[0],y+h,c[1]),(d[0],y+h,d[1]),GRC,tuple(min(255,v+14) for v in wall));M.quad((c[0],y+h,c[1]),(d[0],y+h,d[1]),(d[0],y+h-.14,d[1]),(c[0],y+h-.14,c[1]),GRC,wall) if 0 else None
    cap(M,I,y+h-.06,ROOF,{'grass':GRS,'soil':SOIL}.get(kind,(112,122,72)));r=random.Random(seed);x0,x1=min(p[0] for p in P),max(p[0] for p in P);z0,z1=min(p[1] for p in P),max(p[1] for p in P);IP=smooth(offset(orient(P),-.75),0);a_=abs(area(P));n=int(min(260,a_*(.22 if M.lod else 1.7)));k=0;ph=r.random()*6
    for _ in range(n*3):
        if k>=n:break
        x,z=r.uniform(x0,x1),r.uniform(z0,z1)
        if not pip((x,z),IP):continue
        k+=1;f=sin((x-cx)*.55+ph)+cos((z-cz)*.8+ph*2)   # flowers grow in drifts of one colour
        if kind=='grass':c=(150,160,76) if f>.6 else (98,130,62)
        elif kind=='cyp':c=(188,196,182) if f>-.2 else (150,128,96)
        elif kind=='lav':c=FLO[1] if f<.2 else FLO[0] if f<.9 else (92,126,60)
        else:c=FLO[0] if f<-.8 else (92,126,60) if f<.1 else FLO[1] if f<.9 else FLO[2]
        clump(M,x-S.x,y+h-.1,z-S.z,r.uniform(.26,.5)*(2.1 if M.lod else 1),c,r.random()*6)
    t=0
    for _ in range(60):
        if t>=trees:break
        x,z=cx+(x1-x0)*.3*r.uniform(-1,1),cz+(z1-z0)*.3*r.uniform(-1,1)
        if pip((x,z),IP):
            t+=1
            if not M.lod:GREEN.append((1,round(x,1),round(z,1),round(r.uniform(.45,.7),2)) if kind=='cyp' else (0,round(x,1),round(z,1),round(r.uniform(.55,.75),2)))
            if kind!='cyp':props(M,x-S.x,y+h-.1,z-S.z)
    if a_>9:M.sol.append(orient(S.p(P[::max(1,len(P)//12)])))
def bench(M,x,y,z,a,l=2.2):
    def f(Q):B(Q,-l/2,l/2,-.4,.38,-.42,.42,GRC,CONC_);[B(Q,-l/2-.04,l/2+.04,.38,.46,-.46+.24*i,-.46+.24*i+.2,PLAS,(158,116,80),'fltk') for i in range(1 if M.lod else 4)] if not M.lod else B(Q,-l/2,l/2,.38,.46,-.46,.46,PLAS,(158,116,80),'fltk')
    M.put(M.mod(('bn',l),f),x,y,z,a)
def binn(M,x,y,z,a):
    def f(Q):
        B(Q,-.34,.34,-.2,1.08,-.3,.3,ALU,WHT_,'fltk')
        for s in(1,-1):M_=[(-.24*s,.12,.305*s),(.24*s,.12,.305*s),(.24*s,.72,.305*s),(-.24*s,.72,.305*s)];Q.quad(*M_,PLAS,(132,66,52));N=[(-.24*s,.76,.306*s),(.24*s,.76,.306*s),(.24*s,.98,.306*s),(-.24*s,.98,.306*s)];Q.quad(*N,PLAS,(34,34,36))
    M.put(M.mod(('bin',),f),x,y,z,a)
WHT_=(240,240,238)
def bollard(M,x,y,z):
    def f(Q):rcol(Q_(Q,M),(0,0),-.2,1.0,.075,ALU,(196,200,202),6)
    M.put(M.mod(('bol',),f),x,y,z,0)
class Q_:   # a mesh that knows how fine it has to be
    def __init__(s,m,M):s.m=m;s.lod=M.lod;s.quad=m.quad
def lamp(M,x,y,z,a,h=8.5):
    def f(Q):
        rcol(Q_(Q,M),(0,0),-.2,h,.085,ALU,(168,170,170),6);B(Q,-.16,.16,h-.02,h+.12,-.2,1.0,ALU,(176,178,178),'fltbk');Q.quad((-.13,h-.03,.25),(.13,h-.03,.25),(.13,h-.03,.95),(-.13,h-.03,.95),LAMP,(255,240,214),[(0,0)]*4,(0,-1,0))
    M.put(M.mod(('lp',h),f),x,y,z,a)
def rail(M,S,P,ys=None,c=(226,230,232),h=1.12,lean_=.0):
    """bent steel posts and five rails, as along the lake"""
    P=[P[0]]+[p for a,p in zip(P,P[1:])]
    Y=ys or (lambda x,z:hy(x,z)+.1)
    def post(Q):both(Q,[(0,0,-.05),(0,0,.05),(0,h,.05+.22),(0,h,-.02+.22)],MET,c);both(Q,[(-.03,0,0),(.03,0,0),(.03,h,.24),(-.03,h,.24)],MET,c)
    m=M.mod(('rp',h),post);d=0
    for a,b in zip(P,P[1:]):
        l=hypot(b[0]-a[0],b[1]-a[1])
        if l<.05:continue
        an=atan2(-(b[1]-a[1]),b[0]-a[0]);nx,nz=-(b[1]-a[1])/l,(b[0]-a[0])/l;n=max(1,round(l/(4 if M.lod else 1.6)))
        for i in range(n):x,z=a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n;M.put(m,x-S.x,Y(x,z),z-S.z,an)
        for g in((1.1,) if M.lod else (.2,.42,.64,.86,1.1)):
            o=.24*g/h;y0,y1=Y(*a)+g,Y(*b)+g;p,q=(a[0]+nx*o-S.x,a[1]+nz*o-S.z),(b[0]+nx*o-S.x,b[1]+nz*o-S.z);w=.05 if g>1 else .022;both(M,[(p[0],y0-w,p[1]),(q[0],y1-w,q[1]),(q[0],y1+w,q[1]),(p[0],y0+w,p[1])],MET,c)
def shaft(M,S,x,z,w,d,h,a=.191):
    """the tall portals that let air and light into the car park: panelled concrete, dark slats inside"""
    F=Model('t',0,0,M.lod);G=(226,222,216);t=.75;B(F,-w/2,-w/2+t,-.6,h,-d/2,d/2,GRC,G,'fltk');B(F,w/2-t,w/2,-.6,h,-d/2,d/2,GRC,G,'fltk');B(F,-w/2,w/2,h-t,h,-d/2,d/2,GRC,G,'fltbk');B(F,-w/2+t,w/2-t,-.6,h-t,-d/2,-d/2+.5,GRC,(214,210,204),'fk')
    for zz,s in((d/2-1.2,1),):
        M_=[(-w/2+t,0,zz),(w/2-t,0,zz),(w/2-t,h-t,zz),(-w/2+t,h-t,zz)];F.quad(*M_,ALU,(44,42,44));n=5 if M.lod else 26
        for i in range(n):y=.2+(h*.72-.2)*i/n;B(F,-w/2+t,w/2-t,y,y+(.1 if not M.lod else .4),zz,zz+.14,MET,(74,70,70),'ft')
        for k in range(1,4):y=h*.72*k/4+.0;B(F,-w/2+t,w/2-t,y,y+.24,zz,zz+.3,MET,(58,56,56),'ftb')
        F.quad((-w/2+t,h*.74,zz+.02),(w/2-t,h*.74,zz+.02),(w/2-t,h-t,zz+.02),(-w/2+t,h-t,zz+.02),24,(150,170,186),[(0,0),(round(w/1.4),0),(round(w/1.4),1),(0,1)])
    if not M.lod:
        for s in(-1,1):
            for k in range(1,int(h/1.1)):F.quad(*[(s*(w/2+.012),k*1.1-.02,zz) for zz in((d/2,-d/2) if s>0 else (-d/2,d/2))],*[(s*(w/2+.012),k*1.1+.02,zz) for zz in((-d/2,d/2) if s>0 else (d/2,-d/2))],MET,(104,100,98))
    F.sol.append(rect(0,0,w,d));graft(M,F,x-S.x,hy(x,z),z-S.z,a)
def cpark(M):
    S=S_(M,850,1310);lod=M.lod;r=random.Random(21);LK=orient(LAKE)
    FLY=[A(790,612),Bp(68,634),Bp(110,640),Bp(170,656),Bp(235,676),Bp(300,689),Bp(370,694),Bp(430,690),Bp(500,672),Bp(560,650),Bp(625,612),Bp(680,570),Bp(735,518),Bp(780,470),Bp(820,418),Bp(850,368),Bp(872,318),Bp(885,270),Bp(893,222),Bp(895,175),Bp(892,130),Bp(888,85),(961,1218),(965,1192),(967,1170)]
    fl=cat(FLY,2 if lod else 4);dF=lambda x,z:min(hypot(p[0]-x,p[1]-z) for p in fl[::2])
    lane=cat([ml(-114,65.6),ml(-60,64),ml(0,66.5),ml(45,69),ml(84,71.5),ml(108,72.5)],3 if lod else 8)
    lv=lambda u:next((lm_(*a)[1]+(lm_(*b)[1]-lm_(*a)[1])*(u-lm_(*a)[0])/(lm_(*b)[0]-lm_(*a)[0]) for a,b in zip(lane,lane[1:]) if lm_(*a)[0]<=u<=lm_(*b)[0]),66)
    big=offset(LK,1.2)
    # ---- paving: bands of rose brick and grey sett across the walk
    w=3.0;C_=[(206,174,150),(168,166,162),(190,184,174),(176,172,168)]
    for i in range(int(224/w)):
        u=-112+i*w;c=C_[i%2] if i%7 else C_[2];stop=140
        for v in range(int(lv(u))+3,140):
            x,z=ml(u+w/2,v)
            if pip((x,z),big) or dF(x,z)<9 or (u<-52 and v>98) or hy(x,z)<2.2:stop=v;break
        ys=[40,46,52,58]+[lv(u)-3.3];ys=[y for y in ys]
        for a,b in zip(ys,ys[1:]):S.flat([ml(u,a),ml(u,b),ml(u+w,b),ml(u+w,a)],.07,GRAN,c)
        y=lv(u)+3.3
        while y<stop:
            e=min(stop,y+6);S.flat([ml(u,y),ml(u,e),ml(u+w,e),ml(u+w,y)],.07,GRAN,c);y=e
    # broad walks of dark pebble that wander through the bands
    for P in([Bp(118,548),Bp(150,492),Bp(196,430),Bp(238,392),Bp(272,420),Bp(306,448),Bp(345,446),Bp(384,400),Bp(420,360),Bp(470,330)],[Bp(470,385),Bp(490,415),Bp(516,440),Bp(556,424),Bp(606,378),Bp(650,338),Bp(712,298),Bp(748,316),Bp(778,352)],[Bp(150,235),Bp(190,196),Bp(240,206),Bp(262,240),Bp(310,232),Bp(352,205),Bp(420,212)],[A(850,470),A(842,430),A(806,412),A(770,440),A(720,470),A(660,482)]):
        S.ribbon(cat(P,2 if lod else 5),2.4,.1,TRAV,(156,146,136))
    # ---- the walk for scooters: asphalt, white edges, zebras, green squares
    S.ribbon(lane,3.3,.09,CARP if 0 else GRAN,(112,112,114))
    for s in(-1,1):S.ribbon(sides(lane,3.05*s)[0],.09,.12,PLAS,(238,238,232))
    for u in(-78,-6,40):
        for k in range(6):v=lv(u)-2.7+k*.95;S.flat([ml(u-1.5,v),ml(u-1.5,v+.5),ml(u+1.5,v+.5),ml(u+1.5,v)],.13,PLAS,(240,240,236))
    for u0,u1 in((66,84),(-112,-98)):S.flat([ml(u0,lv(u0)-3),ml(u0,lv(u0)+3),ml(u1,lv(u1)+3),ml(u1,lv(u1)-3)],.105,PLAS,(108,158,112))
    # ---- flower beds, each as the satellite draws it
    BD=[([Bp(275,245),Bp(310,243),Bp(345,272),Bp(337,286),Bp(285,284)],'mix',3),([Bp(390,225),Bp(420,214),Bp(455,230),Bp(452,252),Bp(425,258),Bp(398,246)],'lav',3),([Bp(520,248),Bp(536,224),Bp(565,214),Bp(595,224),Bp(610,250)],'mix',3),([Bp(175,222),Bp(200,205),Bp(225,215),Bp(222,240),Bp(190,236)],'lav',2),
     ([Bp(180,318),Bp(210,310),Bp(222,335),Bp(196,348),Bp(180,340)],'grass',2),([Bp(252,366),Bp(285,355),Bp(300,365),Bp(296,380),Bp(262,376)],'cyp',2),([Bp(387,350),Bp(418,335),Bp(426,356),Bp(396,378)],'grass',2),([Bp(530,370),Bp(552,325),Bp(578,365),Bp(545,376)],'cyp',3),([Bp(585,320),Bp(625,305),Bp(641,320),Bp(610,340),Bp(588,336)],'mix',2),([Bp(682,216),Bp(700,192),Bp(722,186),Bp(716,224),Bp(692,236)],'lav',2),([Bp(724,386),Bp(754,380),Bp(771,400),Bp(736,412)],'grass',2),
     ([A(1007,215),A(1038,192),A(1068,214),A(1060,236),A(1022,236)],'mix',3) if 0 else None,([A(672,395),A(700,382),A(720,405),A(702,424) ,A(682,418)],'cyp',2),([A(748,350),A(798,350),A(800,372),A(752,372)],'mix',2),([A(740,262),A(772,262),A(776,282),A(752,300),A(738,288)],'grass',2),([A(702,484),A(745,455),A(778,440),A(812,430),A(832,440),A(836,462),A(796,470),A(740,484)],'grass',7),([A(402,442),A(468,440),A(535,470),A(530,512),A(412,490)],'cyp',9),([A(560,415),A(586,402),A(592,432),A(572,452),A(552,450)],'mix',2)]
    for i,b in enumerate(b for b in BD if b):bed(M,S,b[0],.75,b[1],b[2],i+3)
    # rows of round basins with young trees between mall and walk
    for u in range(44,112,9):
        q=ml(u,58.2);bed(M,S,[(q[0]+cos(t*pi/4)*2.5,q[1]+sin(t*pi/4)*1.7) for t in range(8)],.7,'mix' if u%2 else 'grass',1,u)
    for P in([Bp(355+i*18,270-i*1.2) for i in range(6)],[Bp(526+i*17,263+i*1.0) for i in range(6)]):
        for x,z in P:y=hy(x,z);rcol(M,(x-S.x,z-S.z),y-.3,y+.5,.95,GRC,CONC_,10);M.poly([(x-S.x+cos(-2*pi*i/10)*.95,y+.5,z-S.z+sin(-2*pi*i/10)*.95) for i in range(10)],GRC,(196,196,192));clump(M,x-S.x,y+.42,z-S.z,.7,(120,150,72))
    # hedge of yellow and green along the walk to the east
    for u in lin(52,106,14 if lod else 40):
        q=ml(u,lv(u)+4.6)
        if dF(*q)>9:clump(M,q[0]-S.x,hy(*q),q[1]-S.z,.85,(196,186,72) if int(u)%3 else (112,140,62),u)
    # ---- shafts of the car park
    for x,y,w_,d_,h in((480,256,10.5,16,9),(620,218,6,9.5,7),(340,412,5.5,8.5,8),(494,384,5,8,8),(154,442,4.6,7.5,7),(794,326,5.5,8,7)):shaft(M,S,*Bp(x,y),w_,d_,h)
    for x,y,w_,d_,h in((697,290,10,17,9),(384,363,5,7,7),(432,421,7.5,4.6,5),(414,472,5,6,5),(591,460,5,6,7),(706,430,4.6,5,7)):shaft(M,S,*A(x,y),w_,d_,h)
    # ---- benches, bins, bollards, lamps
    for u,v,a in[(u,lv(u)+d,0) for u in range(-90,60,13) for d in(7.5,)]+[(u,54,0) for u in range(-90,36,17)]+[(-20,80,pi/2),(-12,84,0),(-4,80,pi/2),(8,82,0),(18,86,0),(58,84,.4),(-34,86,0),(-44,82,.5)]:
        x,z=ml(u,v)
        if not pip((x,z),big) and dF(x,z)>8:bench(M,x-S.x,hy(x,z)+.08,z-S.z,.191+a)
    for u in range(-104,104,26):
        for d in(-4.6,4.8):x,z=ml(u+3,lv(u)+d);binn(M,x-S.x,hy(x,z)+.08,z-S.z,.191)
    for u in range(-108,106,12 if lod else 6):
        for d in(-3.9,3.9):x,z=ml(u,lv(u)+d);bollard(M,x-S.x,hy(x,z)+.08,z-S.z)
    for i,u in enumerate(range(-104,106,20)):
        x,z=ml(u,lv(u)+(4.4 if i%2 else -4.4));lamp(M,x-S.x,hy(x,z)+.05,z-S.z,.191+(pi if i%2 else 0));
    for x,z in(ml(-30,84),ml(12,84),ml(-60,82),ml(50,52),ml(-10,52),ml(-50,52),ml(76,54)):
        if not pip((x,z),big):lamp(M,x-S.x,hy(x,z)+.05,z-S.z,.191+pi,7.5)
    # cafe under wood by the mall, kiosks, the children's corner
    def cafe(u,v,w_,d_,c):
        F=Model('t',0,0,lod);[B(F,x-.08,x+.08,0,2.9,z-.08,z+.08,PLAS,(120,84,60),'fltk') for x in(-w_/2,0,w_/2) for z in(-d_/2,d_/2)];B(F,-w_/2-.4,w_/2+.4,2.9,3.12,-d_/2-.4,d_/2+.4,PLAS,c,'fltbk')
        if not lod:[B(F,-w_/2-.4,w_/2+.4,3.12,3.22,z,z+.16,PLAS,(134,96,70),'fltk') for z in lin(-d_/2,d_/2,9)]
        G_(F,-w_/2,w_/2,.0,2.9,-d_/2+.1,23,round(w_/1.5),1);B(F,-w_/2,w_/2,0,1.05,d_/2-.2,d_/2,PLAS,(126,90,66),'fltk')
        for x in lin(-w_/2+1.2,w_/2-1.2,max(1,round(w_/3))):rcol(F,(x,0),0,.74,.04,MET,(60,60,62),5);B(F,x-.4,x+.4,.72,.78,-.4,.4,PLAS,(190,160,126),'fltbk');[B(F,x+s*.75-.22,x+s*.75+.22,.2,.46,-.22,.22,PLAS,(70,64,60),'fltk') for s in(-1,1)]
        F.sol.append(rect(0,0,w_,d_));x,z=ml(u,v);graft(M,F,x-S.x,hy(x,z)+.08,z-S.z,.191)
    cafe(-84,52,17,6,(150,110,82));cafe(-60,52,14,6,(150,110,82))
    def kiosk(x,z,w_,d_,c,c2,t):
        F=Model('t',0,0,lod);B(F,-w_/2,w_/2,-.3,3.0,-d_/2,d_/2,ALU,c,'fltk');G_(F,-w_/2+.4,w_/2-.4,1.0,2.4,d_/2+.03,23,3,1);B(F,-w_/2-.5,w_/2+.5,3.0,3.25,-d_/2-.5,d_/2+1.2,ALU,c2,'fltbk');word1(F,t,0,3.3,d_/2+.9,.55,(255,255,255));F.sol.append(rect(0,0,w_,d_));graft(M,F,x-S.x,hy(x,z)+.06,z-S.z,.191)
    kiosk(*A(880,276),7,5,(236,232,226),(188,60,56),'KAFE');kiosk(*A(941,271),4,4,(244,244,242),(232,232,230),'QAHVE')
    def umb(x,z,c):
        F=Model('t',0,0,lod);rcol(F,(0,0),0,2.7,.04,MET,(200,200,200),5);n=6
        for i in range(n):t,u=2*pi*i/n,2*pi*(i+1)/n;both(F,[(cos(u)*1.7,2.25,sin(u)*1.7),(cos(t)*1.7,2.25,sin(t)*1.7),(0,2.8,0)],PLAS,c)
        rcol(F,(0,0),0,.74,.05,MET,(90,90,90),5);B(F,-.4,.4,.72,.77,-.4,.4,PLAS,(236,234,230),'fltk');graft(M,F,x-S.x,hy(x,z)+.08,z-S.z,0)
    for i in range(6):x,z=A(866+(i%3)*14,300+(i//3)*13);umb(x,z,(240,236,226) if i%2 else (196,66,60))
    x,z=A(778,392);y=hy(x,z);k=16;M.poly([(x-S.x+cos(-2*pi*i/k)*6.5,y+.14,z-S.z+sin(-2*pi*i/k)*5) for i in range(k)],PLAS,(226,120,70));M.poly([(x-S.x+cos(-2*pi*i/k)*3,y+.17,z-S.z+sin(-2*pi*i/k)*2.4) for i in range(k)],PLAS,(70,150,190))
    F=Model('t',0,0,lod);[rcol(F,(a,b),0,3.0,.06,ALU,(236,196,60),6) for a in(-3,-1.4) for b in(-.8,.8)];B(F,-3.1,-1.3,1.5,1.62,-.9,.9,PLAS,(210,70,60),'fltbk');hiproof(F,-3.1,-1.3,-.9,.9,3.0,.9,(60,140,200),.2);both(F,[(-1.3,1.6,-.4),(-1.3,1.6,.4),(1.4,.2,.4),(1.4,.2,-.4)],PLAS,(240,190,60));[rcol(F,(a,b),0,2.3,.05,ALU,(80,170,120),6) for a in(2.4,5) for b in(-.9,.9)];B(F,2.4,5,2.25,2.35,-.05,.05,ALU,(80,170,120),'fltbk');[B(F,c-.25,c+.25,.5,.56,-.18,.18,PLAS,(40,60,120),'fltbk') for c in(3.1,4.3)];graft(M,F,x-S.x-1,y+.15,z-S.z,.191)
    # ---- the round of steps to sit on (an octagon west of the walk)
    O=[A(422,385),A(436,352),A(458,316),A(545,316),A(568,350),A(588,384),A(574,426),A(520,458),A(462,440)];O=orient(S.p(O));cx=sum(p[0] for p in O)/len(O);cz=sum(p[1] for p in O)/len(O);y=max(hy(p[0]+S.x,p[1]+S.z) for p in O);sc=lambda k:[(cx+(p[0]-cx)*k,cz+(p[1]-cz)*k) for p in O]
    cap(M,sc(.62),y+.12,GRAN,(196,178,150));R=[(1.0,1.5),(.92,1.5),(.92,1.05),(.8,1.05),(.8,.6),(.68,.6),(.68,.12)];ring(M,O,y-4,y+1.5,GRC,(206,190,160))
    for (k0,h0),(k1,h1) in zip(R,R[1:]):
        a,b=sc(k0),sc(k1)
        for i in range(len(O)):
            j=(i+1)%len(O)
            if i in(6,):continue   # the gap to walk in
            if h0==h1:M.quad((a[i][0],y+h0,a[i][1]),(a[j][0],y+h0,a[j][1]),(b[j][0],y+h0,b[j][1]),(b[i][0],y+h0,b[i][1]),GRC if k0<1 else ROOF,(218,204,176) if k0<1 else GRS)
            else:M.quad((a[j][0],y+h1,a[j][1]),(a[i][0],y+h1,a[i][1]),(a[i][0],y+h0,a[i][1]),(a[j][0],y+h0,a[j][1]),GRC,(196,180,150))
    M.sol.append(orient(O))
    # ================= the great fountain
    LQ=S.p(LK);cp=lambda x,z:max(hy(x,z),WY)+.28;n=len(LK)
    for i in range(n):   # stone coping and wall into the water
        j=(i+1)%n;a,b=LK[i],LK[j];o0=offset(LK,.0);o1=offset(LK,.7);o2=offset(LK,-.02);q=[S.v(o0[i][0],cp(*a),o0[i][1]),S.v(o0[j][0],cp(*b),o0[j][1])];w_=[S.v(o1[i][0],cp(*a),o1[i][1]),S.v(o1[j][0],cp(*b),o1[j][1])];M.quad(w_[0],w_[1],q[1],q[0],GRAN,(196,192,186));M.quad((w_[0][0],hy(*a)-1,w_[0][2]),(w_[1][0],hy(*b)-1,w_[1][2]),w_[1],w_[0],GRAN,(176,172,166));M.quad((q[1][0],WY-.6,q[1][2]),(q[0][0],WY-.6,q[0][2]),q[0],q[1],GRAN,(150,170,186))
    sh=offset(LK,-3.2)      # light blue shelf under the north bank
    for i in range(n):
        j=(i+1)%n
        if (LK[i][1]+LK[j][1])/2<1349:M.quad(S.v(LK[i][0],WY+.02,LK[i][1]),S.v(LK[j][0],WY+.02,LK[j][1]),S.v(sh[j][0],WY+.02,sh[j][1]),S.v(sh[i][0],WY+.02,sh[i][1]),PLAS,(150,192,232))
    ls=orient(LAKE);M.sol.append(orient(S.p(offset(LK,.5))))
    # cascades: brown steps that lead water from the walk into the lake
    def casc(U,L_,n0,y1):
        U,L_=cat(U,3 if lod else 6),cat(L_,3 if lod else 6);m=min(len(U),len(L_));rs=lambda P:[P[round(i*(len(P)-1)/(m-1))] for i in range(m)];U,L_=rs(U),rs(L_);mx=lambda i,t:(U[i][0]+(L_[i][0]-U[i][0])*t,U[i][1]+(L_[i][1]-U[i][1])*t);dy=(y1-WY)/n0
        for k in range(n0):
            yy=y1-dy*k;t0,t1=k/n0,(k+1)/n0
            for i in range(m-1):
                a,b,c,d=mx(i,t0),mx(i+1,t0),mx(i+1,t1),mx(i,t1);M.quad(S.v(a[0],yy,a[1]),S.v(d[0],yy,d[1]),S.v(c[0],yy,c[1]),S.v(b[0],yy,b[1]),TRAV,(150,134,122) if k%2 else (136,120,108));M.quad(S.v(d[0],yy-dy-.05,d[1]),S.v(c[0],yy-dy-.05,c[1]),S.v(c[0],yy,c[1]),S.v(d[0],yy,d[1]),TRAV,(96,84,76))
                if not lod:e=.0;p,q=mx(i,t1),mx(i+1,t1);M.quad(S.v(p[0],yy-dy,p[1]+.03),S.v(q[0],yy-dy,q[1]+.03),S.v(q[0],yy+.02,q[1]+.03),S.v(p[0],yy+.02,p[1]+.03),PLAS,(168,186,194))
        for i in range(m-1):a,b=U[i],U[i+1];M.quad(S.v(b[0],hy(*b)-1,b[1]),S.v(a[0],hy(*a)-1,a[1]),S.v(a[0],y1+.25,a[1]),S.v(b[0],y1+.25,b[1]),GRAN,(180,176,170));o=.4;M.quad(S.v(a[0],y1+.25,a[1]),S.v(a[0],y1+.25,a[1]+o),S.v(b[0],y1+.25,b[1]+o),S.v(b[0],y1+.25,b[1]),GRAN,(196,192,186))
        for i in(0,m-1):
            a,d=mx(i,0),mx(i,1);both(M,[S.v(a[0],WY-1,a[1]),S.v(d[0],WY-1,d[1]),S.v(d[0],WY+dy,d[1]),S.v(a[0],y1+.25,a[1])],GRAN,(176,172,166))
        rail(M,S,[(p[0],p[1]-.25) for p in U],lambda x,z:y1+.2);M.sol.append(orient(S.p(U[::3]+[U[-1]]+L_[::-1][::3]+[L_[0]])))
    casc([Bp(150,498),Bp(186,452),Bp(224,440),Bp(262,452),Bp(302,462),Bp(345,462),Bp(396,440)],[Bp(166,526),Bp(200,502),Bp(235,522),Bp(270,514),Bp(302,520),Bp(332,494),Bp(400,480)],8,6.7)
    casc([Bp(470,412),Bp(520,438) if 0 else Bp(512,428),Bp(560,412),Bp(604,398),Bp(650,404),Bp(700,402),Bp(730,424)],[Bp(470,457),Bp(515,464),Bp(560,447),Bp(602,439),Bp(626,456),Bp(680,442),Bp(727,459)],8,6.5)
    # the deck in the middle, with broad wooden seats, over the water
    dk=orient([Bp(402,420),Bp(464,406),Bp(468,470),Bp(404,486)]);DQ=S.p(dk);cap(M,DQ,6.0,GRAN,(212,176,158));ring(M,DQ,WY-.8,6.0,GRAN,(188,170,158));pts=[Bp(404,486),Bp(402,420)];rail(M,S,[Bp(402,421),Bp(404,485),Bp(467,469),Bp(463,408)][::-1],lambda x,z:6.0);M.sol.append(orient(DQ))
    if not lod:
        for i in range(5):
            for j in range(3):x,z=Bp(414+i*10,428+j*14-i*2);B(M,x-S.x-1,x-S.x+1,6.0,6.0+.22*(j+1),z-S.z-1.2,z-S.z+1.2,PLAS,(176,138,104))
    # railing along the open bank, wall and glass fence on the far side
    rail(M,S,[Bp(p[0],p[1]) for p in((116,566),(122,556),(134,540),(158,512))][::-1],lambda x,z:max(hy(x,z),WY)+.3)
    far=[LK[i] for i in range(n) if LK[i][1]>1338 and not LK[i][1]<1339];far=[p for p in LAKE[15:]]+[LAKE[0]];o=[(p[0],p[1]+.9) for p in far]
    for a,b in zip(o,o[1:]):a_,b_=S.p([a,b]);y0,y1=cp(*a),cp(*b);both(M,[(a_[0],y0,a_[1]),(b_[0],y1,b_[1]),(b_[0],y1+1.5,b_[1]),(a_[0],y0+1.5,a_[1])],PLAS,(150,206,200));M.quad((b_[0],y1+1.5,b_[1]),(a_[0],y0+1.5,a_[1]),(a_[0],y0+1.58,a_[1]),(b_[0],y1+1.58,b_[1]),MET,(220,224,224))
    # pipes of the fountain just over the water: five rings and the line that joins them
    def pipe(P,w_=.11,c=(70,96,112)):
        for a,b in zip(P,P[1:]):l=hypot(b[0]-a[0],b[1]-a[1]);nx,nz=-(b[1]-a[1])/l*w_,(b[0]-a[0])/l*w_;y=WY+.06;M.quad(S.v(a[0]-nx,y,a[1]-nz),S.v(a[0]+nx,y,a[1]+nz),S.v(b[0]+nx,y,b[1]+nz),S.v(b[0]-nx,y,b[1]-nz),MET,c)
    for x,y,R_ in((231,578,3.8),(329,580,4),(444,568,7.6),(557,540,4),(649,506,4)):
        X,Z=Bp(x,y);k=14 if lod else 30;pipe([(X-cos(2*pi*i/k)*R_,Z+sin(2*pi*i/k)*R_) for i in range(k+1)][::-1])
        if not lod:
            for i in range(k//2):t=4*pi*i/k;rcol(M,(X+cos(t)*R_-S.x,Z+sin(t)*R_-S.z),WY,WY+.22,.09,ALU,(214,220,222),5)
        rcol(M,(X-S.x,Z-S.z),WY-.3,WY+.35,.3,ALU,(206,212,214),8)
    pipe([Bp(245,546),Bp(630,480)][::1])
    a,b=Bp(416,470),Bp(441,617);l=hypot(b[0]-a[0],b[1]-a[1]);nx,nz=-(b[1]-a[1])/l*.35,(b[0]-a[0])/l*.35;q=orient(S.p([(a[0]-nx,a[1]-nz),(a[0]+nx,a[1]+nz),(b[0]+nx,b[1]+nz),(b[0]-nx,b[1]-nz)]));ring(M,q,WY-.6,WY+.42,GRAN,(196,206,212));cap(M,q,WY+.42,GRAN,(214,220,222))
    # ================= the flyover round the lake
    top=12.4;n=len(fl);L=[0]
    for a,b in zip(fl,fl[1:]):L.append(L[-1]+hypot(b[0]-a[0],b[1]-a[1]))
    dn=74;fe=min(range(n),key=lambda i:hypot(fl[i][0]-958.8,fl[i][1]-1239.7))
    def yd(i):
        t=min(1,max(0,(L[i]-(L[fe]-dn))/dn));t=t*t*(3-2*t);y=top+(hy(*fl[i])+.12-top)*t;t=min(1,max(0,1-L[i]/dn));t=t*t*(3-2*t);return y+(hy(*fl[i])+.12-y)*t   # down to the ground at both ends
    Y=[yd(i) for i in range(n)];W_=6.9;TL,TR=sides(fl,W_);IL,IR=sides(fl,W_-1.5);UL,UR=sides(fl,2.6);PC=(196,194,190)
    for i in range(n-1):
        y0,y1=Y[i],Y[i+1];v=lambda P,k,d:S.v(P[k][0],Y[k]+d,P[k][1]);M.quad(v(IL,i,0),v(IL,i+1,0),v(IR,i+1,0),v(IR,i,0),GRAN,(104,104,106))
        for P,Q,sg in((TL,IL,1),(TR,IR,-1)):
            f=lambda *q:M.quad(*(q if sg>0 else q[::-1]),GRC,PC)
            f(v(P,i,.75),v(P,i+1,.75),v(Q,i+1,.75),v(Q,i,.75));f(v(Q,i,.75),v(Q,i+1,.75),v(Q,i+1,0),v(Q,i,0));f(v(P,i,-.75),v(P,i+1,-.75),v(P,i+1,.75),v(P,i,.75))
        for P,Q,sg in((TL,UL,1),(TR,UR,-1)):
            q=(v(Q,i,-1.7),v(Q,i+1,-1.7),v(P,i+1,-.75),v(P,i,-.75));M.quad(*(q if sg>0 else q[::-1]),GRC,(170,168,164))
        M.quad(v(UL,i,-1.7),v(UR,i,-1.7),v(UR,i+1,-1.7),v(UL,i+1,-1.7),GRC,(160,158,154))
        for o_,c in((.0,(236,232,214)),(2.7,(230,230,226)),(-2.7,(230,230,226))):
            if o_==0 or i%2==0:
                a_,b_=sides(fl,o_+.07)[0],sides(fl,o_-.07)[0];M.quad(v(a_,i,.03),v(a_,i+1,.03),v(b_,i+1,.03),v(b_,i,.03),PLAS,c)
        if not lod or i%2==0:   # greenery on the edges, as on the photographs
            for P in(TL,TR):x,z=P[i];cx_,cz_=fl[i];k=.9;x,z=cx_+(x-cx_)*k,cz_+(z-cz_)*k;clump(M,x-S.x,Y[i]+.7,z-S.z,.6,(120,146,70) if i%3 else (176,172,86),i)
    for P in(TL,TR):rail(M,S,[P[i] for i in range(0,n,1 if not lod else 2)],lambda x,z,P=P:Y[min(range(n),key=lambda k:hypot(P[k][0]-x,P[k][1]-z))]+.75,(214,216,216),.95)
    d=8
    while d<L[-1]:
        i=min(range(n),key=lambda k:abs(L[k]-d));y=Y[i];g=hy(*fl[i]);d+=24
        if y-1.7-g>1.2:
            x,z=fl[i][0]-S.x,fl[i][1]-S.z;rcol(M,(x,z),g-1,y-3.0,1.05,CONC,(186,184,180),12)
            for q in range(3):r0,r1=1.05+.75*q/1.0*.9,1.05+.75*(q+1)*.9;yy=y-3.0+q*.45;k=12;[M.quad((x+cos(2*pi*(j+1)/k)*r0,yy,z+sin(2*pi*(j+1)/k)*r0),(x+cos(2*pi*j/k)*r0,yy,z+sin(2*pi*j/k)*r0),(x+cos(2*pi*j/k)*r1,yy+.45,z+sin(2*pi*j/k)*r1),(x+cos(2*pi*(j+1)/k)*r1,yy+.45,z+sin(2*pi*(j+1)/k)*r1),CONC,(192,190,186)) for j in range(k)]
            M.sol.append(orient([(x+cos(2*pi*j/8)*1.2,z+sin(2*pi*j/8)*1.2) for j in range(8)]))
        elif y-g>.25:
            pass
        lamp(M,TL[i][0]-S.x,y+.6,TL[i][1]-S.z,atan2(fl[i][0]-TL[i][0],fl[i][1]-TL[i][1]),7.5)
    # solid flanks where the ramp comes down
    k0=next((i for i in range(n) if Y[i]-1.7-hy(*fl[i])<2.6 and i>n//2),n-2)
    for i in range(k0,n-1):
        for P,sg in((TL,1),(TR,-1)):q=(S.v(P[i][0],hy(*fl[i])-1.5,P[i][1]),S.v(P[i+1][0],hy(*fl[i+1])-1.5,P[i+1][1]),S.v(P[i+1][0],Y[i+1]-.7,P[i+1][1]),S.v(P[i][0],Y[i]-.7,P[i][1]));M.quad(*(q if sg>0 else q[::-1]),GRC,(182,180,176))
    a,b=TL[k0],TR[k0];both(M,[S.v(a[0],hy(*fl[k0])-1,a[1]),S.v(b[0],hy(*fl[k0])-1,b[1]),S.v(b[0],Y[k0]-.7,b[1]),S.v(a[0],Y[k0]-.7,a[1])],GRC,(174,172,168))
    k1=next(i for i in range(k0,n) if Y[i]-hy(*fl[i])<.4);q=TL[k0:k1:2]+[TL[k1]]+[TR[k1]]+TR[k0:k1:2][::-1];M.sol.append(orient(S.p(q)))
    # the same at the other end, by the hotel
    j0=next(i for i in range(n) if Y[i]-1.7-hy(*fl[i])>=2.6)
    for i in range(j0):
        for P,sg in((TL,1),(TR,-1)):q=(S.v(P[i][0],hy(*fl[i])-1.5,P[i][1]),S.v(P[i+1][0],hy(*fl[i+1])-1.5,P[i+1][1]),S.v(P[i+1][0],Y[i+1]-.7,P[i+1][1]),S.v(P[i][0],Y[i]-.7,P[i][1]));M.quad(*(q if sg>0 else q[::-1]),GRC,(182,180,176))
    a,b=TL[j0],TR[j0];both(M,[S.v(a[0],hy(*fl[j0])-1,a[1]),S.v(b[0],hy(*fl[j0])-1,b[1]),S.v(b[0],Y[j0]-.7,b[1]),S.v(a[0],Y[j0]-.7,a[1])],GRC,(174,172,168))
    j1=max(i for i in range(j0+1) if Y[i]-hy(*fl[i])<.4);q=TL[j1:j0:2]+[TL[j0]]+[TR[j0]]+TR[j1:j0:2][::-1];M.sol.append(orient(S.p(q)))
    # ================= east side: round wells of the car park, lawns, striped walk
    for x,y,R_ in((995,162,8.0),(930,397,10.8)):
        X,Z=Bp(x,y);g=hy(X,Z);k=18 if lod else 36;c_=lambda r_:[(X-S.x+cos(-2*pi*i/k)*r_,Z-S.z+sin(-2*pi*i/k)*r_) for i in range(k)]
        for r_,h_,cc in((R_+2.4,.55,(188,186,182)),(R_+.6,1.25,(206,204,200))):P=orient(c_(r_));ring(M,P,g-1.5,g+h_,GRC,cc)
        a,b=c_(R_+2.4),c_(R_+.6);[M.quad((a[i][0],g+.55,a[i][1]),(a[(i+1)%k][0],g+.55,a[(i+1)%k][1]),(b[(i+1)%k][0],g+.55,b[(i+1)%k][1]),(b[i][0],g+.55,b[i][1]),ROOF,GRS) for i in range(k)]
        a,b=c_(R_+.6),c_(R_);[M.quad((a[i][0],g+1.25,a[i][1]),(a[(i+1)%k][0],g+1.25,a[(i+1)%k][1]),(b[(i+1)%k][0],g+1.25,b[(i+1)%k][1]),(b[i][0],g+1.25,b[i][1]),GRC,(220,218,214)) for i in range(k)]
        [M.quad((b[i][0],g+.2,b[i][1]),(b[(i+1)%k][0],g+.2,b[(i+1)%k][1]),(b[(i+1)%k][0],g+1.25,b[(i+1)%k][1]),(b[i][0],g+1.25,b[i][1]),GRC,(120,118,116)) for i in range(k)]
        for r_,h_,cc in((R_,.22,(58,60,64)),(R_*.62,.24,(34,36,40))):M.poly([(p[0],g+h_,p[1]) for p in c_(r_)],GRAN,cc)
        rail(M,S,[(p[0]+S.x,p[1]+S.z) for p in c_(R_+.3)+c_(R_+.3)[:1]],lambda x,z,g=g:g+1.25);M.sol.append(orient(c_(R_+2.4)))
        for t in range(0,360,45 if not lod else 90):clump(M,X-S.x+cos(t*pi/180)*(R_+1.5),g+.5,Z-S.z+sin(t*pi/180)*(R_+1.5),.7,(120,146,70),t)
    for P,kd,t in(([Bp(942,280),Bp(970,264),Bp(1035,292),Bp(1038,318),Bp(1020,330),Bp(960,312)],'grass',3),([Bp(945,205),Bp(968,215),Bp(985,214),Bp(950,250),Bp(942,240)],'grass',1),([Bp(985,330),Bp(1016,345),Bp(1010,392),Bp(985,425),Bp(984,370)],'grass',2)):bed(M,S,P,.45,kd,t,len(P)*7)
    E1=[Bp(1040,150),Bp(1050,250),Bp(1036,330),Bp(1010,430),Bp(960,475)]
    P=cat([Bp(1090,95),Bp(1066,190),Bp(1052,270),Bp(1040,345),Bp(1016,430),Bp(965,482),Bp(890,470)],3 if lod else 6);S.ribbon(P,3.2,.08,GRAN,(186,182,176))
    for i in range(0,len(P),2 if not lod else 3):
        x,z=sides(P,3.6)[1][i]
        if dF(x,z)>8:lamp(M,x-S.x,hy(x,z),z-S.z,0,6.5) if i%4==0 else None
# ================================================================ Port Baku: before and round the canopy
def ppark(M):
    S=S_(M,890,1115);lod=M.lod;r=random.Random(8)
    free=lambda x,z,q=1.5:not road(x,z,q)
    # the canopy's rim in the world, a little outside it
    rim=[(792,1098),(800,1112),(812,1122),(826,1130),(842,1137),(858,1141),(876,1143),(894,1143),(910,1139),(926,1131),(940,1121),(949,1110)]
    P=cat(rim,3 if lod else 7);O=sides(P,-4.2)[0];O2=sides(P,4.2)[0];cx,cz=870,1090;O=O if hypot(O[9][0]-cx,O[9][1]-cz)>hypot(O2[9][0]-cx,O2[9][1]-cz) else O2
    d=0;last=None;k=0
    for a in O:   # low hedge, small trees and lamps between shops and cars
        if last and hypot(a[0]-last[0],a[1]-last[1])<(2.6 if lod else 1.15):continue
        last=a;k+=1
        if not free(*a,1.6):continue
        clump(M,a[0]-S.x,hy(*a)-.05,a[1]-S.z,.72,(78,108,58) if k%5 else (190,70,92),k)
        if k%7==0 and not lod:GREEN.append((0,round(a[0],1),round(a[1],1),.7))
        if k%(9 if lod else 20)==10:lamp(M,a[0]-S.x,hy(*a),a[1]-S.z,atan2(a[0]-cx,a[1]-cz),7.5)
    # the square between canopy and tower: a fan of grey setts, trees, a show stand with a car, flags
    F0=(944,1096);T=[]
    n=8 if lod else 16
    for i in range(n):
        for j in range(3 if lod else 6):
            t0,t1=1.0-1.05*i/n,1.0-1.05*(i+1)/n;r0,r1=(6+j*(36/(3 if lod else 6))),(6+(j+1)*(36/(3 if lod else 6)));q=[(F0[0]+cos(t)*R,F0[1]+sin(t)*R) for t,R in((t0,r0),(t0,r1),(t1,r1),(t1,r0))]
            if all(free(*p,.6) for p in q) and all(hypot(max(0,(p[0]-966)*1),0)<34 and not tw((p[0],p[1])) for p in q):S.flat(q,.07,GRAN,(176,174,172) if (i+j)%2 else (156,156,156))
    x,z=954,1124
    if free(x,z,4):
        g=hy(x,z);k=22;M.poly([(x-S.x+cos(-2*pi*i/k)*5,g+.3,z-S.z+sin(-2*pi*i/k)*5) for i in range(k)],ALU,(40,42,46));ring(M,orient([(x-S.x+cos(2*pi*i/k)*5,z-S.z+sin(2*pi*i/k)*5) for i in range(k)]),g-.6,g+.3,ALU,(200,202,204));car(M,x-S.x,g+.3,z-S.z,.9,(30,32,36));M.sol.append(orient([(x-S.x+cos(2*pi*i/8)*5,z-S.z+sin(2*pi*i/8)*5) for i in range(8)]))
    for x,z in((948,1113),(960,1112),(968,1106),(964,1118),(975,1108)):
        if free(x,z,2):bed(M,S,[(x+cos(t*pi/3)*1.7,z+sin(t*pi/3)*1.7) for t in range(6)],.55,'mix',1,int(x),(214,206,190))
    for x,z in((946,1130),(958,1133),(970,1126)):
        if free(x,z,1):lamp(M,x-S.x,hy(x,z),z-S.z,0,7.5)
    # Keykab street: the old house has its own pavement with a row of planes and parked cars
    a,b=(772,1090),(782,1160)
    for i in range(9 if not lod else 5):
        t=i/8 if not lod else i/4;x,z=a[0]+(b[0]-a[0])*t+4.6,a[1]+(b[1]-a[1])*t
        if free(x,z,1.5) and not lod:GREEN.append((0,round(x,1),round(z,1),.9))
    PC=[(236,236,234),(28,30,34),(150,156,160),(120,30,34),(44,62,92),(214,214,212)]
    for i in range(14):
        t=(i+.5)/14;x,z=a[0]+(b[0]-a[0])*t+8.6,a[1]+(b[1]-a[1])*t
        if free(x,z,2.6):car(M,x-S.x,hy(x,z)+.02,z-S.z,-.13+pi*(i%2),PC[i%6]);M.sol.append(orient([(x-S.x+u,z-S.z+v) for u,v in((-2.2,-.95),(2.2,-.95),(2.2,.95),(-2.2,.95))]))
def tw(p):return pip(p,[(975,1098),(989,1110),(1097,1037),(1077,956),(950,988)]) or p[0]<941
def car(M,x,y,z,a,c):
    """a parked car: bonnet, glass house, four wheels"""
    def f(Q):
        B(Q,-2.2,2.2,.32,.86,-.88,.88,ALU,c,'fltk');k=[(-1.75,.86),(-1.2,1.46),(.55,1.48),(1.25,.88)];w=.8
        for (p,h0),(q,h1) in zip(k,k[1:]):
            m=24 if h0!=h1 and abs(h1-h0)>.3 else ALU;Q.quad((p,h0,w),(q,h1,w),(q,h1,-w),(p,h0,-w),m,(150,160,170) if m==24 else c,[(.05,.05),(.05,.95),(.95,.95),(.95,.05)] if m==24 else None)
        for s in(1,-1):q=[(k[0][0],k[0][1],w*s),(k[3][0],k[3][1],w*s),(k[2][0],k[2][1],w*s),(k[1][0],k[1][1],w*s)];Q.poly(q if s>0 else q[::-1],24,(150,160,170),[(.05,.05),(.95,.05),(.8,.95),(.2,.95)])
        n=6 if M.lod else 10
        for u in(-1.35,1.35):
            for s in(1,-1):P=[(u+cos(2*pi*i/n)*.33,.33+sin(2*pi*i/n)*.33,.9*s) for i in range(n)];Q.poly(P if s>0 else P[::-1],PLAS,(26,26,28));P=[(u+cos(2*pi*i/n)*.19,.33+sin(2*pi*i/n)*.19,.915*s) for i in range(n)];Q.poly(P if s>0 else P[::-1],ALU,(180,182,184))
        for s in(-.6,.6):Q.quad((2.21,.62,s+.2),(2.21,.62,s-.2),(2.21,.76,s-.2),(2.21,.76,s+.2),PLAS,(240,240,230));Q.quad((-2.21,.62,s-.2),(-2.21,.62,s+.2),(-2.21,.76,s+.2),(-2.21,.76,s-.2),PLAS,(180,30,30))
    M.put(M.mod(('car',c),f),x,y,z,a)
# the garden on the roof of the mall, laid out as from the air; local places of the mall model
def roofgarden(M,y):
    lod=M.lod;r=random.Random(12)
    def area_(P,lay,c,h=.05):cap(M,orient(smooth(P,1 if lod else 2)),y+h,lay,c)
    area_([(-61,36),(-52,33),(-47,44),(-52,54),(-60,48)],ROOF,GRS);area_([(-33,44),(-24,52),(-16,66),(-20,76),(-30,72),(-40,60)],ROOF,GRS)
    area_([(33,70),(46,66),(62,68),(70,74),(64,84),(50,90),(36,86)],ROOF,GRS);area_([(-8,86),(2,78),(4,92),(-4,94)],ROOF,GRS)
    k=14 if lod else 30;C_=lambda cx,cz,R:[(cx+cos(-2*pi*i/k)*R,cz+sin(-2*pi*i/k)*R) for i in range(k)]
    for R,h,c in((6.6,.07,(196,168,148)),(4.6,.1,(222,212,194)),(3.0,.13,(196,168,148))):M.poly([(p[0],y+h,p[1]) for p in C_(-42,52,R)],GRAN,c)
    ring(M,orient(C_(-42,52,1.9)),y,y+.55,GRAN,(206,198,182));M.poly([(p[0],y+.45,p[1]) for p in C_(-42,52,1.8)],PLAS,(96,170,190))
    # rocks and water in the middle, pines round them
    area_([(0,66),(10,62),(24,63),(32,70),(28,80),(16,85),(4,82),(-2,74)],GRAN,(186,150,134),.06);area_([(6,69),(16,66),(26,70),(24,77),(14,80),(6,76)],PLAS,(88,150,170),.12)
    for _ in range(12 if lod else 34):t=r.random()*2*pi;x,z=15+cos(t)*r.uniform(9,14),73+sin(t)*r.uniform(5.5,9);clump(M,x,y,z,r.uniform(.5,1.2),(176,160,146),t) if r.random()<.6 else clump(M,x,y,z,r.uniform(.5,.9),(92,120,64),t)
    P=[(-57,40),(-54,48),(-34,52),(-26,60),(-22,70),(-36,64),(38,74),(46,72),(56,74),(62,78),(50,84),(42,82),(2,64),(28,66),(30,78),(8,84),(-4,88)]
    for i,(x,z) in enumerate(P):leafy(M,x,y,z,4.4+i%3*.7,1.7,((78,108,58),(104,132,66),(122,100,58))[i%3],False,i)
    for i in range(0 if lod else 40):
        a=P[i%len(P)];clump(M,a[0]+r.uniform(-3,3),y,a[1]+r.uniform(-3,3),r.uniform(.4,.8),FLO[i%5],i)
    def star(cx,cz,y2,w,d):   # the formal garden with its star-shaped basin, on the terrace of the eastern house
        B(M,cx-w/2,cx+w/2,y2,y2+.05,cz-d/2,cz+d/2,GRAN,(222,210,188),'t');k=16;P=[(cx+cos(-2*pi*i/k)*(2.6 if i%2 else 3.9),cz+sin(-2*pi*i/k)*(2.6 if i%2 else 3.9)) for i in range(k)];ring(M,orient(P),y2,y2+.6,GRAN,(214,204,186));M.poly([(p[0],y2+.5,p[1]) for p in P],PLAS,(110,180,196));rcol(M,(cx,cz),y2,y2+1.5,.25,GRAN,(230,224,210),8)
        for sx in(-1,1):
            for x0,x1 in((5.5,9.5),(10.5,14.5)):
                for z0,z1 in((-5.2,-1.2),(1.2,5.2)):q=(cx+sx*x0,cx+sx*x1);B(M,min(q),max(q),y2,y2+.55,cz+z0,cz+z1,ROOF,(84,112,62),'fltk');clump(M,cx+sx*(x0+x1)/2,y2+.5,cz+(z0+z1)/2,.9,FLO[1] if x0<6 else FLO[0],x0)
    star(59.8,55.2,12.0+13*3.35+.02,34,13.4)
