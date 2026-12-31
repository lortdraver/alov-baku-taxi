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
# ------------------------------------------------ the dark green house with McDonald's
def mcd(M,W):
    q=[(7915.7,-2874.3),(7934.2,-2840.7),(7943.3,-2826.3),(7959.8,-2835.1),(7951.4,-2850.1),(7933,-2883.7)];q=W(q)
    # corners towards the ring are cut off
    c=lambda a,b,d:at(b,a,d);P=[q[0],q[1],c(q[1],q[2],3.4),at(q[2],q[3],3.4),c(q[2],q[3],3.4),at(q[3],q[4],3.4),q[4],q[5]];P=orient(P)
    G=(96,128,112);O=(240,158,108);GR=(150,154,152);h0=4.6;fh=3.7;H=h0+3*fh;ring(M,P,-3.5,.2,GRAN,(96,96,94))
    S=1.0
    def b_(kind,w):
        def f(Q):
            col={'o':O,'g':G,'x':G}[kind[0]];hole(Q,w,fh,.12,w-.12,.75,fh-.55,GRC,G,.22)
            if kind=='o':Q.quad((.12,.75,-.2),(w-.12,.75,-.2),(w-.12,fh-.55,-.2),(.12,fh-.55,-.2),PLAS,O);[lbox(Q,.12,w-.12,y,y+.05,-.2,-.16,MET,(150,72,46),'ft') for y in(1.2,1.75,2.3,2.8)] if not M.lod else 0
            else:
                glass(Q,.12,w-.12,.75,fh-.55,-.22,22,2,1)
                if not M.lod:frame(Q,.12,w-.12,.75,fh-.55,-.17,(196,200,200),(.5,),(.72,),.06)
        return M.mod(('mc',kind,w),f)
    for i,a,b,l,an in edges(P):
        gb=M.mod('mcg',lambda Q:(hole(Q,3.2,h0-.2,.18,3.02,.15,3.55,GRC,G,.4),glass(Q,.18,3.02,.15,3.55,-.4,23,2,1),0 if M.lod else frame(Q,.18,3.02,.15,3.55,-.34,(188,192,190),(.5,),(.7,),.06)))
        n=row(M,a,b,.2,3.2,lambda i,n:gb)
        for f in range(3):
            row(M,a,b,h0+f*fh,3.2,lambda i,n:b_('o' if n>3 and (i%4 in(1,2)) and f<3 and (i//4+f)%2==0 else 'g',3.2))
        # slatted timber canopy
        if l>3:
            slab(M,a,b,.05,l-.05,4.05,4.2,0,1.5,MET,(150,92,56));
            if not M.lod:
                m=M.mod('slat',lambda Q:lbox(Q,-.05,.05,0,.5,0,1.5,WOOD,(255,236,214)))
                for k in range(int(l/.5)):p=at(a,b,.25+k*.5);M.put(m,p[0],4.2,p[1],an)
    mould(M,P,[(0,H-.5),(.35,H-.35),(.35,H+.35),(-.4,H+.4)],GRC,G);cap(M,offset(P,-.35),H+.3,ROOF,(92,94,94))
    # white shield with the name over the cut corner
    E=[(a,b,l) for i,a,b,l,an in edges(P)];cu=[e for e in E if 4<e[2]<5.6]
    e=max(cu,key=lambda e:-(e[0][0]+e[1][0]));slab(M,e[0],e[1],e[2]/2-1.3,e[2]/2+1.3,3.9,8.6,0,.55,ALU,(244,244,242));slab(M,e[0],e[1],e[2]/2-1.1,e[2]/2+1.1,5.2,8.2,.55,.6,MET,(40,50,46))
    f=[e for e in E if 10<e[2]<16];f=max(f,key=lambda e:e[0][1]+e[1][1]);word(M,"McDonald's",f[0],f[1],8.45,.78,30,(255,255,252),.12);word(M,"McDonald's",e[0],e[1],6.4,.36,30,(255,206,40),.62)
    lg=sorted(E,key=lambda e:-e[2])[:4]
    for e in lg:
        if e[2]>30:word(M,'NEW YORKER',e[0],e[1],8.45,.95,30,(250,250,250),.12)
    for k,(x,z) in enumerate(W([(7930,-2862),(7941,-2846)])):box(M,x,H+.3,z,5,1.8,3,.5,ALU,(206,208,208))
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
SPEC={'orbita':(orbita,7826,-3040,[]),'lcw':(lcw,7884,-2896,[17859]),'mcdhouse':(mcd,7937,-2856,[17857,16283]),'neftc':(ntm,7882,-2725,[16998]),'kfcrow':(kfc,7880,-2966,[])}
def make(n,lod):
    if n in SPEC:
        f,x,z,_=SPEC[n];M=Model(n,x,z,lod);f(M,lambda p:[(a-x,b-z) for a,b in p]);return M
    p,i,s,c=HS[n];x=round(sum(q[0] for q in p)/4);z=round(sum(q[1] for q in p)/4);M=Model(n,x,z,lod);house(M,lambda p:[(a-x,b-z) for a,b in p],p,s,c);return M
NAMES=list(SPEC)+list(HS)
