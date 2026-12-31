"""Port Baku (mall, residences, two towers), the Crescent quarter (mall, Crescent Place, Crescent City, hotel) and the old
house of yellow stone on Keykab Səfərəliyeva street. After street panoramas of 2016-2026, satellite pictures and published heights."""
import random
from mb import *
from nb import slab,at,wall_glass,flight
CRM=(238,228,206);CR2=(222,208,180);DGL=(120,130,140);WHT=(244,244,242)
def loc(P,cx,cz,a):
    c,s=cos(a),sin(a);return orient([((x-cx)*c-(z-cz)*s,(x-cx)*s+(z-cz)*c) for x,z in P])
def rnd(P,r,k=5,e=6,bulge=0):
    """a polygon with round corners, its sides swelling outwards"""
    n=len(P);O=[]
    r=r if isinstance(r,(list,tuple)) else [r]*n
    for i in range(n):
        a,b,c=P[i-1],P[i],P[(i+1)%n];la=hypot(a[0]-b[0],a[1]-b[1]);lc=hypot(c[0]-b[0],c[1]-b[1]);R=min(r[i],la*.45,lc*.45);p=(b[0]+(a[0]-b[0])*R/la,b[1]+(a[1]-b[1])*R/la);q=(b[0]+(c[0]-b[0])*R/lc,b[1]+(c[1]-b[1])*R/lc)
        for j in range(k+1):t=j/k;O.append(((1-t)**2*p[0]+2*t*(1-t)*b[0]+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*b[1]+t*t*q[1]))
        R2=min(r[(i+1)%n],lc*.45);q2=(c[0]+(b[0]-c[0])*R2/lc,c[1]+(b[1]-c[1])*R2/lc);nx,nz=-(c[1]-b[1])/lc,(c[0]-b[0])/lc
        for j in range(1,e):t=j/e;w=bulge*sin(pi*t);O.append((q[0]+(q2[0]-q[0])*t+nx*w,q[1]+(q2[1]-q[1])*t+nz*w))
    return O
def capy(M,p,fy,lay,c,down=False):
    k=len(M.P);t=TILE[lay] if lay<16 else 1;q=[(a[0],fy(*a),a[1]) for a in p]
    cx=sum(a[0] for a in p)/len(p);cz=sum(a[1] for a in p)/len(p);e=.5;n=unit((-(fy(cx+e,cz)-fy(cx-e,cz)),1,-(fy(cx,cz+e)-fy(cx,cz-e))));n=(-n[0],-n[1],-n[2]) if down else n
    for a in q:M.P.append(a);M.N.append(n);M.U.append((a[0]/t,a[2]/t));M.L.append(lay);M.C.append(c)
    for a,b,d in ear(p):
        A,B_,C=p[a],p[b],p[d];up=(B_[1]-A[1])*(C[0]-A[0])-(B_[0]-A[0])*(C[1]-A[1])>0;M.I+=[k+a,k+b,k+d] if up!=down else [k+a,k+d,k+b]
def skin(M,plan,y0,top,m,pw,ph,lay,c,out=1,col=None):
    """a curved glass skin: plan(t) the outline at the share t of the height, top(x,z) the height of its upper edge"""
    R=[plan(j/m) for j in range(m+1)];n=len(R[0]);Yt=[top(*p) for p in R[-1]];Q=[[(R[j][i%n][0],y0+(Yt[i%n]-y0)*j/m,R[j][i%n][1]) for i in range(n+1)] for j in range(m+1)]
    S=[0]
    for i in range(n):a,b=R[m//3][i],R[m//3][(i+1)%n];S.append(S[-1]+hypot(a[0]-b[0],a[1]-b[1]))
    f=max(1,round(S[-1]/pw))/S[-1];k=len(M.P)
    for j in range(m+1):
        for i in range(n+1):
            a=sub(Q[j][(i+1)%n],Q[j][i-1 if i else n-1]);b=sub(Q[min(m,j+1)][i],Q[max(0,j-1)][i]);v=unit(cross(a,b));v=v if out>0 else (-v[0],-v[1],-v[2])
            M.P.append(Q[j][i]);M.N.append(v);M.U.append((S[i]*f,(Q[j][i][1]-y0)/ph));M.L.append(lay);M.C.append(col(Q[j][i]) if col else c)
    w=n+1
    for j in range(m):
        for i in range(n):a,b,d,g=k+j*w+i,k+j*w+i+1,k+(j+1)*w+i+1,k+(j+1)*w+i;M.I+=[a,b,d,a,d,g] if out>0 else [a,d,b,a,g,d]
    return Q
def rib(M,Q,i,w,o,lay=MET,c=(214,222,230)):
    """a thin upright line along the skin"""
    n=len(Q[0])-1
    for A,B_ in zip(Q,Q[1:]):
        r=[]
        for q in(A,B_):a,b=q[i%n],q[(i+1)%n];p=q[(i-1)%n];d=unit(sub(b,p));nx,nz=-d[2],d[0];r.append(((q[i%n][0]-d[0]*w+nx*o,q[i%n][1],q[i%n][2]-d[2]*w+nz*o),(q[i%n][0]+d[0]*w+nx*o,q[i%n][1],q[i%n][2]+d[2]*w+nz*o)))
        M.quad(r[0][0],r[0][1],r[1][1],r[1][0],lay,c)
def hoop(M,Q,j,h,o,lay=MET,c=(70,78,88)):
    q=Q[j];p=[(a[0],a[2]) for a in q[:-1]];R=offset(p,o)
    for i in range(len(p)):k=(i+1)%len(p);a,b=R[i],R[k];ya,yb=q[i][1],q[k][1];M.quad((a[0],ya,a[1]),(b[0],yb,b[1]),(b[0],yb+h,b[1]),(a[0],ya+h,a[1]),lay,c)
scale=lambda P,k,cx=0,cz=0,dx=0,dz=0:[(cx+(x-cx)*k+dx,cz+(z-cz)*k+dz) for x,z in P]
def palm(M,x,z,h,y=0):
    rcol(M,(x,z),y,y+h,.2,CONC,(134,112,84),6);n=6 if M.lod else 11
    for i in range(n):
        t=2*pi*i/n;c,s=cos(t),sin(t);a,b,d=(x,y+h,z),(x+c*1.5,y+h+.7,z+s*1.5),(x+c*2.9,y+h-.5,z+s*2.9);w=.34
        both(M,[a,(b[0]-s*w,b[1],b[2]+c*w),d,(b[0]+s*w,b[1],b[2]-c*w)],ROOF,(82,112,56))
def cypress(M,x,z,h,y=0):
    n=5 if M.lod else 7;K=[(0,.35),(.25,.8),(.6,.6),(1,.03)]
    for (a,ra),(b,rb) in zip(K,K[1:]):
        for i in range(n):t,u=2*pi*i/n,2*pi*(i+1)/n;M.quad((x+cos(u)*ra,y+a*h,z+sin(u)*ra),(x+cos(t)*ra,y+a*h,z+sin(t)*ra),(x+cos(t)*rb,y+b*h,z+sin(t)*rb),(x+cos(u)*rb,y+b*h,z+sin(u)*rb),ROOF,(56,80,50))
def planter(M,x0,x1,z0,z1,h=.55,fl=None,tr=1):
    B(M,x0,x1,-.6,h,z0,z1,GRAN,(150,148,144));M.quad((x0+.3,h+.02,z1-.3),(x1-.3,h+.02,z1-.3),(x1-.3,h+.02,z0+.3),(x0+.3,h+.02,z0+.3),ROOF,(92,112,66))
    r=random.Random(int(x0*7+z0*3));n=int((x1-x0)*(z1-z0)/(9 if M.lod else 4))
    for i in range(n):bush(M,r.uniform(x0+.8,x1-.8),r.uniform(z0+.7,z1-.7),r.uniform(.5,.8),r.uniform(.5,.8),h,fl if fl and i%2 else (84,108,60))
    if tr:tree(M,(x0+x1)/2,(z0+z1)/2,5.2,1.5,h)
# ================================================================ Port Baku mall and residences
RA=.2545;RX,RZ=851,1045
def rbay(M,kind,w,h):
    def f(Q):
        if kind=='b':   # long balcony: a thick cream slab, dark glass behind
            glass(Q,0,w,.55,h,-.35,24,3,1,(170,180,190));lbox(Q,0,w,-.12,.62,-.4,1.35,GRC,CRM,'fltb');Q.quad((0,.62,1.27),(w,.62,1.27),(w,1.5,1.27),(0,1.5,1.27),21,(150,160,160),[(0,.2),(.9,.2),(.9,.8),(0,.8)],(0,0,1));lbox(Q,0,w,1.48,1.54,1.24,1.32,MET,(90,86,80),'ft')
        elif kind=='s': # stone pier with a narrow window
            hole(Q,w,h,w*.34,w*.66,.7,h-.55,GRC,CR2,.3);glass(Q,w*.34,w*.66,.7,h-.55,-.3,22,1,1);lbox(Q,w*.28,w*.72,.5,.68,0,.45,GRC,CRM)
        else:           # flush bay window
            glass(Q,.3,w-.3,.5,h,.55,24,2,1,(190,200,210));lbox(Q,0,w,-.1,.5,-.3,.75,GRC,CRM,'fltb');Q.quad((.0,.5,0),(.3,.5,.55),(.3,h,.55),(0,h,0),GRC,CR2);Q.quad((w-.3,.5,.55),(w,.5,0),(w,h,0),(w-.3,h,.55),GRC,CR2)
    return M.mod(('rb',kind,w,h),f)
PAT='bsbbwsbwbbsb'
def rface(M,a,b,y0,n,fh,ph=0):
    l=hypot(b[0]-a[0],b[1]-a[1])
    if l<2:return
    if M.lod:
        wall_glass(M,a,b,y0,n*fh,3,fh,22,0,(190,184,172))
        for k in range(0,n,1):plain(M,at(a,b,0,.7),at(a,b,l,.7),y0+k*fh-.1,1.0,GRC,CRM)
        return
    w=6.2;q=max(1,round(l/w));an=atan2(-(b[1]-a[1]),b[0]-a[0])
    for i in range(q):
        k=PAT[(i+ph)%len(PAT)] if q>2 else 'b';m=rbay(M,k,w,fh);p=at(a,b,l*i/q)
        for f in range(n):M.put(m,p[0],y0+f*fh,p[1],an,l/q/w,1)
def pagoda(M,cx,cz,w,d,y,hh=3):
    """dark tiled caps, one above another, on the tops of the houses"""
    for k in range(hh):
        s=1-.27*k;W,D=w*s/2,d*s/2;yy=y+k*3.4;box(M,cx,yy,cz,W*2-2.2,2.2,D*2-2.2,0,24 if not M.lod else PLAS,(150,150,146) if not M.lod else (96,92,84));e=.9
        a=[(cx-W-e,yy+2.1,cz+D+e),(cx+W+e,yy+2.1,cz+D+e),(cx+W+e,yy+2.1,cz-D-e),(cx-W-e,yy+2.1,cz-D-e)];g=.62;b=[(cx-W*g,yy+3.5,cz+D*g),(cx+W*g,yy+3.5,cz+D*g),(cx+W*g,yy+3.5,cz-D*g),(cx-W*g,yy+3.5,cz-D*g)]
        for i in range(4):j=(i+1)%4;M.quad(a[i],a[j],b[j],b[i],BRON,(120,110,100))
        M.quad(b[0],b[1],b[2],b[3],BRON,(104,96,88));M.quad(a[3],a[2],a[1],a[0],WOOD,(150,120,92))
def pbmall(M):
    fh=3.35;y0=12.0;r=random.Random(5)
    # base of the mall: one block under everything, its front a long bow
    F=loc([(797,1098),(803,1107),(813,1115),(825,1123),(837,1130),(848,1134),(871,1137),(897,1136),(911,1131),(926,1123),(936,1116),(946,1106)],RX,RZ,RA);F=sorted(F)
    front=[(-65.6,37.7)]+F[1:-1]+[(76.8,62.4)];front=[(-65.6,38)]+[p for p in F if -64<p[0]<76]+[(76.8,66)]
    # glass volumes stand back from the rim
    def bow(d,u0,u1,n):
        O=[]
        for i in range(n+1):
            u=u0+(u1-u0)*i/n;k=next((j for j in range(len(front)-1) if front[j][0]<=u<=front[j+1][0]),len(front)-2);a,b=front[k],front[k+1];O.append((u,a[1]+(b[1]-a[1])*(u-a[0])/(b[0]-a[0])-d))
        return O
    sm=lambda O:[O[0]]+[((a[0]+2*b[0]+c[0])/4,(a[1]+2*b[1]+c[1])/4) for a,b,c in zip(O,O[1:],O[2:])]+[O[-1]]
    n=20 if M.lod else 44
    rim=bow(0,-65.6,76.8,n)
    for _ in range(5):rim=sm(rim)
    # canopy: a cream pebble edge, soffit with a round eye of light
    H=11.2;PR=[(-1.0,0),(-.25,.35),(.35,1.0),(.45,1.6),(.2,2.2),(-.5,2.6),(-1.6,2.75)]
    if M.lod:PR=[(-1.0,0),(.4,.9),(.2,2.1),(-1.6,2.75)]
    P0=[(-65.6,20)]+[(-65.6,30)]+rim+[(76.8,50),(76.8,40)]
    nrm=[]
    for i in range(len(P0)):a,b=P0[max(0,i-1)],P0[min(len(P0)-1,i+1)];l=hypot(b[0]-a[0],b[1]-a[1]);nrm.append((-(b[1]-a[1])/l,(b[0]-a[0])/l))
    nrm=[(-u,-v) if v<-.01 or (abs(v)<=.01 and u*(p[0]-5)<0) else (u,v) for (u,v),p in zip(nrm,P0)]
    A=[[(p[0]+q[0]*(d+4),H+h,p[1]+q[1]*(d+4)) for p,q in zip(P0,nrm)] for d,h in PR]
    for X,Y in zip(A,A[1:]):
        for i in range(len(P0)-1):M.quad(X[i],X[i+1],Y[i+1],Y[i],GRC,(246,238,220))
    edge=[(a[0],a[2]) for a in A[0]];inner=[(76.8,20),(-65.6,20)];sof=orient(edge+inner)
    for i in range(len(edge)-1):  # soffit strip
        a,b=edge[i],edge[i+1];q=lambda p:(p[0]*.985+.1,p[1]-(15 if -60<p[0]<72 else 0));c,d=q(a),q(b);M.quad((c[0],H,c[1]),(d[0],H,d[1]),(b[0],H,b[1]),(a[0],H,a[1]),GRC,(238,230,212))
    for cx,cz,R in((-31,81,4.2),(14,92,3.2),(48,89,3.6)):
        k=12 if M.lod else 24;ring_=[(cx+cos(2*pi*i/k)*R,cz+sin(2*pi*i/k)*R) for i in range(k)];M.poly([(p[0],H-.06,p[1]) for p in ring_],PLAS,(255,253,246),[(0,0)]*k,(0,-1,0))
    # volumes under the canopy: left dark with a silver lattice, right clear glass; a deep entrance between
    def vol(u0,u1,d,k,lay,c,y1=H):
        O=bow(d,u0,u1,k)
        for _ in range(3):O=sm(O)
        r0=5.5;O=[(u0-2.5,O[0][1]-22),(u0-2.2,O[0][1]-r0),(u0-1.1,O[0][1]-1.6)]+O+[(u1+1.1,O[-1][1]-1.6),(u1+2.2,O[-1][1]-r0),(u1+2.5,O[-1][1]-22)]
        for a,b in zip(O,O[1:]):wall_glass(M,a,b,.0,y1,1.6,y1/3 if lay!=24 else y1/2,lay,0,c)
        return O
    L=vol(-58,-14,9,8 if M.lod else 16,24,(190,196,206));Rr=vol(8,66,8,8 if M.lod else 18,20,(205,214,218))
    if not M.lod:
        for a,b in zip(L[2:-2],L[3:-1]):   # criss-cross strips on the dark band
            l=hypot(b[0]-a[0],b[1]-a[1])
            for s0,s1,yb,yt in((0,l,4.4,9.6),(l,0,4.4,9.6),(0,l*.6,7,9.6),(l,l*.4,4.4,7)):
                p,q=at(a,b,s0,.14),at(a,b,s1,.14);w=.13;v=[(p[0],yb,p[1]),(q[0],yt,q[1])];dx,dz=(b[0]-a[0])/l*w,(b[1]-a[1])/l*w
                both(M,[(v[0][0]-dx,v[0][1],v[0][2]-dz),(v[0][0]+dx,v[0][1],v[0][2]+dz),(v[1][0]+dx,v[1][1],v[1][2]+dz),(v[1][0]-dx,v[1][1],v[1][2]-dz)],MET,(206,210,214))
        for a,b in zip(L[1:-1],L[2:]):slab(M,a,b,0,hypot(b[0]-a[0],b[1]-a[1]),4.1,4.4,-.05,.22,MET,(190,194,198));slab(M,a,b,0,hypot(b[0]-a[0],b[1]-a[1]),9.6,9.9,-.05,.22,MET,(190,194,198))
    for a,b in zip(Rr[1:-1],Rr[2:]):slab(M,a,b,0,hypot(b[0]-a[0],b[1]-a[1]),6.9,7.5,-.05,.2,GRC,(236,230,216))
    # entrance: portal and doors
    zE=78;B(M,-14.5,8.5,0,H,zE-3,zE-2.6,GRC,(66,64,62),'f');doors(M,-9.5,3.5,3.4,zE-2.3,8,23,(70,72,74));B(M,-11,5,3.6,4.3,zE-2.6,zE+1.2,MET,(196,190,176));word1(M,'PORT BAKU MALL',-3,5.2,zE-2.4,1.15,(255,250,236))
    k=len(Rr)//2;a,b=Rr[k-2],Rr[k+2];word(M,'EMPORIUM',a,b,8.3,1.5,LAMP,(255,255,255),1.5) if hypot(b[0]-a[0],b[1]-a[1])>8 else None
    # Y columns under the rim
    N=len(rim)
    for i in range(2,N-2,2 if M.lod else 4):
        p=rim[i];a,b=rim[i-1],rim[i+1];l=hypot(b[0]-a[0],b[1]-a[1]);nx,nz=-(b[1]-a[1])/l,(b[0]-a[0])/l;x,z=p[0]-nx*.6,p[1]-nz*.6
        rcol(M,(x,z),0,5.6,.36,CONC,(222,214,198),8);M.sol.append(orient([(x-.4,z-.4),(x+.4,z-.4),(x+.4,z+.4),(x-.4,z+.4)]))
        for s in(-1,1):
            ux,uz=(b[0]-a[0])/l*s,(b[1]-a[1])/l*s
            for q in range(4):   # the arms of the Y in short pieces
                f0,f1=q/4,(q+1)/4;X=lambda f:(x+ux*2.6*f**1.2+nx*1.2*f,5.5+(H-5.5)*f,z+uz*2.6*f**1.2+nz*1.2*f);c,d=X(f0),X(f1);w0,w1=.3-.1*f0,.3-.1*f1
                for t in range(4):
                    e=pi/2*t+pi/4;g=e+pi/2;M.quad((c[0]+cos(g)*w0,c[1],c[2]+sin(g)*w0),(c[0]+cos(e)*w0,c[1],c[2]+sin(e)*w0),(d[0]+cos(e)*w1,d[1],d[2]+sin(e)*w1),(d[0]+cos(g)*w1,d[1],d[2]+sin(g)*w1),GRC,(226,218,202))
    # sides and back of the mall, roof with gardens
    body=[(-65.6,-109),(77.7,-108),(76.8,58),(-65.6,30)]
    for i,(a,b) in enumerate(((body[1],body[2]),(body[3],body[0]),(body[0],body[1]))):
        a,b=(b,a) if (a[0]-b[0],a[1]-b[1]) and (lambda nx,nz:nx*((a[0]+b[0])/2-5)+nz*((a[1]+b[1])/2+30)<0)(-(b[1]-a[1]),b[0]-a[0]) else (a,b);l=hypot(b[0]-a[0],b[1]-a[1]);q=round(l/7)
        if M.lod:plain(M,a,b,0,y0,GRC,CRM)
        else:
            m=shopbay(M,7,5,CR2,GRC);an=atan2(-(b[1]-a[1]),b[0]-a[0])
            for j in range(q):p=at(a,b,l*j/q);M.put(m,p[0],0,p[1],an,l/q/7,1)
            plain(M,a,b,5,y0-5,GRC,CRM)
            for s in range(1,q):slab(M,a,b,l*s/q-.35,l*s/q+.35,5,y0,0,.3,GRC,CR2)
        slab(M,a,b,0,l,y0-.2,y0+.9,-.4,.35,GRC,CRM)
    yR=H+2.75;roof=orient([(a[0],a[2]) for a in A[-1]]+[(76.8,20),(-65.6,20)]);cap(M,roof,yR-.02,GRAN,(206,196,178));cap(M,orient([(-65.6,-109),(77.7,-108),(76.8,41),(-65.6,25)]),y0+.02,GRAN,(200,190,172))
    ring(M,orient([(-65.6,20),(76.8,20),(76.8,40),(-65.6,40)]),y0,yR,GRC,CRM) if False else None
    def disc(cx,cz,R,y,lay,c,r0=0,k=28):
        k=12 if M.lod else k
        for i in range(k):t,u=2*pi*i/k,2*pi*(i+1)/k;M.quad((cx+cos(u)*r0,y,cz+sin(u)*r0),(cx+cos(t)*r0,y,cz+sin(t)*r0),(cx+cos(t)*R,y,cz+sin(t)*R),(cx+cos(u)*R,y,cz+sin(u)*R),lay,c) if r0 else M.poly([(cx,y,cz),(cx+cos(u)*R,y,cz+sin(u)*R),(cx+cos(t)*R,y,cz+sin(t)*R)],lay,c)
    GR=(98,124,62)
    for cx,cz,R in((-44,56,7.5),(-24,68,8.5),(1,74,9),(30,80,8),(53,78,6.5)):
        disc(cx,cz,R,yR+.05,ROOF,GR);disc(cx,cz,R*.62,yR+.1,GRAN,(188,160,136),R*.42);disc(cx,cz,1.3,yR+.14,GRAN,(216,208,194))
        for i in range(3 if M.lod else 9):t=2*pi*i/9+cx;bush(M,cx+cos(t)*R*.82,cz+sin(t)*R*.82,.8,1.0,yR)
        for i in range(3):t=2*pi*i/3+cz;tree(M,cx+cos(t)*R*.75,cz+sin(t)*R*.75,4.4,1.3,yR)
    # residences: three long houses stepping down to the south, and the spine behind them
    def arm(u0,u1,vs,ns,ph,capk):
        for i in range(len(ns)):
            v1,v0,n=vs[i],vs[i+1],ns[i];y1=y0+n*fh;prev=ns[i-1] if i else 0
            rface(M,(u1,v1),(u1,v0),y0,n,fh,ph+i*2);rface(M,(u0,v0),(u0,v1),y0,n,fh,ph+i*2+3)
            rface(M,(u0,v1),(u1,v1),y0+prev*fh,n-prev,fh,0)
            P=rect((u0+u1)/2,(v0+v1)/2,u1-u0,v1-v0);cap(M,P,y1,GRAN,[(214,202,180),(206,192,168),(150,104,88)][(i*2+ph)%3 if i%3==1 else i%2])
            for s in((u0-.1,u0+.3),(u1-.3,u1+.1)):B(M,s[0],s[1],y1,y1+1.05,v0,v1,GRC,CRM)
            B(M,u0,u1,y1,y1+1.05,v1-.3,v1+.1,GRC,CRM)
            if i<len(ns)-1 and not M.lod:
                w=u1-u0
                B(M,u0+1.2,u0+3,y1,y1+.6,v0+2,v1-2,GRAN,(168,160,148));[bush(M,u0+2.1,v0+3+k*2.1,.7,1,y1+.4) for k in range(int((v1-v0-4)/2.1))]
                x=u0+w*.55;[B(M,x+a,x+a+.14,y1,y1+2.7,v0+b,v0+b+.14,PLAS,(156,122,92)) for a in(0,5) for b in(2.5,6)];[B(M,x-.4,x+5.5,y1+2.7,y1+2.82,v0+2.3+k*.55,v0+2.5+k*.55,PLAS,(156,122,92),'fltbk') for k in range(8)]
        n=ns[-1];v0=vs[-1]
        rface(M,(u1,v0),(u0,v0),y0,n,fh,1)
        for (cu,cv) in capk:pagoda(M,cu,cv,min(15,(u1-u0)*.62),12,y0+n*fh)
    arm(-65.6,-39.5,[38,25,12,-1,-14,-27,-109],[9,12,15,18,21,25],0,[(-52.5,-40),(-52.5,-94)])
    arm(-12.6,19,[50,37,24,11,-2,-15,-67],[10,13,16,19,22,26],4,[(3,-28),(3,-55)])
    arm(42.3,77.3,[62.5,48,34,20,6,-8,-108],[13,16,19,22,26,30],7,[(60,-22),(60,-58),(60,-94)])
    arm(-39.5,42.3,[-67,-109],[21],2,[(-20,-88),(24,-88)])
    # courts between the houses
    for u0,u1 in((-39.5,-12.6),(19,42.3)):
        c=(u0+u1)/2;M.quad((u0+3,y0+.08,30),(u1-3,y0+.08,30),(u1-3,y0+.08,-60),(u0+3,y0+.08,-60),ROOF,GR)
        for i in range(4 if M.lod else 9):tree(M,c+(5 if i%2 else -5),24-i*9.4*(2 if M.lod else 1),5.5,1.7,y0)
        M.quad((c-1.4,y0+.12,36),(c+1.4,y0+.12,36),(c+1.4,y0+.12,-64),(c-1.4,y0+.12,-64),GRAN,(214,206,190))
    # pavement before the shops
    pv=[(a[0],a[1]+0) for a in rim];
    for a,b in zip(pv,pv[1:]):M.quad((a[0],.1,a[1]+5.5),(b[0],.1,b[1]+5.5),(b[0],.1,b[1]-14),(a[0],.1,a[1]-14),GRAN,(188,186,182))
    O=L+[(-14,58),(8,58)]+Rr;M.sol.append(orient([(-65.6,-109),(77.7,-108),(76.8,58)]+[p for p in Rr[::-1][1:-1]]+[(6,zE-3),(-13,zE-3)]+[p for p in L[::-1][1:-1]]+[(-65.6,30)]))
# ================================================================ Port Baku towers
def ptower(P,H0,H1,ps,m,lod,M,rd):
    cx=sum(p[0] for p in P)/3;cz=sum(p[1] for p in P)/3;k,e=(3,3) if lod else (7,7)
    base=rnd(P,rd,k,e,2.6)
    zz=[p[1] for p in P];lo,hi=min(zz),max(zz)
    f=lambda t:.97+.17*sin(pi*min(1,t*1.02)**.92)-.12*t**2.2
    # the prow leans in at the top, the back stays nearly upright
    plan=lambda t:[(cx+(x-cx)*f(t),cz+(z-cz)*f(t)-(1.5*t*t*4 if z>cz else 0)) for x,z in base]
    top=lambda x,z:H0+(H1-H0)*(z-lo)/(hi-lo)
    Q=skin(M,plan,ps,top,m,1.55,3.75,20,(214,226,236));T=[(a[0],a[2]) for a in Q[-1][:-1]]
    capy(M,offset(T,-.5),lambda x,z:top(x,z)-1.4,ROOF,(120,126,132))
    for i in range(len(T)):j=(i+1)%len(T);a,b=T[i],T[j];M.quad((b[0],top(*b),b[1]),(a[0],top(*a),a[1]),(a[0],top(*a)-1.5,a[1]),(b[0],top(*b)-1.5,b[1]),20,(190,206,220),[(0,0),(1,0),(1,.4),(0,.4)])
    n=k+1+e-1
    for c in range(3):
        for j in(0,k):rib(M,Q,c*n+j,.13,.1,MET,(226,234,240))
    hoop(M,Q,m,.5,.12,MET,(206,216,226))
    return base,Q
def pbt1(M):
    X,Z=993,1062;o=lambda P:orient([(x-X,z-Z) for x,z in P]);lod=M.lod
    P=orient([(960-X,1046-Z),(1004-X,1099-Z),(1029-X,1032-Z)]);i=max(range(3),key=lambda i:P[i][1]);P=P[i:]+P[:i]
    base,Q=ptower(P,114,120,9.4,10 if lod else 26,lod,M,[17,10,10])
    # two-storey podium: cream curved wing on slanting pillars to the west, white framed boxes along the avenue
    pod=o([(989,1110),(1097,1037),(1077,956),(950,988),(975,1098)]);cap(M,pod,9.4,GRAN,(196,192,186))
    E=[]
    for i,a,b,l,an in edges(pod):
        mid=((a[0]+b[0])/2,(a[1]+b[1])/2);E.append((a,b,l,an))
        side='av' if mid[0]>30 and mid[1]>-20 and l>100 else 'w'
        if side=='av':
            n=8;w=l/n
            for k in range(n):
                s=k*w;big=k%2==0
                wall_glass(M,at(a,b,s),at(a,b,s+w),0,8.2,1.6,2.7,23 if k%3 else 20,-.5,(220,226,228))
                if big:  # a white square frame round a shop window
                    for q in((s+.8,s+1.5,.2,8.4),(s+w-1.5,s+w-.8,.2,8.4),(s+.8,s+w-.8,7.7,8.4),(s+.8,s+w-.8,.2,.7)):slab(M,a,b,*q,-.5,.9,ALU,WHT)
                else:slab(M,a,b,s,s+w,4.0,5.0,-.5,.5,ALU,(232,234,234));slab(M,a,b,s-.4,s+.4,0,8.2,-.5,.35,ALU,(206,210,212))
            slab(M,a,b,0,l,8.2,10.3,-.6,.6,ALU,WHT);slab(M,a,b,0,l,10.3,11.2,-1.4,-1.2,24,(180,190,200))
            word(M,'PORT BAKU',a,b,8.75,1.0,LAMP,(60,64,70),.62,.5)
        else:
            wall_glass(M,a,b,0,7.8,1.7,2.6,20 if l>60 else 23,-.6,(210,222,220));slab(M,a,b,0,l,7.6,10.2,-.8,1.7,GRC,(246,238,220))
            for k in range(1,round(l/7)):
                s=l*k/round(l/7);p,q=at(a,b,s-.8,1.0),at(a,b,s+.8,.6)
                for t in range(3):
                    u0,u1=t/3,(t+1)/3;c,d=(p[0]+(q[0]-p[0])*u0,7.6*u0,p[1]+(q[1]-p[1])*u0),(p[0]+(q[0]-p[0])*u1,7.6*u1,p[1]+(q[1]-p[1])*u1)
                    for g in range(4):e0,e1=pi/2*g,pi/2*(g+1);M.quad((c[0]+cos(e1)*.22,c[1],c[2]+sin(e1)*.22),(c[0]+cos(e0)*.22,c[1],c[2]+sin(e0)*.22),(d[0]+cos(e0)*.22,d[1],d[2]+sin(e0)*.22),(d[0]+cos(e1)*.22,d[1],d[2]+sin(e1)*.22),GRC,(230,222,206))
    M.sol.append(pod)
    # the beige house behind, windows in blue patches
    bl=o([(1073,939),(945,970),(950,988),(1077,956)]);hh=33
    for i,a,b,l,an in edges(bl):
        plain(M,a,b,0,hh,TRAV,(250,246,236));slab(M,a,b,-.2,l+.2,hh-.2,hh+1.1,-.5,.35,TRAV,(238,232,220))
        if l>60:
            for s in (8,30,52,76,100):
                for w,y,h in((9,4,hh-9),):
                    if s+w<l:
                        slab(M,a,b,s-.35,s+w+.35,y-.35,y+h+.35,-.1,.16,TRAV,(230,222,206));wall_glass(M,at(a,b,s),at(a,b,s+w),y,h,1.5,3,20,.2,(214,226,238))
                if s+16<l:slab(M,a,b,s+12.2,s+17,hh-8,hh-7.3,-.1,.05,MET,(120,108,92))
        else:wall_glass(M,at(a,b,l*.3),at(a,b,l*.7),4,hh-8,1.5,3,20,.08,(214,226,238))
    cap(M,bl,hh,ROOF,(170,164,150));M.sol.append(bl)
    r=random.Random(3)
    for k in range(4):t=k/3;x,z=(1062-X)*(1-t)+(965-X)*t,(951-Z)*(1-t)+(975-Z)*t;box(M,x,hh,z,7,2.6,6,-.24,ALU,(188,190,190))
    # little garden before the prow
    for x,z in((-14,51),(-9,57),(1,54)):cypress(M,x,z,5.5) if not lod else None
def pbt2(M):
    X,Z=1165.7,945.2;lod=M.lod
    P=orient([(1126-X,924-Z),(1172-X,988-Z),(1199-X,911-Z)]);i=max(range(3),key=lambda i:P[i][1]);P=P[i:]+P[:i]
    base,Q=ptower(P,139,156,6.2,12 if lod else 32,lod,M,[17,10,10])
    b2=offset(base,-1.8);
    for i in range(len(b2)):a,b=b2[i],b2[(i+1)%len(b2)];wall_glass(M,a,b,0,6.2,1.6,3.1,23,0,(210,216,218))
    cap(M,offset(base,.2),6.2,GRC,(230,226,216),True);bs=offset(base,1.6);ring(M,bs,5.4,6.6,ALU,WHT);cap(M,bs,6.6,ALU,(222,224,224));cap(M,bs,5.4,ALU,(214,216,216),True)
    for i in range(0,len(base),3 if not lod else 5):rcol(M,offset(base,.6)[i],0,5.5,.4,CONC,(214,212,206),8)
    M.sol.append(orient(b2))
# ================================================================ Crescent Mall (front to the south, to Crescent Park)
CA=.191;CX,CZ=827,1232;ANT=(74,72,74);SLT=(176,166,150)
def slits(M,a,b,y,h,w,base,sl,seed,sk=.5,den=.5,lay=ALU):
    """tall panels, light slits of different length strewn over them"""
    plain(M,a,b,y,h,lay,base);l=hypot(b[0]-a[0],b[1]-a[1]);n=max(2,round(l/w));r=random.Random(seed)
    if not M.lod:
        for i in range(n+1):slab(M,a,b,max(0,l*i/n-.03),min(l,l*i/n+.03),y,y+h,0,.04,MET,tuple(int(v*.62) for v in base))
        for g in(1/3,2/3):slab(M,a,b,0,l,y+h*g-.03,y+h*g+.03,0,.05,MET,tuple(int(v*.62) for v in base))
    for i in range(n):
        if r.random()<den:
            h0=y+h*r.choice((0,.15,.3,.45));h1=min(y+h,h0+h*r.choice((.3,.45,.6)));s=l*(i+r.uniform(.12,.5))/n;ww=min(l-s-.05,w*r.uniform(.22,.42))
            p,q=at(a,b,s,.07),at(a,b,s+ww,.07);t0,t1=at(a,b,min(l,s+sk),.07),at(a,b,min(l,s+ww+sk),.07);M.quad((p[0],h0,p[1]),(q[0],h0,q[1]),(t1[0],h1,t1[1]),(t0[0],h1,t0[1]),ALU,sl)
def portal(M,x0,x1,z,h,txt):
    """white frame, bronze slats, glass and doors"""
    w=1.15;B(M,x0-w,x0,-.5,h,z-1,z+1.7,ALU,WHT,'fltk');B(M,x1,x1+w,-.5,h,z-1,z+1.7,ALU,WHT,'fltk');B(M,x0,x1,h-w,h,z-1,z+1.7,ALU,WHT,'fltb')
    G_(M,x0,x1,0,h-w,z+.05,24,round((x1-x0)/1.6),round(h/2.4),(200,196,190));n=5 if M.lod else 26;y0=h*.36
    for i in range(n):y=y0+(h-w-y0-.2)*i/(n-1);B(M,x0,x1,y,y+(.16 if n>9 else .5),z+.75,z+.95,PLAS,(142,104,82),'ftb')
    if not M.lod:[B(M,x-.07,x+.07,y0,h-w,z+.55,z+.78,MET,(66,58,52),'fl') for x in lin(x0,x1,5)[1:-1]]
    B(M,x0,x1,y0-.45,y0,z,z+1.1,MET,(60,56,54),'fltb');doors(M,x0+1.5,x1-1.5,3.4,z+.2,max(4,round((x1-x0)/2)),23,(54,54,56))
    if txt:
        c=(x0+x1)/2;word1(M,'CRESCENT',c,h*.62,z+1.05,1.35,(250,244,232));word1(M,'MALL',c,h*.62-1.9,z+1.05,1.35,(250,244,232))
        # our own simple sign over the name: an arch in a ring
        if not M.lod or 1:
            k=10 if M.lod else 24;Rr=1.25;y=h*.62+2.9
            for i in range(k):t,u=-.25+(pi+.5)*i/k,-.25+(pi+.5)*(i+1)/k;f=lambda t,r:(c+cos(t)*r,y+sin(t)*r,z+1.1);g=lambda t:.62+.0*t;M.quad(f(t,Rr*g(t)),f(t,Rr),f(u,Rr),f(u,Rr*g(u)),LAMP,(250,244,232),[(0,0)]*4,(0,0,1))
def cmall(M):
    zF=24;H1,H2,HE=19.6,25.4,15.4;lod=M.lod;uW,uE=-92,4;r=random.Random(11)
    # ---- west block
    zb=-37;zw=-31;R=13
    q=[(uE,zF-R),(uE,zb+6)];arc=[(uE-R+R*cos(pi/2*(1-i/8)),zF-R+R*sin(pi/2*(1-i/8))) for i in range(9)] # from front to the east side
    W=orient([(uW,zF),(uE-R,zF)]+arc[1:]+[(uE,zb),(uW+30,zb),(uW,zw)])
    out=offset(W,1.2);
    # ground floor: dark glass behind stone feet
    for i,a,b,l,an in edges(W):
        if l>.1:
            wall_glass(M,a,b,0,5.2,2,2.6,23,-1.0,(170,170,172));slab(M,a,b,0,l,4.9,5.6,-1,.15,ALU,(52,52,54))
            if l>8 and not lod:[slab(M,a,b,l*k/round(l/8)-.3,l*k/round(l/8)+.3,0,4.9,-1,-.2,GRAN,(120,116,112)) for k in range(1,round(l/8))]
    top=H1-1.6
    # south front: mirror tiles hung in rows, each row shifted; portal; ribbed green glass at the round corner
    def tiles(x0,x1,y0,y1,nr):
        G_(M,x0,x1,y0,y1,zF,24,round((x1-x0)/3),nr,(150,160,172));h=(y1-y0)/nr;rr=random.Random(int(x0*3)+9)
        for j in range(nr):
            x=x0+(0 if j%2 else 1.1)
            while x<x1-1:
                w=min(1.75,x1-x);t=.34 if not lod else .3;y=y0+j*h
                if rr.random()<.94:
                    M.quad((x,y+.14,zF+.12),(x+w,y+.14,zF+.12+t),(x+w,y+h-.14,zF+.12+t),(x,y+h-.14,zF+.12),21,(225,240,250),[(.12,.12),(.88,.12),(.88,.88),(.12,.88)])
                    if not lod:M.quad((x+w,y+.14,zF+.12+t),(x+w,y+.14,zF),(x+w,y+h-.14,zF),(x+w,y+h-.14,zF+.12+t),MET,(196,204,208))
                x+=2.25
    pa,pb=-31.5,-11.5
    tiles(uW+2,pa-1.4,5.8,top-1.7,5);tiles(pb+1.4,-4.6,5.8,top-1.7,5);tiles(pa-1.4,pb+1.4,14.6,top-1.7,1)
    G_(M,uW,uE-R,top-1.7,top,zF,20,36,1,(160,176,190));B(M,uW,uW+2,5.5,top,zF-1,zF+.3,ALU,(90,90,92),'fl')
    B(M,uW-.6,uW+16,11.4,12.0,zF-.5,zF+2.2,ALU,(70,66,64),'fltb');B(M,uW-.6,uW+16,15.6,16.3,zF-.5,zF+2.2,ALU,(70,66,64),'fltb');G_(M,uW-.6,uW+16,12,15.6,zF+2.0,20,10,1,(190,206,214))
    portal(M,pa,pb,zF,14.4,True)
    for a,b in zip(W,W[1:]+W[:1]):
        mx,mz=(a[0]+b[0])/2,(a[1]+b[1])/2;l=hypot(b[0]-a[0],b[1]-a[1])
        if mz>zF-.05 and l>20:continue
        if mz>zF-R-.3 and mx>uE-R-.5:  # round corner
            wall_glass(M,a,b,5.6,top-5.6,.9,(top-5.6)/2,21,0,(180,206,206))
        elif mx>uE-1:wall_glass(M,a,b,5.6,top-5.6,1.4,3.4,21,0,(150,170,176))
        elif mz<zb+7:slits(M,a,b,5.6,top-5.6,3.2,(150,147,146),(196,190,180),5,.35,.75,GRC);[slab(M,a,b,l*f,l*f+9,7.2,16.4,0,.35,MET,(58,58,62)) for f in((.12,.38,.66) if l>40 else (.3,))];[slab(M,a,b,l*f+.4+k*.72,l*f+.62+k*.72,7.4,16.2,.3,.75,MET,(176,178,180)) for f in((.12,.38,.66) if l>40 else (.3,)) for k in range(0 if not lod else 9,12)]
        else:plain(M,a,b,5.6,top-5.6,ALU,(88,86,88));wall_glass(M,at(a,b,l*.3),at(a,b,l*.55),7,8,1.5,2.7,20,.1,(190,206,216))
    # two dark curved slabs with the terrace storey between, fins of bronze and wood
    def plate(p,y0,y1,c):ring(M,p,y0,y1,ALU,c);cap(M,p,y1,ALU,tuple(min(255,v+26) for v in c));cap(M,p,y0,ALU,tuple(int(v*.8) for v in c),True)
    plate(offset(W,1.5),top,H1,(64,62,62));plate(offset(W,1.9),H2-1.0,H2,(56,54,54));T=offset(W,-3.0)
    for i,a,b,l,an in edges(T):wall_glass(M,a,b,H1,H2-1-H1,1.7,H2-1-H1,24 if i%2 else 20,0,(200,200,196))
    F=offset(W,.4)
    for i,a,b,l,an in edges(F):
        n=round(l/(7.6 if l>20 else 3));
        for k in range(n):
            for d in((0,) if lod else (0,.45,.9)):p=at(a,b,l*(k+.5)/n+d,-.9);box(M,p[0],H1,p[1],.16 if not lod else .6,H2-1-H1,1.9,an,PLAS,(150,108,84))
        if not lod:slab(M,a,b,0,l,H1,H1+1.0,-.05,.0,24,(170,180,186))
    cap(M,offset(W,1.2),H2+.02,ROOF,(150,148,144))
    # roof: low walls making channels, plant
    for x in range(-60,-2,9):
        B(M,x,x+5.5,H2,H2+2.6,-28,-8 if x%2 else -14,ALU,(176,176,174));B(M,x+1,x+4,H2,H2+.8,2,14,MET,(60,60,62))
    M.sol.append(W)
    # ---- east block, anthracite with light slits
    E=orient([(uE,zF-1.5),(113.2,zF-1.5),(121.7,8.3),(123.3,-30),(116,-38),(30,-41.5),(uE,-30)])
    for i,a,b,l,an in edges(E):
        mx,mz=(a[0]+b[0])/2,(a[1]+b[1])/2
        if mx<uE+1:continue
        wall_glass(M,a,b,0,5.0,2.2,2.5,23,-.7,(176,170,164));slab(M,a,b,0,l,4.7,5.4,-.8,.2,ALU,(48,48,50));n=round(l/9)
        if not lod:[slab(M,a,b,l*k/max(1,n)-.25,l*k/max(1,n)+.25,0,4.8,-.8,-.1,GRAN,(90,88,86)) for k in range(1,n)]
        if mz>10 or mx>118:slits(M,a,b,5.4,HE-5.4,1.9,ANT,SLT,int(l),.4,.62)
        else:
            slits(M,a,b,5.4,HE-5.4,4.2,(226,220,208),(64,62,62),int(l)+1,.35,.6,GRC)
            for f in(.2,.48,.76):
                if l>40:
                    for k in range(3 if lod else 9):s=l*f+k*(2.7 if lod else .9);p,q=at(a,b,s,.12),at(a,b,s+.4,.12);u,v=at(a,b,s+.8,.12),at(a,b,s+1.2,.12);M.quad((p[0],6.4,p[1]),(q[0],6.4,q[1]),(v[0],14.4,v[1]),(u[0],14.4,u[1]),MET,(48,48,50))
        slab(M,a,b,0,l,HE-.15,HE+.9,-.4,.12,ALU,(60,58,60))
    cap(M,E,HE,ROOF,(168,164,158));M.sol.append(E)
    portal(M,33,46,zF-1.5,12.2,False)
    # roof of the east block: skylight, wood terrace, black channels
    x0,x1=17,74;n=6 if lod else 19
    for i in range(n):
        a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n-.25;M.quad((a,HE+.4,-8),(b,HE+.4,-8),(b,HE+2.6,-16),(a,HE+2.6,-16),20,(190,214,240),[(.05,.05),(1.95,.05),(1.95,2.95),(.05,2.95)]);M.quad((b,HE+.4,-24),(a,HE+.4,-24),(a,HE+2.6,-16),(b,HE+2.6,-16),20,(190,214,240),[(.05,.05),(1.95,.05),(1.95,2.95),(.05,2.95)])
    B(M,x0-.6,x1+.6,HE,HE+.42,-24.6,-7.4,ALU,(210,212,212));M.quad((9,HE+.1,19),(48,HE+.1,19),(48,HE+.1,0),(9,HE+.1,0),PLAS,(186,122,100))
    for x in range(11,46,5):
        if not lod:B(M,x,x+2.6,HE,HE+.75,6,8.4,WOOD,(196,170,140));B(M,x,x+2.6,HE,HE+.9,13,14.2,GRAN,(120,118,114));bush(M,x+1.3,13.6,.8,1,HE+.8)
    for x in(82,91,100,109):B(M,x,x+3,HE,HE+1.0,-32,14,MET,(40,40,42));B(M,x+3.6,x+7,HE,HE+1.9,-30,-2,ALU,(196,194,190))
    # park side: stone stripes, planters, lavender
    for i,x in enumerate(range(-90,120,6)):pave(M,x,x+6,zF-.8,zF+15,.1+.004*(i%2),GRAN,[(186,150,128),(150,150,150)][i%2])
    L_=(128,104,196)
    for x,t in((-78,1),(-60,0),(-44,1),(-4,1),(16,0),(56,1),(76,0),(96,1)):planter(M,x-4.5,x+4.5,zF+6.5,zF+11,.6,L_ if t else None)
    for x in(-34,-28,-15,-9):
        if not lod:rcol(M,(x,zF+8),0,1.1,.1,ALU,(224,226,226),6)
# ================================================================ Crescent Place: the tower of homes over the mall
def shell(M,P,rd,plan,y0,top,m,lod,col,ph=3.6,pw=1.5,bulge=3,lay=20):
    k,e=(3,4) if lod else (6,9);base=rnd(P,rd,k,e,bulge);Q=skin(M,lambda t:plan(base,t),y0,top,m,pw,ph,lay,col);return base,Q,k,e
def cplace(M):
    lod=M.lod;P=orient([(-26,-20),(28,-20),(7,28)]);i=min(range(3),key=lambda i:P[i][0]);P=P[i:]+P[:i]
    lo,hi=-20,28
    def plan(b,t):  # the north side stays upright, the south prow and the west side draw in with the height
        s=1-.20*t**1.35;return[((x*(1-.13*t**1.5)+(2.6*t if x<0 else -1.2*t)),(-20+(z+20)*s)) for x,z in b]
    top=lambda x,z:171-9*((x+26)/54)**1.6-3.5*((z+20)/48)
    base,Q,k,e=shell(M,P,[7,10,15],plan,25.5,top,12 if lod else 34,lod,(206,224,240),3.7,1.5,3.4)
    T=[(a[0],a[2]) for a in Q[-1][:-1]];n=len(T)
    for i in range(n):a,b=T[i],T[(i+1)%n];M.quad((b[0],top(*b),b[1]),(a[0],top(*a),a[1]),(a[0],top(*a)-5,a[1]),(b[0],top(*b)-5,b[1]),20,(170,190,210),[(0,0),(1,0),(1,1.4),(0,1.4)])
    capy(M,T,lambda x,z:top(x,z)-5,ROOF,(118,122,128));hoop(M,Q,len(Q)-1,.45,.1,MET,(220,228,236))
    for c in range(3):
        for j in(0,k):rib(M,Q,c*(k+e)+j,.12,.08,MET,(190,206,220))
    # open technical floor under the skin, on the roof of the mall
    B2=offset(base,-3);ring(M,B2,0 if False else 24.5,25.6,24,(120,120,120));cap(M,base,25.4,ALU,(96,98,100),True)
    r=random.Random(4)
    if not lod:   # a few open windows
        for _ in range(26):
            j=r.randrange(4,30);i=r.randrange(n);a,b,c,d=Q[j][i],Q[j][i+1],Q[j+1][i+1],Q[j+1][i];mx=lambda p,q,f:tuple(p[g]+(q[g]-p[g])*f for g in range(3));p0,p1=mx(a,b,.3),mx(a,b,.3+min(.5,1.3/max(.5,dist(a,b))));q0,q1=mx(p0,mx(d,c,.3),.45),mx(p1,mx(d,c,.6),.45);nr=unit(cross(sub(b,a),sub(d,a)));o=lambda p,k:(p[0]+nr[0]*k,p[1]+nr[1]*k,p[2]+nr[2]*k);M.quad(o(p0,.5),o(p1,.5),o(q1,.08),o(q0,.08),24,(120,130,140),[(0,0),(.9,0),(.9,.9),(0,.9)])
    M.sol.append(offset(base,-3)) if False else None
def ccity(M):
    lod=M.lod;P=[(650,1297),(666,1301),(689,1286),(694,1258),(664,1263),(649,1280)];X,Z=671.5,1279.5;P=orient([(x-X,z-Z) for x,z in P])
    P=orient([(-23,-13),(22,-22),(24,6),(2,23),(-20,19)]);i=min(range(5),key=lambda i:P[i][0]*1+P[i][1]*2);P=P[i:]+P[:i]
    def plan(b,t):
        s=.93+.20*sin(pi*min(1,t*1.12)**.85)-.33*max(0,t-.32)**1.45/.68;dx,dz=5.0*t**1.6,-7.0*t**1.6;return[(x*s+dx,z*s+dz) for x,z in b]
    top=lambda x,z:208-.30*max(0,(z+12))-.22*max(0,-(x-6))-.0045*((x-6)**2+(z+12)**2)
    y0=11.0;m=14 if lod else 44;base,Q,k,e=shell(M,P,[11,11,10,14,11],plan,y0,top,m,lod,(196,216,234),4.4,1.5,1.6)
    T=[(a[0],a[2]) for a in Q[-1][:-1]];n=len(T);cx,cz=sum(p[0] for p in T)/n,sum(p[1] for p in T)/n;yc=top(cx,cz)
    # crown: an open lattice drawn over the top, white bars
    j0=len(Q)-1-(2 if lod else 5);bar=(232,240,246)
    capy(M,[(a[0],a[2]) for a in Q[j0][:-1]],lambda x,z:top(x,z)*0+Q[j0][0][1]-1,ROOF,(110,116,122)) if False else cap(M,scale(T,1.0),min(a[1] for a in Q[-1])-9,ROOF,(110,116,122))
    rad=lambda i,f:(cx+(T[i][0]-cx)*f,top(cx+(T[i][0]-cx)*f,cz+(T[i][1]-cz)*f)+3.2*(1-f*f)+.0,cz+(T[i][1]-cz)*f)
    st=3 if not lod else 5;fs=(1,.72,.44,.16)
    for i in range(0,n,st):
        for f,g in zip(fs,fs[1:]):
            a,b=rad(i,f),rad(i,g);t=unit(sub(b,a));w=.2 if not lod else .35;sx,sz=-t[2]*w,t[0]*w;both(M,[(a[0]-sx,a[1],a[2]-sz),(a[0]+sx,a[1],a[2]+sz),(b[0]+sx,b[1],b[2]+sz),(b[0]-sx,b[1],b[2]-sz)],MET,bar)
        for f in fs[1:]:
            a,b=rad(i,f),rad((i+st)%n if i+st<n else 0,f);both(M,[(a[0],a[1]-.2,a[2]),(b[0],b[1]-.2,b[2]),(b[0],b[1]+.2,b[2]),(a[0],a[1]+.2,a[2])],MET,bar)
    hoop(M,Q,len(Q)-1,.5,.12,MET,bar)
    for i in range(n):a,b=T[i],T[(i+1)%n];M.quad((b[0],top(*b),b[1]),(a[0],top(*a),a[1]),(a[0],top(*a)-9,a[1]),(b[0],top(*b)-9,b[1]),20,(180,200,220),[(0,0),(1,0),(1,2),(0,2)])
    # plant floor in the middle: dark gaps on the skin
    j=round(m*.46)
    for i in range(0,n):
        if i%4==1:a,b,c,d=Q[j][i],Q[j][i+1],Q[j+1][i+1],Q[j+1][i];N_=unit(cross(sub(b,a),sub(d,a)));o=lambda p:(p[0]+N_[0]*.12,p[1]+N_[1]*.12,p[2]+N_[2]*.12);d2=tuple(a[g]+(d[g]-a[g])*.5 for g in range(3));c2=tuple(b[g]+(c[g]-b[g])*.5 for g in range(3));M.quad(o(a),o(b),o(c2),o(d2),24,(90,84,76),[(0,0),(1.9,0),(1.9,.9),(0,.9)])
    # the foot: glass hall behind branching pillars, a wide white brim over it
    hall=offset(base,-4.5)
    for i in range(len(hall)):wall_glass(M,hall[i],hall[(i+1)%len(hall)],0,9.6,1.8,3.2,23,0,(200,210,214))
    br=[(x*1.23+0,z*1.23) for x,z in base];cap(M,br,9.6,GRC,(206,206,204),True);cap(M,br,10.9,GRC,(222,222,218))
    for (a,ha),(b,hb) in zip([(0,9.6),(.9,10.1)],[(.9,10.1),(0,10.9)]):
        A,B_=offset(br,a),offset(br,b)
        for i in range(len(br)):j=(i+1)%len(br);M.quad((A[i][0],ha,A[i][1]),(A[j][0],ha,A[j][1]),(B_[j][0],hb,B_[j][1]),(B_[i][0],hb,B_[i][1]),GRC,(232,232,228))
    st=max(1,len(base)//10)
    for i in range(0,len(base),st):
        x,z=base[i];l=hypot(x,z);x,z=x*1.02,z*1.02;rcol(M,(x,z),0,4.6,.55,CONC,(196,194,190),8)
        for s in(-1,1):
            tx,tz=-z/l*s,x/l*s
            for q in range(3):
                f0,f1=q/3,(q+1)/3;X_=lambda f:(x+tx*2.6*f+x/l*1.6*f,4.5+5.1*f,z+tz*2.6*f+z/l*1.6*f);c,d=X_(f0),X_(f1)
                for g in range(4):e0,e1=pi/2*g,pi/2*(g+1);M.quad((c[0]+cos(e1)*.34,c[1],c[2]+sin(e1)*.34),(c[0]+cos(e0)*.34,c[1],c[2]+sin(e0)*.34),(d[0]+cos(e0)*.34,d[1],d[2]+sin(e0)*.34),(d[0]+cos(e1)*.34,d[1],d[2]+sin(e1)*.34),CONC,(200,198,194))
    M.sol.append(orient(hall))
# ================================================================ Crescent Hotel: the moon turned over, front to the city
HA=atan2(.40,-.916);HX,HZ=715,1466
def chotel(M):
    lod=M.lod;yb=19.0;C=74.5;Rx,Ry=92,91.2;m=40 if lod else 96   # outer ring
    ix,iy,ic=78,68,52;dp=lambda a:15.5+3.5*sin(a)         # inner arc: half width, height, its middle
    a0=-math_asin((C-yb)/Ry)
    A=[a0+(pi-2*a0)*i/m for i in range(m+1)]
    out=lambda a:(cos(a)*Rx,C+sin(a)*Ry)
    b0=-math_asin((ic-yb)/iy);inn=lambda i:(cos(b0+(pi-2*b0)*i/m)*ix,ic+sin(b0+(pi-2*b0)*i/m)*iy)
    O=[out(a) for a in A];I=[inn(i) for i in range(m+1)];h=4.05
    # the two broad faces, slightly swollen: thick at the middle of the band
    nr=4 if lod else 9;swell=lambda f:1.0+ .0*f
    for s in(1,-1):
        F=lambda i,f:(O[i][0]+(I[i][0]-O[i][0])*f,O[i][1]+(I[i][1]-O[i][1])*f,s*(dp(A[i])*(.80+.20*sin(pi*(f*.86+.14)))))
        k=len(M.P)
        for j in range(nr+1):
            for i in range(m+1):
                f=j/nr;p=F(i,f);a=sub(F(min(m,i+1),f),F(max(0,i-1),f));g=.02;b=sub(F(i,min(1,f+g)),F(i,max(0,f-g)));n=unit(cross(a,b));n=n if n[2]*s>0 else tuple(-v for v in n);M.P.append(p);M.N.append(n);M.U.append((p[0]/1.6*s,p[1]/h-4));M.L.append(20);M.C.append((186,210,232))
        w=m+1
        for j in range(nr):
            for i in range(m):a,b,c,d=k+j*w+i,k+j*w+i+1,k+(j+1)*w+i+1,k+(j+1)*w+i;M.I+=[a,c,b,a,d,c] if s<0 else [a,b,c,a,c,d]
            # fix the winding by the normal of the first face
        a,b,c=M.I[-6*nr*m:][:3];q=cross(sub(M.P[b],M.P[a]),sub(M.P[c],M.P[a]))
        if q[2]*s<0:
            t=M.I[-6*nr*m:];M.I[-6*nr*m:]=[v for r in range(0,len(t),3) for v in(t[r],t[r+2],t[r+1])]
    # rim outside: glass between two silver edges; inside: dark soffit
    e0=.80+.20*sin(pi*.14);e1=.80+.20*sin(pi*1.0);S=[0]
    for a,b in zip(O,O[1:]):S.append(S[-1]+hypot(a[0]-b[0],a[1]-b[1]))
    for i in range(m):
        a,b=O[i],O[i+1];za,zb=dp(A[i])*e0,dp(A[i+1])*e0;v0,v1=S[i]/h,S[i+1]/h;M.quad((a[0],a[1],za),(a[0],a[1],-za),(b[0],b[1],-zb),(b[0],b[1],zb),20,(170,196,220),[(0,v0%64),(16,v0%64),(16,v0%64+v1-v0),(0,v0%64+v1-v0)])
        a,b=I[i],I[i+1];za,zb=dp(A[i])*e1,dp(A[i+1])*e1;M.quad((a[0],a[1],-za),(a[0],a[1],za),(b[0],b[1],zb),(b[0],b[1],-zb),ALU,(74,72,76))
        for X_,Z_,c in((O,e0,(196,214,228)),(I,e1,(104,104,110))):
            for s in(1,-1):
                p,q=X_[i],X_[i+1];n=unit((-(q[1]-p[1]),q[0]-p[0],0));w=.45;zp,zq=dp(A[i])*Z_*s+.14*s,dp(A[i+1])*Z_*s+.14*s;v=[(p[0]-n[0]*w,p[1]-n[1]*w,zp),(q[0]-n[0]*w,q[1]-n[1]*w,zq),(q[0]+n[0]*w,q[1]+n[1]*w,zq),(p[0]+n[0]*w,p[1]+n[1]*w,zp)];r=cross(sub(v[1],v[0]),sub(v[2],v[0]));M.quad(*(v if r[2]*s>0 else v[::-1]),MET,c)
    # the two glass shafts under the arch, their inner faces upright, belts at every floor
    ysof=lambda x:ic+iy*sqrt(max(0,1-(x/ix)**2))
    for s in(1,-1):
        x0,x1=33,76;pl=rnd(orient([(s*x0,-12),(s*x1,-10),(s*x1,10),(s*x0,12)]),[8,3,3,8] if False else 5,3 if lod else 5,2 if lod else 6,.8)
        pts=[p for p in pl];Q=[]
        n=len(pts);nf=8 if lod else 26
        for i in range(n):
            a,b=pts[i],pts[(i+1)%n]
            ya,yb2=max(yb,ysof(a[0])+1.5),max(yb,ysof(b[0])+1.5)
            if ya<=yb+.1 and yb2<=yb+.1:continue
            l=hypot(b[0]-a[0],b[1]-a[1]);u=max(1,round(l/1.6));nn=(-(b[1]-a[1])/l,0,(b[0]-a[0])/l);M.quad((a[0],yb,a[1]),(b[0],yb,b[1]),(b[0],yb2,b[1]),(a[0],ya,a[1]),20,(130,158,186),[(0,0),(u,0),(u,(yb2-yb)/h),(0,(ya-yb)/h)],nn)
        ply=offset(pts,.22)
        for f in range(1,round(100/ (h*(3 if lod else 1)))):
            y=yb+f*h*(3 if lod else 1)
            for i in range(n):
                a,b=ply[i],ply[(i+1)%n]
                if y<min(ysof(a[0]),ysof(b[0]))-.3:M.quad((a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+.42,b[1]),(a[0],y+.42,a[1]),MET,(52,58,68))
    # podium: a flowing dark brim on three terraces, as the satellite shows it
    px=[(515,275),(560,262),(600,280),(625,320),(660,355),(700,350),(740,365),(770,345),(810,350),(832,385),(822,420),(805,445),(808,490),(780,522),(700,515),(600,505),(500,482),(440,450),(432,405),(470,360),(518,345),(520,310)]
    W=[(729.2+(x-640)*.4544+4,1482+(y-450)*.4544-3) for x,y in px];L=loc(W,HX,HZ,HA)
    def smooth(P,k=2):
        for _ in range(k):P=[q for a,b in zip(P,P[1:]+P[:1]) for q in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]
        return P
    L=smooth(L,1 if lod else 2);wave=lambda x,z:18.2+1.5*sin(x*.045+1)*cos(z*.05)
    def inset(P,d):
        cx=sum(p[0] for p in P)/len(P);cz=sum(p[1] for p in P)/len(P);R=60;return[(cx+(x-cx)*(1-d/R),cz+(z-cz)*(1-d/R)) for x,z in P]
    capy(M,L,wave,ALU,(92,84,88));Lo=inset(L,1.2);n=len(L)
    for i in range(n):j=(i+1)%n;a,b,c,d=L[i],L[j],Lo[i],Lo[j];M.quad((c[0],wave(*a)-2.0,c[1]),(d[0],wave(*b)-2.0,d[1]),(b[0],wave(*b),b[1]),(a[0],wave(*a),a[1]),ALU,(70,62,64))
    capy(M,Lo,lambda x,z:wave(x,z)-2.0,WOOD,(150,120,96),True)
    for d,y0_,y1_,lay in((7,0,5.4,23),(9,6.4,11.2,20),(11,12.2,17.4,20)):
        P=inset(L,d)
        for i in range(n):wall_glass(M,P[i],P[(i+1)%n],y0_,y1_-y0_,1.9,2.6,lay,0,(196,208,216))
        if y1_<17:
            P=inset(L,d-6.2);ring(M,P,y1_-.1,y1_+1.1,GRC,(228,222,212));cap(M,P,y1_+1.0,GRAN,(196,190,180));cap(M,P,y1_-.1,GRC,(214,208,198),True)
    for i in range(0,n,4 if not lod else 5):p=inset(L,3.2)[i];rcol(M,p,0,5.4,.45,CONC,(206,202,194),8)
    # entrance to the city: canopy and doors
    k=max(range(n),key=lambda i:L[i][1]-abs(L[i][0])*.6);p=inset(L,6.6)[k];D=Model('t',0,0,lod);B(D,-9,9,4.6,5.2,-1,6,ALU,WHT,'fltbk');doors(D,-6,6,3.6,.2,8,23,(80,80,84));word1(D,'CRESCENT HOTEL',0,5.35,5.8,1.2,(255,248,230));[rcol(D,(x,5.2),0,4.6,.18,ALU,(200,204,208),6) for x in(-8,8)];graft(M,D,p[0],.05,p[1],0)
    M.sol.append(orient(inset(L,7)))
def math_asin(v):return atan2(v,sqrt(max(0,1-v*v)))
# ================================================================ the old house, front to Keykab Səfərəliyeva street
YS=(255,238,200);YL=(255,252,240);YD=(240,220,180);ZN=(138,142,146);IR=(44,42,44)
def quoin(M,x,y0,y1,z,d=.16,w=.62):
    if M.lod:B(M,x-w/2,x+w/2,y0,y1,z,z+d,ASH,YL,'flt');return
    n=round((y1-y0)/.42)
    for i in range(n):k=w if i%2 else w*.68;B(M,x-k/2,x+k/2,y0+(y1-y0)*i/n+.02,y0+(y1-y0)*(i+1)/n-.02,z,z+d,ASH,YL,'fltb')
def balcony(M,x0,x1,y,z,d=1.25,br=None):
    B(M,x0,x1,y-.22,y,z,z+d,ASH,YL,'fltb');B(M,x0+.1,x1-.1,y-.36,y-.22,z,z+d-.15,ASH,YS,'fltb')
    n=max(2,round((x1-x0)/1.5))
    for i in range(n+1):   # carved brackets
        x=x0+.25+(x1-x0-.5)*i/n;M.poly([(x-.13,y-.36,z+d-.3),(x+.13,y-.36,z+d-.3),(x+.13,y-1.15,z+.02),(x-.13,y-1.15,z+.02)][::-1],ASH,YL)
        for s in(-1,1):t=[(x+s*.13,y-.36,z),(x+s*.13,y-.36,z+d-.3),(x+s*.13,y-1.15,z+.02)];both(M,t,ASH,YS)
    if M.lod:
        both(M,[(x0,y+.45,z+d-.05),(x1,y+.45,z+d-.05),(x1,y+.95,z+d-.05),(x0,y+.95,z+d-.05)],MET,IR);return
    for yy in(.08,.98):B(M,x0,x1,y+yy,y+yy+.05,z+d-.08,z+d-.03,MET,IR);[B(M,x-.025,x+.025,y+yy,y+yy+.05,z,z+d-.03,MET,IR) for x in(x0+.03,x1-.03)]
    k=round((x1-x0)/.17)
    def f(Q):both(Q,[(-.016,.1,0),(.016,.1,0),(.016,.98,0),(-.016,.98,0)],MET,IR);both(Q,[(-.05,.45,.01),(0,.36,.05),(.05,.45,.01),(0,.6,.05)],MET,IR)
    m=M.mod(('bal',),f)
    for i in range(k+1):M.put(m,x0+(x1-x0)*i/k,y,z+d-.055,0)
    for i in range(round(d/.17)):
        for x in(x0+.03,x1-.03):M.put(m,x,y,z+.1+i*.17,pi/2)
def win(M,x,y,w,h,z,arch=0,pair=False,sill=True):
    """white window with a stone frame, laid on the wall"""
    B(M,x-w/2-.22,x+w/2+.22,y-.02,y+h+(.0 if arch else .24),z,z+.12,ASH,YL,'flt')
    if arch:
        n=5 if M.lod else 9;P=[(x+cos(pi*i/n)*(w/2+.22),y+h+sin(pi*i/n)*(arch+.22),z+.12) for i in range(n+1)];M.poly(P,ASH,YL,None,(0,0,1));P=[(x+cos(pi*i/n)*(w/2),y+h+sin(pi*i/n)*arch,z+.14) for i in range(n+1)];M.poly(P,22,(210,220,226),[(.5+cos(pi*i/n)*.48,.02+sin(pi*i/n)*.9) for i in range(n+1)],(0,0,1))
    G_(M,x-w/2,x+w/2,y,y+h,z+.14,22,1,1,(210,220,226))
    if not M.lod:
        W_=(246,246,242)
        for a,b,c,d in((x-w/2,x-w/2+.09,y,y+h),(x+w/2-.09,x+w/2,y,y+h),(x-w/2,x+w/2,y,y+.09),(x-w/2,x+w/2,y+h-.08,y+h),(x-.045,x+.045,y,y+h),(x-w/2,x+w/2,y+h*.68,y+h*.68+.07)):M.quad((a,c,z+.17),(b,c,z+.17),(b,d,z+.17),(a,d,z+.17),PLAS,W_,None,(0,0,1))
        B(M,x-.16,x+.16,y+h+(arch or .0)+.05,y+h+(arch or 0)+.42,z+.1,z+.24,ASH,YL)
    if sill:B(M,x-w/2-.3,x+w/2+.3,y-.2,y-.02,z,z+.24,ASH,YL,'fltb')
def gable(M,x0,x1,z,y,prof,c=YS,back=.7):
    """a stepped and curved gable: prof is a list of (share of the half width, height)"""
    m=(x0+x1)/2;w=(x1-x0)/2;R=[(m+w*a,y+b) for a,b in prof];P=R+[(2*m-a,b) for a,b in R[::-1]];ps=[];[ps.append(p) for p in P if not ps or p!=ps[-1]]
    ps=[(x1,y)]+[p for p in ps]+[(x0,y)] if ps[0]!=(x1,y) else ps
    q=[(a,-b) for a,b in ps];k=len(M.P)
    for zz,n in((z,1),(z-back,-1)):
        k=len(M.P)
        for a,b in ps:M.P.append((a,b,zz));M.N.append((0,0,n));M.U.append((a/TILE[ASH],b/TILE[ASH]));M.L.append(ASH);M.C.append(c)
        for a,b,d in ear(ps):
            A,B_,C=ps[a],ps[b],ps[d];up=(B_[0]-A[0])*(C[1]-A[1])-(B_[1]-A[1])*(C[0]-A[0])>0;M.I+=[k+a,k+b,k+d] if up==(n>0) else [k+a,k+d,k+b]
    for a,b in zip(ps,ps[1:]):   # coping stones
        if hypot(a[0]-b[0],a[1]-b[1])<.01 or (abs(a[1]-y)<.01 and abs(b[1]-y)<.01):continue
        M.quad((a[0],a[1],z+.14),(a[0],a[1],z-back-.1),(b[0],b[1],z-back-.1),(b[0],b[1],z+.14),ASH,YL)
        t=unit((b[0]-a[0],b[1]-a[1],0));nx,ny=t[1]*-1,t[0];w=.24;M.quad((b[0],b[1],z+.14),(b[0]+nx*w,b[1]+ny*w,z+.14),(a[0]+nx*w,a[1]+ny*w,z+.14),(a[0],a[1],z+.14),ASH,YL) if ny<0 or 1 else 0
        M.quad((a[0],a[1],z+.14),(a[0]+nx*w,a[1]+ny*w,z+.14),(b[0]+nx*w,b[1]+ny*w,z+.14),(b[0],b[1],z+.14),ASH,YL)
def oldh(M):
    lod=M.lod;X0,X1=-34.5,35;D=-13.5;yb,y1,y2,yc=1.1,1.5,5.75,9.9
    # body, plinth, belts, cornice
    P=orient([(X0,0),(X1,0),(X1,D),(X0,D)]);ring(M,P,-1.2,yb,OLD,(236,220,190));ring(M,P,yb,yc,ASH,YS)
    for y,h,d in((yb,.22,.14),(y2-.55,.3,.18),(yc-.55,.25,.22),(yc-.3,.3,.42)):
        for i,a,b,l,an in edges(P):slab(M,a,b,-d,l+d,y,y+h,0,d,ASH,YL)
    if not lod:
        for x in lin(X0+.6,X1-.6,round((X1-X0)/.75)):B(M,x-.13,x+.13,yc-.72,yc-.5,0,.34,ASH,YL,'flb')
    # mansard of grey metal: steep skirt, then a flat hip
    e=.55;a=[(X0-e,D-e),(X1+e,D-e),(X1+e,e),(X0-e,e)];s=2.5;y3,y4=yc+3.5,yc+5.0
    A=[(X0-e,yc,e),(X1+e,yc,e),(X1+e,yc,D-e),(X0-e,yc,D-e)];Bb=[(X0+s-e,y3,-s+e),(X1-s+e,y3,-s+e),(X1-s+e,y3,D+s-e),(X0+s-e,y3,D+s-e)];mz=(D)/2;C=[(X0+7,y4,mz),(X1-7,y4,mz)]
    for i in range(4):j=(i+1)%4;M.quad(A[i],A[j],Bb[j],Bb[i],ALU,ZN)
    M.quad(Bb[0],Bb[1],C[1],C[0],ALU,(150,154,158));M.quad(Bb[2],Bb[3],C[0],C[1],ALU,(150,154,158));M.poly([Bb[1],Bb[2],C[1]],ALU,(144,148,152));M.poly([Bb[3],Bb[0],C[0]],ALU,(144,148,152))
    if not lod:   # standing seams
        for x in lin(X0+1.5,X1-1.5,58):f=lambda y:e-(y-yc)/(y3-yc)*(s);M.quad((x-.03,yc,e+.06),(x+.03,yc,e+.06),(x+.03,y3,e-s+.06),(x-.03,y3,e-s+.06),MET,(112,116,120))
    # arched dormers on the street
    def dorm(x):
        z=.15;w=.95;B(M,x-w,x+w,yc+.55,yc+2.0,-2.6,z,PLAS,(236,234,226),'fl');n=5 if lod else 10
        for i in range(n):
            t,u=pi*i/n,pi*(i+1)/n;p,q=(x+cos(t)*(w+.18),yc+2.0+sin(t)*.85),(x+cos(u)*(w+.18),yc+2.0+sin(u)*.85);M.quad((p[0],p[1],z+.15),(p[0],p[1],-3.2),(q[0],q[1],-3.2),(q[0],q[1],z+.15),ALU,(122,126,130));M.poly([(x,yc+2.0,z),(p[0],p[1],z),(q[0],q[1],z)],PLAS,(236,234,226),None,(0,0,1))
        G_(M,x-.62,x+.62,yc+.75,yc+2.15,z+.04,22,1,1,(200,210,216));
        if not lod:[B(M,x+v-.04,x+v+.04,yc+.75,yc+2.15,z+.04,z+.09,PLAS,(246,246,242),'f') for v in(-.6,0,.6)]
    for x in(-20.5,-13.5,13.2,18.6,-27.0+0):dorm(x) if x!=-27 else None
    dorm(-9.2) if False else None
    for x,z in((-23,-8),(-8.5,-9),(12,-8),(22,-9)):
        B(M,x-.55,x+.55,yc+1.5,y4+1.9,z-.45,z+.45,ASH,YS);B(M,x-.7,x+.7,y4+1.9,y4+2.15,z-.6,z+.6,ASH,YL)
    # ---- projections with gables
    pz=.75
    def proj(x0,x1,h):
        B(M,x0,x1,-1.2,yb,-.1,pz,OLD,(236,220,190),'fl');B(M,x0,x1,yb,h,-.1,pz,ASH,YS,'fl')
        for y,hh,d in((yb,.22,.14),(y2-.55,.3,.18),(yc-.55,.25,.2),(yc-.3,.3,.32)):B(M,x0-d,x1+d,y,y+hh,0,pz+d,ASH,YL,'fltb')
        for x in(x0+.31,x1-.31):quoin(M,x,yb+.25,y2-.6,pz);quoin(M,x,y2-.2,yc-.6,pz)
    # centre: gateway for carriages, wide balcony, small windows in a row, triangular top
    c0,c1=-6.5,6.5;proj(c0,c1,yc)
    gable(M,c0,c1,pz,yc,[(1,0),(1,1.0),(.8,1.0),(.8,2.0),(.72,2.25),(.6,2.35),(.6,3.5),(.42,3.5),(.42,4.1),(0,5.9)])
    n=6 if lod else 14;gw=2.0;gh=2.5;arch=[(cos(pi*i/n)*gw,gh+sin(pi*i/n)*1.75) for i in range(n+1)];M.poly([(gw,-.2,pz+.05)]+[(a,b,pz+.05) for a,b in arch]+[(-gw,-.2,pz+.05)],24,(120,112,104),[(0,0)]*(n+3),(0,0,1))
    for p,q in zip(arch,arch[1:]):
        k=1.24;v=[(p[0],p[1],pz+.2),(p[0]*k,gh+(p[1]-gh)*k,pz+.2),(q[0]*k,gh+(q[1]-gh)*k,pz+.2),(q[0],q[1],pz+.2)];M.quad(*v,ASH,YL)
    for s in(-1,1):B(M,s*gw-(.0 if s>0 else .48),s*gw+(.48 if s>0 else 0),-.6,gh,pz,pz+.2,ASH,YL,'fl')
    if not lod:   # leaves of the iron gate
        for x in lin(-gw+.1,gw-.1,14):B(M,x-.03,x+.03,0,gh+.2,pz+.08,pz+.13,MET,IR,'fl')
        for y in(.3,1.4,gh):B(M,-gw,gw,y,y+.07,pz+.08,pz+.14,MET,IR,'ftb')
    for x in(-4.4,4.4):win(M,x,2.3,1.1,2.1,pz)
    balcony(M,-4.6,4.6,y2,pz,1.45)
    for x in(-3.3,-1.1,1.1,3.3):win(M,x,y2+.05,1.0,2.5,pz,.0,False,False)
    balcony(M,-1.6,1.6,yc+.35,pz,1.0);win(M,0,yc+.4,1.0,1.75,pz,.4,False,False);[win(M,x,yc+.75,.62,1.3,pz) for x in(-2.6,2.6)]
    # north end: scroll parapet, balcony, segmental window
    n0,n1=24.6,35;proj(n0,n1,yc)
    gable(M,n0,n1,pz,yc,[(1,0),(1,.9),(.88,.95),(.78,1.25),(.7,1.8),(.66,2.4),(.56,2.7),(.42,3.3),(.22,3.75),(0,3.9)])
    m=(n0+n1)/2;[win(M,x,2.1,1.35,2.5,pz) for x in(m-2.6,m+2.6)];win(M,m,2.1,1.35,2.5,pz);win(M,m,y2+.1,2.7,2.2,pz,.75,False,False);balcony(M,m-2.6,m+2.6,y2,pz,1.3);[win(M,x,y2+.75,.85,2.1,pz) for x in(m-3.7,m+3.7)];win(M,m,yc+.7,.9,1.1,pz,.45)
    # south end at the avenue: gable and the round turret with its helmet
    s0,s1=X0+3.4,-24.2;proj(s0,s1,yc)
    gable(M,s0,s1,pz,yc,[(1,0),(1,.9),(.84,1.0),(.74,1.6),(.7,2.4),(.5,2.5),(.44,3.2),(.2,3.7),(0,3.75)]);m=(s0+s1)/2;[win(M,x,y2+.7,1.0,2.3,pz) for x in(m-1.6,m+1.6)];win(M,m,yc+.75,.8,1.2,pz,.4)
    tx,tz,R=X0+1.2,-.8,3.1;k=10 if lod else 20
    def drum(prof,lay,c,kk=k):
        for (r0,h0),(r1,h1) in zip(prof,prof[1:]):
            for i in range(kk):t,u=2*pi*i/kk,2*pi*(i+1)/kk;M.quad((tx+cos(u)*r0,h0,tz+sin(u)*r0),(tx+cos(t)*r0,h0,tz+sin(t)*r0),(tx+cos(t)*r1,h1,tz+sin(t)*r1),(tx+cos(u)*r1,h1,tz+sin(u)*r1),lay,c) if r1>.02 or r0>.02 else 0
    drum([(R,-1.2),(R,yb)],OLD,(236,220,190));drum([(R,yb),(R,13.0)],ASH,YS)
    for y,h in((yb,.22),(y2-.55,.3),(yc-.5,.4),(12.6,.4)):drum([(R,y),(R+.25,y),(R+.25,y+h),(R,y+h)],ASH,YL)
    drum([(R+.45,13.0),(R+.5,13.15),(R+.05,13.9),(R-.1,14.7),(R+.25,15.5),(R+.1,16.4),(R-.7,17.4),(1.35,18.2),(.62,18.7),(.55,19.3),(.75,19.7),(.35,20.3),(.1,20.8),(.03,23.2)],ALU,(150,156,162));drum([(.24,21.2),(.3,21.45),(.05,21.7)],MET,(214,190,110),6)
    W_=Model('t',0,0,lod);win(W_,0,0,.95,2.3,0,.0,False,True);W2=Model('t',0,0,lod);win(W2,0,0,.8,1.5,0,.4)
    for t in(.55,1.35,2.15,2.95):   # windows round the turret: angles measured from east to the front
        an=pi/2-t;graft(M,W_,tx+cos(t)*(R-.02),y2+.7,tz+sin(t)*(R-.02),an);graft(M,W_,tx+cos(t)*(R-.02),1.95,tz+sin(t)*(R-.02),an);graft(M,W2,tx+cos(t)*(R-.02),10.4,tz+sin(t)*(R-.02),an)
    # ---- walls between: paired tall windows above, single below, little cellar windows, shop with slats
    xs=[-22.0,-18.6,-15.2,-11.8,-8.6]
    for x in xs:
        for d in(-.62,.62):win(M,x+d,y2+.7,.88,2.5,0,.0,False,False)
        B(M,x-1.5,x+1.5,y2+.5,y2+.68,0,.26,ASH,YL,'fltb')
    B(M,-23.4,-7.4,0.35,4.75,.02,.45,PLAS,(176,132,92),'flt')   # shop front clad with slats
    if not lod:[B(M,x,x+.09,.35,4.75,.45,.53,PLAS,(150,108,74),'fl') for x in lin(-23.3,-7.6,62)]
    for a,b in((-22.6,-19.2),(-18.6,-16.4),(-13.9,-11.6),(-11.0,-8.0)):G_(M,a,b,1.1,4.0,.56,23,2,1);[B(M,p,q,r_,s_,.54,.66,MET,(52,48,46),'fltb') for p,q,r_,s_ in((a,b,1.0,1.12),(a,b,3.95,4.08),(a,a+.09,1.1,4),(b-.09,b,1.1,4))]
    doors(M,-16.0,-14.3,2.9,.58,2,23,(52,48,46),1.0);B(M,-23.4,-7.4,4.1,4.75,.5,.72,MET,(48,44,44),'fltb');word1(M,'FILLET HOUSE',-15.4,4.22,.74,.42,(255,236,200))
    for i in range(6):B(M,-16.6-.0,-13.7,-1.0,1.0-i*.167,.5+.32*i,.5+.32*(i+1),GRAN,(176,170,160),'flt')
    balcony(M,-23.2,-7.6,y2-.05,0,1.2)
    for i,x in enumerate((9.0,12.3,15.6,18.9,22.2)):
        for d in(-.62,.62):win(M,x+d,y2+.7,.88,2.5,0,.0,False,False)
        B(M,x-1.5,x+1.5,y2+.5,y2+.68,0,.26,ASH,YL,'fltb');win(M,x,1.95,1.25,2.55,0)
        if not lod:quoin(M,x-1.05,2.0,4.5,0,.1,.36);quoin(M,x+1.05,2.0,4.5,0,.1,.36)
        G_(M,x-.45,x+.45,.25,.8,.05,24,1,1);B(M,x-.55,x+.55,.8,.92,0,.12,OLD,(206,182,134),'fltb')
    for x in(-24.0,-6.9,6.9,24.2):rcol(M,(x,.12),0,yc-.6,.07,MET,(150,150,146),6)
    # sides and back
    for y,h in((1.95,2.4),(y2+.7,2.5)):
        for z in(-4,-9.5):win_side(M,X0 if False else X1,z,y,h)
        S=Model('t',0,0,lod);[win(S,x,y,1.05,h,0) for x in lin(-31,32,14)];graft(M,S,0,0,D,pi)
    for z in(.0,D):quoin_side(M,X1,z)
    # north: low stone wall, gate posts, tree
    B(M,X1,X1+9,-.6,2.0,-1.0,-.55,OLD,(214,190,140));B(M,X1,X1+9,2.0,2.15,-1.1,-.45,ASH,YL,'fltbk')
    for x in(X1+3.2,X1+6.6):B(M,x-.4,x+.4,-.6,3.1,-1.2,-.4,ASH,YS);B(M,x-.52,x+.52,3.1,3.35,-1.3,-.3,ASH,YL,'fltbk')
    B(M,X1+3.6,X1+6.2,0,2.6,-.82,-.76,MET,(70,58,48),'fltk');tree(M,X1+5,-5,8.5,2.6)
    pave(M,X0-4,X1+9,-.5,5.2,.12,GRAN,(176,170,160));M.sol.append(P);M.sol.append(orient([(s0,0),(s0,pz),(s1,pz),(s1,0)]));M.sol.append([(tx+cos(-2*pi*i/10)*R,tz+sin(-2*pi*i/10)*R) for i in range(10)][::-1] if False else orient([(tx+cos(2*pi*i/10)*R,tz+sin(2*pi*i/10)*R) for i in range(10)]))
def win_side(M,x,z,y,h):
    S=Model('t',0,0,M.lod);win(S,0,0,1.05,h,0);graft(M,S,x,y,z,pi/2)
def quoin_side(M,x,z):
    S=Model('t',0,0,M.lod);quoin(S,-.32 if z>-1 else .32,1.35,9.2,0);graft(M,S,x,0,z,pi/2)
SPEC={'pbmall':(pbmall,RX,RZ,RA,[491,2821]),'pbt1':(pbt1,993,1062,0,[441,485,7176]),'pbt2':(pbt2,1165.7,945.2,0,[8068]),
 'cmall':(cmall,CX,CZ,CA,[7710]),'cplace':(cplace,767,1236,.1,[]),'ccity':(ccity,671.5,1279.5,0,[8422]),'chotel':(chotel,HX,HZ,HA,[]),'oldh':(oldh,769.5,1130,T_(.99,-.13),[])}
def make(n,lod):
    f,x,z,a,_=SPEC[n];M=Model(n,x,z,lod);f(M)
    for q in M.sol:
        if len(q)>4 or abs(area(q))>60:ring(M,offset(q,-.06),-3.6,.06,GRAN,(150,146,140))
    if a:F=M;M=Model(n,x,z,lod);graft(M,F,0,0,0,a)
    return M
NAMES=list(SPEC)
if __name__=='__main__':
    import sys
    for n in sys.argv[1:] or NAMES:
        for l in(0,1):M=make(n,l);print(n,l,len(M.I)//3,sum(len(M.mlist[q[0]].I)//3 for q in M.inst),[len(q) for q in M.sol][:4],flush=True)
