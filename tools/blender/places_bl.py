"""Дома вне Нефтчиляра, сделанные прямо в Blender (bpy): сетки, фаски, повторы (Array), объёмные буквы, текстуры общего атласа игры (public/lm/c.jpg).
   python places_bl.py            собрать модели, places.blend и картинки
   затем  python places_pk.py     переложить их в public/lm (near15, far, list) и public/m/lm/f
Нужны: pip install bpy numpy.  Слой атласа записан в имени материала: L05 = панели, L10 = травертин, L23 = витрина с комнатой за стеклом.
Название и место «Metro Ticarət Mərkəzi» настоящие, вид и размеры примерные: фотографий не было."""
import bpy,math,os,sys
from mathutils import Vector
HERE=os.path.dirname(os.path.abspath(__file__));PUB=os.path.join(HERE,'..','..','public')
TILE=[2.4,3,1,1.8,3,2.4,1,4,2,2,2.4,3,2.4,1,2,3]
ASH,OLD,GRC,GRAN,PLAS,ALU,CARP,ROOF,CLAY,MET,TRAV,CONC,STEP,WOOD,RUST,BRON=range(16);BLUE,DARK,ROOM,SHOP,BLACK,LAMP=20,21,22,23,24,30
W=(255,255,255)
MATS={}
def mat(l):
    if l in MATS:return MATS[l]
    m=bpy.data.materials.new('L%02d'%l);m.use_nodes=True;t=m.node_tree;b=t.nodes.get('Principled BSDF');a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='Col'
    if l<16:
        im=bpy.data.images.load(os.path.join(PUB,'lm','c.jpg'),check_existing=True);uv=t.nodes.new('ShaderNodeUVMap');uv.uv_map='UVMap';s=t.nodes.new('ShaderNodeSeparateXYZ');c=t.nodes.new('ShaderNodeCombineXYZ');t.links.new(uv.outputs[0],s.inputs[0])
        for ax in(0,1):
            f=t.nodes.new('ShaderNodeMath');f.operation='FRACT';t.links.new(s.outputs[ax],f.inputs[0]);k=t.nodes.new('ShaderNodeMath');k.operation='MULTIPLY_ADD';t.links.new(f.outputs[0],k.inputs[0]);k.inputs[1].default_value=(1,1/16)[ax];k.inputs[2].default_value=(0,1-(l+1)/16)[ax];t.links.new(k.outputs[0],c.inputs[ax])
        i=t.nodes.new('ShaderNodeTexImage');i.image=im;t.links.new(c.outputs[0],i.inputs[0]);x=t.nodes.new('ShaderNodeMixRGB');x.blend_type='MULTIPLY';x.inputs[0].default_value=1;t.links.new(i.outputs[0],x.inputs[1]);t.links.new(a.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45 if l in(3,5) else .85
    elif l<30:
        b.inputs['Base Color'].default_value={BLUE:(.05,.12,.2,1),DARK:(.03,.13,.13,1),ROOM:(.08,.1,.12,1),SHOP:(.14,.15,.15,1)}.get(l,(.02,.02,.03,1));b.inputs['Roughness'].default_value=.06;b.inputs['Metallic'].default_value=.4
    else:t.links.new(a.outputs[0],b.inputs['Base Color'])
    MATS[l]=m;return m
class House:
    """parts of one house; local axes: x along the front, y depth (front looks to -y), z up"""
    def __init__(s,name,lod):
        s.name=name;s.lod=lod;s.col=bpy.data.collections.new(name+('_far' if lod else ''));bpy.context.scene.collection.children.link(s.col);s.root=bpy.data.objects.new(s.col.name,None);s.col.objects.link(s.root)
    def obj(s,n,me):
        o=bpy.data.objects.new(s.name+'.'+n,me);s.col.objects.link(o);o.parent=s.root;return o
    def mesh(s,n,faces,loc=(0,0,0),rz=0,arr=None,bev=0):
        """faces: (points, layer, colour, uv or None)"""
        me=bpy.data.meshes.new(n);V=[];F=[];ls=sorted({f[1] for f in faces})
        for f in faces:k=len(V);V+=f[0];F.append(range(k,k+len(f[0])))
        me.from_pydata(V,[],F);[me.materials.append(mat(l)) for l in ls];uv=me.uv_layers.new(name='UVMap').data;c=me.color_attributes.new('Col','BYTE_COLOR','CORNER').data
        for p,f in zip(me.polygons,faces):
            p.material_index=ls.index(f[1])
            for j,i in enumerate(p.loop_indices):
                if f[3]:uv[i].uv=f[3][j]
                c[i].color_srgb=[v/255 for v in f[2]]+[1]
        o=s.obj(n,me);o.location=loc;o.rotation_euler[2]=rz;o['glassuv']=1
        if bev and not s.lod:
            # neighbouring faces must share corners for the bevel
            w=o.modifiers.new('weld','WELD');w.merge_threshold=.001;b=o.modifiers.new('bevel','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE'
        if arr and arr[0]>1:a=o.modifiers.new('repeat','ARRAY');a.use_relative_offset=False;a.use_constant_offset=True;a.constant_offset_displace=arr[1];a.count=arr[0]
        return o
    def box(s,n,x0,x1,y0,y1,z0,z1,l,c=W,bev=0,arr=None,skip='',loc=(0,0,0),rz=0):
        q={'f':[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],'b':[(x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)],'l':[(x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)],'r':[(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],'t':[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],'d':[(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)]}
        return s.mesh(n,[(p,l,c,None) for k,p in q.items() if k not in skip],loc,rz,arr,bev)
    def text(s,n,t,size,x,y,z,c,l=LAMP,rz=0,dep=.06):
        cu=bpy.data.curves.new(n,'FONT');cu.body=t;cu.size=size;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=0 if s.lod else dep;cu.resolution_u=1 if s.lod else 3;cu.offset=size*.012;o=s.obj(n,cu);o.location=(x,y,z);o.rotation_euler=(math.pi/2,0,rz);k='L%02d_%02x%02x%02x'%(l,*c);m=bpy.data.materials.get(k)
        if not m:m=bpy.data.materials.new(k);m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=[(v/255)**2.2 for v in c]+[1]
        cu.materials.append(m);o['col']=c;return o
def opening(w,h,x0,x1,z0,z1,l,c,gl,nu,nv,d=.3,fr=(238,236,230),lod=0,mull=(.5,),tr=(.68,),sill=None):
    """a wall w by h with a window sunk into it: reveals, pane, frame, sill"""
    F=[];q=lambda a,b,e,g,y=0,L=l,C=c:F.append(([(a,y,b),(e,y,b),(e,y,g),(a,y,g)],L,C,None))
    q(0,0,w,z0);q(0,z1,w,h);q(0,z0,x0,z1);q(x1,z0,w,z1)
    F+=[([(x0,0,z0),(x0,d,z0),(x0,d,z1),(x0,0,z1)],l,c,None),([(x1,d,z0),(x1,0,z0),(x1,0,z1),(x1,d,z1)],l,c,None),([(x0,0,z0),(x1,0,z0),(x1,d,z0),(x0,d,z0)],l,c,None),([(x0,d,z1),(x1,d,z1),(x1,0,z1),(x0,0,z1)],l,c,None)]
    F.append(([(x0,d,z0),(x1,d,z0),(x1,d,z1),(x0,d,z1)],gl,W,[(.01,.01),(nu-.01,.01),(nu-.01,nv-.01),(.01,nv-.01)]))
    if not lod:
        t=.07;y=d-.06;k=lambda a,b,e,g:q(a,b,e,g,y,MET,fr);k(x0,z0,x0+t,z1);k(x1-t,z0,x1,z1);k(x0,z0,x1,z0+t);k(x0,z1-t,x1,z1)
        for m in mull:x=x0+(x1-x0)*m;k(x-t/2,z0,x+t/2,z1)
        for m in tr:z=z0+(z1-z0)*m;k(x0,z-t/2,x1,z+t/2)
        if sill:
            a,b,o,r=x0-.15,x1+.15,-.16,z0;F+=[([(a,o,r-.14),(b,o,r-.14),(b,o,r),(a,o,r)],l,sill,None),([(a,o,r),(b,o,r),(b,0,r),(a,0,r)],l,sill,None),([(a,0,r-.14),(b,0,r-.14),(b,o,r-.14),(a,o,r-.14)],l,sill,None),([(a,0,r-.14),(a,o,r-.14),(a,o,r),(a,0,r)],l,sill,None),([(b,o,r-.14),(b,0,r-.14),(b,0,r),(b,o,r)],l,sill,None)]
    return F
def side(k,w,d):
    """frame of a side: origin and turn; walls run left to right seen from outside"""
    return {'f':((-w/2,-d/2,0),0,w),'r':((w/2,-d/2,0),math.pi/2,d),'b':((w/2,d/2,0),math.pi,w),'l':((-w/2,d/2,0),-math.pi/2,d)}[k]
def along(H,n,k,w,d,z,faces,step,cnt,first=0,out=0,bev=0):
    (x,y,_),r,L=side(k,w,d);c,s=math.cos(r),math.sin(r);o=(x+c*first+s*out,y+s*first-c*out,z);return H.mesh(n,faces,o,r,(cnt,(step,0,0)),bev)

def shopping(lod):
    """Metro Ticarət Mərkəzi, Xalqlar Dostluğu"""
    H=House('metrotm',lod);w,d=34,20;S=(236,228,212);S2=(206,196,176);N=(26,74,156);G=(120,116,112);FR=(62,68,74);h0,h1,top=4.3,4.1,9.3
    H.box('plinth',-w/2-.06,w/2+.06,-d/2-.06,d/2+.06,-2.5,.45,GRAN,G,skip='td')
    b=4.25;cnt=8
    shop=opening(b,h0-.45,.3,b-.3,.1,3.1,ASH,S,SHOP,2,1,.35,FR,lod,(.33,.67),(.78,));door=opening(b,h0-.45,.55,b-.55,-.0,3.1,ASH,S,SHOP,2,1,.9,(200,206,210),lod,(.25,.5,.75),(.76,))
    up=opening(b,h1,.45,b-.45,.95,3.15,TRAV,S,BLUE,3,1,.28,(232,234,234),lod,(.333,.667),(),S2)
    for i in range(cnt):along(H,'front%d'%i,'f',w,d,.45,door if i in(2,5) else shop,b,1,i*b)
    along(H,'front_up','f',w,d,h0,up,b,cnt)
    for k in'lr':
        s=d/5;along(H,'side_'+k,k,w,d,.45,opening(s,h0-.45,.5,s-.5,.9,2.9,ASH,S,ROOM,2,1,.28,FR,lod,(.5,),(),S2),s,5);along(H,'side_up_'+k,k,w,d,h0,opening(s,h1,.5,s-.5,.95,3.15,TRAV,S,BLUE,2,1,.28,(232,234,234),lod,(.5,),(),S2),s,5)
    along(H,'back','b',w,d,.45,[([(0,0,0),(w,0,0),(w,0,h0-.45),(0,0,h0-.45)],ASH,S2,None)],w,1);along(H,'back_up','b',w,d,h0,opening(b,h1,1,b-1,1.3,2.9,TRAV,S,ROOM,2,1,.25,(232,234,234),lod,(.5,),(),S2),b,cnt)
    H.box('attic',-w/2,w/2,-d/2,d/2,h0+h1,top,TRAV,S,skip='td')
    # roof behind the parapet
    H.box('roof',-w/2+.3,w/2-.3,-d/2+.3,d/2-.3,top-.4,top-.35,ROOF,(176,170,160),skip='fblrd')
    for n,(a,e,z0,z1,o,l,c) in dict(band=(0,0,h0-.12,h0+.2,.12,ASH,S2),cornice=(0,0,top-.35,top-.1,.32,ASH,S2),coping=(0,0,top-.1,top+.12,.42,CONC,(214,208,196))).items():
        for i,(x0,x1,y0,y1) in enumerate([(-w/2-o,w/2+o,-d/2-o,-d/2+.3),(-w/2-o,w/2+o,d/2-.3,d/2+o),(-w/2-o,-w/2+.3,-d/2+.3,d/2-.3),(w/2-.3,w/2+o,-d/2+.3,d/2-.3)]):H.box('%s%d'%(n,i),x0,x1,y0,y1,z0,z1,l,c,.05)
    # stone pilasters, corner piers in dark granite
    H.box('pilaster',-.28,.28,-.16,.02,.45,top-.35,TRAV,(246,238,222),.04,(cnt-1,(b,0,0)),'db',(-w/2+b,-d/2,0))
    for x in(-1,1):
        for y in(-1,1):H.box('corner',x*w/2-.42,x*w/2+.42,y*d/2-.42,y*d/2+.42,-2,top-.35,GRAN,(150,142,132),.05,skip='td')
    # blue fascia with cut-out letters
    H.box('fascia',-12.6,12.6,-d/2-.5,-d/2-.14,3.72,5.12,ALU,N,.05);H.text('name','METRO TİCARƏT MƏRKƏZİ',1.12,0,-d/2-.55,4.4,(250,250,250))
    H.box('fascia_line',-12.6,12.6,-d/2-.53,-d/2-.48,3.72,3.82,LAMP,(120,190,255),skip='b')
    for s in(-1,1):
        x=s*b*1.5;H.box('canopy',x-2.3,x+2.3,-d/2-2.5,-d/2-.1,3.42,3.62,ALU,(224,228,230),.04)
        if not lod:
            for e in(-2.1,2.1):H.box('rod',x+e-.03,x+e+.03,-d/2-2.35,-d/2-.45,3.62,3.68,MET,(90,96,100))
        for i in range(3):H.box('step%d'%i,x-2.6+i*.12,x+2.6-i*.12,-d/2-1.9+i*.42,-d/2,-1.2,.15+i*.15,STEP,(206,200,192),.02,skip='db')
    # small shops' boards and a metro board on the corner
    if not lod:
        for i,(t,c,k) in enumerate([('AYAQQABI',(150,34,40),0),('GEYİM',(34,96,70),1),('ÇANTA',(120,60,130),3),('PARÇA',(196,120,30),4),('USTA',(40,44,50),6),('APTEK',(28,130,80),7)]):
            x=-w/2+b*(k+.5);H.box('board%d'%i,x-1.7,x+1.7,-d/2-.12,-d/2,2.98,3.62,MET,c,.02,skip='b');H.text('boardt%d'%i,t,.46,x,-d/2-.15,3.28,(252,250,244),dep=.02)
        # air conditioners, vents and tanks
        H.box('ac',-.42,.42,-.36,0,0,.62,MET,(226,228,226),.03,(4,(b*2,0,0)),'b',(-w/2+b*.5+.7,d/2+.36,h0+.4),0)
        for i,x in enumerate((-10,-4.5,6)):H.box('unit%d'%i,x,x+2.6,1,3,top-.35,top+1.1,ALU,(196,200,202),.05,skip='d')
        for i,x in enumerate((-9,8)):H.box('gate%d'%i,x-1.5,x+1.5,d/2,d/2+.06,-.3,3,CONC,(120,126,130),.02,skip='f')
        H.box('stairhouse',10,15,1,6,top-.35,top+2.3,PLAS,(226,216,198),.04,skip='d')
        H.box('trim',10-.2,15.2,.8,6.2,top+2.3,top+2.5,CONC,(200,194,184),.03)
    else:H.box('stairhouse',10,15,1,6,top-.35,top+2.3,PLAS,(226,216,198),skip='d')
    H.root.location=(0,0,0);H.root.rotation_euler[2]=-1.103;H.at=(8750,-1362);H.sol=(w,d,0,0);return H

def academy(lod):
    """the long hall behind the arches of the metro Elmlər Akademiyası; the arches themselves are drawn by places.js"""
    H=House('elmhall',lod);w,d=42,82;yc=50;S=(240,224,190);S2=(250,240,214);D=(112,102,92);FR=(236,234,226);top=11.4;s=82/14
    lo=opening(s,5,1.15,s-1.15,1.3,4.35,TRAV,S,ROOM,3,2,.34,FR,lod,(.333,.667),(.66,),S2);up=opening(s,5.2,1.15,s-1.15,1.0,4.2,TRAV,S,ROOM,3,2,.34,FR,lod,(.333,.667),(.66,),S2)
    for k,n in(('l',14),('r',14),('b',7)):
        L=side(k,w,d)[2];q=L/n;f=lo if k!='b' else opening(q,5,1.2,q-1.2,1.3,4.35,TRAV,S,ROOM,3,2,.34,FR,lod,(.333,.667),(.66,),S2);g=up if k!='b' else opening(q,5.2,1.2,q-1.2,1.0,4.2,TRAV,S,ROOM,3,2,.34,FR,lod,(.333,.667),(.66,),S2)
        a=along(H,'low_'+k,k,w,d,.6,f,q,n);e=along(H,'up_'+k,k,w,d,5.6,g,q,n)
        r=side(k,w,d);pil=lambda z0,z1,o,c,t,hw:[(p,t,c,None) for p in([(-hw,-o,z0),(hw,-o,z0),(hw,-o,z1),(-hw,-o,z1)],[(-hw,0,z0),(-hw,-o,z0),(-hw,-o,z1),(-hw,0,z1)],[(hw,-o,z0),(hw,0,z0),(hw,0,z1),(hw,-o,z1)])]
        along(H,'pil_'+k,k,w,d,0,pil(.9,top-.6,.24,S2,TRAV,.42),q,n-1,q);along(H,'pilfoot_'+k,k,w,d,0,pil(-1,1.0,.36,D,GRAN,.54),q,n-1,q)
        if not lod:along(H,'pilcap_'+k,k,w,d,0,pil(top-1.15,top-.75,.36,S2,ASH,.56)+[([(-.56,0,top-1.15),(.56,0,top-1.15),(.56,-.36,top-1.15),(-.56,-.36,top-1.15)],ASH,S2,None)],q,n-1,q)
    H.box('wallfront',-w/2,w/2,-d/2,-d/2+.1,-1,top,TRAV,S,skip='tdlrb')
    H.box('plinth',-w/2-.16,w/2+.16,-d/2-.02,d/2+.16,-2.5,.9,GRAN,D,skip='d')
    H.box('attic',-w/2,w/2,-d/2,d/2,10.8,top+.9,TRAV,S,skip='td');H.box('roof',-w/2+.4,w/2-.4,-d/2+.4,d/2-.4,top+.4,top+.45,ROOF,(178,172,162),skip='fblrd')
    for n,(z0,z1,o,l,c) in dict(belt=(5.35,5.75,.3,ASH,S2),frieze=(top-.7,top-.4,.3,ASH,S2),cornice=(top-.4,top-.1,.62,ASH,S2),coping=(top+.7,top+.95,.2,CONC,(212,206,194))).items():
        for i,(x0,x1,y0,y1) in enumerate([(-w/2-o,w/2+o,d/2-.4,d/2+o),(-w/2-o,-w/2+.4,-d/2,d/2-.4),(w/2-.4,w/2+o,-d/2,d/2-.4)]+([(-w/2+.4,w/2-.4,-d/2,-d/2+.4)] if n=='coping' else [])):H.box('%s%d'%(n,i),x0,x1,y0,y1,z0,z1,l,c,.05)
    if not lod:
        n=60;H.box('dentil',-.16,.16,0,.34,0,.26,ASH,S2,0,(n,(0,d/n,0)),'t',(-w/2-.2,-d/2+.5,top-.68));H.box('dentil2',-.16,.16,0,.34,0,.26,ASH,S2,0,(n,(0,d/n,0)),'t',(w/2+.2,-d/2+.5,top-.68))
        # glass lights in the roof over the hall
        for i in range(4):
            y=-26+i*16;H.box('light%d'%i,-7,7,y,y+8,top+.4,top+1.2,CONC,(204,198,188),.05,skip='td');z0,z1=top+1.2,top+3.4;m=y+4;g=lambda *p:p
            H.mesh('lightglass%d'%i,[([(-7,y,z0),(7,y,z0),(7,m,z1),(-7,m,z1)],DARK,W,[(0,0),(7,0),(7,3),(0,3)]),([(7,y+8,z0),(-7,y+8,z0),(-7,m,z1),(7,m,z1)],DARK,W,[(0,0),(7,0),(7,3),(0,3)]),([(-7,y+8,z0),(-7,y,z0),(-7,m,z1)],ALU,(214,216,216),None),([(7,y,z0),(7,y+8,z0),(7,m,z1)],ALU,(214,216,216),None)])
        for i,(x,y) in enumerate(((-15,-20),(13,8),(-14,26))):H.box('unit%d'%i,x,x+3,y,y+2.2,top+.4,top+2,ALU,(198,202,204),.05,skip='d')
    for o in H.col.objects:
        if o.parent:o.location.y+=yc
    H.root.rotation_euler[2]=1.67;H.at=(-2920,1092);H.sol=(w,d,0,yc);return H
ALL=dict(metrotm=shopping,elmhall=academy)
def build():
    bpy.ops.wm.read_factory_settings(use_empty=True);R={}
    for n,f in ALL.items():R[n]=(f(0),f(1))
    bpy.context.view_layer.update();return R
def tris(H):
    """evaluated triangles in the axes of the game: x east, y up, z south"""
    dg=bpy.context.evaluated_depsgraph_get();out=[];wm=H.root.matrix_world
    for o in H.col.objects:
        if o.type not in('MESH','FONT'):continue
        e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();M=o.matrix_world;R=M.to_3x3();uvl=me.uv_layers.get('UVMap') if o.type=='MESH' else None;ca=me.color_attributes.get('Col') if o.type=='MESH' else None
        for t in me.loop_triangles:
            n=(R@t.normal).normalized();l=int((o.data.materials[t.material_index] if o.type=='FONT' or not me.materials else me.materials[t.material_index]).name[1:3]);V=[]
            loc=[M@me.vertices[i].co for i in t.vertices];g=(n.x,n.z,-n.y)
            for i,li,p in zip(t.vertices,t.loops,loc):
                P=(p.x,p.z,-p.y)
                if 20<=l<30 and uvl:uv=tuple(uvl.data[li].uv)
                elif l>=30:uv=(0,0)
                else:
                    k=TILE[l]
                    # stone courses follow the wall, not the compass
                    q=Vector(p);
                    if abs(g[1])>.75:uv=(P[0]/k,P[2]/k)
                    else:h=math.hypot(g[0],g[2]) or 1;uv=((P[0]*g[2]/h-P[2]*g[0]/h)/k,P[1]/k)
                c=o['col'] if 'col' in o else [round(v*255) for v in ca.data[li].color_srgb[:3]] if ca else W;V.append((P,uv,tuple(int(v) for v in c)))
            out.append((l,g,V,(o.name,t.polygon_index)))
        e.to_mesh_clear()
    return out
def bakeuv(H):
    """the same map for the .blend, so that Blender shows what the game shows"""
    for o in H.col.objects:
        if o.type!='MESH':continue
        me=o.data;u=me.uv_layers['UVMap'].data;R=o.matrix_world.to_3x3()
        for p in me.polygons:
            l=int(me.materials[p.material_index].name[1:3])
            if l>=16:continue
            n=R@p.normal
            for i in p.loop_indices:
                q=o.matrix_world@me.vertices[me.loops[i].vertex_index].co;k=TILE[l];h=math.hypot(n.x,n.y) or 1;u[i].uv=(q.x/k,-q.y/k) if abs(n.z)>.75 else ((-q.x*n.y+q.y*n.x)/h/k,q.z/k)
if __name__=='__main__':
    R=build()
    for n,(a,b) in R.items():
        bakeuv(a);b.col.hide_render=True;b.col.hide_viewport=True;print(n,'near',len(tris(a)))
    out=os.path.join(HERE,'places.blend');i=0
    for n,(a,b) in R.items():a.root.location=(i*90,0,0);i+=1
    bpy.ops.file.pack_all() if '--pack' in sys.argv else None
    bpy.ops.wm.save_as_mainfile(filepath=out,compress=True)
