"""Прокатный самокат: одна модель, три расцветки (JET, WINGZ, Bolt).
   python3 tools/blender/sk.py            -> public/scoot.json (для игры)
   в Blender: открыть и запустить этот же файл (Text Editor -> Run Script) — три самоката встанут рядом.
   Оси: x вперёд, y вверх, z вправо, метры."""
import math,json,os,sys
BRANDS={'JET':{'body':'#1f6fe0','acc':'#0f4fb4','text':'#ffffff'},'WINGZ':{'body':'#23272c','acc':'#f2622e','text':'#ff7a3d'},'Bolt':{'body':'#2fb572','acc':'#1c8f57','text':'#ffffff'}}
MAT={'body':None,'acc':None,'rub':'#17191b','dark':'#2b2f33','met':'#9aa1a6','leg':'#5b6166','lamp':'#fff6dc','red':'#d61f26','amb':'#f08a1c','scr':'#0c1a22','plate':'#f1f1ee'}
def add(a,b):return[a[i]+b[i] for i in range(3)]
def sub(a,b):return[a[i]-b[i] for i in range(3)]
def mul(a,k):return[v*k for v in a]
def dot(a,b):return sum(a[i]*b[i] for i in range(3))
def crs(a,b):return[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def nor(a):
    l=math.sqrt(dot(a,a)) or 1;return[v/l for v in a]
class M:
    def __init__(s,lo):s.g={};s.lo=lo
    def part(s,m,front=0):return s.g.setdefault((m,front),([],[],[]))  # точки, индексы, (подпись: uv)
    def mesh(s,m,P,F,front=0):
        p,i,_=s.part(m,front);o=len(p);p.extend(P);i.extend([[a+o for a in f] for f in F])
    def n(s,k):return max(4,int(round(k*(.45 if s.lo else 1))))
    def sweep(s,m,path,R,seg=12,front=0,sq=0,up=(0,0,1),cap=1,round_=0):
        """трубка вдоль линии; R: радиус или (вдоль up, поперёк) у каждой точки; sq: насколько сечение квадратное"""
        seg=s.n(seg)
        if s.lo and len(path)>4:path,R=path[::2]+([path[-1]] if len(path)%2==0 else []),(R if not isinstance(R,list) else R[::2]+([R[-1]] if len(R)%2==0 else []))
        N=len(path);R=R if isinstance(R,list) else [R]*N;P=[];F=[]
        rings=[]
        for k in range(N):
            t=nor(sub(path[min(N-1,k+1)],path[max(0,k-1)]));u=nor(sub(up,mul(t,dot(up,t))));v=crs(t,u);r=R[k];a,b=(r if isinstance(r,(tuple,list)) else (r,r))
            rings.append((path[k],t,u,v,a,b))
        if round_ and not s.lo:
            p,t,u,v,a,b=rings[0];q=rings[-1];e=round_
            rings=[(add(p,mul(t,-e)),t,u,v,a-e,b-e),(add(p,mul(t,-e*.3)),t,u,v,a-e*.3,b-e*.3)]+rings+[(add(q[0],mul(q[1],e*.3)),q[1],q[2],q[3],q[4]-e*.3,q[5]-e*.3),(add(q[0],mul(q[1],e)),q[1],q[2],q[3],q[4]-e,q[5]-e)]
        for p,t,u,v,a,b in rings:
            for j in range(seg):
                w=2*math.pi*(j+.5*(sq>0))/seg;c,d=math.cos(w),math.sin(w)
                if sq:
                    k=(abs(c)**(2+sq)+abs(d)**(2+sq))**(-1/(2+sq));c*=k;d*=k
                P.append(add(p,add(mul(u,a*c),mul(v,b*d))))
        for k in range(len(rings)-1):
            for j in range(seg):
                a,b=k*seg+j,k*seg+(j+1)%seg;F.append([a,b,b+seg,a+seg])
        s.mesh(m,P,F,front)
        if cap:
            for k,rev in ((0,1),(len(rings)-1,0)):
                q=P[k*seg:(k+1)*seg];s.mesh(m,q,[list(range(seg))[::-1] if rev else list(range(seg))],front)
    def lathe(s,m,c,prof,seg=28,front=0):
        """тело вращения вокруг оси z; prof: (радиус, z)"""
        seg=max(10,s.n(seg));P=[];F=[];n=len(prof)
        for j in range(seg):
            w=2*math.pi*j/seg
            for r,z in prof:P.append([c[0]+r*math.cos(w),c[1]+r*math.sin(w),c[2]+z])
        for j in range(seg):
            for k in range(n-1):
                a=j*n+k;b=((j+1)%seg)*n+k;F.append([a,b,b+1,a+1])
        s.mesh(m,P,F,front)
    def box(s,m,c,d,front=0,tilt=0):
        x,y,z=[v/2 for v in d];Q=[[-x,-y,z],[x,-y,z],[x,y,z],[-x,y,z],[x,-y,-z],[-x,-y,-z],[-x,y,-z],[x,y,-z]];C,S=math.cos(tilt),math.sin(tilt)
        Q=[[c[0]+p[0]*C-p[1]*S,c[1]+p[0]*S+p[1]*C,c[2]+p[2]] for p in Q]
        for f in ([0,1,2,3],[4,5,6,7],[3,2,7,6],[5,4,1,0],[1,4,7,2],[5,0,3,6]):s.mesh(m,[Q[i] for i in f],[[0,1,2,3]],front)
WR=.125;RX,FX_=-.47,.47;TOP=(.305,1.115);AX=nor([TOP[0]-FX_,TOP[1]-WR,0])      # ось руля
def onax(k,f=0):return[FX_+AX[0]*k+AX[1]*f,WR+AX[1]*k-AX[0]*f,0]                     # k: вдоль оси от колеса, f: вперёд от неё
def build(lo=0):
    s=M(lo)
    # колёса
    for x,fr in ((RX,0),(FX_,1)):
        c=[x,WR,0];s.lathe('rub',c,[(.092,-.024),(.112,-.027),(.121,-.018),(.125,0),(.121,.018),(.112,.027),(.092,.024)] if not lo else [(.092,-.025),(.125,-.012),(.125,.012),(.092,.025)],36,fr)
        for z in (-1,1):
            s.lathe('dark',c,[(.094,z*.022),(.086,z*.016),(.052,z*.02),(.046,z*.032),(0,z*.034)][::z],30,fr)
            if not lo:s.lathe('met',c,[(.016,z*.034),(.015,z*.052),(0,z*.053)][::z],10,fr)
    # дека: корпус, резиновый коврик, нижняя крышка
    y=.128;s.sweep('body',[[-.36,y,0],[-.33,y,0],[.24,y,0],[.29,y+.008,0]],[(.066,.03),(.08,.036),(.08,.036),(.056,.036)],20,sq=5,round_=.008)
    s.sweep('dark',[[-.31,.088,0],[.22,.088,0]],(.062,.012),12,sq=6)
    s.box('rub',[-.045,.1655,0],[.56,.006,.146])
    if not lo:
        for k in range(9):s.box('dark',[-.045,.1692,-.056+.014*k],[.53,.002,.005])
        for z in (-1,1):
            s.box('amb',[-.29,.128,z*.0745],[.05,.014,.008]);s.box('amb',[.20,.128,z*.0775],[.05,.014,.008])
    # задняя вилка и крыло
    for z in (-1,1):s.sweep('body',[[-.33,.125,z*.05],[-.40,.127,z*.05],[RX,WR,z*.048]],[(.012,.03),(.011,.026),(.009,.02)],10,sq=3,round_=.004)
    def arc(cx,r,a0,a1,n):return[[cx+r*math.cos(math.radians(a0+(a1-a0)*i/(n-1))),WR+r*math.sin(math.radians(a0+(a1-a0)*i/(n-1))),0] for i in range(n)]
    s.sweep('rub',arc(RX,.147,42,178,11),(.036,.006),10,sq=4)
    s.sweep('rub',[[-.36,.158,0],[-.365,.215,0]],(.03,.014),8,sq=3)
    s.box('red',[RX-.139,WR+.066,0],[.016,.026,.05],tilt=-.42)
    s.box('plate',[RX-.158,WR+.008,0],[.006,.075,.085],tilt=.12)
    # подножка
    s.sweep('leg',[[-.10,.098,-.055],[-.115,.05,-.12],[-.12,.006,-.165]],[.009,.0085,.008],8)
    if not lo:s.sweep('leg',[[-.121,.012,-.160],[-.122,.002,-.172]],.013,8)
    # шея: от деки к рулевой колонке
    a=onax(.235);s.sweep('body',[[.22,.134,0],[.29,.15,0],[.345,.205,0],[.385,.285,0],[a[0]-.012,a[1]-.005,0]],[(.052,.034),(.046,.036),(.038,.038),(.034,.036),(.033,.034)],16,sq=2.4)
    s.sweep('acc',[onax(.175),onax(.29)],.0385,18,round_=.004)
    # вилка и переднее крыло
    for z in (-1,1):s.sweep('body',[[FX_,WR,z*.047],onax(.07,.004)[:2]+[z*.05],onax(.15,.004)[:2]+[z*.046],onax(.178)[:2]+[z*.02]],[(.009,.022),(.011,.024),(.014,.026),(.018,.028)],10,1,sq=2,round_=.004)
    s.sweep('rub',arc(FX_,.145,20,150,10),(.034,.0055),10,1,sq=4)
    # стойка, на ней подпись
    s.sweep('body',[onax(.29),onax(.34),onax(.60),onax(.93),onax(.975)],[.036,.0345,.033,.031,.031],20,1,round_=.003)
    s.sweep('acc',[onax(.315),onax(.335)],.0375,20,1);s.sweep('acc',[onax(.875),onax(.90)],.0345,20,1)
    # фара
    s.sweep('rub',[onax(.80,.028),onax(.80,.062)],(.026,.032),14,1,sq=2);s.sweep('lamp',[onax(.80,.0615),onax(.80,.066)],(.021,.026),14,1,sq=2)
    # руль: труба, ручки, ручка тормоза, звонок, экран, держатель телефона
    h=onax(1.0);hx,hy=h[0],h[1];bar=[[hx-.035,hy+.028,-.245],[hx-.022,hy+.028,-.15],[hx,hy+.022,-.06],[hx,hy+.022,.06],[hx-.022,hy+.028,.15],[hx-.035,hy+.028,.245]]
    s.sweep('dark',bar,.0135,12,1,up=(0,1,0))
    s.sweep('dark',[onax(.965),onax(1.03)],(.034,.036),16,1,sq=2,round_=.006)
    for z in (-1,1):
        g=[[hx-.0365,hy+.028,z*.252],[hx-.0235,hy+.028,z*.142]];s.sweep('rub',g,.0185,14,1,up=(0,1,0),round_=.003)
        s.sweep('acc',[[hx-.0215,hy+.028,z*.138],[hx-.020,hy+.028,z*.128]],.0195,14,1,up=(0,1,0))
        s.sweep('met',[[hx+.004,hy+.022,z*.112],[hx+.032,hy+.016,z*.135],[hx+.022,hy+.012,z*.225]],[(.008,.005),(.007,.0045),(.006,.004)],8,1,up=(0,1,0))
    s.box('dark',[hx+.004,hy+.043,0],[.075,.022,.088],1,tilt=.42);s.box('scr',[hx-.0005,hy+.0545,0],[.058,.003,.066],1,tilt=.42)
    if not lo:
        s.lathe('met',[hx-.004,hy+.05,.098],[(.017,-.012),(.017,.004),(.011,.012),(0,.014)],14,1)
        s.sweep('rub',[[hx+.03,hy+.015,.10],[hx+.058,hy-.05,.05],[hx+.045,hy-.17,.022],onax(.80,.036)[:2]+[.012]],.0042,6,1)
        s.sweep('rub',[[hx+.03,hy+.015,-.10],[hx+.062,hy-.06,-.05],[hx+.048,hy-.2,-.022],onax(.74,.034)[:2]+[-.008]],.0042,6,1)
        s.box('scr',onax(.70,-.034),[.004,.052,.036],1,tilt=math.atan2(-AX[0],AX[1]));s.box('plate',onax(.70,-.0365),[.002,.036,.030],1,tilt=math.atan2(-AX[0],AX[1]))
    # подписи: на стойке слева и справа, на деке слева и справа. uv: u вдоль слова, v поперёк
    p,f,uv=s.part('lab',1)
    for z in (-1,1):
        K=6 if not lo else 3;o=len(p);r=.0352
        for i in range(2):
            for j in range(K+1):
                w=math.radians(-62+124*j/K);q=onax((.38,.78)[i],math.sin(w)*r);p.append([q[0],q[1],z*math.cos(w)*r]);uv.append([i,(j/K if z<0 else 1-j/K)])
        for j in range(K):
            a=[o+j,o+j+1,o+K+2+j,o+K+1+j];f.append(a[::-1] if z<0 else a)
    p,f,uv=s.part('lab',0)
    for z in (-1,1):
        o=len(p)
        for u,v in ((0,0),(1,0),(1,1),(0,1)):p.append([(-.17+.30*u)*(1 if z>0 else 1)+(0 if z>0 else 0),.108+.04*v,z*.0815]);uv.append([u if z>0 else 1-u,v])
        f.append([o,o+1,o+2,o+3] if z>0 else [o+3,o+2,o+1,o])
    return s
def orient(s): pass
def tri(s):
    """грани -> треугольники с гладкими нормалями внутри каждой части"""
    out={}
    for (m,fr),(P,F,uv) in s.g.items():
        N=[[0,0,0] for _ in P];I=[]
        for f in F:
            for k in range(1,len(f)-1):
                a,b,c=f[0],f[k],f[k+1];n=crs(sub(P[b],P[a]),sub(P[c],P[a]))
                if dot(n,n)<1e-16:continue
                I+=[a,b,c]
                for q in (a,b,c):N[q]=add(N[q],n)
        out[f'{m}.{fr}']={'p':[round(v*1e4) for q in P for v in q],'n':[round(v*127) for q in N for v in nor(q)],'i':I,**({'u':[round(v,3) for q in uv for v in q]} if uv else {})}
    return out
def game(dst):
    d={'brands':BRANDS,'mat':MAT,'ax':[*AX[:2]],'piv':[FX_,WR],'hi':tri(build(0)),'lo':tri(build(1)),'spots':json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scoot_spots.json')))}
    json.dump(d,open(dst,'w'),separators=(',',':'));return{k:sum(len(v['i'])//3 for v in d[k].values()) for k in('hi','lo')}
def blender():
    import bpy
    def lin(h):return tuple(((int(h[i:i+2],16)/255)**2.2) for i in (1,3,5))+(1,)
    col=bpy.data.collections.new('Самокаты');bpy.context.scene.collection.children.link(col);s=build(0)
    def mt(n,c,r,me=0,e=0):
        m=bpy.data.materials.new(n);m.use_nodes=True;b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=lin(c);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=me
        if e:b.inputs['Emission Color'].default_value=lin(c);b.inputs['Emission Strength'].default_value=e
        return m
    for k,(name,B) in enumerate(BRANDS.items()):
        root=bpy.data.objects.new('Самокат '+name,None);col.objects.link(root);root.location=(0,k*.9,0)
        for (m,fr),(P,F,uv) in s.g.items():
            if m=='lab':continue
            me=bpy.data.meshes.new(f'{name} {m}');me.from_pydata([(p[0],-p[2],p[1]) for p in P],[],F);me.update();me.shade_smooth() if hasattr(me,'shade_smooth') else None
            me.materials.append(mt(f'{name} {m}',MAT[m] or B[m],{'rub':.9,'met':.3,'body':.35,'acc':.35}.get(m,.5),.9 if m=='met' else 0,3 if m=='lamp' else 0))
            o=bpy.data.objects.new(f'{name} {m} {"руль" if fr else "дека"}',me);col.objects.link(o);o.parent=root
        ang=math.atan2(AX[1],AX[0])
        for z in (-1,1):
            c=bpy.data.curves.new('Надпись '+name,'FONT');c.body=name;c.size=.066;c.align_x='CENTER';c.align_y='CENTER';c.materials.append(mt('Надпись '+name,B['text'],.4));o=bpy.data.objects.new('Надпись '+name,c);col.objects.link(o);o.parent=root;q=onax(.58)
            from mathutils import Matrix
            t=(AX[0],0,AX[1]);n=(0,-z,0);u=(n[1]*t[2]-n[2]*t[1],n[2]*t[0]-n[0]*t[2],n[0]*t[1]-n[1]*t[0]);o.matrix_local=Matrix(((t[0],u[0],n[0],q[0]),(t[1],u[1],n[1],-z*.036),(t[2],u[2],n[2],q[1]),(0,0,0,1)))
if __name__=='__main__':
    try:
        import bpy;IN=1
    except ImportError:IN=0
    if IN:blender()
    else:print(game(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','public','scoot.json')))
