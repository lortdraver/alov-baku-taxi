"""Дома у метро Нефтчиляр как объекты Blender. Запускать внутри Blender: build(код, папка для картинки, папка для .blend).
Те же описания домов (nb.py), из которых pk.py делает файлы игры."""
import sys,types,math,os
def build(src,tex,out):
    import bpy,numpy as np
    for n in('glyphs','nk','nb'):
        m=types.ModuleType(n);sys.modules[n]=m;exec(compile(src[n],n+'.py','exec'),m.__dict__)
    nb=sys.modules['nb'];nk=sys.modules['nk'];old=bpy.data.scenes.get('Neftciler')
    sc=old or bpy.data.scenes.new('Neftciler');root=sc.collection
    for o in list(root.all_objects):
        if o.get('neftc'):bpy.data.objects.remove(o)
    im=bpy.data.images.load(tex,check_existing=True);W,H=im.size;cell=H//16 if H>W else W//4;mats={}
    def mat(l):
        if l in mats:return mats[l]
        m=bpy.data.materials.new('neftc_%d'%l);m.use_nodes=True;t=m.node_tree;b=t.nodes.get('Principled BSDF');a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='Col'
        if l<16:
            # one square of the common picture, repeated
            uv=t.nodes.new('ShaderNodeUVMap');uv.uv_map='UVMap';sep=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(uv.outputs[0],sep.inputs[0]);com=t.nodes.new('ShaderNodeCombineXYZ');n=(1,16) if H>W else (4,4)
            for ax in(0,1):
                f=t.nodes.new('ShaderNodeMath');f.operation='FRACT';t.links.new(sep.outputs[ax],f.inputs[0]);k=t.nodes.new('ShaderNodeMath');k.operation='MULTIPLY_ADD';t.links.new(f.outputs[0],k.inputs[0]);k.inputs[1].default_value=1/n[ax]
                i=(l%n[0]) if ax==0 else l//n[0];k.inputs[2].default_value=i/n[ax] if ax==0 else 1-(i+1)/n[ax];t.links.new(k.outputs[0],com.inputs[ax])
            i=t.nodes.new('ShaderNodeTexImage');i.image=im;t.links.new(com.outputs[0],i.inputs[0]);x=t.nodes.new('ShaderNodeMixRGB');x.blend_type='MULTIPLY';x.inputs[0].default_value=1;t.links.new(i.outputs[0],x.inputs[1]);t.links.new(a.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45 if l in(5,9) else .85
        elif l<30:
            c={20:(.05,.12,.2),21:(.03,.13,.13),22:(.1,.12,.13),23:(.12,.13,.13),24:(.02,.02,.03)}.get(l,(.1,.1,.1));uv=t.nodes.new('ShaderNodeUVMap');br=t.nodes.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=1;br.inputs['Row Height'].default_value=1;br.inputs['Mortar Size'].default_value=.03;br.inputs['Color1'].default_value=br.inputs['Color2'].default_value=(*c,1);br.inputs['Mortar'].default_value=(.35,.37,.38,1)
            t.links.new(uv.outputs[0],br.inputs[0]);t.links.new(br.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.06;b.inputs['Metallic'].default_value=.4
        else:
            t.links.new(a.outputs[0],b.inputs['Base Color']);t.links.new(a.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.6
        mats[l]=m;return m
    rep={}
    for n in nb.NAMES:
        M=nb.make(n,0);P=[];U=[];L=[];C=[];I=[];k=0
        for m,x,y,z,a,sx,sy in [(M,0,0,0,0,1,1)]+[(M.mlist[q[0]],*q[1:7]) for q in M.inst]:
            p=np.array(m.P,float).reshape(-1,3);ca,sa=math.cos(a),math.sin(a);X=p[:,0]*sx;P.append(np.stack([x+X*ca+p[:,2]*sa,-(z-X*sa+p[:,2]*ca),y+p[:,1]*sy],1));U.append(np.array(m.U,float).reshape(-1,2));L.append(np.array(m.L));C.append(np.array(m.C,float).reshape(-1,3)/255);I.append(np.array(m.I).reshape(-1,3)+k);k+=len(p)
        P,U,L,C,I=map(np.concatenate,(P,U,L,C,I));me=bpy.data.meshes.new(n);me.vertices.add(len(P));me.vertices.foreach_set('co',P.astype(np.float32).ravel());F=len(I);me.loops.add(F*3);me.loops.foreach_set('vertex_index',I.astype(np.int32).ravel());me.polygons.add(F);me.polygons.foreach_set('loop_start',np.arange(0,F*3,3,dtype=np.int32))
        ls=sorted(set(L.tolist()));[me.materials.append(mat(l)) for l in ls];me.polygons.foreach_set('material_index',np.array([ls.index(v) for v in L[I[:,0]]],np.int32));me.update(calc_edges=True)
        me.uv_layers.new(name='UVMap').data.foreach_set('uv',U[I.ravel()].astype(np.float32).ravel());c=me.color_attributes.new('Col','BYTE_COLOR','CORNER');c.data.foreach_set('color_srgb',np.concatenate([C[I.ravel()],np.ones((F*3,1))],1).astype(np.float32).ravel());me.validate()
        o=bpy.data.objects.new(n,me);o['neftc']=1;o.location=(M.ax-7800,-(M.az+2850),0);root.objects.link(o);rep[n]=F
    if out:bpy.data.libraries.write(out,{sc},fake_user=True,compress=True)
    return rep
