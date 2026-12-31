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
def rcol(M,p,y0,y1,r,lay,c,n=8):
    n=5 if M.lod else n
    for k in range(n):
        a,b=2*pi*k/n,2*pi*(k+1)/n;M.quad((p[0]+cos(b)*r,y0,p[1]+sin(b)*r),(p[0]+cos(a)*r,y0,p[1]+sin(a)*r),(p[0]+cos(a)*r,y1,p[1]+sin(a)*r),(p[0]+cos(b)*r,y1,p[1]+sin(b)*r),lay,c)
def flight(M,a,b,s0,s1,o0,o1,y0,y1,c=(150,150,150),rail=True):
    """steps climbing towards the wall a-b: from o1 (low, y0) to o0 (high, y1)"""
    n=max(2,round((y1-y0)/.17));q=lambda s,o,y:(lambda p:(p[0],y,p[1]))(at(a,b,s,o))
    for k in range(n):
        y=y0+(y1-y0)*(k+1)/n;yl=y0+(y1-y0)*k/n-(3 if k==0 else 0);f=o1+(o0-o1)*k/n;g=o1+(o0-o1)*(k+1)/n;M.quad(q(s0,f,yl),q(s1,f,yl),q(s1,f,y),q(s0,f,y),GRAN,c);M.quad(q(s0,f,y),q(s1,f,y),q(s1,g,y),q(s0,g,y),GRAN,tuple(min(255,int(v*1.15)) for v in c))
        for s,d in((s0,1),(s1,-1)):
            v=[q(s,g,y0-3),q(s,f,y0-3),q(s,f,y),q(s,g,y)];M.quad(*(v if d>0 else [v[1],v[0],v[3],v[2]]),GRAN,c)
    if rail and not M.lod:
        for s in(s0+.06,s1-.06):
            p,r=q(s,o1,y0),q(s,o0,y1);M.quad((p[0],p[1]+.95,p[2]),(r[0],r[1]+.95,r[2]),(r[0],r[1]+1.02,r[2]),(p[0],p[1]+1.02,p[2]),MET,(70,56,48));M.quad((r[0],r[1]+.95,r[2]),(p[0],p[1]+.95,p[2]),(p[0],p[1]+1.02,p[2]),(r[0],r[1]+1.02,r[2]),MET,(70,56,48))
            for k in range(7):u=k/6;box(M,p[0]+(r[0]-p[0])*u,p[1]+(r[1]-p[1])*u,p[2]+(r[2]-p[2])*u,.04,.98,.04,0,MET,(70,56,48))
def board(M,a,b,s0,s1,y0,y1,c,txt=None,tc=(250,250,250),h=None,o=.0,d=.14):
    slab(M,a,b,s0,s1,y0,y1,o,o+d,MET,c)
    if txt:word(M,txt,a,b,y0+(y1-y0-(h or (y1-y0)*.55))/2,h or (y1-y0)*.55,30,tc,o+d+.01,(s0+s1)/2/L_(a,b),.05)
def orbita(M,W):
    S=(255,238,204);D=(240,218,180);R=(150,40,40);BL=(40,86,170);LB=(84,176,236)
    H=orient(W([(7778,-3086),(7816,-2998.3),(7828.7,-3007.5),(7836.5,-3023.9),(7822.3,-3049.5),(7806.6,-3097)]))
    ring(M,H,-3.5,0,GRAN,(168,150,128))
    for i,a,b,l,an in edges(H):
        A=[(178,34,34),(28,112,70),(226,92,30),(178,34,34),(214,190,150)];ms=[shopbay(M,4.2,4.4,S,ASH,c) for c in A]
        if l>12:row(M,a,b,0,4.2,lambda i,n:ms[(i*3+1)%5])
        else:plain(M,a,b,0,4.4,ASH,S)
        if l>90:
            board(M,a,b,l-12,l-6,4.75,5.35,(236,196,40),'LOMBARD',(40,30,20));N=[('SALATA BAKU',(250,244,236),(214,30,70)),('KABABLAR',(120,30,36),(250,250,250)),('OPTİKA',(30,90,60),(250,250,250)),('ÇİÇƏK',(250,240,240),(200,40,110))]
            for k,(x,c,q) in enumerate(N):board(M,a,b,10+k*17,16.5+k*17,3.45,4.25,c,x,q)
    mould(M,H,[(0,4.3),(.22,4.42),(.22,4.62),(.1,4.7),(.1,5.35),(.3,5.5),(.3,5.62),(-.3,5.7)],ASH,D);cap(M,offset(H,-.25),5.6,ROOF,(170,160,146))
    G=offset(H,-1.4);rz=8.9
    for i,a,b,l,an in edges(G):
        n=max(1,round(l/4.4));m=M.mod('hw2',lambda Q:(hole(Q,4.4,3.3,1.1,3.3,.9,2.7,ASH,S,.2),glass(Q,1.1,3.3,.9,2.7,-.2,20,2,1)));row(M,a,b,5.6,4.4,lambda i,n:m)
    mould(M,G,[(0,8.4),(.5,8.5),(.5,8.75),(-3,rz+1.2)],CLAY,(190,110,96));cap(M,offset(G,-2.9),rz+1.15,ROOF,(150,120,110))
    T=orient(W([(7839.3,-3009),(7851.4,-2991.9),(7874.1,-3008.3),(7856.3,-3033.8),(7842.6,-3060.1),(7822.3,-3049.5),(7836.5,-3023.9)]));ring(M,T,-3.5,0,GRAN,(168,150,128));h=9.4
    A0,B0=W([(7839.3,-3009),(7851.4,-2991.9)]);E0=W([(7874.1,-3008.3)])[0];fr=ol=None
    for i,a,b,l,an in edges(T):
        k=lambda p,q:L_(p,q)<.2
        if(k(a,A0) and k(b,B0)) or (k(a,B0) and k(b,A0)):fr=(a,b);plain(M,a,b,0,h,ASH,S);continue
        g=shopbay(M,4.2,4.2,S);w1=bay(M,4.2,4.2,1.9,.9,2.4,ASH,S,0,(226,190,120),1,(.5,),(.65,),20)
        if(k(a,B0) and k(b,E0)) or (k(a,E0) and k(b,B0)):ol=(a,b,k(a,B0))
        if l<3:plain(M,a,b,0,h,ASH,S);continue
        row(M,a,b,0,4.2,lambda i,n:g);row(M,a,b,4.2,4.2,lambda i,n:w1);plain(M,a,b,8.4,h-8.4,ASH,S)
    mould(M,T,[(0,4.1),(.16,4.2),(.16,4.45),(0,4.55)],ASH,D);mould(M,T,[(0,h-.5),(.3,h-.35),(.3,h-.15),(.12,h-.1),(.12,h+.3),(.3,h+.4),(.3,h+.5),(-.4,h+.55)],ASH,D);cap(M,offset(T,-.35),h+.45,ROOF,(170,160,146))
    a,b=fr;l=L_(a,b);flip=L_(a,A0)>.2  # the tower stands by the old hall, the bank by the stairs
    X=(lambda s,w:l-s-w) if flip else (lambda s,w:s);ht=12.6;tw=9.0;s0=X(.2,tw)
    F=orient([at(a,b,s0,.9),at(a,b,s0+tw,.9),at(a,b,s0+tw,-6),at(a,b,s0,-6)])
    for i,p,q,L,an in edges(F):
        if abs((q[0]-p[0])*(b[0]-a[0])+(q[1]-p[1])*(b[1]-a[1])-L*l)<.1:
            plain(M,p,at(p,q,1.05),0,ht,ASH,S);plain(M,at(p,q,tw-1.05),q,0,ht,ASH,S)
            hl=M.mod('orbq',lambda Q:(hole(Q,6.9,4.6,2.3,4.6,.05,2.75,MET,(176,30,36),.6),glass(Q,2.3,4.6,.05,2.75,-.6,23,2,1),lbox(Q,.1,2.2,.1,2.7,0,.05,MET,(128,70,170)),lbox(Q,4.7,5.7,.1,2.7,0,.05,MET,(190,36,40)),lbox(Q,5.8,6.8,.1,2.7,0,.05,MET,(210,216,214)),0 if M.lod else [lbox(Q,.12+k*.97,1.0+k*.97,2.8,3.5,0,.05,MET,c) for k,c in enumerate([(230,230,232),(206,206,210),(150,24,28),(196,40,40),(150,24,28),(70,70,140),(40,40,44)])]))
            A=at(p,q,1.05);M.put(hl,A[0],0,A[1],an);m1=bay(M,1.9,ht-4.6,1.25,.9,3.2,ASH,S,1,(196,150,84),1,(),(.62,),20)
            plain(M,at(p,q,1.05),at(p,q,1.65),4.6,ht-4.6,ASH,S);plain(M,at(p,q,7.35),at(p,q,7.95),4.6,ht-4.6,ASH,S)
            for k in range(3):A=at(p,q,1.65+1.9*k);M.put(m1,A[0],4.6,A[1],an)
            for s in(.42,tw-.42):rcol(M,at(p,q,s,.12),-.3,ht-.5,.34,ASH,(252,232,196));u=at(p,q,s,.12);box(M,u[0],ht-.55,u[1],.95,.3,.8,an,ASH,D)
            slab(M,p,q,2.6,6.4,9.55,10.35,0,.07,ASH,D);word(M,'ORBİTA',p,q,10.65,1.15,30,LB,.12,.5,.24);word(M,'QIZIL',p,q,3.72,.8,30,(250,206,60),.06,.44,.08)
            if not M.lod:
                for k in range(9):u=2.9+k*.4;slab(M,p,q,u,u+.26,9.75+(k%2)*.12,10.1+(k%2)*.1,.07,.12,ASH,(224,200,160))
        else:plain(M,p,q,0,ht,ASH,S)
    mould(M,F,[(0,ht-.3),(.3,ht-.12),(.3,ht+.1),(-.3,ht+.15)],ASH,D);cap(M,offset(F,-.2),ht+.1,ROOF,(170,160,146))
    # the bank beside it
    v0=X(tw+.5,l-tw-.7);v1=v0+l-tw-.7;w=v1-v0;board(M,a,b,v0,v1,4.0,4.85,BL,'VTB',(250,250,250),.5,.02,.35);slab(M,a,b,v0+.2,v0+w*.48,.4,3.0,0,1.1,MET,(226,230,232));slab(M,a,b,v0+.1,v0+w*.48+.1,3.0,3.5,0,1.3,MET,BL);slab(M,a,b,v0+w*.12,v0+w*.36,1.0,2.4,1.1,1.16,MET,(40,60,110))
    slab(M,a,b,v0+w*.58,v1-.3,.1,3.6,0,.06,MET,(214,208,196));q=at(a,b,v0+w*.58+.1,.07);an=atan2(-(b[1]-a[1]),b[0]-a[0]);M.put(M.mod('vtbd',lambda Q:glass(Q,0,w*.42-.55,.1,3.3,0,23,2,2)),q[0],0,q[1],an);slab(M,a,b,v0+1,v1-1,6,8,0,.05,MET,(190,160,110));q=at(a,b,v0+1.1,.06);M.put(M.mod('vtbw',lambda Q:glass(Q,0,w-2.2,.1,1.8,0,20,3,2)),q[0],6,q[1],an)
    # stone lattice and the outer stairs by the hall
    s1=X(-3.2,3.0);u=W([(7831.4,-3005)])[0]
    ha=[(p,q) for i,p,q,L,an in edges(H) if 12<L<17 and L_(p,W([(7816,-2998.3)])[0])<.2 or 12<L<17 and L_(q,W([(7816,-2998.3)])[0])<.2]
    for p,q in ha[:1]:
        L=L_(p,q);slab(M,p,q,L*.5-1.3,L*.5+1.3,5.9,8.2,-1.35,-1.2,ASH,D);flight(M,p,q,L*.5-1.4,L*.5+1.4,.4,4.6,-.6,1.7,(214,200,176));board(M,p,q,L*.5-1.2,L*.5+1.2,1.8,3.9,(196,186,166))
    # beauty shop at the foot of the public stairs
    a,b,f=ol;l=L_(a,b);X=(lambda s,w:s) if f else (lambda s,w:l-s-w);z=X(.1,9.4);slab(M,a,b,z,z+9.4,0,.25,0,.5,GRAN,(160,160,158));board(M,a,b,z+.2,z+7.6,.3,3.7,(70,150,220));slab(M,a,b,z+.4,z+7.4,.4,1.0,.14,.17,MET,(200,232,250));slab(M,a,b,z+4.6,z+7.3,1.4,3.4,.14,.17,MET,(236,244,250));word(M,'gözəllik'.upper(),a,b,2.1,.6,30,(255,255,255),.18,(z+2.6)/l,.03);slab(M,a,b,z+7.7,z+8.3,0,3.8,0,.5,ASH,S)
    slab(M,a,b,z,z+9.4,3.75,4.95,0,.45,MET,(112,48,42));word(M,'OLİVİA',a,b,4.05,.62,30,(168,96,220),.47,(z+2.4)/l,.08);word(M,'BEAUTY & CARE'.replace('&','+'),a,b,4.1,.36,30,(24,22,26),.47,(z+6.6)/l,.08) if '+' in __import__('glyphs').G else 0
    slab(M,a,b,z,z+9.4,4.95,8.9,0,.2,ALU,(150,156,160));q=at(a,b,z+.3,.22);an=atan2(-(b[1]-a[1]),b[0]-a[0]);M.put(M.mod('olg',lambda Q:glass(Q,0,8.8,.2,3.6,0,24,6,2)),q[0],4.95,q[1],an)
    for k,c in enumerate([(250,214,40),(150,206,50),(250,214,40),(228,60,130),(150,206,50),(240,130,40)]):
        for y in(5.2,7.1):slab(M,a,b,z+.4+k*.62,z+.86+k*.62,y,y+1.6,.22,.3,MET,c)
    slab(M,a,b,z+8.9,z+9.3,3.0,4.6,.45,1.35,MET,(112,60,180))
    M.sol+=[H,T,F]
# ------------------------------------------------ LC Waikiki
def lcw(M,W):
    P=orient(W([(7873.6,-2930.5),(7858.4,-2921.4),(7894.8,-2861),(7910,-2870.1)]));WH=(243,244,245);SI=(196,200,203);H=21.2;g=5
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
        # last floor: blue glass leaning outwards
        y=g+12.3;o=.9;v=lambda k,y:(k[0],y,k[1]);A,B=at(a,b,-o,o),at(a,b,l+o,o);n=max(1,round(l/1.6));M.quad(v(a,y),v(b,y),v(B,H),v(A,H),20,W3,[(0,0),(n,0),(n,3),(0,3)])
    # hollow silver band over the shop windows
    mould(M,P,[(-.3,3.7),(.35,3.85),(.25,4.25),(.45,4.75),(.62,4.95),(.62,5.12),(0,5.16)],ALU,SI);mould(M,P,[(.9,H),(1.05,H+.05),(1.05,H+.3),(-.4,H+.32)],ALU,WH);cap(M,offset(P,-.35),H+.3,ROOF,(214,214,212))
    if not M.lod:
        for i,a,b,l,an in edges(offset(P,.7)):
            m=M.mod('trail',lambda Q:(lbox(Q,0,2,1.0,1.06,0,.04,MET,(230,230,230)),[lbox(Q,k*.25,k*.25+.03,0,1,0,.03,MET,(224,224,224),'f') for k in range(8)]));row(M,a,b,H+.3,2,lambda i,n:m)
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
    word(M,'LC WAIKIKI',a,b,3.98,.92,30,(40,86,190),.68,.24);word(M,'LC WAIKIKI',a,b,3.98,.92,30,(40,86,190),.68,.72);word(M,'LC WAIKIKI',a,b,13.6,1.5,30,(40,86,190),.1)
    # canopy like a bow over the terrace, and the two ends of the house
    E=[e for e in edges(P) if e[3]<25];pl=W([(7902,-2865.5)])[0];E.sort(key=lambda e:hypot((e[1][0]+e[2][0])/2-pl[0],(e[1][1]+e[2][1])/2-pl[1]));_,a,b,l,an=E[0];_,a2,b2,l2,an2=E[1]
    for p,q,L in((a,b,l),(a2,b2,l2)):
        N=12;A=[at(p,q,L*k/N,-5+sin(pi*k/N)*5.6) for k in range(N+1)]+[at(p,q,L,-9),at(p,q,0,-9)];A=orient(A);ring(M,A,H+3.6,H+4.5,ALU,(214,216,214));cap(M,A,H+4.5,ROOF,(226,226,222));cap(M,A,H+3.6,ALU,(190,192,190),True)
        for s in(.8,L-.8):slab(M,p,q,s-.4,s+.4,H+.3,H+3.6,-6,-4.6,ALU,(206,206,202))
    street=at(fr[0],fr[1],L_(*fr)*.5,8);side=1 if L_(at(a,b,l,0),street)<L_(at(a,b,0,0),street) else -1  # which end of this wall is nearer the street
    X=(lambda s,w:l-s-w) if side>0 else (lambda s,w:s)
    z=X(5.2,l-5.6);slab(M,a,b,z,z+l-5.6,5.2,17.2,0,.12,ALU,(222,224,228))
    for y in(8.6,13.2):slab(M,a,b,z,z+l-5.6,y,y+.7,.12,.16,MET,(24,60,66))
    cs=[(226,60,50),(60,70,170),(110,50,140),(40,140,190),(230,130,40),(226,60,50),(60,70,170)];w=l-5.6;f0=.5*w-2.9
    for k,ch in enumerate('FUNLAND'):word(M,ch,a,b,11.3,1.25,30,cs[k],.17,(z+f0+k*.97)/l,.12)
    word(M,'UŞAQ ƏYLƏNCƏ MƏRKƏZİ',a,b,10.2,.52,30,(240,240,240),.17,(z+w/2)/l,.06)
    # red awning of the döner terrace, bulbs, hedges in brown boxes
    R=(196,30,40);v=lambda p,y:(p[0],y,p[1]);p0,p1=at(a,b,z+.3,.1),at(a,b,z+w-.3,.1);q0,q1=at(a,b,z+.3,3.6),at(a,b,z+w-.3,3.6);M.quad(v(q0,3.35),v(q1,3.35),v(p1,4.5),v(p0,4.5),MET,R);M.quad(v(q1,3.35),v(q0,3.35),v(p0,4.5),v(p1,4.5),MET,R);M.quad(v(q0,2.95),v(q1,2.95),v(q1,3.35),v(q0,3.35),MET,(170,22,32));M.quad(v(q1,2.95),v(q0,2.95),v(q0,3.35),v(q1,3.35),MET,(170,22,32))
    board(M,a,b,z+.8,z+w-.8,2.3,3.2,(24,22,24),'ŞAH DÖNƏR',(250,196,30),.55,1.9,.1)
    for s in(z+.35,z+w*.5,z+w-.45):slab(M,a,b,s,s+.12,.0,3.3,3.4,3.52,MET,(60,58,58))
    slab(M,a,b,z+.2,z+w-.2,-.8,.55,4.2,4.8,WOOD,(180,96,60));slab(M,a,b,z+.3,z+w-.3,.55,1.15,4.25,4.75,PLAS,(70,112,52))
    if not M.lod:
        for k in range(int(w/.55)):p=at(a,b,z+.4+k*.55,3.62);box(M,p[0],2.72,p[1],.1,.16,.1,0,30,[(255,226,150),(160,220,255),(255,240,200)][k%3])
    # black arch of the shopping hall before the round corner
    c=at(fr[0],fr[1],L_(*fr)-5.6 if L_(fr[1],at(a,b,l/2))<L_(fr[0],at(a,b,l/2)) else 5.6,-3.4);u=at(a,b,X(2.3,0),4.4);d=((u[0]-c[0]),(u[1]-c[1]));dl=hypot(*d);d=(d[0]/dl,d[1]/dl);ctr=(c[0]+d[0]*7.4,c[1]+d[1]*7.4);tx=(d[1],-d[0]);A=lambda s,o:(ctr[0]+tx[0]*s+d[0]*o,ctr[1]+tx[1]*s+d[1]*o);n=14 if not M.lod else 8;BK=(40,40,44)
    if (A(1,0)[0]-A(0,0)[0])*(-d[1])+(A(1,0)[1]-A(0,0)[1])*d[0]<0:tx=(-tx[0],-tx[1])
    for k in range(n):
        g0,g1=pi-pi*k/n,pi-pi*(k+1)/n;pt=lambda g,r,o:(lambda q:(q[0],-.6+sin(g)*r*1.02+.6,q[1]))(A(cos(g)*r,o))
        M.quad(pt(g0,2.7,.25),pt(g1,2.7,.25),pt(g1,3.7,.25),pt(g0,3.7,.25),MET,BK);M.quad(pt(g1,2.7,-.25),pt(g0,2.7,-.25),pt(g0,3.7,-.25),pt(g1,3.7,-.25),MET,BK);M.quad(pt(g0,3.7,.25),pt(g1,3.7,.25),pt(g1,3.7,-.25),pt(g0,3.7,-.25),MET,BK);M.quad(pt(g1,2.7,.25),pt(g0,2.7,.25),pt(g0,2.7,-.25),pt(g1,2.7,-.25),MET,BK)
    from glyphs import G as GL
    s='NEFTÇİLƏR MALL';h=.62;ws=[GL[k][0]*h for k in s];tot=sum(ws);x=-tot/2;dirn=atan2(-tx[1],tx[0])
    for k,wd in zip(s,ws):
        g=pi/2-(x+wd/2)/2.95;x+=wd
        if k==' ':continue
        ad,V,TT,EE=GL[k];cg,sg=cos(g-pi/2),sin(g-pi/2);o=(cos(g)*2.95,sin(g)*2.95*1.02);base=len(M.P)
        for vx,vy in V:
            lx,ly=(vx*h-wd/2),(vy*h);X1=o[0]+lx*cg-ly*sg;Y1=o[1]+lx*sg+ly*cg;q=A(X1,.29);M.P.append((q[0],Y1,q[1]));M.N.append((d[0],0,d[1]));M.U.append((vx,vy));M.L.append(30);M.C.append((250,250,250))
        for tr in TT:M.I+=[base+i for i in tr]
    for s in(-3.2,3.2):q=A(s,0);box(M,q[0],-1.5,q[1],1.0,1.6,.5,dirn,MET,BK)
    # far end, to the stairs
    word(M,'MILAVITSA',a2,b2,13.7,.8,30,(150,30,50),.1,.5,.1);word(M,'UŞAQ ƏYLƏNCƏ MƏRKƏZİ',a2,b2,9.5,.55,30,(150,60,130),.1,.5,.08)
    M.sol+=[P]
# ------------------------------------------------ McDonald's after the rebuilding of December 2026, from the film
GN=(84,104,88);TC=(236,122,74);WD=(236,160,116);GF=(150,142,124)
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
    w,s,e,n=W([(7936.6,-2838.7),(7943.3,-2826.3),(7959.8,-2835.1),(7953.1,-2847.5)]);ch=3.7;tw=18.7;z=6.5
    c1,c2=at(s,w,ch),at(s,e,ch);t=e;r=n;P=orient([w,c1,c2,t,r]);k=min(range(5),key=lambda i:L_(P[i],w)+1e-6);P=P[k:]+P[:k]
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
    a,b=F[2];l=L_(a,b);e0=3.6;e1=8.7;N=(.7,2.0)
    storey(M,a,at(a,b,e0),.5,4.4,[(*N,.05,4.0,dict(v=(),hz=(.55,)))],GRC,GN);storey(M,a,at(a,b,e0),4.9,3.9,[(*N,.25,3.4,dict(v=(),hz=(.55,)))],GRC,GN);storey(M,a,at(a,b,e0),8.8,3.3,[(*N,.4,2.9,dict(v=(),hz=(.7,)))],GRC,GN);storey(M,a,at(a,b,e0),12.1,H-12.1,[(*N,.5,3.2,dict(v=(),hz=(.6,)))],GRC,GN)
    A,B=at(a,b,e0,-.35),at(a,b,l,-.35);g=lambda s:s-e0
    for y,h,wn in((.5,4.4,(.9,3.9)),(4.9,3.9,(.4,3.5)),(8.8,3.3,(.3,3.0)),(12.1,3.0,(.2,2.8))):storey(M,A,B,y,h,[(g(e1),g(e1+5.2),*wn,dict(v=(.33,.66),lay=24)),(g(e1+5.9),g(l-.5),*wn,dict(v=(.5,),lay=24))],PLAS,WD)
    for y in(6.3,7.6,10.1,11.3,13.2,14.2):slab(M,A,B,0,e1-e0,y,y+.06,0,.02,MET,(70,60,52))
    slab(M,A,B,0,l-e0,8.7,9.25,0,.5,GRC,GN);slab(M,A,B,0,l-e0,15.0,16.0,0,1.3,GRC,GN);slab(M,A,B,0,.05,.5,15,0,.35,GRC,GN);word(M,"McDonald's",a,b,9.32,1.15,30,(252,252,250),1.05,.3,.2)
    a,b=F[3];l=L_(a,b);an=atan2(-(b[1]-a[1]),b[0]-a[0]);DK=(70,60,52);plain(M,a,b,.5,z-.2,PLAS,WD)  # the back: two storeys above the yard
    storey(M,a,b,z+.3,4.4,[(.9,3.7,.0,3.7,dict(v=v3,hz=(.7,),lay=23,d=.4)),(8.0,l-.4,2.5,3.85,dict(v=(),lay=23,fr=DK,d=.12))],PLAS,WD);storey(M,a,b,z+4.7,H-z-4.7,[(.9,3.7,.3,3.3,dict(v=v3,hz=(.7,))),(8.0,l-.4,2.0,3.3,dict(v=(),lay=23,fr=DK,d=.12))],PLAS,WD)
    for y in(2.9,6.8):slab(M,a,b,8.1,l-.5,z+y,z+y+1.15,-.11,-.07,MET,(214,216,214))
    slab(M,a,b,4.2,5.4,z+.3,z+2.6,-.02,.05,MET,(70,76,82));slab(M,a,b,5.25,5.3,z+1.2,z+1.5,.05,.1,MET,(200,200,200))
    for y in(1.75,3.2,6.4,7.9):slab(M,a,b,5.5 if y<4 else 0,l,z+y,z+y+.07,0,.02,MET,DK)
    slab(M,a,b,-.02,l+.02,z+4.62,z+4.95,0,1.0,PLAS,WD);slab(M,a,b,-1,l,H-1.1,H,0,1.3,GRC,(74,92,78));word(M,"McDonald's",a,b,z+5.5,1.15,30,(252,252,250),.12,.54,.2)
    p=orient([at(a,b,-.2,0),at(a,b,l+.5,0),at(a,b,l+.5,7.7),at(a,b,-.2,7.7)]);ring(M,p,-4.5,z,OLD,(226,214,188));cap(M,p,z,STEP,(176,172,164))
    for o,y in((1.5,.3),(1.95,.15)):p=orient([at(a,b,.4,0),at(a,b,3.9,0),at(a,b,3.9,o),at(a,b,.4,o)]);ring(M,p,z,z+y,GRAN,(170,168,162));cap(M,p,z+y,GRAN,(186,184,178))
    v=lambda q,y:(q[0],y,q[1]);M.quad(v(at(a,b,3.9,0),z+.3),v(at(a,b,3.9,1.4),z+.3),v(at(a,b,7,1.4),z+.02),v(at(a,b,7,0),z+.02),GRAN,(186,184,178))
    if not M.lod:
        for x in(.55,3.75):
            p=at(a,b,x,1.0);box(M,p[0],z+.1,p[1],.55,.65,.55,an,MET,(52,54,56))
            for q in range(5):box(M,p[0]+cos(q*2.4)*.13,z+.7+q*.17,p[1]+sin(q*2.4)*.13,.42-q*.05,.3,.42-q*.05,q*.9,PLAS,(66,104,52))
    flags(M,at(a,b,4.4,.9),at(a,b,-.1,5.2),z+5,z+2.9);flags(M,at(a,b,2.6,.9),at(a,b,-.1,3.4),z+5,z+3.1)
    a,b=F[4];l=L_(a,b);plain(M,a,b,.5,H-.5,GRC,GN)
    for i in(1,2):lean(M,P,i,.0,4.7,.5,.12,.5);lean(M,P,i,4.9,8.75,.06,.5,.42);lean(M,P,i,8.9,12.1,.3,.06,.3)
    # eaves above the second floor: from the ribs round to the far side
    G=offset(P,1.15);v=lambda p,y:(p[0],y,p[1]);a,b=F[0];g=[at(a,b,x3+.05,1.15),G[1],G[2],at(*F[2],3.6,1.15)];h=[at(a,b,x3+.05),P[1],P[2],at(*F[2],3.6)];lo,hi=8.62,9.2
    for q in range(3):M.quad(v(g[q],lo),v(g[q+1],lo),v(g[q+1],hi),v(g[q],hi),GRC,GN);M.quad(v(g[q],hi),v(g[q+1],hi),v(h[q+1],hi+.12),v(h[q],hi+.12),GRC,GN);M.quad(v(h[q],lo),v(h[q+1],lo),v(g[q+1],lo),v(g[q],lo),GRC,(66,82,70))
    M.quad(v(h[0],lo),v(g[0],lo),v(g[0],hi),v(h[0],hi),GRC,GN);M.quad(v(g[3],lo),v(h[3],lo),v(h[3],hi),v(g[3],hi),GRC,GN)
    if not M.lod:
        for q in range(3):
            for u in(.3,.75):
                x,z=[(g[q][i]*(1-u)+g[q+1][i]*u)*.55+(h[q][i]*(1-u)+h[q+1][i]*u)*.45 for i in(0,1)];M.quad(*[(x+d,lo-.01,z+f) for d,f in((-.13,-.13),(.13,-.13),(.13,.13),(-.13,.13))],30,(255,226,170))
    lat=P[:3]+[at(*F[2],8.7),P[4]];lattice(M,lat,0,3,4.72,1.5,(1,1.2));lattice(M,lat,0,3,12.05,1.75)
    mould(M,P,[(0,H),(.12,H+.02),(.12,H+.18),(-.35,H+.2),(-.35,H-.5)],GRC,GN);cap(M,offset(P,-.3),H-.5,ROOF,(104,106,104));word(M,"McDonald's",*F[0],5.12,.98,30,(252,252,250),1.42,.34,.2)
    # steps before the doors, all dark stone
    a,b=F[1];l=L_(a,b)
    for q in range(5):
        d=1.5+q*.36;f=.1+q*.36;p=orient([at(a,b,-f+.3,-.3),at(a,b,l+f-.3,-.3),at(a,b,l+f-.9,d),at(a,b,f*-1+.9,d)]);y=.5-q*.17;ring(M,p,-2.6,y,GRAN,(120,122,124));cap(M,p,y,GRAN,(134,136,138))
    a,b=F[1];l=L_(a,b);flags(M,at(a,b,-1.6,1.6),at(a,b,l/2-1.2,1.9),4.95,4.75,.35);flags(M,at(a,b,l/2+1.2,1.9),at(a,b,l+1.6,1.6),4.75,4.95,.35)
    box(M,sum(q[0] for q in P)/5,H-.5,sum(q[1] for q in P)/5,3,1.6,2.2,.5,ALU,(206,208,208));M.sol+=[P]
# ------------------------------------------------ its white neighbour with the clothes shop
def nyk(M,W):
    P=orient(W([(7915.7,-2874.3),(7934.2,-2840.7),(7951.4,-2850.1),(7933,-2883.7)]));WH=(238,239,238);OR=(236,150,52);GR=(44,110,92);H=15.4;ring(M,P,-3.5,.0,GRAN,(70,96,86));DG=24
    f0=W([(7915.7,-2874.3)])[0];f1=W([(7934.2,-2840.7)])[0]
    def slots(M,a,b,s0,s1,y,h):
        """white panels cut by tall amber slots, framed top and bottom by leaning amber sills"""
        n=max(3,round((s1-s0)/1.35));w=(s1-s0)/n
        def f(Q):
            hole(Q,w,h,w*.62,w-.06,.5,h-.5,ALU,WH,.35);glass(Q,w*.62,w-.06,.5,h-.5,-.35,DG,1,2)
            if not M.lod:lbox(Q,w*.62-.1,w*.62,.4,h-.4,0,.1,MET,OR,'flt');lbox(Q,w-.08,w,.4,h-.4,0,.1,MET,OR,'flt')
        m=M.mod(('slot',round(w,2),round(h,2)),f);an=atan2(-(b[1]-a[1]),b[0]-a[0])
        for k in range(n):p=at(a,b,s0+k*w);M.put(m,p[0],y,p[1],an)
        slab(M,a,b,s0,s1,y-.3,y+.35,0,.45,MET,OR);slab(M,a,b,s0,s1,y+h-.35,y+h+.2,0,.45,MET,OR)
    for i,a,b,l,an in edges(P):
        front=L_(a,f0)+L_(b,f1)<.3 or L_(a,f1)+L_(b,f0)<.3
        if not front:
            m=M.mod('nyb',lambda Q:(hole(Q,4.6,4.9,.9,3.7,1.1,3.7,ALU,WH,.25),glass(Q,.9,3.7,1.1,3.7,-.25,22,2,1),0 if M.lod else frame(Q,.9,3.7,1.1,3.7,-.2,(120,122,124),(.5,),(.7,))))
            for f in range(3):row(M,a,b,.2+f*4.95,4.6,lambda k,n:m)
            plain(M,a,b,0,.2,ALU,WH);plain(M,a,b,15.05,.35,ALU,WH);slab(M,a,b,0,l,5.0,5.3,0,.2,MET,OR);slab(M,a,b,0,l,10,10.3,0,.2,MET,OR);continue
        fl=L_(a,f1)<.3;X=(lambda s0,s1:(l-s1,l-s0)) if fl else (lambda s0,s1:(s0,s1))  # s runs from the bank to McDonald's
        z=1.0  # floor of the ground storey above the square
        S=[X(0,12.2),X(13.4,25.2),X(26.4,l)]
        for s in(X(12.2,13.4),X(25.2,26.4)):slab(M,a,b,*s,0,H,-.2,.35,ALU,GR);[slab(M,a,b,q-.1,q+.1,0,H,.0,.45,MET,OR) for q in s]
        plain(M,a,b,0,z,GRAN,(70,96,86))
        for s0,s1 in(S[0],S[2]):
            p,q=at(a,b,s0,-.1),at(a,b,s1,-.1);wall_glass(M,p,q,z,4.0,1.9,2.0,DG);plain(M,p,q,z+4,.8,ALU,WH);slots(M,a,b,s0+.15,s1-.15,5.7,4.7);slots(M,a,b,s0+.15,s1-.15,11.2,3.6);plain(M,p,q,10.2,1,ALU,WH);plain(M,p,q,14.9,.5,ALU,WH)
        s0,s1=S[1];p,q=at(a,b,s0,-.1),at(a,b,s1,-.1);wall_glass(M,p,q,5.6,H-5.6,1.7,2.4,DG);plain(M,p,q,4.6,1.0,ALU,(60,62,64))
        A=at(a,b,s0,-1.5);wall_glass(M,A,at(a,b,s1,-1.5),z,3.7,2,3.7,23);cap(M,orient([p,q,at(a,b,s1,-1.6),A]),z,GRAN,(120,150,138));cap(M,orient([p,q,at(a,b,s1,-1.6),A]),z+3.7,ALU,(210,210,210),True)
        d0=X(18.2,21.2);slab(M,a,b,*d0,z,z+3.2,-1.5,-1.35,MET,(60,60,62));slab(M,a,b,d0[0]+.15,d0[1]-.15,z+.05,z+3.05,-1.36,-1.33,MET,(28,26,26))
        for u,c in((14.2,(110,190,180)),(16.0,(70,110,110)),(22.0,(110,190,180)),(23.8,(60,120,120))):e0,e1=X(u,u+1.1);slab(M,a,b,e0,e1,z+.1,z+3.4,-1.45,-1.38,MET,c)
        # bowed screen of steel laths with the name
        N=10;w=s1-s0;ar=[at(a,b,s0+w*k/N,.35+sin(pi*k/N)*1.9) for k in range(N+1)];v=lambda p,y:(p[0],y,p[1])
        for y in([4.55+.21*k for k in range(10)] if not M.lod else [4.55+.42*k for k in range(5)]):
            for g,h in zip(ar,ar[1:]):M.quad(v(g,y),v(h,y),v(h,y+.09),v(g,y+.09),MET,(176,180,182));M.quad(v(h,y),v(g,y),v(g,y+.09),v(h,y+.09),MET,(120,124,126))
        for g,h in zip(ar,ar[1:]):M.quad(v(at(a,b,s0),4.5),v(at(a,b,s1),4.5),v(h,4.5),v(g,4.5),MET,(110,114,116))
        k0,k1=ar[2],ar[8];word(M,'NEW YORKER',k0,k1,4.95,1.25,30,(232,30,70),.62,.5,.3)
        # green stone steps
        t0,t1=X(12.6,26.2);flight(M,a,b,t0,t1,1.3,3.2,-.3,z,(92,122,110),False);slab(M,a,b,t0,t1,-3,z,0,1.3,GRAN,(92,122,110));t0,t1=X(5.2,10.6);flight(M,a,b,t0,t1,1.3,3.0,-.3,z,(92,122,110));slab(M,a,b,t0,t1,-3,z,0,1.3,GRAN,(92,122,110));t0,t1=X(28.5,33);flight(M,a,b,t0,t1,.9,2.6,-.3,z,(92,122,110));slab(M,a,b,t0,t1,-3,z,0,.9,GRAN,(92,122,110))
        board(M,a,b,*X(.4,11.8),4.9,6.0,(30,66,150),'BANK OF BAKU',(250,250,250),.62,.45,.2)
        for u in(5.6,9.0):e0,e1=X(u,u+1.3);slab(M,a,b,e0,e1,z,z+2.0,.0,.5,ALU,(200,204,206));slab(M,a,b,e0-.05,e1+.05,z+2.0,z+2.6,.0,.65,MET,(40,80,170));slab(M,a,b,e0+.3,e1-.3,z+1.0,z+1.6,.5,.53,MET,(40,60,90))
        for u in(1.2,3.0):e0,e1=X(u,u+.95);slab(M,a,b,e0,e1,-.2,.75,.3,.65,ALU,(232,230,222))
    mould(M,P,[(0,H-.2),(.3,H-.1),(.3,H+.3),(-.35,H+.35)],ALU,(226,228,228));cap(M,offset(P,-.3),H+.25,ROOF,(150,150,146))
    for x,q in((-6,-9),(3,6)):box(M,x,H,q,3,1.5,2.2,.5,ALU,(206,208,208))
    M.sol+=[P]
# ------------------------------------------------ Neftçilər Ticarət Mərkəzi
def ntm(M,W):
    P=orient(W([(7869.5,-2738.1),(7876.6,-2742.3),(7879.4,-2743.3),(7882.2,-2743),(7884.6,-2741.7),(7886.3,-2739.4),(7899.1,-2717.1),(7875.7,-2703.9)]));BE=(206,196,180);DK=(74,72,80);g=4.3;H=10.6;ring(M,P,-3.5,.1,GRAN,(110,106,100))
    for i,a,b,l,an in edges(P):
        sh=[shopbay(M,3.6,3.6,BE,TRAV,None,c) for c in((60,60,62),(150,40,36),(40,60,100))];row(M,a,b,.1,3.6,lambda i,n:sh[i%3]) if l>5 else (plain(M,a,b,.1,3.7,TRAV,BE),slab(M,a,b,.15,l-.15,.5,3.2,0,.04,MET,(60,66,72)))
        slab(M,a,b,0,l,3.7,5.2,0,.45,TRAV,BE);wall_glass(M,a,b,5.2,3.6,1.15,1.2,22);slab(M,a,b,0,l,8.8,H,0,.35,MET,DK)
        if l>20:
            word(M,'NEFTÇİLƏR TİCARƏT MƏRKƏZİ',a,b,9.25,.86,30,(250,232,190),.38)
            C=[(120,24,30),(28,28,32),(30,70,150),(200,160,30),(140,30,60),(24,90,70)]
            NM=[('QARABAĞ ÇAYI',(24,22,20),(250,214,30)),('ZƏRGƏR',(24,24,28),(250,250,250)),('KEBAB',(240,186,60),(60,30,10)),('DƏRİ',(24,22,20),(250,214,30)),('KİTAB',(150,24,40),(255,255,255)),('SEYX',(24,24,28),(255,255,255)),('TEXNO',(20,60,140),(255,255,255)),('ƏTİR',(60,20,60),(250,214,120))]
            for k in range(int(l/3.6)):x,c,q=NM[(k+i)%8];board(M,a,b,k*3.6+.2,k*3.6+3.35,3.9+(k%2)*.15,4.85+(k%2)*.15,c,x,q,.46,.45,.13)
        if not M.lod:
            m=M.mod('nmul',lambda Q:lbox(Q,-.05,.05,0,3.6,0,.1,MET,(168,172,176),'fl'))
            for k in range(int(l/3.45)+1):p=at(a,b,min(l,k*3.45));M.put(m,p[0],5.2,p[1],an)
    cap(M,offset(P,-.02),H-.02,ROOF,(120,124,130));M.sol+=[P]
    for k,(x,z) in enumerate(W([(7884,-2728),(7888,-2716)])):box(M,x,H,z,3,1.3,2.2,.5,ALU,(206,208,208))
# ------------------------------------------------ the stone row on Qara Qarayev avenue; behind it, a storey higher, KFC
def kfc(M,W):
    P=orient(W([(7857.7,-2980.0),(7881,-2992.8),(7891,-2973.4),(7906.2,-2937.9),(7885.9,-2927.6),(7867.6,-2958.5)]));S=(242,232,214);D=(226,214,192);BE=(236,214,172);H=10.6;ring(M,P,-3.5,.1,GRAN,(150,146,138));m0=W([(7857.7,-2980.0),(7867.6,-2958.5),(7885.9,-2927.6)]);u0=W([(7881,-2992.8),(7891,-2973.4),(7906.2,-2937.9)]);nr=lambda p,q:L_(p,q)<.3
    N=[('OPTİKA',(28,40,36),(240,60,50)),('ƏTİR',(250,246,240),(190,30,50)),('DOMİNO',(226,40,120),(255,255,255)),('SOLO',(200,20,34),(255,255,255)),('AYAQQABI',(60,60,64),(250,220,90)),('ELİT',(30,80,150),(255,255,255)),('GEYİM',(250,250,246),(40,40,44)),('ÇANTA',(150,30,40),(255,255,255))]
    for i,a,b,l,an in edges(P):
        side=lambda q,r:(nr(a,q) and nr(b,r)) or (nr(a,r) and nr(b,q))
        if side(m0[0],m0[1]) or side(m0[1],m0[2]):
            old=side(m0[1],m0[2]);sh=[shopbay(M,4.5,4.3,BE if old else S,ASH,c) for c in(None,(190,176,120),None,(170,40,44))];n=row(M,a,b,.1,4.5,lambda i,n:sh[(i*3)%4])
            if not old:
                ab=M.mod('reb',lambda Q:(hole(Q,3.0,H-4.6,.62,2.38,.75,4.2,GRC,S,.3,1,M.lod),0 if M.lod else (lbox(Q,.42,.62,.75,4.2,0,.1,ASH,(250,246,236),'fl'),lbox(Q,2.38,2.58,.75,4.2,0,.1,ASH,(250,246,236),'fl'),lbox(Q,.4,2.6,.6,.75,0,.16,ASH,(250,246,236)))));row(M,a,b,4.6,3.0,lambda i,n:ab);plain(M,a,b,4.4,.2,ASH,S)
            else:
                w1=M.mod('reo',lambda Q:(hole(Q,2.8,3.0,.7,2.1,.8,2.5,ASH,BE,.22),glass(Q,.7,2.1,.8,2.5,-.22,22,2,1),0 if M.lod else frame(Q,.7,2.1,.8,2.5,-.17,(230,226,216),(.5,),(.7,))));row(M,a,b,4.6,2.8,lambda i,n:w1);row(M,a,b,7.6,2.8,lambda i,n:w1);plain(M,a,b,4.4,.2,ASH,BE)
            for k in range(n):
                q=l*(k+.5)/n;x,c,tc=N[(k*3+(4 if old else 0))%8];board(M,a,b,q-1.7,q+1.7,3.35,4.1,c,x,tc,.42,.02)
                if not M.lod and k%2:p=at(a,b,q+1.9,.3);box(M,p[0],4.75+(k%4),p[1],.85,.6,.42,an,ALU,(228,228,224),True)
            if not M.lod:
                de=M.mod('kde',lambda Q:lbox(Q,-.1,.1,0,.2,0,.2,ASH,D,'flb'))
                for k in range(int(l/.5)):p=at(a,b,(k+.5)*.5);M.put(de,p[0],4.38,p[1],an)
            slab(M,a,b,0,l,4.55,4.75,0,.3,ASH,D)
        elif side(u0[0],u0[1]) or side(u0[1],u0[2]):
            z=2.7;first=side(u0[0],u0[1]);plain(M,a,b,.1,z,ASH,(200,194,180))  # street level behind
            if first:
                m=M.mod('kfg',lambda Q:(hole(Q,4.2,3.9,.5,3.7,.35,3.3,PLAS,(126,92,70),.35),glass(Q,.5,3.7,.35,3.3,-.35,24,2,1),lbox(Q,.36,.5,.2,3.45,0,.12,MET,(30,32,36),'fl'),lbox(Q,3.7,3.84,.2,3.45,0,.12,MET,(30,32,36),'fl'),lbox(Q,.36,3.84,3.3,3.45,0,.12,MET,(30,32,36))))
                row(M,a,b,z,4.2,lambda i,n:m);plain(M,a,b,z+3.9,H-z-3.9,ALU,(206,204,200));slab(M,a,b,0,l,z+3.85,z+4.05,0,.4,MET,(34,36,40));word(M,'KFC',a,b,z+4.5,1.2,30,(190,20,36),.05,.3,.16);word(M,'CHICKEN',a,b,z+4.6,.8,30,(30,30,34),.05,.62,.12);q=l-.4;slab(M,a,b,l*.93,l*.93+.2,z+3.2,z+5.0,.0,1.6,MET,(240,240,238));slab(M,a,b,l*.93-.03,l*.93+.23,z+3.2,z+3.5,.0,1.63,MET,(34,36,40))
            else:sh=shopbay(M,4.4,4.0,BE);row(M,a,b,z,4.4,lambda i,n:sh);plain(M,a,b,z+4,H-z-4,ASH,BE);board(M,a,b,l*.3,l*.7,z+3.3,z+4.1,(24,24,28),'RESTORAN',(240,200,110))
        else:
            v=M.mod('ksd',lambda Q:(hole(Q,3.6,3.2,.9,2.5,.8,2.6,ASH,S,.22),glass(Q,.9,2.5,.8,2.6,-.22,22,2,1)));plain(M,a,b,.1,4.3,ASH,S);row(M,a,b,4.4,3.6,lambda i,n:v);plain(M,a,b,7.6,H-7.6,ASH,S)
            if L_(a,m0[0])<.3 or L_(b,m0[0])<.3:t=1.6/l if L_(a,m0[0])<.3 else 1-1.6/l;s=t*l;slab(M,a,b,s-.35,s+.35,4.6,9.4,0,.5,MET,(70,72,76));[word(M,k,a,b,8.6-j*.78,.62,30,(220,40,50),.52,t,.06) for j,k in enumerate('REBUS')]
    mould(M,P,[(0,H-.5),(.35,H-.35),(.35,H-.1),(.1,H),(-.3,H+.05)],ASH,D);cap(M,offset(P,-.2),H,CLAY,(150,140,134))
    # last house of the row: dark glass and brown brick, a floor taller
    a,b=m0[1],m0[2];Q=[at(a,b,L_(a,b)-13,0),b];n=1
    q=W([(7879.2,-2938.8),(7885.9,-2927.6),(7906.2,-2937.9),(7901,-2949.8)]);q=orient(q);q=offset(q,.25);DB=(120,64,50);GY=(92,96,100)
    for i,a,b,l,an in edges(q):plain(M,a,b,0,4.6,MET,(110,34,36));slab(M,a,b,.6,l-.6,.3,3.6,.0,.06,MET,(40,42,46));plain(M,a,b,4.6,3.2,CLAY,DB);wall_glass(M,a,b,7.8,2.8,1.5,1.4,24);plain(M,a,b,10.6,2.4,ALU,GY)
    mould(M,q,[(0,12.6),(.7,12.8),(.7,13.3),(-.3,13.4)],ALU,GY);cap(M,offset(q,-.2),13.35,ROOF,(120,122,124));M.sol+=[P]
# ------------------------------------------------ the stone house over the steps, its rounded balcony shop above
def mia(M,W):
    P=orient(W([(7916.0,-2919.6),(7903.8,-2913.1),(7916.9,-2888.9),(7929.0,-2895.4)]));S=(246,226,184);D=(230,208,166);H=16.5;ring(M,P,-3.5,.2,GRAN,(150,146,138));w=4.0
    for i,a,b,l,an in edges(P):
        sh=shopbay(M,w,4.4,S);bw=M.mod('miw',lambda Q:(hole(Q,w,4.0,.95,3.05,.7,3.3,ASH,S,.3),glass(Q,.95,3.05,.7,3.3,-.3,20,2,2),0 if M.lod else (frame(Q,.95,3.05,.7,3.3,-.24,(90,96,100),(.5,),(.35,)),lbox(Q,.8,3.2,.55,.7,0,.2,ASH,D),lbox(Q,.05,.4,0,4,0,.12,ASH,D,'fl'),[lbox(Q,.4,w,y,y+.04,-.0,.02,ASH,(206,184,144),'f') for y in(.25,3.6)])))
        row(M,a,b,.2,w,lambda i,n:sh);[row(M,a,b,4.6+4*f,w,lambda i,n:bw) for f in range(3)];slab(M,a,b,0,l,4.4,4.75,0,.3,ASH,D)
        if not M.lod:
            for k in range(int(l/4)):p=at(a,b,k*4+2,.3);box(M,p[0],4.85+(k%2)*4,p[1],.9,.65,.42,an,ALU,(230,230,226),True)
    mould(M,P,[(0,H-.6),(.5,H-.4),(.5,H-.1),(.15,H),(-.3,H+.05)],ASH,D);cap(M,offset(P,-.2),H,ROOF,(160,150,138))
    E=[(a,b,l) for i,a,b,l,an in edges(P) if l<16];e=max(E,key=lambda e:e[0][0]+e[1][0]);a,b,l=e;z=2.2;N=10;ar=[at(a,b,l*k/N,.2+sin(pi*k/N)*1.7) for k in range(N+1)];v=lambda p,y:(p[0],y,p[1])
    for g,h in zip(ar,ar[1:]):M.quad(v(g,z+3.4),v(h,z+3.4),v(h,z+4.7),v(g,z+4.7),ASH,S)
    cap(M,orient(ar),z+4.7,ASH,D);cap(M,orient(ar),z+3.4,PLAS,(250,226,180),True);word(M,'MIA MODA',ar[2],ar[8],z+3.65,.85,30,(236,196,90),.5,.5,.16)
    L=max(((a,b,l) for i,a,b,l,an in edges(P) if l>16),key=lambda e:-(e[0][0]+e[1][0]));L=min(((a,b,l) for i,a,b,l,an in edges(P) if l>16),key=lambda e:e[0][0]+e[1][0]);word(M,'MEMİ',L[0],L[1],2.4,.6,30,(30,70,180),.12,.8,.06);M.sol+=[P]
# ------------------------------------------------ Kontakt across the avenue from Orbita
def kont(M,W):
    """Kontakt Home: a house of its own on the island between the side road and the avenue; its long face looks at the avenue, its red gate at the way out of the metro"""
    a,b=W([(7788.0,-2983.8),(7799.8,-2962.9)]);l=L_(a,b);u=((b[0]-a[0])/l,(b[1]-a[1])/l);n=(u[1],-u[0]);p=lambda s,o:(a[0]+u[0]*s+n[0]*o,a[1]+u[1]*s+n[1]*o);P=orient([p(0,0),p(l,0),p(l,-11.4),p(0,-11.4)]);G=(118,114,112);R=(206,24,44);H=9.2;ring(M,P,-3.5,.1,GRAN,(90,90,90));av,gt=p(l/2,0),p(l,-5.7)
    for i,a,b,l,an in edges(P):
        m=at(a,b,l/2)
        if L_(m,av)<.5:
            wall_glass(M,at(a,b,.6,-.4),at(a,b,l-.6,-.4),.1,3.5,2,3.5,23);[plain(M,at(a,b,s),at(a,b,s+.6),.1,H-.1,GRC,G) for s in(0,l-.6)];plain(M,a,b,3.6,1.6,GRC,G);slab(M,a,b,-.3,l+.3,3.5,4.75,0,.8,MET,R);plain(M,a,b,7.9,H-7.9,GRC,G)
            for k in range(5):s=1+k*(l-2)/4;slab(M,a,b,s-.18,s+.18,.1,3.5,-.4,.1,GRC,(150,146,142))
            board(M,a,b,.9,11.8,4.8,8.0,(226,52,56),None,o=.0,d=.25);w0,w1=at(a,b,12.6,-.25),at(a,b,l-.6,-.25);wall_glass(M,w0,w1,5.2,2.7,1.4,1.35,24);[plain(M,at(a,b,s0),at(a,b,s1),5.2,2.7,GRC,G) for s0,s1 in((.6,.9),(11.8,12.6))]
            slab(M,a,b,0,l,8.2,H+.3,0,1.0,GRC,(134,130,126));word(M,'KONTAKT',a,b,3.8,.7,30,(255,255,255),.82,.52,.08);word(M,'KREDİT',a,b,6.9,.62,30,(255,255,255),.27,2.7/l,.04)
            for k,c in enumerate([(236,238,244),(90,100,150),(240,150,60),(60,60,80)]):slab(M,a,b,5.4+k*1.5,6.5+k*1.5,5.2,6.9,.25,.29,MET,c)
        elif L_(m,gt)<.5:
            # the entrance: red frame, sliding doors, a yellow cloth over it
            plain(M,a,b,.1,H-.1,GRC,G);slab(M,a,b,l*.16,l+.3,3.5,4.75,0,.9,MET,R);slab(M,a,b,l*.2,l*.2+.45,.1,3.5,0,.6,MET,R);slab(M,a,b,l-.5,l-.05,.1,3.5,0,.6,MET,R);wall_glass(M,at(a,b,l*.2+.45,.06),at(a,b,l-.5,.06),.1,3.4,1.5,3.4,23);word(M,'KONTAKT',a,b,3.8,.7,30,(255,255,255),.92,.56,.08)
            slab(M,a,b,.7,l-.7,5.1,7.9,0,.16,PLAS,(246,204,30));word(M,'SUPER GÜNLƏR',a,b,5.5,.62,30,(200,30,40),.17,.5,.04);word(M,'-70%',a,b,6.5,1.05,30,(30,26,24),.17,.4,.04);slab(M,a,b,.3,l,8.2,H+.3,0,.5,GRC,(134,130,126))
        else:
            plain(M,a,b,.1,H-.1,GRC,G)
            if l>16:
                for k in range(5):s=2+k*(l-4)/4.6;slab(M,a,b,s,s+2.2,1.0,3.0,0,.06,MET,(60,64,68));slab(M,a,b,s+.6,s+1.5,5.6,6.2,.05,.4,ALU,(222,222,218))
    cap(M,P,H+.05,ROOF,(140,138,134));mould(M,P,[(0,H-.05),(.05,H+.3),(-.3,H+.3),(-.3,H)],GRC,(134,130,126))
    for s in(4,11,18):q=p(s,-6);box(M,q[0],H,q[1],2.6,1.3,2,.5,ALU,(206,208,208))
    M.sol+=[P]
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
# ------------------------------------------------ the square at exit five
def rahat(M,W):
    P=orient(W([(7883.1,-2708.0),(7903.3,-2672.2),(7918.3,-2680.6),(7912.8,-2690.4),(7909.4,-2688.4),(7894.7,-2714.5)]));S=(222,220,214);G=(176,178,180);H=7.6;ring(M,P,-3.5,.25,GRAN,(150,150,146));e0,e1=W([(7909.4,-2688.4),(7894.7,-2714.5)])
    N=[('LOMBARD',(250,206,30),(20,20,20)),('TƏMİR',(24,60,150),(255,255,255)),('FOTO KSEROKS',(150,20,60),(255,255,255)),('TELEFON',(20,20,24),(250,214,30)),('ELECTRONİCS',(90,40,150),(255,255,255)),('ÇÖRƏK',(200,60,30),(255,255,255))]
    for i,a,b,l,an in edges(P):
        fr=min(L_(a,e0)+L_(b,e1),L_(a,e1)+L_(b,e0))<.3
        if fr or l<14:
            sh=shopbay(M,3.7,3.9,S,GRC,None,(230,230,228));n=row(M,a,b,.25,3.7,lambda i,n:sh)
            for k in range(n):x,c,q=N[(k+i)%6];s=l*(k+.5)/n;board(M,a,b,s-1.6,s+1.6,3.35,4.0,c,x,q,.4,.03)
            slab(M,a,b,0,l,4.2,H,0,.5,ALU,G)
            if fr:word(M,'RAHAT',a,b,5.1,1.35,30,(224,40,50),.55,.17,.2);word(M,'SUPERMARKET',a,b,5.1,1.35,30,(40,190,70),.55,.62,.2)
        else:plain(M,a,b,.25,H-.25,GRC,S)
    mould(M,P,[(0,H-.05),(.55,H),(.55,H+.15),(-.3,H+.2)],ALU,G);cap(M,offset(P,-.2),H+.1,ROOF,(160,160,156));M.sol+=[P]
def pav(M,W):
    P=orient(W([(7919.3,-2695.5),(7926.0,-2683.5),(7933.6,-2687.7),(7947.3,-2663.1),(7956.1,-2667.9),(7935.8,-2704.6)]));S=(240,230,212);R=(120,62,52);H=4.6;ring(M,P,-3.5,.7,ASH,(196,186,166))
    N=[('LOMBARD',(24,22,20),(250,214,30)),('NƏĞD PUL',(214,30,90),(255,255,255)),('TELEKOM',(20,30,60),(255,255,255)),('BƏRBƏR',(20,20,22),(236,150,60)),('GÜMÜŞ',(24,22,20),(250,214,30)),('AKSESUAR',(120,40,140),(255,255,255))]
    for i,a,b,l,an in edges(P):
        sh=shopbay(M,3.4,3.6,S,PLAS,None,(236,236,234));n=row(M,a,b,.7,3.4,lambda i,n:sh);plain(M,a,b,4.3,.3,PLAS,S)
        for k in range(n):x,c,q=N[(k+2*i)%6];s=l*(k+.5)/n;board(M,a,b,s-1.4,s+1.4,3.5,4.1,c,x,q,.38,.02)
        slab(M,a,b,-.9,l+.9,4.6,4.75,0,.9,PLAS,(244,238,226));slab(M,a,b,-.9,l+.9,4.75,5.6,.7,.9,MET,R)
        if not M.lod:
            m=M.mod('crg',lambda Q:lbox(Q,-.05,.05,4.8,5.55,.9,.95,MET,(150,82,70),'fl'))
            for k in range(int(l/.24)):p=at(a,b,(k+.5)*.24);M.put(m,p[0],0,p[1],an)
        flight(M,a,b,l*.5-1.6,l*.5+1.6,.05,1.2,.1,.72,(190,182,166),False)
    q=offset(P,.7);cap(M,q,5.5,ROOF,(120,70,60));M.sol+=[P]
def two(M,W):
    P=orient(W([(7914.5,-2738),(7931,-2708.6),(7937.8,-2712.4),(7921.3,-2741.8)]));H=8.8;BR=(112,72,52);S=(206,192,172);ring(M,P,-3.5,.6,GRAN,(196,186,166));e0,e1=W([(7914.5,-2738),(7931,-2708.6)])
    N=[('AGAH',(24,22,22),(250,214,150)),('APTEK',(24,120,70),(255,255,255)),('LOTUS',(30,60,140),(255,255,255)),('TƏBİƏT',(40,44,50),(250,250,250)),('SOLDAİLE',(96,40,130),(255,255,255)),('ROSE BUTİK',(250,240,236),(180,40,90))]
    for i,a,b,l,an in edges(P):
        fr=min(L_(a,e0)+L_(b,e1),L_(a,e1)+L_(b,e0))<.3
        def f(Q):
            hole(Q,5.6,3.6,.5,5.1,.0,3.1,GRC,S,.25);glass(Q,.5,5.1,.0,3.1,-.25,23,3,1);hole2=0
            for y,h in((3.6,4.6),):Q.quad((0,y,0),(5.6,y,0),(5.6,y+.5,0),(0,y+.5,0),GRC,S);glass(Q,.35,5.25,4.1,7.7,.02,24,4,2);Q.quad((0,4.1,0),(.35,4.1,0),(.35,7.7,0),(0,7.7,0),GRC,S);Q.quad((5.25,4.1,0),(5.6,4.1,0),(5.6,7.7,0),(5.25,7.7,0),GRC,S);Q.quad((0,7.7,0),(5.6,7.7,0),(5.6,8.2,0),(0,8.2,0),GRC,S)
            for x in(0,5.6-.3):lbox(Q,x,x+.3,0,8.2,0,.4,PLAS,BR,'fl')
        m=M.mod('two',f)
        if l>12:
            n=row(M,a,b,.6,5.6,lambda i,n:m)
            if fr:
                for k in range(n):x,c,q=N[k%6];s=l*(k+.5)/n;board(M,a,b,s-2.3,s+2.3,3.9,4.75,c,x,q,.5,.05)
                flight(M,a,b,.6,l-.6,.9,2.1,-.1,.62,(206,196,176),False);slab(M,a,b,.6,l-.6,-2,.61,0,.9,GRAN,(206,196,176))
        else:plain(M,a,b,.6,8.2,GRC,S)
    mould(M,P,[(0,H-.05),(1.0,H+.05),(1.0,H+.3),(-1.5,H+1.2)],MET,(92,60,48));cap(M,offset(P,-1.4),H+1.15,MET,(92,60,48));M.sol+=[P]
# ------------------------------------------------ Khazar University: the old wing on the street and the new one round the yard
def khaz(M,W):
    P=orient(W([(7383.8,-2614.8),(7369.0,-2607.1),(7395.8,-2556.3),(7410.5,-2564.0)]));S=(232,208,166);R=(196,100,88);BR=(120,72,58);fh=3.6;z=.9;H=z+4*fh;w=3.4;ring(M,P,-3.5,z,GRAN,(92,90,90))
    def bayf(Q):
        hole(Q,w,fh,.55,w-.55,1.15,3.05,ASH,S,.22);glass(Q,.55,w-.55,1.15,3.05,-.22,20,1,1)
        Q.quad((.4,.2,.03),(w-.4,.2,.03),(w-.4,1.1,.03),(.4,1.1,.03),PLAS,R);lbox(Q,0,w,-.02,.16,0,.12,ASH,(214,150,130),'ftb');lbox(Q,0,w,3.2,3.34,0,.1,ASH,(214,150,130),'ftb')
        if not M.lod:frame(Q,.55,w-.55,1.15,3.05,-.16,(244,244,242),(.33,.66),(.7,),.07);lbox(Q,w-.5,w-.02,1.5,1.95,.02,.32,ALU,(236,236,232))
    m=M.mod('khb',bayf)
    for i,a,b,l,an in edges(P):
        for f in range(4):row(M,a,b,z+f*fh,w,lambda i,n:m)
    mould(M,P,[(0,H-.05),(.7,H+.05),(.7,H+.3),(.1,H+.35)],MET,BR);k=min(L_(P[0],P[1]),L_(P[1],P[2]))*.45;mould(M,P,[(.6,H+.3),(-k,H+2.6)],CLAY,(206,128,110));cap(M,offset(P,-k),H+2.6,CLAY,(206,128,110));M.sol+=[P]
def khaz2(M,W):
    P=orient(W([(7383.8,-2614.8),(7391.7,-2599.4),(7403.8,-2605.5),(7409.4,-2594.7),(7424.3,-2602.3),(7410.8,-2628.6)]));S=(246,220,160);R=(168,84,74);T=(186,100,88);DK=(50,52,56);w=3.5;z=.3;g=4.6;fh=3.5;ring(M,P,-3.5,z,GRAN,DK);H=z+g+5*fh+1.0
    def gr(Q):hole(Q,w,g,.35,w-.35,.7,3.7,GRAN,DK,.5);glass(Q,.35,w-.35,.7,3.7,-.5,20,2,2);lbox(Q,0,w,4.1,g,0,.3,PLAS,S,'fb')
    def mid(Q):
        hole(Q,w,fh,.75,w-.75,.7,2.75,PLAS,S,.2);glass(Q,.75,w-.75,.7,2.75,-.2,20,1,1);lbox(Q,0,w,.5,.68,0,.08,PLAS,R,'ftb');lbox(Q,0,w,2.77,2.93,0,.08,PLAS,R,'ftb')
        if not M.lod:frame(Q,.75,w-.75,.7,2.75,-.14,(50,60,80),(.62,),(.72,),.07)
    def rnd_(Q):
        Q.quad((0,0,.12),(w,0,.12),(w,fh,.12),(0,fh,.12),PLAS,T);n=10 if M.lod else 20;c=(w/2,1.75);ps=[(c[0]+cos(2*pi*k/n)*.98,c[1]+sin(2*pi*k/n)*.98,.15) for k in range(n)];Q.poly(ps,20,W3,[((p[0]-c[0])/2+.5,(p[1]-c[1])/2+.5) for p in ps],(0,0,1))
        for k in range(n):a,b=2*pi*k/n,2*pi*(k+1)/n;v=lambda t,r:(c[0]+cos(t)*r,c[1]+sin(t)*r,.17);Q.quad(v(a,.92),v(a,1.08),v(b,1.08),v(b,.92),MET,(110,56,50),None,(0,0,1))
        if not M.lod:frame(Q,w/2-.38,w/2+.38,1.2,2.3,.18,(40,50,66),(),(),.07);[lbox(Q,k*.35,k*.35+.03,0,fh,.12,.145,MET,(150,78,68),'f') for k in range(10)]
    def top(Q):
        hole(Q,w,fh,.15,w-.15,1.0,2.0,PLAS,S,.2);glass(Q,.15,w-.15,1.0,2.0,-.2,20,3,1)
    a0,a1,a2,a3=M.mod('kg',gr),M.mod('km',mid),M.mod('kr',rnd_),M.mod('kt',top)
    for i,a,b,l,an in edges(P):
        row(M,a,b,z,w,lambda i,n:a0)
        for f in range(3):row(M,a,b,z+g+f*fh,w,lambda i,n:a1)
        row(M,a,b,z+g+3*fh,w,lambda i,n:a2);row(M,a,b,z+g+4*fh,w,lambda i,n:a3);plain(M,a,b,z+g+5*fh,1.0,PLAS,S)
        if not M.lod:
            for k in range(int(l/3.5)):p=at(a,b,k*3.5+.15,.3);f=(k*2+i)%3;box(M,p[0],z+g+f*fh+1.0,p[1],.85,.6,.4,an,ALU,(236,236,230),True)
    mould(M,P,[(0,H-.05),(.22,H),(.22,H+.2),(-.3,H+.2)],PLAS,R);cap(M,offset(P,-.25),H+.1,ROOF,(160,150,140));M.sol+=[P]
# ------------------------------------------------ schools 62 and 214 (houses only)
def school(M,W,p,front,fl,roof,rows,arch):
    P=orient(W(p));f0,f1=W(front);S=(240,226,196);D=(222,206,174);fh=3.55;z=.9;H=z+fl*fh;w=3.3;ring(M,P,-3.5,z,ASH,(206,190,160))
    def b(low):
        def f(Q):
            hole(Q,w,fh,.65,w-.65,.85,2.95,PLAS,S,.24);glass(Q,.65,w-.65,.85,2.95,-.24,22,1,1);lbox(Q,.45,w-.45,.68,.85,0,.2,PLAS,D)
            if not M.lod:
                frame(Q,.65,w-.65,.85,2.95,-.18,(246,246,244),(.33,.66),(.68,),.07);[lbox(Q,x,x+.16,.85,3.0,0,.07,PLAS,D,'fl') for x in(.49,w-.65)];lbox(Q,.45,w-.45,2.97,3.12,0,.1,PLAS,D)
                if low:[lbox(Q,.75+k*.25,.78+k*.25,.9,2.9,.0,.03,MET,(70,70,72),'f') for k in range(8)]
        return f
    lo,up=M.mod('sl',b(1)),M.mod('su',b(0))
    for i,a,b_,l,an in edges(P):
        if l<7:plain(M,a,b_,z,H-z,PLAS,S);continue
        for f in range(fl):row(M,a,b_,z+f*fh,w,lambda i,n:lo if f==0 else up)
        fr=min(L_(a,f0)+L_(b_,f1),L_(a,f1)+L_(b_,f0))<.3
        if not fr:continue
        m=l/2;pw=12;s0,s1=m-pw/2,m+pw/2;d=4.2;slab(M,a,b_,s0,s1,-1.5,z,0,d,ASH,(214,198,166));flight(M,a,b_,s0+.6,s1-.6,d,d+2.0,-.2,z,(206,192,164),False);v=lambda s,o,y:(lambda q:(q[0],y,q[1]))(at(a,b_,s,o))
        for k in range(5 if not arch else 2):s=s0+.5+(pw-1)*k/((5 if not arch else 2)-1);slab(M,a,b_,s-.4,s+.4,z,z+3.4,d-.9,d-.1,ASH,D);slab(M,a,b_,s-.52,s+.52,z,z+.35,d-1.0,d,ASH,D);slab(M,a,b_,s-.52,s+.52,z+3.15,z+3.4,d-1.0,d,ASH,D)
        slab(M,a,b_,s0-.2,s1+.2,z+3.4,z+4.4,0,d+.1,ASH,(230,212,178))
        if arch:
            N=10
            for k in range(N):
                g,h=k/N,(k+1)/N;y=lambda t:z+4.4+sin(pi*t)*.9;M.quad(v(s0+pw*g,d+.1,z+4.4),v(s0+pw*h,d+.1,z+4.4),v(s0+pw*h,d+.1,y(h)),v(s0+pw*g,d+.1,y(g)),ASH,(230,212,178));M.quad(v(s0+pw*g,d+.1,y(g)),v(s0+pw*h,d+.1,y(h)),v(s0+pw*h,0,y(h)),v(s0+pw*g,0,y(g)),MET,roof)
        word(M,'62 SAYLI MƏKTƏB-LİSEY' if arch else '214 SAYLI TAM ORTA MƏKTƏB',a,b_,z+3.68,.45,30,(96,78,54),d+.13,.5,.05);slab(M,a,b_,m-1.3,m+1.3,z,z+2.7,.0,.06,MET,(70,50,40));slab(M,a,b_,m-1.1,m+1.1,z+.1,z+2.5,.06,.08,MET,(40,46,50))
        for k,c in enumerate([(0,160,200),(226,40,60),(70,160,60)]):slab(M,a,b_,m+pw/2+1.2,m+pw/2+2.7,z+6.8-k*.45,z+7.2-k*.45,.1,.14,MET,c)
        for s in(l*.12,l*.3,l*.7,l*.88):slab(M,a,b_,s-.06,s+.06,.2,H,0,.12,MET,(226,220,204))
    mould(M,P,[(0,H-.35),(.16,H-.25),(.16,H-.1),(.6,H),(.6,H+.14),(-3.6,H+1.9)],MET,roof);cap(M,offset(P,-3.5),H+1.85,MET,roof);M.sol+=[P]
S62=[(7484.0,-2832.4),(7500.3,-2803.6),(7549.8,-2831.4),(7533.4,-2860.2),(7522.7,-2854.2),(7530.4,-2840.5),(7500.2,-2823.5),(7492.5,-2837.2)]
S214=[(7585.8,-2893.9),(7607.7,-2854.5),(7617.5,-2859.9),(7616.1,-2862.3),(7632.4,-2871.3),(7633.9,-2868.6),(7683.4,-2896.0),(7675.2,-2910.6),(7625.7,-2883.2),(7627.2,-2880.5),(7611.7,-2871.9),(7601.4,-2890.4),(7667.5,-2927.0),(7662.3,-2936.2)]
sc62=lambda M,W:school(M,W,S62,[(7500.3,-2803.6),(7549.8,-2831.4)],4,(214,222,228),1,True)
sc214=lambda M,W:school(M,W,S214,[(7585.8,-2893.9),(7662.3,-2936.2)],4,(170,176,180),1,False)
# ------------------------------------------------ up the hill: the mosque, Start, the towers with the superstore, Xaçapuri Love
def lathe(M,cx,cz,prof,n,lay,c,pick=None,ph=0):
    """prof: (radius, height) from the bottom up"""
    for j,((r0,y0),(r1,y1)) in enumerate(zip(prof,prof[1:])):
        for k in range(n):
            a,b=2*pi*k/n+ph,2*pi*(k+1)/n+ph;q=pick(k,j) if pick else c;v=lambda t,r,y:(cx+cos(t)*r,y,cz+sin(t)*r)
            if r1<.01:M.poly([v(b,r0,y0),v(a,r0,y0),v(a,r1,y1)],lay,q)
            else:M.quad(v(b,r0,y0),v(a,r0,y0),v(a,r1,y1),v(b,r1,y1),lay,q)
def ogive(M,a,b,s0,s1,y0,y1,o,lay,c):
    """a flat pointed arch on the wall a-b"""
    m=(s0+s1)/2;r=(s1-s0)/2;h=y1-y0;up=min(r*1.25,h*.6);L=[(s0,y0),(s1,y0),(s1,y1-up)]+[(m+r*(1-t)**.62,y1-up+up*t) for t in((.25,.5,.75) if not M.lod else (.5,))]+[(m,y1)]+[(m-r*(1-t)**.62,y1-up+up*t) for t in((.75,.5,.25) if not M.lod else (.5,))]+[(s0,y1-up)]
    M.poly([(lambda p:(p[0],y,p[1]))(at(a,b,s,o)) for s,y in L],lay,c)
def mescid(M,W):
    S=(236,206,150);D=(212,180,124);DK=(60,62,62);TQ=(24,120,136);BL=(44,86,150);GD=(214,170,96);LT=(196,226,220)
    P=orient(W([(8521.8,-3262.8),(8524.1,-3250.1),(8517.9,-3249.2),(8522.9,-3229.2),(8525.7,-3229.2),(8539.8,-3192.0),(8577.7,-3202.6),(8564.3,-3226.7),(8574.1,-3233.8),(8572.8,-3236.0),(8573.4,-3240.4),(8572.2,-3242.2),(8540.4,-3263.6)]))
    F0,F1=W([(8539.8,-3192.0),(8577.7,-3202.6)]);H=5.5;ring(M,P,-4.5,.35,GRAN,(150,138,120))
    # the row of shops along the street, a stone order between the windows
    def shop(k):
        def f(Q):
            w=5.6;hole(Q,w,H-.35,.75,w-.75,.0,3.5,ASH,S,.35);glass(Q,.75,w-.75,.0,3.5,-.35,24 if k else 23,3,2)
            if k==2:Q.quad((.75,0,-.3),(w-.75,0,-.3),(w-.75,3.5,-.3),(.75,3.5,-.3),MET,(74,78,80));[lbox(Q,.75,w-.75,.2+i*.3,.24+i*.3,-.3,-.27,MET,(50,54,56),'f') for i in range(0 if M.lod else 11)]
            lbox(Q,0,.55,0,4.5,0,.32,ASH,S);lbox(Q,w-.55,w,0,4.5,0,.32,ASH,S);lbox(Q,-.02,.62,3.6,3.95,0,.45,ASH,D);lbox(Q,w-.62,w+.02,3.6,3.95,0,.45,ASH,D)
            lbox(Q,.75,w-.75,3.55,4.3,0,.16,MET,(36,44,42) if k!=1 else (22,70,58))
        return M.mod(('msh',k),f)
    def side(Q):
        w=4.6;hole(Q,w,H-.35,1.3,w-1.3,1.0,3.4,ASH,S,.25,0,M.lod);glass(Q,1.3,w-1.3,1.0,3.4,-.25,22);lbox(Q,0,.3,0,H-.35,0,.14,ASH,D,'fl')
    for i,a,b,l,an in edges(P):
        fr=min(L_(a,F0)+L_(b,F1),L_(a,F1)+L_(b,F0))<.3
        if fr:
            n=row(M,a,b,.35,5.6,lambda i,n:shop(1 if i==n//2 else 2 if i%3==0 else 0));w=l/n;word(M,'HİRA',a,b,4.02,.42,30,(120,220,170),.2,(n//2+.5)/n,.04)
            slab(M,a,b,-.3,l+.3,H-.3,H,0,.55,ASH,D);slab(M,a,b,-.4,l+.4,H,H+.18,-.4,.75,ASH,S)
        elif l>8:row(M,a,b,.35,4.6,lambda i,n:M.mod('mss',side))
        else:plain(M,a,b,.35,H-.35,ASH,S)
    mould(M,P,[(0,H-.1),(.2,H),(.2,H+.75),(-.3,H+.75),(-.3,H)],ASH,S);cap(M,offset(P,-.25),H+.02,GRC,(196,188,172))
    # the house of prayer
    A=.06;c=W([(8539.6,-3237)])[0];ca,sa=cos(A),sin(A);loc=lambda u,v:(c[0]+u*ca+v*sa,c[1]-u*sa+v*ca);B=rect(c[0],c[1],25,25,A);Z=11.2;ring(M,B,H,Z,ASH,S)
    for i,a,b,l,an in edges(B):
        slab(M,a,b,-.1,l+.1,Z-1.0,Z-.75,0,.22,ASH,D);slab(M,a,b,-.4,l+.4,Z-.2,Z+.15,-.3,.55,ASH,D)
        for k in range(3):
            m=l/2+(k-1)*4.6;slab(M,a,b,m-1.75,m+1.75,H+.7,Z-1.2,0,.16,ASH,D);slab(M,a,b,m-1.5,m+1.5,H+.95,Z-1.4,.16,.2,PLAS,BL);ogive(M,a,b,m-1.15,m+1.15,H+1.0,Z-1.65,.22,PLAS,TQ)
            if not M.lod:
                ogive(M,a,b,m-.72,m+.72,H+1.05,Z-2.2,.24,PLAS,LT);ogive(M,a,b,m-.5,m+.5,H+1.1,Z-2.6,.26,20,(120,150,170))
                for q in range(6):x=m-1.38+q*.55;slab(M,a,b,x,x+.2,Z-1.62,Z-1.46,.2,.23,PLAS,GD)
        for s in(.9,5.2,l-5.2,l-.9):slab(M,a,b,s-.35,s+.35,H,Z-.75,0,.28,ASH,S)
        # stepped crown over the middle with an oval of blue
        slab(M,a,b,l/2-4.6,l/2+4.6,Z+.15,Z+1.5,-1.2,.2,ASH,S);slab(M,a,b,l/2-4.9,l/2+4.9,Z+1.5,Z+1.75,-1.4,.4,ASH,D);n=8 if M.lod else 16;q0=[(lambda p,y:(p[0],y,p[1]))(at(a,b,l/2+cos(2*pi*k/n)*1.5,.24),Z+.85+sin(2*pi*k/n)*.42) for k in range(n)];M.poly(q0,PLAS,BL)
    cap(M,B,Z+.05,GRC,(200,186,158));N=16 if M.lod else 48;ph=A
    lathe(M,*c,[(10.6,Z),(10.6,Z+.5),(10.2,Z+.6),(10.2,Z+2.6),(10.7,Z+2.8),(10.7,Z+3.1),(10.0,Z+3.2)],8 if M.lod else 32,ASH,S)
    if not M.lod:
        for k in range(24):
            t=2*pi*k/24;p=(c[0]+cos(t)*10.22,c[1]+sin(t)*10.22);an=atan2(cos(t),sin(t));m=M.mod('drw',lambda Q:(Q.poly([(-.55,0,.03),(.55,0,.03),(.55,1.1,.03),(0,1.6,.03),(-.55,1.1,.03)],20,W3),lbox(Q,-.75,-.58,-.1,1.7,0,.12,ASH,D,'fl')));M.put(m,p[0],Z+.75,p[1],an)
    R=9.9;y0=Z+3.15;hh=9.0;prof=[(R*cos(t)**.92 if t<1.45 else .5,y0+hh*sin(t)) for t in [k*1.5/(6 if M.lod else 14) for k in range((6 if M.lod else 14)+1)]];J=len(prof)-1
    def skin(k,j):
        u=k%(N//8)/(N//8);f=j/J
        if f<.08 or .5<f<.56:return GD if k%2 else TQ
        if .12<=f<.5 and .16<=u<.84:return LT if .24<f<.36 and .3<u<.7 else (32,134,148) if j%2 else TQ
        if f>.86:return (150,170,164)
        return (222,180,106) if j%2 else (214,172,98)
    lathe(M,*c,prof,N,PLAS,S,skin,ph);t=prof[-1];lathe(M,*c,[(t[0],t[1]),(1.0,t[1]+.1),(.35,t[1]+.9),(.12,t[1]+1.6),(.42,t[1]+1.95),(.1,t[1]+2.3),(.28,t[1]+2.7),(.05,t[1]+3.0),(.0,t[1]+4.2)],6 if M.lod else 10,MET,(206,190,140))
    # two tall minarets on the street side
    for u in(-9.2,9.2):
        x,z=loc(u,11.6);n=8;e=pi/8;lathe(M,x,z,[(2.35,H-.2),(2.35,H+1.1),(2.05,H+1.3),(2.05,15.2),(2.3,15.5),(2.8,16.2),(3.0,16.4),(3.0,17.4),(2.86,17.4),(2.86,16.5),(1.6,16.5)],n,ASH,S,None,e)
        for k in range(8):
            t=2*pi*k/8;q=2.05*cos(pi/8);p=(x+cos(t)*q,z+sin(t)*q);w=2.05*sin(pi/8);a=(p[0]+sin(t)*w,p[1]-cos(t)*w);b=(p[0]-sin(t)*w,p[1]+cos(t)*w);a,b=(a,b) if (-(b[1]-a[1])*cos(t)+(b[0]-a[0])*sin(t))>0 else (b,a);l=L_(a,b);ogive(M,a,b,.2,l-.2,10.2,14.6,.04,PLAS,D)
            if not M.lod:ogive(M,a,b,.36,l-.36,10.4,14.2,.07,PLAS,BL if k%2 else TQ);ogive(M,a,b,.55,l-.55,10.5,13.4,.09,PLAS,S);slab(M,a,b,.1,l-.1,14.75,15.0,0,.06,PLAS,TQ)
        n=8 if M.lod else 16;lathe(M,x,z,[(1.6,16.5),(1.5,26.4),(1.66,26.5),(1.66,27.0),(1.52,27.1),(1.52,27.7),(1.75,28.0),(2.15,28.7),(2.35,28.9),(2.35,29.9),(2.24,29.9),(2.24,29.0),(1.0,29.0)],n,ASH,S,lambda k,j:TQ if j==4 else D if j in(2,7) else S)
        lathe(M,x,z,[(.95,29),(.95,32.2),(1.25,32.4),(1.25,32.7),(1.05,32.8)],8,ASH,S,lambda k,j:(90,84,70) if j==0 and k%2 else S);lathe(M,x,z,[(1.05,32.8),(1.2,33.3),(1.0,34.1),(.55,34.8),(.12,35.3),(.26,35.7),(.05,36.1),(0,37.0)],8 if M.lod else 12,PLAS,(196,150,78))
    M.sol+=[P]
def start(M,W):
    C=(228,214,186);GY=(166,170,170);P=orient(W([(8502.0,-3213.4),(8522.4,-3220.4),(8532.1,-3189.6),(8511.9,-3183.0)]));Q0=orient(W([(8483.6,-3207.2),(8502.0,-3213.4),(8511.9,-3183.0),(8491.4,-3176.4)]));f0,f1,g0=W([(8511.9,-3183.0),(8532.1,-3189.6),(8491.4,-3176.4)]);H=21;h=11.6
    ring(M,P,-4.5,0,GRAN,(120,116,108));ring(M,Q0,-4.5,0,GRAN,(120,116,108))
    for i,a,b,l,an in edges(P):
        fr=min(L_(a,f0)+L_(b,f1),L_(a,f1)+L_(b,f0))<.3;plain(M,a,b,0,H,PLAS,C)
        if fr:
            # grey sheets, two long ribbons, the name above
            for k in range(6):
                for j in range(4):
                    s0=.6+k*2.6;y=6.4+j*2.05;slab(M,a,b,s0+.03,s0+2.57,y+.03,y+2.02,0,.35,ALU,(176,180,180) if (k+j)%4 else (156,160,160))
            wall_glass(M,at(a,b,.6,.08),at(a,b,16.2,.08),4.5,1.7,1.5,1.7,24);wall_glass(M,at(a,b,.6,.08),at(a,b,16.2,.08),.2,3.4,2,1.7,23);slab(M,a,b,.4,16.4,3.7,4.4,0,.5,ALU,(190,192,190))
            word(M,'START',a,b,17.3,2.0,30,(206,30,70),.25,.42,.2);word(M,'İDMAN VƏ ƏYLƏNCƏ KOMPLEKSİ',a,b,15.7,.78,30,(30,50,130),.25,.5,.12)
        elif not M.lod:
            for s in(l*.3,l*.7):slab(M,a,b,s-.7,s+.7,9,9.8,0,.06,MET,(70,70,66))
    mould(M,P,[(0,H-.3),(.25,H-.2),(.25,H+.35),(-.35,H+.35),(-.35,H)],CONC,(210,200,176));cap(M,offset(P,-.3),H+.02,ROOF,(226,216,190))
    for i,a,b,l,an in edges(Q0):
        fr=min(L_(a,f0)+L_(b,g0),L_(a,g0)+L_(b,f0))<.3
        if not fr:plain(M,a,b,0,h,PLAS,(222,214,198));continue
        plain(M,a,b,0,h,ALU,(206,208,204))
        for y in(.3,4.4,7.9):wall_glass(M,at(a,b,.6,.06),at(a,b,l-.6,.06),y,2.6,1.6,2.6,24)
        for k in range(8):s=.4+k*(l-.8)/7;slab(M,a,b,s-.09,s+.09,0,h,0,.25,ALU,(226,226,222))
        # the red and black trestle in the corner
        t=l-.2 if L_(b,f0)<L_(a,f0) else .2;sg=-1 if t>1 else 1
        for o in(1.2,3.0):
            for u in(0,3.4):p=at(a,b,t+sg*u,o);box(M,p[0],-1,p[1],.24,h+3.6,.24,an,MET,(120,28,26) if u else (40,34,34))
        for k in range(6):
            y=1+k*2.2;p=at(a,b,t+sg*1.7,3.0);box(M,p[0],y,p[1],3.4,.14,.14,an,MET,(120,28,26));e0,e1=at(a,b,t,3.0),at(a,b,t+sg*3.4,3.0);(e0,e1)=(e1,e0) if k%2 else (e0,e1);M.quad((e0[0],y,e0[1]),(e1[0],y+2.2,e1[1]),(e1[0],y+2.38,e1[1]),(e0[0],y+.18,e0[1]),MET,(60,34,32));M.quad((e1[0],y+2.2,e1[1]),(e0[0],y,e0[1]),(e0[0],y+.18,e0[1]),(e1[0],y+2.38,e1[1]),MET,(60,34,32))
    mould(M,Q0,[(0,h-.1),(.2,h),(.2,h+.4),(-.3,h+.4),(-.3,h)],ALU,(200,200,196));cap(M,offset(Q0,-.25),h+.02,ROOF,(224,222,214))
    for s,d in((.75,3.5),(.8,2.6),(.7,4.4)):p=(P[0][0]*(1-s)+P[2][0]*s+d,P[0][1]*(1-s)+P[2][1]*s);box(M,p[0],H,p[1],.12,5.2,.12,0,MET,(90,92,94));box(M,p[0],H+3,p[1],.4,1.7,.2,.4,ALU,(226,226,222))
    M.sol+=[P,Q0]
def tower(M,W,p,fl,podium=None,al=None,seed=5):
    """sand-coloured flats with brick-red stripes, a band of shops in the foot"""
    P=orient(W(p));r=random.Random(seed);S=(232,206,152);RD=(158,62,46);D=(212,186,136);g=5.2;fh=3.0;w=3.3;H=g+fl*fh;ring(M,P,-4.5,0,GRAN,(130,122,110))
    def win(k):
        c=RD if k in(3,5) else S;ww=1.15 if k in(3,5) else 1.6
        def f(Q):
            if M.lod or k>3:Q.quad((0,0,0),(w,0,0),(w,fh,0),(0,fh,0),PLAS,c);glass(Q,(w-ww)/2,(w+ww)/2,.85,2.4,.03,22,2,1);return
            s0,s1=(w-ww)/2,(w+ww)/2;hole(Q,w,fh,s0,s1,.85,2.4,PLAS,c,.2);glass(Q,s0,s1,.85,2.4,-.2,22,2,1)
            if not M.lod:
                frame(Q,s0,s1,.85,2.4,-.15,(240,240,236),(.5,),(),.06);lbox(Q,s0-.1,s1+.1,.76,.85,0,.1,PLAS,D)
                if k==1:lbox(Q,s1+.06,min(w-.05,s1+.72),1.0,1.5,.05,.36,ALU,(232,232,228))
                if k==3:lbox(Q,0,w,-.05,.05,0,.05,PLAS,(236,216,176),'f')
        return M.mod(('tw',k),f)
    def bal(k):
        def f(Q):
            o=1.2;s0,s1=.12,w-.12
            if M.lod or k>3:
                k_=k%4;Q.quad((0,0,0),(w,0,0),(w,fh,0),(0,fh,0),PLAS,S);lbox(Q,s0,s1,-.15,1.0,0,o,PLAS,S if k_ else D,'flt')
                if k_==2:glass(Q,s0,s1,1.0,2.6,o-.05,21,3,1);lbox(Q,s0,s1,2.55,2.7,0,o,MET,(236,234,228),'fb')
                else:glass(Q,.5,w-.5,.9,2.4,.03,22,2,1)
                return
            hole(Q,w,fh,.5,w-.5,.1,2.4,PLAS,S,.2);glass(Q,.5,w-.5,.1,2.4,-.2,22,2,1);lbox(Q,s0,s1,-.15,1.0,0,o,PLAS,S if k else D,'fltb')
            if k==2:
                glass(Q,s0+.05,s1-.05,1.0,2.55,o-.03,21,3,1);lbox(Q,s0,s1,2.55,2.7,0,o+.05,MET,(236,234,228),'fltb')
                if not M.lod:frame(Q,s0+.05,s1-.05,1.0,2.55,o,(238,238,234),(.33,.66),(),.06)
        return M.mod(('tb',k),f)
    def foot(k):
        def f(Q):hole(Q,w,g,.3,w-.3,.3,3.5,PLAS,(206,200,190),.3);glass(Q,.3,w-.3,.3,3.5,-.3,23 if k else 24,2,1)
        return M.mod(('tf',k),f)
    for i,a,b,l,an in edges(P):
        n=max(1,round(l/w));pl_=['r' if k%6==0 or (k==n-1 and n>4) else 'b' if k%3==1 else 'w' for k in range(n)]
        if n<3:pl_=['w']*n
        yd=4 if podium and not any(L_(a,u)+L_(b,v)<.3 or L_(a,v)+L_(b,u)<.3 for u,v in zip(W(podium),W(podium)[1:])) else 0
        row(M,a,b,0,w,lambda k,n:foot((k+i)%3))
        for f in range(fl):row(M,a,b,g+f*fh,w,lambda k,n:win(5 if yd else 3) if pl_[k]=='r' else bal(r.choice([0,1,1,2,2])+yd) if pl_[k]=='b' and f>0 else win(4 if yd else r.choice([0,0,1])))
    mould(M,P,[(0,H-.1),(.45,H),(.45,H+.5),(-.35,H+.5),(-.35,H)],PLAS,D);cap(M,offset(P,-.3),H+.02,CLAY,(206,96,66))
    cx,cz=sum(q[0] for q in P)/len(P),sum(q[1] for q in P)/len(P)
    if podium:
        # the white wave with its long blue glass, two floors high
        q=W(podium);o0=3.2;WH=(236,234,226);h0,h1=4.0,8.6
        for a,b in zip(q,q[1:]):
            l=L_(a,b);s=1 if (lambda p:(p[0]-cx)**2+(p[1]-cz)**2)(at(a,b,l/2,4))>(lambda p:(p[0]-cx)**2+(p[1]-cz)**2)(at(a,b,l/2,-4)) else -1
            if s<0:a,b=b,a
            A,B_=at(a,b,-(o0 if l<60 else 0),o0),at(a,b,l+(0 if l<60 else o0),o0);ll=L_(A,B_);wall_glass(M,A,B_,0,3.4,2.2,3.4,23);slab(M,A,B_,0,ll,3.3,h0,-.2,.55,ALU,WH);wall_glass(M,A,B_,h0,h1-h0,1.9,2.3,20);slab(M,A,B_,-.4,ll+.4,h1,h1+1.0,-3.4,.8,ALU,WH);slab(M,A,B_,0,ll,-4,.02,-.1,.1,GRAN,(120,118,112))
            for k in range(int(ll/6.6)+1):s=min(ll-.2,k*6.6+.1);slab(M,A,B_,s-.16,s+.16,0,h0,0,.3,ALU,(150,152,152))
            if l<60:
                m=ll*.46;slab(M,A,B_,m-4.6,m+4.6,2.9,6.9,.3,1.5,ALU,(74,78,82));slab(M,A,B_,m-4.1,m+4.1,3.4,6.5,1.5,1.56,MET,(244,246,244));word(M,'ARAZ',A,B_,4.9,1.25,30,(60,170,60),1.58,m/ll,.08);word(M,'SUPERSTORE',A,B_,3.95,.6,30,(236,110,36),1.58,m/ll,.06);slab(M,A,B_,m-3.7,m+3.7,3.6,3.72,1.56,1.6,MET,(236,110,36))
            else:
                for t,x,c,qc in((.12,'MEYVƏ BAZAR',(250,250,244),(210,40,40)),(.24,'APTEK',(28,140,80),(255,255,255)),(.38,'NİŞANTAŞI',(40,34,30),(240,214,150)),(.54,'AZZA',(150,30,34),(255,255,255)),(.7,'AVTO MEGA',(30,50,110),(255,255,255)),(.86,'KAFE',(60,120,50),(255,255,255))):board(M,A,B_,ll*t-4,ll*t+4,3.0,4.1,c,x,qc,.62,.55)
    if al:
        a,b=W(al);l=L_(a,b);s=(lambda p:(p[0]-cx)**2+(p[1]-cz)**2)(at(a,b,l/2,4))>(lambda p:(p[0]-cx)**2+(p[1]-cz)**2)(at(a,b,l/2,-4));a,b=(a,b) if s else (b,a);PK=(226,20,70);slab(M,a,b,.2,l-.2,3.5,4.6,0,.5,PLAS,(232,222,200))
        for k in range(int(l/3.3)+1):x=min(l-.5,k*3.3);slab(M,a,b,x,x+.45,0,3.5,0,.18,MET,PK)
        for x in(l*.2,l*.75):slab(M,a,b,x-.9,x+.9,4.0,5.6,.3,.65,MET,PK);word(M,'AL',a,b,4.45,.75,30,(255,255,255),.66,x/l,.04)
    for k in range(2):box(M,cx+k*6-3,H,cz,4,2.6,4,.5,PLAS,D)
    M.sol+=[P]
E25=[(8376.7,-3254.7),(8436.2,-3147.5),(8483.0,-3173.4),(8473.8,-3189.9),(8444.7,-3173.9),(8402.4,-3250.0),(8436.5,-3268.8),(8453.4,-3238.4),(8469.7,-3247.4),(8444.7,-3292.3)]
ev25=lambda M,W:tower(M,W,E25,14,[(8376.7,-3254.7),(8436.2,-3147.5),(8483.0,-3173.4)])
evA=lambda M,W:tower(M,W,[(8392.6,-3286.3),(8383.5,-3302.0),(8371.0,-3294.8),(8365.9,-3303.5),(8347.6,-3292.9),(8361.9,-3268.5)],12,None,[(8392.6,-3286.3),(8361.9,-3268.5)],7)
evB=lambda M,W:tower(M,W,[(8406.5,-3292.6),(8437.0,-3310.0),(8421.7,-3336.6),(8403.4,-3326.1),(8409.2,-3316.0),(8397.1,-3309.0)],12,None,None,9)
def xaca(M,W):
    """a low house of brown stone on the corner, its tall end towards the crossing"""
    T=(206,172,136);D=(176,142,108);c=(7379.9,-2544.4);e=(.8715,-.4904);n=(.4904,.8715);p=lambda s,o:(c[0]+e[0]*s+n[0]*o,c[1]+e[1]*s+n[1]*o)
    A=orient(W([p(-7.5,-3.6),p(2.4,-3.6),p(2.4,3.6),p(-7.5,3.6)]));B=orient(W([p(2.4,-4.2),p(7.6,-4.2),p(7.6,4.2),p(2.4,4.2)]));h=3.9;H=5.3
    for P,z in((A,h),(B,H)):
        ring(M,P,-3,.45,TRAV,D);ring(M,P,.45,z-.75,TRAV,T);ring(M,P,z-.75,z,ASH,(186,158,128));mould(M,P,[(0,z-.8),(.1,z-.75),(.1,z-.66),(0,z-.62)],ASH,D);mould(M,P,[(0,z-.05),(.18,z),(.18,z+.16),(-.3,z+.16),(-.3,z-.1)],ASH,D);cap(M,offset(P,-.25),z-.05,ROOF,(150,140,124))
    f0,f1=W([p(-7.5,3.6),p(2.4,3.6)])
    for s in(1.4,4.4,7.4):
        slab(M,f0,f1,s-.9,s+.9,1.1,2.7,0,.05,MET,(70,52,40));wall_glass(M,at(f0,f1,s-.78,.07),at(f0,f1,s+.78,.07),1.2,1.4,.78,1.4,24);q=lambda u,o,y:(lambda k:(k[0],y,k[1]))(at(f0,f1,u,o));v=[q(s-1,1.0,2.35),q(s+1,1.0,2.35),q(s+1,.03,3.0),q(s-1,.03,3.0)];M.quad(*v,PLAS,(176,40,34));M.quad(v[1],v[0],v[3],v[2],PLAS,(150,32,28))
    b0,b1,b2=W([p(2.4,4.2),p(7.6,4.2),p(7.6,-4.2)])
    for a,b in((b0,b1),(b1,b2)):
        l=L_(a,b);m=l*.45;word(M,'XAÇAPURİ',a,b,4.0,.5,30,(246,244,238),.04,.5,.07);word(M,'LOVE',a,b,3.4,.42,30,(246,244,238),.04,.5,.07)
        for s in(l*.22,l*.78):slab(M,a,b,s-.09,s+.09,2.3,2.7,0,.2,MET,(60,50,44))
    slab(M,b1,b2,5.6,7.0,.1,2.5,0,.08,MET,(66,48,38));M.sol+=[A,B]
HS={'rr191':([(7794.6,-2779.6),(7800.3,-2768.9),(7841.4,-2790.7),(7833.6,-2801.5)],17519,3,(226,204,184)),'rr175':([(7741.7,-2753.2),(7748.4,-2741.5),(7787.8,-2763.7),(7781.2,-2775.5)],16239,5,(222,206,176)),
 'rr167':([(7679.7,-2718.8),(7686,-2707.2),(7740,-2736.7),(7733.6,-2748.3)],16138,7,(232,220,194)),'rr132':([(7634,-2727.1),(7655.2,-2686.8),(7669.3,-2694.2),(7648.1,-2734.5)],16210,11,(234,222,192)),
 'rr155':([(7593.6,-2669.4),(7599.6,-2658.7),(7638.8,-2680.3),(7632.8,-2691.1)],16225,13,(224,204,180)),'rr139':([(7483.9, -2607.9), (7491.1, -2594.8), (7539.0, -2621.2), (7531.8, -2634.3)],16169,17,(230,214,186))}
SPEC={'orbita':(orbita,7826,-3040,[]),'lcw':(lcw,7884,-2896,[17859]),'mcdhouse':(mcd,7948,-2837,[16283]),'newyorker':(nyk,7933,-2862,[17857]),'neftc':(ntm,7882,-2725,[16998]),'kfcrow':(kfc,7880,-2966,[]),'miamoda':(mia,7916,-2904,[17858]),'kontakt':(kont,7789,-2971,[]),'rahat':(rahat,7900,-2692,[15870]),'pav5':(pav,7937,-2684,[16964]),'row5':(two,7926,-2725,[]),'sc62':(sc62,7517,-2832,[16127]),'sc214':(sc214,7634,-2894,[17556]),'khaz':(khaz,7390,-2586,[17905]),'khaz2':(khaz2,7404,-2611,[17904]),
 'mescid':(mescid,8546,-3230,[15855]),'start':(start,8508,-3198,[]),'ev25':(ev25,8430,-3220,[16995]),'evA':(evA,8370,-3288,[16835]),'evB':(evB,8416,-3314,[16833]),'xaca':(xaca,7384,-2546,[])}
def make(n,lod):
    if n in SPEC:
        f,x,z,_=SPEC[n];M=Model(n,x,z,lod);f(M,lambda p:[(a-x,b-z) for a,b in p]);return M
    p,i,s,c=HS[n];x=round(sum(q[0] for q in p)/4);z=round(sum(q[1] for q in p)/4);M=Model(n,x,z,lod);house(M,lambda p:[(a-x,b-z) for a,b in p],p,s,c);return M
NAMES=list(SPEC)+list(HS)
