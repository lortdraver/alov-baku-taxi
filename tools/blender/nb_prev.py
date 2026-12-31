# houses round the metro Neftçilər, after photographs and a film shot on the street
from nk import *
SD=0
def wall_glass(M,a,b,y,h,pw=1.5,ph=1.8,lay=20,o=0.0,c=W3):
    l=hypot(b[0]-a[0],b[1]-a[1]);nx,nz=-(b[1]-a[1])/l*o,(b[0]-a[0])/l*o;n=max(1,round(l/pw));m=max(1,round(h/ph))
    M.quad((a[0]+nx,y,a[1]+nz),(b[0]+nx,y,b[1]+nz),(b[0]+nx,y+h,b[1]+nz),(a[0]+nx,y+h,a[1]+nz),lay,c,[(0,0),(n,0),(n,m),(0,m)])
def at(a,b,s,o=0):l=hypot(b[0]-a[0],b[1]-a[1]);ux,uz=(b[0]-a[0])/l,(b[1]-a[1])/l;return(a[0]+ux*s-uz*o,a[1]+uz*s+ux*o)
def slab(M,a,b,s0,s1,y0,y1,o0,o1,lay,c):
    """a box on the wall a-b"""
    p,q=at(a,b,s0,o1),at(a,b,s1,o1);r,t=at(a,b,s0,o0),at(a,b,s1,o0);Q=M.quad;v=lambda k,y:(k[0],y,k[1])
    Q(v(p,y0),v(q,y0),v(q,y1),v(p,y1),lay,c);Q(v(p,y1),v(q,y1),v(t,y1),v(r,y1),lay,c);Q(v(r,y0),v(t,y0),v(q,y0),v(p,y0),lay,c);Q(v(r,y0),v(p,y0),v(p,y1),v(r,y1),lay,c);Q(v(q,y0),v(t,y0),v(t,y1),v(q,y1),lay,c)
L_=lambda a,b:hypot(b[0]-a[0],b[1]-a[1])
def shopbay(M,w,h,col,mat=ASH,awn=None,fr=(70,66,60)):
    def f(Q):
        hole(Q,w,h,.35,w-.35,.15,h-1.1,mat,col,.35);glass(Q,.35,w-.35,.15,h-1.1,-.35,23)
        if not M.lod:frame(Q,.35,w-.35,.15,h-1.1,-.3,fr,(.34,.67),(.72,))
        if awn:
            Q.quad((.15,h-1.75,1.1),(w-.15,h-1.75,1.1),(w-.15,h-1.05,.02),(.15,h-1.05,.02),MET,awn);Q.quad((w-.15,h-1.75,1.1),(.15,h-1.75,1.1),(.15,h-1.05,.02),(w-.15,h-1.05,.02),MET,awn);Q.quad((.15,h-1.95,1.1),(w-.15,h-1.95,1.1),(w-.15,h-1.75,1.1),(.15,h-1.75,1.1),MET,(240,236,226))
    return M.mod(('shop',w,h,col,mat,awn),f)
def bay(M,w,h,ww,sh,wh,mat,col,arch=0,fr=(238,236,230),sur=0,v=(.5,),hz=(.68,),lay=22):
    def f(Q):
        s0,s1=(w-ww)/2,(w+ww)/2;hole(Q,w,h,s0,s1,sh,sh+wh,mat,col,.28,arch,M.lod)
        if not arch:glass(Q,s0,s1,sh,sh+wh,-.28,lay)
        if not M.lod:
            frame(Q,s0,s1,sh,sh+wh,-.22,fr,v,hz);lbox(Q,s0-.12,s1+.12,sh-.12,sh,0,.14,mat,col)
            if sur:lbox(Q,s0-.18,s0,sh,sh+wh,0,.08,mat,col,'fl');lbox(Q,s1,s1+.18,sh,sh+wh,0,.08,mat,col,'fl')
    return M.mod(('bay',w,h,ww,sh,wh,mat,col,arch,fr,sur,lay),f)
# ------------------------------------------------ Orbita
def orbita(M,W):
    S=(228,208,170);D=(208,186,146);R=(150,34,34)
    H=orient(W([(7778,-3086),(7816,-2998.3),(7828.7,-3007.5),(7836.5,-3023.9),(7822.3,-3049.5),(7806.6,-3097)]))
    ring(M,H,-3.5,0,GRAN,(120,112,104))
    for i,a,b,l,an in edges(H):
        A=[(178,34,34),(28,112,70),(30,30,34),(178,34,34),(214,190,150)];ms=[shopbay(M,4.2,4.4,S,ASH,c) for c in A]
        if l>12:row(M,a,b,0,4.2,lambda i,n:ms[(i*3+1)%5])
        else:plain(M,a,b,0,4.4,ASH,S)
    mould(M,H,[(0,4.3),(.22,4.42),(.22,4.62),(.1,4.7),(.1,5.35),(.3,5.5),(.3,5.62),(-.3,5.7)],ASH,D);cap(M,offset(H,-.25),5.6,ROOF,(150,142,130))
    mould(M,H,[(.14,4.74),(.14,5.32)],MET,R)
    G=offset(H,-2.2);rz=8.9
    for i,a,b,l,an in edges(G):
        wall_glass(M,a,b,5.6,2.9,1.5,1.45,20)
        if not M.lod:
            m=M.mod(('post',),lambda Q:lbox(Q,-.07,.07,0,2.9,0,.14,MET,(228,228,224),'fl'))
            for k in range(int(l/4.5)+1):p=at(a,b,min(l,k*4.5));M.put(m,p[0],5.6,p[1],an)
    mould(M,G,[(0,8.4),(.5,8.5),(.5,8.75),(0,rz)],MET,(70,98,120));cap(M,offset(G,.02),rz,ROOF,(112,128,140))
    # the taller stone part
    T=orient(W([(7839.3,-3009),(7851.4,-2991.9),(7874.1,-3008.3),(7856.3,-3033.8),(7842.6,-3060.1),(7822.3,-3049.5),(7836.5,-3023.9)]));ring(M,T,-3.5,0,GRAN,(120,112,104));h=10.2
    for i,a,b,l,an in edges(T):
        g=shopbay(M,4.2,4.2,S);w1=bay(M,4.2,4.2,1.7,.8,2.5,ASH,S,0,(60,60,62),1);w2=bay(M,4.2,4.2,1.5,.8,1.9,ASH,S,1,(60,60,62),1)
        if l<3:plain(M,a,b,0,h,ASH,S);continue
        row(M,a,b,0,4.2,lambda i,n:g);row(M,a,b,4.2,4.2,lambda i,n:w2 if i%3==1 else w1);plain(M,a,b,8.4,h-8.4,ASH,S)
    mould(M,T,[(0,4.1),(.16,4.2),(.16,4.45),(0,4.55)],ASH,D);mould(M,T,[(0,h-.7),(.3,h-.5),(.3,h-.25),(.12,h-.2),(.12,h+.3),(.35,h+.42),(.35,h+.56),(-.4,h+.6)],ASH,D);cap(M,offset(T,-.35),h+.5,ROOF,(150,142,130))
    if not M.lod:
        m=M.mod('dent',lambda Q:lbox(Q,-.14,.14,0,.26,0,.26,ASH,D,'flb'))
        for i,a,b,l,an in edges(T):
            for k in range(int(l/.7)):p=at(a,b,(k+.5)*.7);M.put(m,p[0],h-.78,p[1],an)
    # the front with the name: three round-topped windows over the goldsmiths
    a,b=W([(7839.3,-3009),(7851.4,-2991.9)])
    if area(T)<0:
        k=[tuple(q) for q in T];i=min(range(len(k)),key=lambda i:hypot(k[i][0]-a[0],k[i][1]-a[1]));
        if hypot(k[(i+1)%len(k)][0]-b[0],k[(i+1)%len(k)][1]-b[1])>1:a,b=b,a
    n=(at((0,0),(b[0]-a[0],b[1]-a[1]),0,1));c0,c1=at(a,b,1.2,1.3),at(a,b,13.2,1.3);d0,d1=at(a,b,1.2,-6),at(a,b,13.2,-6);F=orient([c0,c1,d1,d0]);ht=14.2
    for i,p,q,l,an in edges(F):
        if hypot(p[0]-c0[0],p[1]-c0[1])+hypot(q[0]-c1[0],q[1]-c1[1])<.1 or hypot(p[0]-c1[0],p[1]-c1[1])+hypot(q[0]-c0[0],q[1]-c0[1])<.1:
            for s,k in((0,2.4),(9.6,2.4)):A,B=at(p,q,s),at(p,q,s+k);plain(M,A,B,0,ht,ASH,S)
            m0=M.mod('orbg',lambda Q:(hole(Q,7.2,4.4,.2,7,.1,3.1,ASH,S,.5),glass(Q,.2,7,.1,3.1,-.5,23,4,1),lbox(Q,.1,7.1,3.15,4.25,0,.16,MET,(120,24,30))));A=at(p,q,2.4);M.put(m0,A[0],0,A[1],an)
            m1=bay(M,2.4,ht-4.4,1.35,.9,3.4,ASH,S,1,(50,54,60),1,(.5,),(.33,.66))
            for k in range(3):A=at(p,q,2.4+2.4*k);M.put(m1,A[0],4.4,A[1],an)
            if not M.lod:
                for s in(2.3,9.5):slab(M,p,q,s,s+.2,4.4,ht-1.4,0,.14,ASH,D)
            word(M,'ORBİTA',p,q,11.3,1.35,30,(60,130,220),.2)
            word(M,'QIZIL',p,q,3.4,.62,30,(250,246,240),.2)
        else:plain(M,p,q,0,ht,ASH,S)
    mould(M,F,[(0,ht-.4),(.3,ht-.2),(.3,ht+.1),(-.3,ht+.15)],ASH,D);cap(M,offset(F,-.2),ht+.1,ROOF,(150,142,130))
    # flight of steps between the two parts
    s0=W([(7831.2,-3000.5)])[0];an=atan2(-(b[1]-a[1]),b[0]-a[0])
    M.sol+=[H,T,F]
# ------------------------------------------------ LC Waikiki
def lcw(M,W):
    P=orient(W([(7873.6,-2930.5),(7858.4,-2921.4),(7894.8,-2861),(7910,-2870.1)]));WH=(243,244,245);SI=(196,200,203);H=17.4;g=5
    a0,b0=W([(7858.4,-2921.4),(7894.8,-2861)]);fr=None
    ring(M,P,-3.5,.35,GRAN,(104,102,100))
    for i,a,b,l,an in edges(P):
        front=abs(l-L_(a0,b0))<1 and min(hypot(a[0]-a0[0],a[1]-a0[1]),hypot(b[0]-a0[0],b[1]-a0[1]))<1
        if front:fr=(a,b)
        # street floor: glass set back behind silver piers
        A,B=at(a,b,0,-1.3),at(a,b,l,-1.3);wall_glass(M,A,B,.35,3.6,2.2,3.6,23)
        M.quad((a[0],.35,a[1]),(b[0],.35,b[1]),(B[0],.35,B[1]),(A[0],.35,A[1]),STEP,(205,202,196))
        m=M.mod('pier',lambda Q:(lbox(Q,-.45,.45,0,3.7,-1.2,.05,ALU,(222,224,226),'fl'),lbox(Q,-.6,.6,3.2,3.7,-.9,.12,ALU,(222,224,226),'flb')));n=round(l/6.2)
        for k in range(n+1):p=at(a,b,min(max(l*k/n,.5),l-.5));M.put(m,p[0],.35,p[1],an)
        # white panels with long ribbons of glass
        for f in range(3):
            y=g+f*4.1;plain(M,a,b,y,1.5,ALU,WH);A,B=at(a,b,0,-.22),at(a,b,l,-.22);wall_glass(M,A,B,y+1.5,1.55,1.5,1.55,20);plain(M,a,b,y+3.05,1.05,ALU,WH)
            if not M.lod:
                v=lambda k,y:(k[0],y,k[1]);M.quad(v(a,y+1.5),v(b,y+1.5),v(B,y+1.5),v(A,y+1.5),ALU,WH);M.quad(v(A,y+3.05),v(B,y+3.05),v(b,y+3.05),v(a,y+3.05),ALU,WH)
            if front:
                for s in(.27,.46,.65):slab(M,a,b,l*s,l*s+3.2,y+1.45,y+3.1,-.22,.02,ALU,WH)
    # hollow silver band over the shop windows
    mould(M,P,[(-.3,3.7),(.35,3.85),(.25,4.25),(.45,4.75),(.62,4.95),(.62,5.12),(0,5.16)],ALU,SI);mould(M,P,[(0,H-.3),(.25,H-.2),(.25,H+.35),(-.4,H+.4)],ALU,WH);cap(M,offset(P,-.35),H+.3,ROOF,(214,214,212))
    a,b=fr;l=L_(a,b);sg=24 if not M.lod else 12
    for s in(5.6,l-5.6):
        c=at(a,b,s,-3.4);r=6.2;C=[(c[0]+cos(2*pi*k/sg)*r,c[1]-sin(2*pi*k/sg)*r) for k in range(sg)];C=orient(C)
        for y0,y1,n in((5.1,H+1.6,7),):
            for k in range(sg):
                p,q=C[k],C[(k+1)%sg];M.quad((p[0],y0,p[1]),(q[0],y0,q[1]),(q[0],y1,q[1]),(p[0],y1,p[1]),21,W3,[(k,0),(k+1,0),(k+1,n),(k,n)])
        ring(M,offset(C,.02),0,.35,GRAN,(104,102,100))
        for k in range(sg):p,q=C[k],C[(k+1)%sg];M.quad((p[0],.35,p[1]),(q[0],.35,q[1]),(q[0],3.8,q[1]),(p[0],3.8,p[1]),23,W3,[(k,0),(k+1,0),(k+1,1),(k,1)])
        mould(M,C,[(0,3.75),(.45,3.9),(.3,4.3),(.5,4.8),(.62,5.0),(.62,5.14),(0,5.2)],ALU,SI);mould(M,C,[(0,H+1.3),(.3,H+1.4),(.3,H+1.75),(-.3,H+1.8)],ALU,SI);cap(M,offset(C,-.2),H+1.7,ROOF,(70,78,82))
        # clock-work of ribs on the dark round roof
        if not M.lod:
            for k in range(0,sg,2):an=2*pi*k/sg;box(M,c[0]+cos(an)*r*.5,H+1.7,c[1]-sin(an)*r*.5,r*.95,.12,.12,an,MET,(196,200,203))
    # swelling glass hall on the roof
    c=at(a,b,l*.5,-7);t=atan2(-(b[1]-a[1]),b[0]-a[0]);N=14 if not M.lod else 7;R=[]
    for k in range(N+1):
        an=pi*k/N;u,v=-cos(an)*13,sin(an)*6.6;R.append((c[0]+cos(t)*u+sin(t)*v,c[1]-sin(t)*u+cos(t)*v))
    R=orient(R);ring(M,R,H+.3,H+3,20);mould(M,R,[(0,H+2.8),(.3,H+2.9),(.3,H+3.2),(-.3,H+3.25)],ALU,WH);cap(M,offset(R,-.2),H+3.2,ROOF,(226,226,224))
    word(M,'LC WAIKIKI',a,b,3.98,.92,30,(40,86,190),.68,.24);word(M,'LC WAIKIKI',a,b,3.98,.92,30,(40,86,190),.68,.72);word(M,'LC WAIKIKI',a,b,14.3,1.5,30,(40,86,190),.1)
    M.sol+=[P]
# ------------------------------------------------ McDonald's after the rebuilding of December 2026, from the film
GN=(84,104,88);TC=(236,122,74);WD=(255,150,96);GF=(150,142,124)
def leaf(M,a,b,s0,s1,y,h0,h1,mat,col,fr=GF,v=(.5,),hz=(),lay=22,d=.3,o=0.0,key=''):
    """one opening of its own size, glazed, in the wall a-b"""
    w=s1-s0
    def f(Q):
        hole(Q,w,h1-h0,.0,w,.0,h1-h0,mat,col,d,0,M.lod);glass(Q,0,w,0,h1-h0,-d,lay,1,1)
        if not M.lod:frame(Q,0,w,0,h1-h0,-d+.06,fr,v,hz,.08)
    p=at(a,b,s0,o);an=atan2(-(b[1]-a[1]),b[0]-a[0]);M.put(M.mod(('lf',round(w,2),round(h1-h0,2),mat,col,fr,v,hz,lay),f),p[0],y+h0,p[1],an)
def storey(M,a,b,y,h,ops,mat,col):
    """a floor of wall with openings (s0,s1,h0,h1,{...}) from left to right"""
    l=L_(a,b);s=0;W=lambda s0,s1,y0,y1:plain(M,at(a,b,s0),at(a,b,s1),y0,y1-y0,mat,col) if s1-s0>.02 and y1-y0>.02 else 0
    for s0,s1,h0,h1,k in ops:W(s,s0,y,y+h);W(s0,s1,y,y+h0);W(s0,s1,y+h1,y+h);leaf(M,a,b,s0,s1,y,h0,h1,mat,col,**k);s=s1
    W(s,l,y,y+h)
def ribs(M,a,b,s0,s1,y0,y1):
    n=max(2,round((s1-s0)/.24));slab(M,a,b,s0,s1,y0,y1,0,.12,MET,(150,62,38))
    if M.lod:slab(M,a,b,s0,s1,y0,y1,.1,.3,MET,(196,88,54));return
    m=M.mod(('rib',round(y1-y0,2)),lambda Q:lbox(Q,-.065,.065,0,y1-y0,.1,.34,MET,(212,96,58),'flt'));an=atan2(-(b[1]-a[1]),b[0]-a[0])
    for k in range(n):p=at(a,b,s0+(k+.5)*(s1-s0)/n);M.put(m,p[0],y0,p[1],an)
def lattice(M,P,i0,i1,y,o1,cut=None,solid=.0):
    """open sun-screen carried out round the corners i0..i1 of P: bars along the wall, ribs across, a beam at the edge"""
    n=len(P);B=[offset(P,o1*k/5) for k in range(6)];RD=(150,66,42);v=lambda p,y:(p[0],y,p[1])
    for i in range(i0,i1):
        a,b=P[i%n],P[(i+1)%n];l=L_(a,b);an=atan2(-(b[1]-a[1]),b[0]-a[0])
        for k in range(1,6):
            A,C=B[k][i%n],B[k][(i+1)%n];h,w=(.34,.12) if k==5 else (.1,.12)
            if M.lod and k in(2,4):continue
            L=L_(A,C);sl=[(0,L)] if not cut or cut[0]!=i else [(0,L/2-cut[1]),(L/2+cut[1],L)]
            for s0,s1 in sl:slab(M,A,C,s0,s1,y,y+h,-w,0,MET,(206,96,60) if k==5 else RD);M.quad(v(at(A,C,s1,-w),y),v(at(A,C,s0,-w),y),v(at(A,C,s0,-w),y+h),v(at(A,C,s1,-w),y+h),MET,RD)
        if not M.lod:
            m=M.mod(('lat',o1),lambda Q:lbox(Q,-.05,.05,0,.2,0,o1-.1,MET,RD))
            for k in range(int(l/1.5)+1):
                s=min(l-.05,k*1.5+.05)
                if cut and cut[0]==i and abs(s-l/2)<cut[1]:continue
                p=at(a,b,s);M.put(m,p[0],y+.1,p[1],an)
def lean(M,P,i,y0,y1,o0,o1,w,col=GN):
    """corner pier that is thicker at one end"""
    n=len(P);A,B=offset(P,o0),offset(P,o1);v=lambda p,y:(p[0],y,p[1])
    for d in(-1,1):
        j=(i+d)%n;l=L_(P[i],P[j]);u=((P[j][0]-P[i][0])/l*w,(P[j][1]-P[i][1])/l*w);s=lambda q:(q[0]+u[0],q[1]+u[1]);q0,q1,r0,r1=A[i],s(A[i]),B[i],s(B[i]);t=s(P[i])
        if d==1:M.quad(v(q0,y0),v(q1,y0),v(r1,y1),v(r0,y1),GRC,col);M.quad(v(q1,y0),v(t,y0),v(t,y1),v(r1,y1),GRC,col)
        else:M.quad(v(q1,y0),v(q0,y0),v(r0,y1),v(r1,y1),GRC,col);M.quad(v(t,y0),v(q1,y0),v(r1,y1),v(t,y1),GRC,col)
def flags(M,p,q,y0,y1,sag=.5):
    """a string of little pennants"""
    if M.lod:return
    l=L_(p,q);n=int(l/.42);K=[(240,190,30),(230,110,40),(226,70,140),(50,90,190),(238,232,214),(190,40,50)]
    f=lambda t:(p[0]+(q[0]-p[0])*t,y0+(y1-y0)*t-sag*4*t*(1-t),p[1]+(q[1]-p[1])*t)
    for k in range(n):
        a,b=f(k/n+.12/n),f((k+.8)/n);c=((a[0]+b[0])/2,(a[1]+b[1])/2-.42,(a[2]+b[2])/2);M.poly([a,b,c],PLAS,K[k%6]);M.poly([b,a,c],PLAS,K[k%6])
def mcd(M,W):
    w,s,e,n=W([(7936.6,-2838.7),(7943.3,-2826.3),(7959.8,-2835.1),(7953.1,-2847.5)]);ch=3.7;tw=10.8
    c1,c2=at(s,w,ch),at(s,e,ch);t=at(s,e,tw);r=(t[0]+w[0]-s[0],t[1]+w[1]-s[1]);P=orient([w,c1,c2,t,r]);k=min(range(5),key=lambda i:L_(P[i],w)+1e-6);P=P[k:]+P[:k]
    # after this w-c1 is the side to the metro, c1-c2 the cut corner with the doors, c2-t the side to the ring
    if L_(P[1],c1)>.1:P=[P[0]]+P[1:][::-1]
    H=16.0;C5=[4.75,8.7,12.1,H];ring(M,P,-3.5,.5,GRAN,(150,150,148))
    F=[(P[i],P[(i+1)%5]) for i in range(5)];v3=(.333,.667);sh=(204,204,198)
    a,b=F[0];l=L_(a,b);x0,x1,x2,x3,x4=1.5,4.3,4.5,6.5,6.7;x5=l-.75
    B=lambda s0,s1,h0,h1,hz=(.55,),v=v3,**q:(s0,s1,h0,h1,dict(v=v,hz=hz,**q))
    storey(M,a,b,.5,4.4,[B(x0,x1,.05,4.0),B(x4,x5,.05,4.0)],GRC,GN);storey(M,a,b,4.9,3.9,[B(x0,x1,.25,3.4),B(x4,x5,.25,3.4)],GRC,GN)
    storey(M,a,b,8.8,3.3,[B(x0,x1,.7,2.9,(.7,)),B(x4,x5,.7,2.9,(.7,))],GRC,GN);storey(M,a,b,12.1,H-12.1,[B(x0,x1,.5,2.3,(.6,)),B(x4,x5,.5,2.3,(.6,))],GRC,GN);ribs(M,a,b,x2,x3,.5,14.7)
    # the poster by the neighbour's wall
    slab(M,a,b,.3,1.25,1.5,3.5,0,.12,MET,(40,42,44));slab(M,a,b,.38,1.17,1.58,3.42,.12,.14,MET,(222,60,30));slab(M,a,b,.46,1.09,2.3,3.2,.14,.15,MET,(246,196,40))
    a,b=F[1];l=L_(a,b);m=l/2
    storey(M,a,b,.5,4.4,[(.55,m-.95,.0,2.75,dict(v=())),(m-.95,m+.95,.0,2.75,dict(v=(.5,),lay=23)),(m+.95,l-.55,.0,2.75,dict(v=()))],GRC,GN)
    slab(M,a,b,.55,l-.55,3.3,4.55,0,.03,MET,(120,112,118))
    if not M.lod:
        for q in(.55,m-.95,m+.95,l-.63):slab(M,a,b,q,q+.08,3.25,4.55,.03,.07,MET,GF)
        for q in(m-.16,m+.1):slab(M,a,b,q,q+.05,1.3,2.5,.0,.1,MET,(220,218,210))
    storey(M,a,b,4.9,3.9,[(.6,m-.8,.25,3.4,dict(v=(),hz=(.55,))),(m+.8,l-.6,.25,3.4,dict(v=(),hz=(.55,)))],GRC,GN);storey(M,a,b,8.8,3.3,[B(.5,l-.5,.7,2.9,(.7,))],GRC,GN);storey(M,a,b,12.1,H-12.1,[B(.5,l-.5,.5,2.3,(.6,))],GRC,GN)
    WH=(248,246,240);slab(M,a,b,m-.8,m+.8,5.2,8.7,0,.7,ALU,WH);slab(M,a,b,m-1.12,m+1.12,4.65,5.25,0,1.75,ALU,WH);slab(M,a,b,m-.66,m+.66,6.35,7.7,.7,.78,GRC,(56,72,58));word(M,"McDonald's",a,b,6.92,.2,30,(255,204,30),.8,.5,.06)
    a,b=F[2];l=L_(a,b);storey(M,a,b,.5,4.4,[(.7,2.1,.05,4.0,dict(v=(),hz=(.55,)))],GRC,GN);storey(M,a,b,4.9,3.9,[(.7,2.1,.25,3.4,dict(v=(),hz=(.55,)))],GRC,GN);slab(M,a,b,2.4,l,.5,8.75,0,.1,WOOD,WD)
    storey(M,a,b,8.8,3.3,[B(.7,l-.9,.7,2.9,(.7,),(.25,.5,.75))],GRC,GN);storey(M,a,b,12.1,H-12.1,[B(.7,l-.9,.5,2.3,(.6,),(.25,.5,.75))],GRC,GN)
    for a,b in F[3:]:
        l=L_(a,b);plain(M,a,b,.5,8.3,GRC,GN)
        for y,h,q in((8.8,3.3,(.7,2.9)),(12.1,H-12.1,(.5,2.3))):storey(M,a,b,y,h,[B(k*3.4+.8,k*3.4+3.2,*q,(.6,),(.5,)) for k in range(int((l-1)/3.4))],GRC,GN)
    for i in(1,2):lean(M,P,i,.0,4.7,.5,.12,.5);lean(M,P,i,4.9,8.75,.06,.5,.42);lean(M,P,i,8.9,12.1,.3,.06,.3)
    # eaves above the second floor: from the ribs round to the far side
    G=offset(P,1.15);v=lambda p,y:(p[0],y,p[1]);a,b=F[0];g=[at(a,b,x3+.05,1.15),G[1],G[2],at(*F[2],L_(*F[2]),1.15)];h=[at(a,b,x3+.05),P[1],P[2],P[3]];lo,hi=8.62,9.2
    for q in range(3):M.quad(v(g[q],lo),v(g[q+1],lo),v(g[q+1],hi),v(g[q],hi),GRC,GN);M.quad(v(g[q],hi),v(g[q+1],hi),v(h[q+1],hi+.12),v(h[q],hi+.12),GRC,GN);M.quad(v(h[q],lo),v(h[q+1],lo),v(g[q+1],lo),v(g[q],lo),GRC,(66,82,70))
    M.quad(v(h[0],lo),v(g[0],lo),v(g[0],hi),v(h[0],hi),GRC,GN);M.quad(v(g[3],lo),v(h[3],lo),v(h[3],hi),v(g[3],hi),GRC,GN)
    if not M.lod:
        for q in range(3):
            for u in(.3,.75):
                x,z=[(g[q][i]*(1-u)+g[q+1][i]*u)*.55+(h[q][i]*(1-u)+h[q+1][i]*u)*.45 for i in(0,1)];M.quad(*[(x+d,lo-.01,z+f) for d,f in((-.13,-.13),(.13,-.13),(.13,.13),(-.13,.13))],30,(255,226,170))
    lattice(M,P,0,3,4.72,1.5,(1,1.2));lattice(M,P,0,3,12.05,1.75)
    mould(M,P,[(0,H),(.12,H+.02),(.12,H+.18),(-.35,H+.2),(-.35,H-.5)],GRC,GN);cap(M,offset(P,-.3),H-.5,ROOF,(104,106,104));word(M,"McDonald's",*F[0],5.12,.98,30,(252,252,250),1.42,.34,.2)
    # steps before the doors, all dark stone
    a,b=F[1];l=L_(a,b)
    for q in range(5):
        d=1.5+q*.36;f=.1+q*.36;p=orient([at(a,b,-f+.3,-.3),at(a,b,l+f-.3,-.3),at(a,b,l+f-.9,d),at(a,b,f*-1+.9,d)]);y=.5-q*.17;ring(M,p,-2.6,y,GRAN,(120,122,124));cap(M,p,y,GRAN,(134,136,138))
    # the lower wing faced with boards; it stands higher up the slope
    Q=orient([t,e,n,r]);z=1.0;h=9.0;ring(M,Q,-3.5,z+.3,GRAN,(150,150,148));DK=(70,60,52)
    for i,a,b,l,an in edges(Q):
        if L_(a,t)+L_(b,r)<.2 or L_(a,r)+L_(b,t)<.2:continue
        if min(L_(a,e),L_(b,e))<.1 and min(L_(a,n),L_(b,n))<.1:  # the back, with its own doors and the big name
            storey(M,a,b,z+.3,4.4,[(.9,3.7,.0,3.7,dict(v=v3,hz=(.7,),lay=23,d=.4)),(8.0,l-.4,2.5,3.85,dict(v=(),lay=23,fr=DK,d=.12))],WOOD,WD);storey(M,a,b,z+4.7,h-4.4,[(.9,3.7,.3,3.3,dict(v=v3,hz=(.7,))),(8.0,l-.4,2.2,3.5,dict(v=(),lay=23,fr=DK,d=.12))],WOOD,WD)
            for y,q in((2.6,3.9),(7.2,3.9)):slab(M,a,b,8.1,l-.5,z+y+(.3 if y<5 else -.2),z+y+(1.45 if y<5 else .95),-.11,-.07,MET,(214,216,214))
            slab(M,a,b,4.2,5.4,z+.3,z+2.6,-.02,.05,MET,(70,76,82));slab(M,a,b,5.25,5.3,z+1.2,z+1.5,.05,.1,MET,(200,200,200))
            p=orient([at(a,b,.5,0),at(a,b,3.9,0),at(a,b,3.9,1.5),at(a,b,.5,1.5)]);ring(M,p,-2,z+.3,GRAN,(170,168,162));cap(M,p,z+.3,GRAN,(186,184,178));p=orient([at(a,b,.3,0),at(a,b,3.9,0),at(a,b,3.9,1.95),at(a,b,.3,1.95)]);ring(M,p,-2,z+.14,GRAN,(170,168,162));cap(M,p,z+.14,GRAN,(186,184,178))
            v=lambda q,y:(q[0],y,q[1]);M.quad(v(at(a,b,3.9,0),z+.3),v(at(a,b,3.9,1.4),z+.3),v(at(a,b,7,1.4),z-.1),v(at(a,b,7,0),z-.1),GRAN,(186,184,178));M.quad(v(at(a,b,3.9,1.4),z-1),v(at(a,b,7,1.4),z-1),v(at(a,b,7,1.4),z-.1),v(at(a,b,3.9,1.4),z+.3),GRAN,(170,168,162))
            if not M.lod:
                for x in(.55,3.75):
                    p=at(a,b,x,1.0);box(M,p[0],z+.1,p[1],.55,.65,.55,an,MET,(52,54,56))
                    for q in range(5):box(M,p[0]+cos(q*2.4)*.13,z+.7+q*.17,p[1]+sin(q*2.4)*.13,.42-q*.05,.3,.42-q*.05,q*.9,PLAS,(66,104,52))
            word(M,"McDonald's",a,b,z+5.5,1.15,30,(252,252,250),.12,.54,.2);A,B=(a,b);p,q=at(a,b,.6,.9),at(a,b,-.6,4.6);flags(M,at(a,b,4.4,.9),at(a,b,-.4,5.2),z+5,z+2.9);flags(M,at(a,b,2.6,.9),at(a,b,-2.4,3.4),z+5,z+3.1)
        else:storey(M,a,b,z+.3,4.4,[],WOOD,WD);storey(M,a,b,z+4.7,h-4.4,[(1,l-1,1.9,3.3,dict(v=v3))] if l>6 else [],WOOD,WD)
        for y in(1.75,3.2,6.4,7.9):slab(M,a,b,0 if y!=1.75 and y!=3.2 else 5.5 if l>12 else 0,l,z+y,z+y+.07,0,.02,MET,DK)
        slab(M,a,b,-.02,l+.02,z+4.62,z+4.95,0,1.0,WOOD,WD)
    mould(M,Q,[(0,z+h-.5),(1.05,z+h-.35),(1.05,z+h+.75),(-.3,z+h+.8)],GRC,(74,92,78));cap(M,offset(Q,-.25),z+h+.75,ROOF,(104,106,104))
    a,b=F[1];l=L_(a,b);flags(M,at(a,b,-1.6,1.6),at(a,b,l/2-1.2,1.9),4.95,4.75,.35);flags(M,at(a,b,l/2+1.2,1.9),at(a,b,l+1.6,1.6),4.75,4.95,.35)
    box(M,sum(q[0] for q in P)/5,H-.5,sum(q[1] for q in P)/5,3,1.6,2.2,.5,ALU,(206,208,208));M.sol+=[P,Q]
# ------------------------------------------------ its white neighbour with the clothes shop
def nyk(M,W):
    P=orient(W([(7915.7,-2874.3),(7934.2,-2840.7),(7951.4,-2850.1),(7933,-2883.7)]));WH=(238,239,238);OR=(222,118,52);H=14.3;ring(M,P,-3.5,.15,GRAN,(120,120,118));w=4.6
    def gr(Q):
        hole(Q,w,4.3,.5,w-.5,.0,3.6,ALU,WH,.7);glass(Q,.5,w-.5,.0,3.6,-.7,24 if M.lod else 23,3,1)
        if not M.lod:frame(Q,.5,w-.5,.0,3.6,-.64,(70,72,74),(.333,.667),(.72,))
    def up(h,g0,g1):
        def f(Q):
            hole(Q,w,h,.75,w-.75,g0,g1,ALU,WH,.35);x0,x1=.75,w-.75;m=w/2
            for a,b in((x0,x0+.32),(m-.2,m+.2),(x1-.32,x1)):lbox(Q,a,b,g0,g1,-.35,.0 if a!=m-.2 else .08,ALU,OR,'fl')
            lbox(Q,x0,x1,g1-.3,g1,-.35,.0,ALU,OR,'fb');glass(Q,x0+.32,m-.2,g0,g1-.3,-.32,24,1,2);glass(Q,m+.2,x1-.32,g0,g1-.3,-.32,24,1,2)
            if not M.lod:
                for a,b in((x0+.32,m-.2),(m+.2,x1-.32)):frame(Q,a,b,g0,g1-.3,-.27,(196,150,110),(),(.5,),.06)
                lbox(Q,-.012,.012,0,h,0,.012,MET,(150,152,152),'f')
        return f
    for i,a,b,l,an in edges(P):
        g=M.mod('ng',gr);u=M.mod('nu',up(5.2,.35,4.6));t=M.mod('nt',up(3.4,.5,2.7));r=random.Random(i);row(M,a,b,.15,w,lambda k,n:g);row(M,a,b,5.1,w,lambda k,n:u);row(M,a,b,10.7,w,lambda k,n:t);plain(M,a,b,4.45,.65,ALU,WH);plain(M,a,b,10.3,.4,ALU,WH);plain(M,a,b,14.1,.2,ALU,WH)
        if not M.lod:
            for k in range(3 if l>25 else 1):
                p=at(a,b,2+r.random()*(l-4),.3);box(M,p[0],10.0+(k%2)*3.4,p[1],.85,.6,.4,an,ALU,(226,226,222),True)
    mould(M,P,[(0,4.3),(.55,4.4),(.75,4.95),(.1,5.05)],ALU,WH);mould(M,P,[(.56,4.28),(.6,4.42)],MET,OR);mould(M,P,[(0,9.95),(.45,10.05),(.45,10.25),(0,10.5)],ALU,OR);mould(M,P,[(0,13.75),(.4,13.85),(.4,14.05),(.12,14.1),(.12,H+.5),(-.35,H+.5),(-.35,H)],ALU,WH);mould(M,P,[(.41,13.86),(.41,14.04)],MET,OR);cap(M,offset(P,-.3),H,ROOF,(150,150,146))
    E=sorted([(a,b,l) for i,a,b,l,an in edges(P) if l>30],key=lambda e:e[0][0]+e[1][0]);a,b,l=E[0];slab(M,a,b,l*.5-5,l*.5+5,4.3,5.7,.4,.72,MET,(30,30,32));word(M,'NEW YORKER',a,b,4.62,.8,30,(250,250,250),.74)
    for x,z in((-6,-9),(3,6)):box(M,x,H,z,3,1.5,2.2,.5,ALU,(206,208,208))
    M.sol+=[P]
# ------------------------------------------------ Neftçilər Ticarət Mərkəzi
def ntm(M,W):
    P=orient(W([(7869.5,-2738.1),(7878.4,-2743.3),(7884.4,-2742.3),(7899.1,-2717.1),(7875.7,-2703.9)]));BE=(206,196,180);DK=(74,72,80);g=4.3;H=10.6;ring(M,P,-3.5,.1,GRAN,(110,106,100))
    for i,a,b,l,an in edges(P):
        sh=[shopbay(M,3.6,3.6,BE,TRAV,None,c) for c in((60,60,62),(150,40,36),(40,60,100))];row(M,a,b,.1,3.6,lambda i,n:sh[i%3])
        slab(M,a,b,0,l,3.7,5.2,0,.45,TRAV,BE);wall_glass(M,a,b,5.2,3.6,1.15,1.2,22);slab(M,a,b,0,l,8.8,H,0,.35,MET,DK)
        if l>20:
            word(M,'NEFTÇİLƏR TİCARƏT MƏRKƏZİ',a,b,9.25,.86,30,(250,232,190),.38)
            C=[(120,24,30),(28,28,32),(30,70,150),(200,160,30),(140,30,60),(24,90,70)]
            for k in range(int(l/3.6)):slab(M,a,b,k*3.6+.2,k*3.6+3.3,3.85+(k%2)*.12,4.95+(k%3)*.1,.45,.58,MET,C[(k*5+i)%6])
        if not M.lod:
            m=M.mod('nmul',lambda Q:lbox(Q,-.05,.05,0,3.6,0,.1,MET,(168,172,176),'fl'))
            for k in range(int(l/3.45)+1):p=at(a,b,min(l,k*3.45));M.put(m,p[0],5.2,p[1],an)
    cap(M,offset(P,-.02),H-.02,ROOF,(120,124,130));M.sol+=[P]
    for k,(x,z) in enumerate(W([(7884,-2728),(7888,-2716)])):box(M,x,H,z,3,1.3,2.2,.5,ALU,(206,208,208))
# ------------------------------------------------ the block with KFC, Miamed's neighbour
def kfc(M,W):
    P=orient(W([(7852.5,-2991.2),(7875.6,-3003.2),(7891,-2973.4),(7906.2,-2937.9),(7885.9,-2927.6),(7867.6,-2958.5)]));GR=(108,110,114);R=(170,30,38);H=11.4;ring(M,P,-3.5,.1,GRAN,(96,96,94))
    for i,a,b,l,an in edges(P):
        sh=shopbay(M,4.4,4.2,GR,ALU,None,(40,40,42));row(M,a,b,.1,4.4,lambda i,n:sh);slab(M,a,b,0,l,3.5,4.7,0,.35,MET,R)
        m0=M.mod('kf0',lambda Q:(hole(Q,4.4,6.2,.3,4.1,.7,4.9,ALU,GR,.3),glass(Q,.3,4.1,.7,4.9,-.3,20,3,3)))
        m1=M.mod('kf1',lambda Q:(hole(Q,4.4,6.2,.9,3.5,.7,3.6,ALU,GR,.3,1,M.lod),))
        row(M,a,b,4.7,4.4,lambda i,n:m1 if i%4==2 else m0);plain(M,a,b,10.9,.5,ALU,GR)
    mould(M,P,[(0,H-.5),(.6,H-.3),(.6,H),(.1,H+.05)],MET,R);r=offset(P,-6);mould(M,P,[(.5,H),(-6,H+2.3)],MET,(176,84,74));cap(M,r,H+2.3,MET,(176,84,74))
    E=sorted([(a,b,l) for i,a,b,l,an in edges(P)],key=lambda e:-(e[0][0]+e[1][0]));word(M,'KFC',E[0][0],E[0][1],3.72,.75,30,(255,250,246),.4);M.sol+=[P]
# ------------------------------------------------ five storeys of the seventies
def house(M,W,p,seed=1,col=(226,212,184),base=(150,132,108),fl=5):
    P=orient(W(p));r=random.Random(seed);fh=2.95;w=3.2;g=.9;IC=(66,64,62)
    BC=[(238,236,230),(214,204,184),(122,70,46),(150,176,186),(196,170,140),(176,196,176)];ring(M,P,-3.5,g,GRAN,base)
    def pane(Q,s0,s1,h0,h1,o,c,n):
        glass(Q,s0,s1,h0,h1,o,22,n,1)
        if not M.lod:frame(Q,s0,s1,h0,h1,o+.05,c,[k/n for k in range(1,n)],(.72,),.06)
    def win(k):
        ww,fr=[(1.45,(240,238,234)),(1.45,(120,82,56)),(1.8,(240,238,234)),(1.2,(236,236,236))][k]
        def f(Q):
            s0,s1=(w-ww)/2,(w+ww)/2;hole(Q,w,fh,s0,s1,.85,2.35,PLAS,col,.22);pane(Q,s0,s1,.85,2.35,-.22,fr,2)
            if M.lod:return
            lbox(Q,s0-.1,s1+.1,.77,.85,0,.1,PLAS,(236,226,204))
            if k in(0,2):lbox(Q,s1+.08,s1+.75,.95,1.42,.05,.36,ALU,(232,232,228));Q.quad((s1+.16,1.0,.365),(s1+.52,1.0,.365),(s1+.52,1.37,.365),(s1+.16,1.37,.365),MET,(96,100,102))
        return M.mod(('hw',k,col),f)
    def bal(k):
        c=BC[k%6]
        def f(Q):
            o=1.15;s0,s1=.18,w-.18;hole(Q,w,fh,.5,w-.5,.12,2.35,PLAS,col,.2);pane(Q,.5,w-.5,.12,2.35,-.2,(238,236,230),2);lbox(Q,s0,s1,-.14,.02,0,o,CONC,(214,206,192),'fltb')
            if k<4:  # closed in with glass by the tenants
                lbox(Q,s0,s1,.02,1.0,0,o,ALU if k!=2 else WOOD,c,'fl');pane(Q,s0+.04,s1-.04,1.0,2.45,o-.03,(240,240,238) if k!=2 else (110,64,42),4);lbox(Q,s0,s1,2.45,2.6,0,o+.06,MET,c,'fltb')
                for x,sg in((s0,1),(s1,-1)):
                    v=[(x,1.0,0),(x,1.0,o),(x,2.45,o),(x,2.45,0)];v=v if sg>0 else [v[1],v[0],v[3],v[2]];Q.quad(*v,22,W3,[(0,0),(1,0),(1,1),(0,1)])
            elif k<6:  # open, with a solid front
                lbox(Q,s0,s1,.02,1.0,o-.08,o,CONC,c,'fltb');lbox(Q,s0,s0+.07,.02,1.0,0,o,CONC,c,'fl');lbox(Q,s1-.07,s1,.02,1.0,0,o,CONC,c,'fl')
            else:
                lbox(Q,s0,s1,.98,1.04,o-.06,o,MET,IC,'ftb')
                for q in range(6 if M.lod else 15):x=s0+(s1-s0)*(q+.5)/(6 if M.lod else 15);Q.quad((x-.014,.02,o-.03),(x+.014,.02,o-.03),(x+.014,.98,o-.03),(x-.014,.98,o-.03),MET,IC)
            if k>3 and not M.lod:  # the wash hangs over the rail
                for q,cc in enumerate({4:[(236,236,240),(222,214,200),(150,170,190)],5:[(210,150,140),(240,240,238),(120,130,120),(236,228,204)],6:[(238,238,240),(238,238,240),(90,96,120),(200,184,150),(170,90,90)]}[k]):x=s0+.2+q*.5;Q.quad((x,1.1,o+.12),(x+.4,1.1,o+.12),(x+.4,1.75,o+.12),(x,1.75,o+.12),PLAS,cc);Q.quad((x+.4,1.1,o+.11),(x,1.1,o+.11),(x,1.75,o+.11),(x+.4,1.75,o+.11),PLAS,cc)
        return M.mod(('hb',k,col),f)
    def blank(Q):Q.quad((0,0,0),(w,0,0),(w,fh,0),(0,fh,0),PLAS,col)
    H=g+fl*fh
    for i,a,b,l,an in edges(P):
        if l<16:
            plain(M,a,b,g,H-g,PLAS,tuple(int(q*.96) for q in col))
            if not M.lod:
                for f in range(fl):
                    if l>9:M.put(win(1+(f+i)%3),*(lambda p:(p[0],g+f*fh,p[1]))(at(a,b,l/2-w/2,.012)),an)
            continue
        n=round(l/w);plan=['b' if k%4 in(1,2) else 'w' for k in range(n)]
        for f in range(fl):
            row(M,a,b,g+f*fh,w,lambda k,n:(bal(r.choice([0,0,1,1,2,3,4,5,6,6])) if plan[k]=='b' and f>0 else win(r.choice([0,0,1,2,3,3]))))
        if not M.lod:
            for k in range(n+1):
                if k%4==0:p=at(a,b,min(max(l*k/n,.2),l-.2),.09);box(M,p[0],.2,p[1],.13,H-.4,.13,an,MET,(196,188,172))
    for f in(1,fl):mould(M,P,[(0,g+f*fh-.12),(.1,g+f*fh-.06),(.1,g+f*fh+.08),(0,g+f*fh+.12)],PLAS,(238,228,206))
    mould(M,P,[(0,H-.1),(.5,H),(.5,H+.16),(0,H+.2)],CONC,(210,202,188));wd=min(L_(P[0],P[1]),L_(P[1],P[2]));k=wd*.32;mould(M,P,[(.4,H+.16),(-k,H+1.5)],MET,(150,154,156));cap(M,offset(P,-k),H+1.5,MET,(150,154,156))
    if not M.lod:
        c=(sum(q[0] for q in P)/4,sum(q[1] for q in P)/4);ll=sorted(((L_(a,b),a,b) for i,a,b,l,an in edges(P)),key=lambda t:-t[0])[0];an=atan2(-(ll[2][1]-ll[1][1]),ll[2][0]-ll[1][0])
        for q in range(4):u=(q-1.5)*ll[0]*.22;box(M,c[0]+cos(an)*u,H+1.3,c[1]-sin(an)*u,1.2,1.3,.7,an,OLD,(200,180,150))
    M.sol+=[P]
HS={'rr191':([(7794.6,-2779.6),(7800.3,-2768.9),(7841.4,-2790.7),(7833.6,-2801.5)],17519,3,(226,204,184)),'rr175':([(7741.7,-2753.2),(7748.4,-2741.5),(7787.8,-2763.7),(7781.2,-2775.5)],16239,5,(222,206,176)),
 'rr167':([(7679.7,-2718.8),(7686,-2707.2),(7740,-2736.7),(7733.6,-2748.3)],16138,7,(232,220,194)),'rr132':([(7634,-2727.1),(7655.2,-2686.8),(7669.3,-2694.2),(7648.1,-2734.5)],16210,11,(234,222,192)),
 'rr155':([(7593.6,-2669.4),(7599.6,-2658.7),(7638.8,-2680.3),(7632.8,-2691.1)],16225,13,(224,204,180)),'rr139':([(7483.9, -2607.9), (7491.1, -2594.8), (7539.0, -2621.2), (7531.8, -2634.3)],16169,17,(230,214,186))}
SPEC={'orbita':(orbita,7826,-3040,[]),'lcw':(lcw,7884,-2896,[17859]),'mcdhouse':(mcd,7948,-2837,[16283]),'newyorker':(nyk,7933,-2862,[17857]),'neftc':(ntm,7882,-2725,[16998]),'kfcrow':(kfc,7880,-2966,[])}
def make(n,lod):
    if n in SPEC:
        f,x,z,_=SPEC[n];M=Model(n,x,z,lod);f(M,lambda p:[(a-x,b-z) for a,b in p]);return M
    p,i,s,c=HS[n];x=round(sum(q[0] for q in p)/4);z=round(sum(q[1] for q in p)/4);M=Model(n,x,z,lod);house(M,lambda p:[(a-x,b-z) for a,b in p],p,s,c);return M
NAMES=list(SPEC)+list(HS)
