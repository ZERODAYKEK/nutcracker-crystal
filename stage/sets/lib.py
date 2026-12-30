"""Tiny set-building kit on top of Blender's Cycles. Everything here is modelled from primitives for this project."""
import bpy, numpy as np, math, os, sys, time, random
from mathutils import Vector, Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','build','sets'); os.makedirs(OUT,exist_ok=True)
def hexl(h):
    if not isinstance(h,str): return tuple(h)[:3]
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
class Set:
    def __init__(s,world='#000000',strength=1.0,samples=160,bounces=6):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.sc=bpy.context.scene; c=s.sc; c.render.engine='CYCLES'; c.cycles.device='CPU'; c.cycles.samples=samples; c.cycles.use_denoising=True; c.cycles.max_bounces=bounces; c.cycles.sample_clamp_indirect=6; c.cycles.caustics_reflective=False; c.cycles.caustics_refractive=False
        c.view_settings.view_transform='Standard'; w=bpy.data.worlds.new('w'); c.world=w; w.use_nodes=True; bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); s.wn=w.node_tree; 
        if not any(n.type=='OUTPUT_WORLD' for n in s.wn.nodes): o=s.wn.nodes.new('ShaderNodeOutputWorld'); s.wn.links.new(bg.outputs[0],o.inputs[0])
        bg.inputs[0].default_value=(*hexl(world),1); bg.inputs[1].default_value=strength; s.mats={}; s.rng=random.Random(5); s.meshes={}
    def sky(s,stops):
        """vertical gradient seen by camera and light: [(elevation -1..1, colour), ...]"""
        t=s.wn; bg=t.nodes['Background']; g=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); m=t.nodes.new('ShaderNodeMapRange'); m.inputs[1].default_value=-1; m.inputs[2].default_value=1; r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
        while len(e)>1: e.remove(e[0])
        for i,(p,c) in enumerate(stops):
            q=e[0] if i==0 else e.new((p+1)/2); q.position=(p+1)/2; q.color=(*hexl(c),1)
        t.links.new(g.outputs['Generated'],sp.inputs[0]); t.links.new(sp.outputs[2],m.inputs[0]); t.links.new(m.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],bg.inputs[0])
    def mat(s,name,col,rough=.6,metal=0,emit=0,spec=.5,tex=None,col2=None,scale=5.,bump=0,trans=0,sheen=0,alpha=1,coat=0,mapping=None):
        if name in s.mats: return s.mats[name]
        m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; b=t.nodes.get('Principled BSDF')
        if b is None: b=t.nodes.new('ShaderNodeBsdfPrincipled'); o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(b.outputs[0],o.inputs[0])
        I=b.inputs; c=(*hexl(col),1); I['Base Color'].default_value=c; I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Specular IOR Level'].default_value=spec
        if emit: I['Emission Color'].default_value=c; I['Emission Strength'].default_value=emit
        if trans: I['Transmission Weight'].default_value=trans
        if sheen: I['Sheen Weight'].default_value=sheen; I['Sheen Roughness'].default_value=.4
        if coat: I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.08
        if alpha<1: I['Alpha'].default_value=alpha
        if tex:
            co=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); t.links.new(co.outputs['Object'],mp.inputs[0]); 
            if mapping: mp.inputs['Scale'].default_value=mapping
            if tex=='noise': n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=5
            if tex=='wave': n=t.nodes.new('ShaderNodeTexWave'); n.inputs['Scale'].default_value=scale; n.inputs['Distortion'].default_value=3; n.inputs['Detail'].default_value=2
            if tex=='stripe': n=t.nodes.new('ShaderNodeTexWave'); n.inputs['Scale'].default_value=scale; n.inputs['Distortion'].default_value=0
            if tex=='check': n=t.nodes.new('ShaderNodeTexChecker'); n.inputs['Scale'].default_value=scale
            if tex=='voro': n=t.nodes.new('ShaderNodeTexVoronoi'); n.inputs['Scale'].default_value=scale
            if tex=='snow':                                     # white where the surface looks up
                g=t.nodes.new('ShaderNodeNewGeometry'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Normal'],sp.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=scale; e[1].position=min(scale+.18,1); e[0].color=c; e[1].color=(*hexl(col2 or '#ffffff'),1); t.links.new(sp.outputs[2],r.inputs[0]); t.links.new(r.outputs[0],I['Base Color'])
            elif tex=='grad':
                sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(co.outputs['Object'],sp.inputs[0]); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=scale[0]; mr.inputs[2].default_value=scale[1]; t.links.new(sp.outputs[2],mr.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=c; e[1].color=(*hexl(col2),1); t.links.new(mr.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],I['Base Color'])
                if emit: t.links.new(r.outputs[0],I['Emission Color'])
            else:
                t.links.new(mp.outputs[0],n.inputs['Vector']); r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=c; e[1].color=(*hexl(col2 or col),1)
                if tex=='stripe': r.color_ramp.interpolation='CONSTANT'; e[1].position=.5
                if tex=='noise': e[0].position=.35; e[1].position=.65
                t.links.new(n.outputs[1] if tex=='check' else n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],I['Base Color'])
                if bump: q=t.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; q.inputs['Distance'].default_value=.02; t.links.new(n.outputs[0],q.inputs['Height']); t.links.new(q.outputs[0],I['Normal'])
        s.mats[name]=m; return m
    def obj(s,verts,faces,mat,loc=(0,0,0),rot=(0,0,0),scale=(1,1,1),smooth=True,key=None):
        if key and key in s.meshes: me=s.meshes[key]
        else:
            me=bpy.data.meshes.new('m'); me.from_pydata([tuple(map(float,v)) for v in verts],[],[tuple(map(int,f)) for f in faces]); me.update()
            if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
            if mat: me.materials.append(mat)
            if key: s.meshes[key]=me
        o=bpy.data.objects.new('o',me); o.location=loc; o.rotation_euler=rot; o.scale=(scale,)*3 if np.isscalar(scale) else scale; s.sc.collection.objects.link(o); return o
    def box(s,size,loc,mat,rot=(0,0,0),bevel=0):
        x,y,z=[q/2 for q in size]; v=[(a,b,c) for a in(-x,x) for b in(-y,y) for c in(-z,z)]; f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; o=s.obj(v,f,mat,loc,rot,smooth=False)
        if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=3
        return o
    def lathe(s,prof,mat,loc=(0,0,0),rot=(0,0,0),scale=(1,1,1),seg=32,key=None,flute=0,nf=16):
        n=len(prof); v=[]; 
        for r,z in prof:
            for k in range(seg): a=2*math.pi*k/seg; q=r*(1-flute*(.5+.5*math.cos(a*nf))); v.append((q*math.cos(a),q*math.sin(a),z))
        f=[(i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k) for i in range(n-1) for k in range(seg)]; return s.obj(v,f,mat,loc,rot,scale,key=key)
    def sphere(s,r,loc,mat,scale=(1,1,1),seg=20,rot=(0,0,0),key=None):
        p=[(r*math.sin(math.pi*i/(seg//2)),-r*math.cos(math.pi*i/(seg//2))) for i in range(seg//2+1)]; return s.lathe(p,mat,loc,rot,scale,seg,key=key)
    def tube(s,pts,r,mat,seg=10,loc=(0,0,0),rot=(0,0,0),scale=(1,1,1),key=None,twist=0):
        P=[Vector(p) for p in pts]; n=len(P); v=[]; R=r if hasattr(r,'__len__') else [r]*n; ref=Vector((0,0,1)); 
        for i in range(n):
            t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized(); x=t.cross(ref); x=x if x.length>1e-3 else t.cross(Vector((1,0,0))); x.normalize(); y=t.cross(x)
            for k in range(seg): a=2*math.pi*k/seg; v.append(P[i]+x*(R[i]*math.cos(a))+y*(R[i]*math.sin(a)))
        f=[(i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k) for i in range(n-1) for k in range(seg)]; f+=[tuple(range(seg))[::-1],tuple((n-1)*seg+k for k in range(seg))]; return s.obj(v,f,mat,loc,rot,scale,key=key)
    def plane(s,w,d,loc,mat,rot=(0,0,0)): return s.obj([(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0)],[(0,1,2,3)],mat,loc,rot,smooth=False)
    def sheet(s,fn,nu,nv,mat,**k):
        v=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; f=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]; return s.obj(v,f,mat,**k)
    def area(s,loc,tgt,size,power,col='#ffffff',shape='DISK',spread=None):
        l=bpy.data.lights.new('a','AREA'); l.shape=shape; l.size=size; l.energy=power; l.color=hexl(col); 
        if spread: l.spread=math.radians(spread)
        o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); s.sc.collection.objects.link(o); o.visible_camera=False; o.visible_glossy=False; return o
    def spot(s,loc,tgt,ang,power,col='#ffffff',blend=.5,size=.2):
        l=bpy.data.lights.new('s','SPOT'); l.energy=power; l.color=hexl(col); l.spot_size=math.radians(ang); l.spot_blend=blend; l.shadow_soft_size=size; o=bpy.data.objects.new('s',l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); s.sc.collection.objects.link(o); return o
    def point(s,loc,power,col='#ffffff',size=.1):
        l=bpy.data.lights.new('p','POINT'); l.energy=power; l.color=hexl(col); l.shadow_soft_size=size; o=bpy.data.objects.new('p',l); o.location=loc; s.sc.collection.objects.link(o); o.visible_camera=False; o.visible_glossy=False; return o
    def sun(s,rot,strength,col='#ffffff',angle=2): l=bpy.data.lights.new('u','SUN'); l.energy=strength; l.color=hexl(col); l.angle=math.radians(angle); o=bpy.data.objects.new('u',l); o.rotation_euler=rot; s.sc.collection.objects.link(o); return o
    # ---- richer pieces
    def pine(s,loc,h=4.,r=1.2,tiers=13,mat=None,seed=0,dense=1.0,key=None,trunk=None):
        """branches as flattened tapering fronds; one mesh"""
        if key and key in s.meshes: return s.obj(None,None,None,loc,(0,0,seed*1.7),(1,1,1),key=key)
        R=random.Random(seed); V=[]; F=[]
        for t in range(tiers):
            u=t/(tiers-1); z=h*(.10+.88*u); rad=r*(1-u)**.85+.04*r; n=max(5,int((9+rad*11)*dense))
            for k in range(n):
                a=2*math.pi*(k+R.random()*.8)/n+t*.7; L=rad*(.85+.3*R.random()); w=L*.20+.05; dr=.30+.25*R.random(); b=len(V); ca,sa=math.cos(a),math.sin(a); th=.05*L+.02
                for i,(q,ww,dz) in enumerate(((0,.35,.0),(.35,1.,-.10),(.7,.72,-.24),(1,.08,-.34))):
                    x=L*q; zz=z+dz*L*dr*2.2; hw=w*ww
                    V+= [(ca*x-sa*hw,sa*x+ca*hw,zz-th),(ca*x,sa*x,zz+th),(ca*x+sa*hw,sa*x-ca*hw,zz-th)]
                for i in range(3): c=b+i*3; F+=[(c,c+3,c+4,c+1),(c+1,c+4,c+5,c+2),(c,c+2,c+5,c+3)]
        o=s.obj(V,F,mat,loc,(0,0,0),smooth=False,key=key)
        if trunk: s.lathe([(h*.035,0),(h*.03,h*.3)],trunk,loc,seg=8)
        return o
    def candycane(s,loc,h,r,mat,rot=(0,0,0),hook=1):
        pts=[(0,0,h*.72*i/12) for i in range(13)]+[(hook*h*.16*(1-math.cos(a)),0,h*.72+h*.16*math.sin(a)) for a in np.linspace(.15,math.pi*.98,14)]; return s.tube(pts,r,mat,14,loc,rot)
    def stripes(s,name,a,b,turns=6.,rough=.25,emit=0):
        """helical candy stripes around local Z"""
        if name in s.mats: return s.mats[name]
        m=s.mat(name,a,rough,coat=.6); t=m.node_tree; I=t.nodes['Principled BSDF'].inputs; g=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Object'],sp.inputs[0]); at=t.nodes.new('ShaderNodeMath'); at.operation='ARCTAN2'; t.links.new(sp.outputs[1],at.inputs[0]); t.links.new(sp.outputs[0],at.inputs[1]); z=t.nodes.new('ShaderNodeMath'); z.operation='MULTIPLY_ADD'; z.inputs[1].default_value=turns; t.links.new(sp.outputs[2],z.inputs[0]); t.links.new(at.outputs[0],z.inputs[2]); q=t.nodes.new('ShaderNodeMath'); q.operation='SINE'; t.links.new(z.outputs[0],q.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements; e[0].color=(*hexl(a),1); e[1].color=(*hexl(b),1); e[1].position=.5; mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[2].default_value=1; t.links.new(q.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],I['Base Color'])
        if emit: I['Emission Strength'].default_value=emit; t.links.new(r.outputs[0],I['Emission Color'])
        return m
    def drape(s,x0,x1,z0,z1,y,mat,folds=8,depth=.10,gather=0,sag=0,n=140):
        """hanging cloth between x0..x1, z0(bottom)..z1(top); gather>0 pulls it to the side like a tied curtain"""
        def f(u,v_):
            z=z0+(z1-z0)*v_; pinch=1-gather*math.exp(-((v_-.38)/.16)**2) if gather else 1; x=x0+(x1-x0)*u*pinch; p=2*math.pi*folds*u; return (x,y+depth*(math.sin(p)+.35*math.sin(2.3*p+1.)+.15*math.sin(5*p)),z-sag*math.sin(math.pi*u)*(1-v_))
        return s.sheet(f,n,16,mat)
    def swag(s,x0,x1,z,drop,y,mat,thick=.10,folds=5):
        def f(u,v_): x=x0+(x1-x0)*u; c=1-(2*u-1)**2; return (x,y-.06-thick*abs(math.sin(math.pi*folds*v_))*(.4+c),z-drop*c*v_-.12*v_)
        return s.sheet(f,40,24,mat)
    def rose(s,loc,r,mat,rot=(0,0,0),key='rose'):
        if key+mat.name in s.meshes: return s.obj(None,None,None,loc,rot,(r,r,r),key=key+mat.name)
        V=[];F=[]; R=random.Random(1)
        for ring,(n,rr,tilt,h) in enumerate(((3,.20,.15,.55),(4,.38,.40,.50),(5,.62,.75,.38),(6,.88,1.10,.20))):
            for k in range(n):
                a=2*math.pi*(k+.5*(ring%2))/n; w=2.6*rr*math.sin(math.pi/n)*1.35; b=len(V)
                for i in range(5):
                    v_=i/4; 
                    for j in range(5):
                        u=j/4*2-1; wd=w*.5*math.sin(math.pi*(.15+.72*v_))*u; out=rr*(.35+.65*v_**1.4)*(1-.18*u*u)+.10*max(0,v_-.75)*4*tilt; z=h*.2+.62*v_*math.cos(tilt)*1.0-.10*max(0,v_-.75)*4*tilt; V.append((out*math.cos(a)-wd*math.sin(a),out*math.sin(a)+wd*math.cos(a),z))
                for i in range(4):
                    for j in range(4): q=b+i*5+j; F.append((q,q+1,q+6,q+5))
        return s.obj(V,F,mat,loc,rot,(r,r,r),key=key+mat.name)
    def blossom(s,loc,r,mat,cmat,rot=(0,0,0),n=5):
        for k in range(n):
            a=2*math.pi*k/n; o=s.sphere(1,(0,0,0),mat,seg=10,key='petal'+mat.name); M=Matrix.Translation(loc)@Matrix(((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)))@__import__('mathutils').Euler(rot).to_matrix().to_4x4()@Matrix.Rotation(a,4,'Z')@Matrix.Translation((r*.55,0,r*.06))@Matrix.Rotation(-.35,4,'Y')@Matrix.Diagonal((r*.52,r*.36,r*.10,1)); o.matrix_world=M
        o=s.sphere(1,(0,0,0),cmat,seg=8,key='pc'+cmat.name); o.matrix_world=Matrix.Translation(loc)@__import__('mathutils').Euler(rot).to_matrix().to_4x4()@Matrix.Translation((0,0,r*.12))@Matrix.Diagonal((r*.2,r*.2,r*.16,1))
    # ---- render
    def shoot(s,name,eye,tgt,fov,ss=3,samples=None,gloss=None):
        """gloss: fn(pos array)->mask 0..1 for floor reflections"""
        c=s.sc; cam=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cam); c.collection.objects.link(o); o.location=eye; o.rotation_euler=(Vector(tgt)-Vector(eye)).to_track_quat('-Z','Y').to_euler(); cam.sensor_fit='HORIZONTAL'; cam.angle=math.radians(fov); cam.clip_end=500; c.camera=o; c.render.resolution_x=160*ss; c.render.resolution_y=144*ss; c.render.resolution_percentage=100
        if samples: c.cycles.samples=samples
        vl=c.view_layers[0]; vl.use_pass_position=True; im=c.render.image_settings; im.media_type='MULTI_LAYER_IMAGE'; im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='32'; fn='/tmp/_set_%s.exr'%name; c.render.filepath=fn; t=time.time(); bpy.ops.render.render(write_still=True)
        import OpenEXR; f=OpenEXR.File(fn,separate_channels=True); ch={}; 
        for p in f.parts:
            for k,v in p.channels.items(): ch[k]=v.pixels
        g=lambda a:ch[[k for k in ch if k.endswith(a)][0]]; col=np.stack([g('Combined.'+q) for q in 'RGB'],-1); pos=np.stack([g('Position.'+q) for q in 'XYZ'],-1); gl=gloss(pos) if gloss else np.zeros(pos.shape[:2]); os.remove(fn)
        np.savez_compressed(f'{OUT}/{name}.npz',col=col.astype('f2'),pos=pos.astype('f4'),gloss=gl.astype('f2'),eye=np.array(eye,float),tgt=np.array(tgt,float),fov=float(fov)); print('%-22s %.0f s  mean %.3f max %.1f'%(name,time.time()-t,col.mean(),col.max()),flush=True)
def floor(y0=-20,y1=20,x=50): return lambda p:((np.abs(p[...,2])<.012)&(p[...,1]>y0)&(p[...,1]<y1)&(np.abs(p[...,0])<x)&(np.abs(p).sum(-1)>1e-6)).astype(float)
