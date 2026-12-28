import sys,os,math,random
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[R_+'/demo',R_+'/lib',R_+'/shots2']
import bpy,bmesh,numpy as np
from mathutils import Vector,Quaternion,Matrix,Euler,noise as mnoise
import toonlib as T, lighting as L, hero as H, outfit
TEX=R_+'/demo/tex/'
V=Vector
def _lf(nt,threshold,soft):      # no cast shadows in this film: skip the (slow) received-shadow branch
    geo=nt.nodes.new('ShaderNodeNewGeometry'); key=T._scene_vec(nt,'key_dir',T.KEY_DIR); nl=T._vm(nt,'DOT_PRODUCT',geo.outputs['Normal'],key).outputs['Value']
    c=(threshold-T.AMBIENT)/T._KEY_GAIN; k=soft/T._KEY_GAIN; return T._maprange(nt,nl,c-k,c+k)
_LF0=T._light_factor; T._light_factor=_lf
def link(o): bpy.context.scene.collection.objects.link(o); return o
def img(p,data=False):
    i=bpy.data.images.load(TEX+p); i.colorspace_settings.name='Non-Color' if data else 'sRGB'; return i
def texnode(nt,p,data=False,ext='REPEAT'):
    n=nt.nodes.new('ShaderNodeTexImage'); n.image=img(p,data); n.extension=ext; return n
def emit(nt,col,st=1.):
    o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(col,e.inputs[0]); e.inputs[1].default_value=st; nt.links.new(e.outputs[0],o.inputs[0]); return e
def newmat(n): m=bpy.data.materials.new(n); return m,T._nodes(m)
# ------------------------------------------------------------------ sky
def build_sky():
    m,nt=newmat('SkyTex'); geo=nt.nodes.new('ShaderNodeNewGeometry'); lp=nt.nodes.new('ShaderNodeVectorMath'); lp.operation='SCALE'; lp.inputs[3].default_value=-1
    nt.links.new(geo.outputs['Incoming'],lp.inputs[0]); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(lp.outputs[0],s.inputs[0])
    az=T._m(nt,'ARCTAN2',s.outputs[0],s.outputs[1]); u=T._m(nt,'ADD',T._m(nt,'DIVIDE',az,2*math.pi),.5)
    el=T._m(nt,'ARCSINE',s.outputs[2]); v=T._m(nt,'DIVIDE',T._m(nt,'ADD',el,math.radians(15)),math.radians(105))
    c=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(u,c.inputs[0]); nt.links.new(v,c.inputs[1])
    t=texnode(nt,'sky.png',ext='EXTEND'); nt.links.new(c.outputs[0],t.inputs[0]); emit(nt,t.outputs[0])
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=2500); me=bpy.data.meshes.new('Dome'); bm.to_mesh(me); me.materials.append(m)
    return link(bpy.data.objects.new('Dome',me))
# ------------------------------------------------------------------ city
class Boxes:
    def __init__(s): s.v=[];s.f=[];s.uv=[];s.c=[];s.m=[]; s.hv=[];s.hf=[]
    def add(s,x0,x1,y0,y1,z0,z1,col,style=0,off=(0,0),win=True,hull=None):
        o=len(s.v); P=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
        s.v+=[(x,y,z) for z in (z0,z1) for x,y in P]
        cell=3.2; w=x1-x0; d=y1-y0; h=z1-z0; c=np.array(col)
        for k,(a,b,ln,li) in enumerate([(0,1,w,1.0),(1,2,d,.60),(2,3,w,.62),(3,0,d,1.12)]):
            s.f.append((o+a,o+b,o+b+4,o+a+4)); n=max(1,round(ln/cell)); q=max(1,round(h/3.6)); u0,v0=off[0]/16,off[1]/16
            s.uv+=[(u0,v0),(u0+n/16,v0),(u0+n/16,v0+q/16),(u0,v0+q/16)]; s.c+=[tuple(c*li)+((1 if win else 0),)]*4; s.m.append(style)
        s.f.append((o+4,o+5,o+6,o+7)); s.uv+=[(0,0)]*4; s.c+=[tuple(c*.92)+(0,)]*4; s.m.append(style)
        g=hull if hull is not None else .05+.0012*math.hypot((x0+x1)/2,(y0+y1)/2)
        o=len(s.hv); s.hv+=[(x+(g if x==x1 else -g),y+(g if y==y1 else -g),z) for z in (z0-g,z1+g) for x,y in P]
        s.hf+=[(o+a,o+a+4,o+b+4,o+b) for a,b in ((0,1),(1,2),(2,3),(3,0))]+[(o+4,o+7,o+6,o+5),(o,o+1,o+2,o+3)]
    def make(s,name,mats,ink):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array(s.uv,np.float32).ravel())
        a=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); a.data.foreach_set('color',np.array(s.c,np.float32).ravel())
        for m in mats: me.materials.append(m)
        me.polygons.foreach_set('material_index',s.m); me.update(); a=link(bpy.data.objects.new(name,me))
        me=bpy.data.meshes.new(name+'_hull'); me.from_pydata(s.hv,[],s.hf); me.materials.append(ink); b=link(bpy.data.objects.new(name+'_hull',me)); return a,b
def haze(nt,col,amt=1.):
    geo=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(geo.outputs['Position'],sp.inputs[0]); cd=nt.nodes.new('ShaderNodeCameraData')
    f1=T._maprange(nt,sp.outputs[2],-45,-185,0,.62*amt); m=T.mix_rgba(nt); nt.links.new(f1,m.inputs[0]); nt.links.new(col,m.inputs[6]); m.inputs[7].default_value=T.lin('#8a4a94')
    f2=T._maprange(nt,cd.outputs['View Distance'],90,680,0,.80*amt); m2=T.mix_rgba(nt); nt.links.new(f2,m2.inputs[0]); nt.links.new(m.outputs[2],m2.inputs[6]); m2.inputs[7].default_value=T.lin('#ef8a7c'); return m2.outputs[2]
def city_mats():
    out=[]
    for i in range(4):
        m,nt=newmat('City%d'%i); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='Col'; t=texnode(nt,'win%d.png'%i,True); s=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(t.outputs[0],s.inputs[0])
        w=T.mix_rgba(nt,'MULTIPLY',1); nt.links.new(at.outputs[0],w.inputs[6]); br=T._maprange(nt,s.outputs[2],0,1,.45,1.55); nt.links.new(br,w.inputs[7])
        w2=T.mix_rgba(nt); nt.links.new(at.outputs[1],w2.inputs[0]); nt.links.new(at.outputs[0],w2.inputs[6]); nt.links.new(w.outputs[2],w2.inputs[7])
        g=T.mix_rgba(nt); nt.links.new(T._m(nt,'MULTIPLY',s.outputs[1],T._m(nt,'MULTIPLY',at.outputs[1],.85)),g.inputs[0]); nt.links.new(w2.outputs[2],g.inputs[6]); g.inputs[7].default_value=T.lin('#3b3a78')
        l=T.mix_rgba(nt); nt.links.new(T._m(nt,'MULTIPLY',s.outputs[0],at.outputs[1]),l.inputs[0]); nt.links.new(haze(nt,g.outputs[2]),l.inputs[6]); l.inputs[7].default_value=T.lin('#ffcf72'); emit(nt,l.outputs[2]); out.append(m)
    ink,nt=newmat('CityInk'); c=nt.nodes.new('ShaderNodeRGB'); c.outputs[0].default_value=T.lin('#251d44'); emit(nt,haze(nt,c.outputs[0],.95)); ink.use_backface_culling=True
    return out,ink
def lin3(h): return T.lin(h)[:3]
PAL=['#8f6fa8','#a56f9a','#7a6bb0','#b77f94','#6b5f9c','#c48c8c','#5f6aa6','#96618f']
START=V((-8,-72,-42))
def build_city():
    r=random.Random(12); B=Boxes(); mats,ink=city_mats(); near=[]
    def top(x,y,w,d,z,col,near=False):
        dk=tuple(c*.72 for c in col); g=None
        B.add(x-w/2-.35,x+w/2+.35,y-d/2-.35,y+d/2+.35,z,z+.9,dk,0,win=False)
        for _ in range(r.randint(1,3)):
            a,b=r.uniform(2,w*.32),r.uniform(2,d*.32); px,py=x+r.uniform(-.28,.28)*w,y+r.uniform(-.28,.28)*d; B.add(px-a/2,px+a/2,py-b/2,py+b/2,z,z+r.uniform(2,4.5),tuple(c*r.uniform(.75,1.15) for c in col),0,win=False)
        if r.random()<.4: px,py=x+r.uniform(-.3,.3)*w,y+r.uniform(-.3,.3)*d; B.add(px-.18,px+.18,py-.18,py+.18,z,z+r.uniform(7,16),dk,0,win=False)
    for i in range(-20,21):
        for j in range(-20,25):
            x,y=i*30+r.uniform(-3,3),j*30+r.uniform(-3,3); D=math.hypot(x,y)
            if D>620 or (abs(x)<34 and abs(y)<27): continue
            if abs(x-START.x)<26 and abs(y-START.y)<24: continue
            if abs(x)<26 and -140<y<-20: continue      # clear corridor for the first leap
            if D>330 and r.random()<.35: continue
            w,d=r.uniform(16,24),r.uniform(16,24); z=r.uniform(-125,-48) if D<150 else r.uniform(-120,-22)
            if D>200 and r.random()<.16: z=r.uniform(-20,-5)
            col=lin3(r.choice(PAL)); col=tuple(c*r.uniform(.8,1.15) for c in col); st=r.randint(0,3); off=(r.randint(0,15),r.randint(0,15))
            if r.random()<.35 and D<400:                # stepped tower
                zz=z-r.uniform(14,35); B.add(x-w/2,x+w/2,y-d/2,y+d/2,-185,zz,col,st,off); top(x,y,w,d,zz,col); w*=.62;d*=.62; B.add(x-w/2,x+w/2,y-d/2,y+d/2,zz,z,col,st,off)
            else: B.add(x-w/2,x+w/2,y-d/2,y+d/2,-185,z,col,st,off)
            top(x,y,w,d,z,col)
    # launch building (shot A) and the hero tower
    c=lin3('#a9789f'); B.add(START.x-9,START.x+9,-88,-64,-185,-42,c,0,(3,2)); 
    for a in [(START.x-9.3,START.x+9.3,-64.5,-63.9),(START.x-9.3,START.x-8.7,-88,-64),(START.x+8.7,START.x+9.3,-88,-64)]: B.add(a[0],a[1],a[2],a[3],-42,-41.35,tuple(k*.7 for k in c),0,win=False,hull=.03)
    for (x,y,w,d,h) in [(-14,-69,2.6,2.4,1.7),(-1.5,-70,2,3,2.3),(-13,-77,1.6,1.6,3.5)]: B.add(x-w/2,x+w/2,y-d/2,y+d/2,-42,-42+h,lin3('#8d83ab'),0,win=False,hull=.03)
    t=lin3('#8a78c4'); B.add(-16,16,-10,10,-185,-5,t,3,(0,0),hull=.12); B.add(-16.7,16.7,-10.7,10.7,-5,-3.4,lin3('#5b4f92'),0,win=False,hull=.1); B.add(-16.3,16.3,-10.3,10.3,-3.4,-.02,lin3('#a08fd6'),0,win=False,hull=.1)
    for x in range(-15,17,3): B.add(x-.35,x+.35,-10.55,-10.2,-60,-5,lin3('#b5a5e6'),0,win=False,hull=.06)
    B.add(-21,21,-14,14,-185,-75,tuple(k*.85 for k in t),3,(4,4),hull=.12)
    B.make('City',mats,ink)
    # street level fog floor
    m,nt=newmat('Fog'); c=nt.nodes.new('ShaderNodeRGB'); c.outputs[0].default_value=T.lin('#8a4a94'); emit(nt,haze(nt,c.outputs[0]))
    me=bpy.data.meshes.new('Fog'); s=2400; me.from_pydata([(-s,-s,-184),(s,-s,-184),(s,s,-184),(-s,s,-184)],[],[(0,1,2,3)]); me.materials.append(m); link(bpy.data.objects.new('Fog',me))
def build_roof():
    m,nt=newmat('RoofTop'); t=texnode(nt,'roof.png'); emit(nt,t.outputs[0]); me=bpy.data.meshes.new('RoofTop'); me.from_pydata([(-16,-10,0),(16,-10,0),(16,10,0),(-16,10,0)],[],[(0,1,2,3)])
    u=me.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); me.materials.append(m); link(bpy.data.objects.new('RoofTop',me))
    T.OUTLINE_EVEN=True; tn=lambda n,c,**k:T.toon(n,c,rim=True,**k)
    wall,ac,dark,red,cream=tn('RfWall','#a795d6'),tn('RfAC','#c9c0e2'),tn('RfDark','#4a4378'),tn('RfRed','#e0584f'),tn('RfCream','#f0dcc0')
    P=lambda k,n,mt,loc,size,o=.03,**kw:T.prim(k,n,mt,loc,size,outline=o,**kw)
    P('cube','Par1',wall,(0,10.05,.28),(16.3,.25,.3)); P('cube','Par2',wall,(-16.05,0,.28),(.25,10.3,.3)); P('cube','Par3',wall,(-3,-10.05,.10),(13,.2,.12))
    P('cube','Hut',wall,(-10.5,8,1.5),(2.2,1.6,1.5)); P('cube','HutRoof',dark,(-10.5,8,3.08),(2.5,1.9,.12)); P('cube','Door',red,(-10.5,6.38,1.05),(.55,.05,1.05),.02)
    for i,(x,y,s) in enumerate([(-3.6,8.2,1.),(0.2,8.3,1.),(8.5,8.0,1.2)]):
        P('cube','AC%d'%i,ac,(x,y,.8*s),(1.3*s,.9*s,.75*s)); P('cyl','ACf%d'%i,dark,(x,y-.92*s,.8*s),(.5*s,.5*s,.05),.02,rot=(math.pi/2,0,0)); P('cyl','ACt%d'%i,dark,(x,y,1.6*s),(.6*s,.6*s,.08),.02)
        for k in range(3): P('cube','ACb%d%d'%(i,k),ac,(x,y-.99*s,(.5+.3*k)*s),(.5*s,.02,.035),0)
    P('cyl','Tank',red,(4.6,8,3.2),(1.35,1.35,1.2)); P('cone','TankTop',dark,(4.6,8,4.85),(1,1,.45),r1=1.5,r2=.1)
    for a in (-1,1):
        for b in (-1,1): P('cyl','TankLeg%d%d'%(a,b),dark,(4.6+a*.85,8+b*.85,1),(.08,.08,1.05),.02)
    P('cyl','Mast',cream,(-14,8.4,5),(.09,.09,5),.025); P('sphere','Beacon',T.flat('Beac','#ff5a4a'),(-14,8.4,10.1),(.22,.22,.22),.03)
    for z in (4,6,8): P('cube','MastX%d'%z,cream,(-14,8.4,z),(.7,.04,.04),.02)
    P('cyl','Pipe',cream,(2,9.4,.25),(.13,.13,9),.02,rot=(0,math.pi/2,0))
    T.OUTLINE_EVEN=False
    # soft contact shadow
    m,nt=newmat('Blob'); g=nt.nodes.new('ShaderNodeTexCoord'); d=T._vm(nt,'LENGTH',g.outputs['Object']).outputs['Value']; a=T._maprange(nt,d,1,.72,0,.55)
    o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=T.lin('#2c2554'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(a,mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); m.surface_render_method='BLENDED'
    me=bpy.data.meshes.new('Blob'); me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); me.materials.append(m); return link(bpy.data.objects.new('Blob',me))
# ------------------------------------------------------------------ meteor
def rock_mesh(name,seed,sub,amp,mats):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); o=V((seed*7.3,seed*3.1,0))
    for v in bm.verts:
        n=v.co.normalized(); v.co=n*(1+amp*(mnoise.noise(n*1.6+o)*1.2+.5*mnoise.noise(n*3.7+o)-.35*max(0,mnoise.noise(n*2.4-o))))
    me=bpy.data.meshes.new(name); bm.to_mesh(me); [me.materials.append(m) for m in mats]; return me
def puff_mesh(name,seed,mats):
    r=random.Random(seed); C=[]
    for i in range(15):
        a=i*2.39996+r.uniform(-.3,.3); z=1-2*(i+.5)/15; q=math.sqrt(1-z*z); C.append((V((q*math.cos(a),q*math.sin(a),z)),r.uniform(.42,.62),r.uniform(.42,.58)))
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1)
    for v in bm.verts:
        n=v.co.normalized(); b=.62
        for c,d,rr in C:
            k=n.dot(c); e=rr*rr-d*d*(1-k*k)
            if e>0 and k>0: b=max(b,d*k+math.sqrt(e))
        v.co=n*b
    me=bpy.data.meshes.new(name); bm.to_mesh(me); [me.materials.append(m) for m in mats]; return me
def rock_mat():
    m,nt=newmat('Rock'); tc=nt.nodes.new('ShaderNodeTexCoord'); geo=nt.nodes.new('ShaderNodeNewGeometry')
    vt=nt.nodes.new('ShaderNodeTexVoronoi'); vt.feature='DISTANCE_TO_EDGE'; vt.inputs['Scale'].default_value=1.9
    ns=T.noise(nt,2.5,tc.outputs['Object'],2); ad=nt.nodes.new('ShaderNodeVectorMath'); ad.operation='ADD'; sc=nt.nodes.new('ShaderNodeVectorMath'); sc.operation='SCALE'; sc.inputs[3].default_value=.45
    nt.links.new(ns.outputs['Color'],sc.inputs[0]); nt.links.new(tc.outputs['Object'],ad.inputs[0]); nt.links.new(sc.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],vt.inputs['Vector'])
    key=T._scene_vec(nt,'key_dir',T.KEY_DIR); nl=T._vm(nt,'DOT_PRODUCT',geo.outputs['Normal'],key).outputs['Value']
    a=T.mix_rgba(nt); nt.links.new(T._maprange(nt,nl,.22,.25),a.inputs[0]); a.inputs[6].default_value=T.lin('#4a2440'); a.inputs[7].default_value=T.lin('#8a4a52')
    cr=nt.nodes.new('ShaderNodeValue'); cr.name='crack'; cr.outputs[0].default_value=.05
    b=T.mix_rgba(nt); nt.links.new(T._m(nt,'LESS_THAN',vt.outputs['Distance'],cr.outputs[0]),b.inputs[0]); nt.links.new(a.outputs[2],b.inputs[6]); b.inputs[7].default_value=T.lin('#ff7a2a')
    c=T.mix_rgba(nt); nt.links.new(T._m(nt,'LESS_THAN',vt.outputs['Distance'],T._m(nt,'MULTIPLY',cr.outputs[0],.5)),c.inputs[0]); nt.links.new(b.outputs[2],c.inputs[6]); c.inputs[7].default_value=T.lin('#fff0a0')
    emit(nt,c.outputs[2]); m['fill']='#4a2440'; return m,cr
class Meteor:
    """root at rock centre; flames stream toward local +Z"""
    def __init__(s,R=7.):
        s.R=R; s.root=link(bpy.data.objects.new('Met',None)); s.root.rotation_mode='QUATERNION'
        m,s.crack=rock_mat(); s.mat=m; ink=T.outline_mat('#2a1030'); me=rock_mesh('Rock',1,5,.34,[m,ink]); me.polygons.foreach_set('use_smooth',[False]*len(me.polygons))
        s.rock=link(bpy.data.objects.new('Rock',me)); s.rock.parent=s.root; s.rock.scale=(R,)*3; so=s.rock.modifiers.new('O','SOLIDIFY'); so.thickness=.022; so.offset=1; so.use_flip_normals=True; so.use_rim=False; so.material_offset=1
        s.shell=[]
        for i,(col,r,l) in enumerate([('#e8412e',1.42,8.0),('#ff8a2b',1.27,6.0),('#ffd84d',1.15,4.2),('#fffbe0',1.05,2.6)]):
            fm=T.flat('Fl%d'%i,col); fm.use_backface_culling=True; nu,nt_=54,72; f=[(a*nt_+b,(a+1)*nt_+b,(a+1)*nt_+(b+1)%nt_,a*nt_+(b+1)%nt_) for a in range(nu-1) for b in range(nt_)]
            me=bpy.data.meshes.new('Fl%d'%i); me.from_pydata([(0,0,0)]*(nu*nt_),[],f); me.materials.append(fm); o=link(bpy.data.objects.new('Fl%d'%i,me)); o.parent=s.root; s.shell.append((o,r*R,l*R,nu,nt_,i))
    def set(s,pos,tail,t,spin=None,scale=1.,vis=True):
        s.root.location=pos; s.root.rotation_quaternion=V(tail).to_track_quat('Z','Y'); s.root.scale=(scale,)*3
        for o in [s.rock]+[x[0] for x in s.shell]: o.hide_render=not vis
        s.rock.rotation_euler=spin or (t*1.1,t*.7,.4)
        if not vis: return
        for o,r,l,nu,nt,i in s.shell:
            u=np.linspace(0,1,nu)[:,None]; th=np.linspace(0,2*np.pi,nt,endpoint=False)[None,:]
            L_=l*(1+.20*np.sin(3*th+t*9+i)+.16*np.sin(5*th-t*13+2*i)+.10*np.sin(9*th+t*21))
            v=np.clip((u-.2)/.8,0,1); z=-r*np.cos(np.minimum(u*5,1)*np.pi/2)*(u<.2)+(u>=.2)*v**1.25*L_
            rad=r*np.where(u<.2,np.sin(np.minimum(u*5,1)*np.pi/2),np.power(1-v,.8))
            wob=1+np.minimum(u*2.2,1)*(.13*np.sin(4*th-u*14+t*17+i)+.10*np.sin(7*th+u*21-t*26+i*2)+.05*np.sin(13*th-u*33+t*31))
            rad=rad*wob; sway=.18*r*u*np.sin(u*7-t*12)
            co=np.stack([rad*np.cos(th)+sway,rad*np.sin(th),np.broadcast_to(z,rad.shape)],-1).astype(np.float32); o.data.vertices.foreach_set('co',co.ravel()); o.data.update()
class Boom:
    def __init__(s,met,n=54,np_=90):
        r=random.Random(9); s.ch=[];s.pf=[]
        ink=T.outline_mat('#2a1030'); ms=[rock_mesh('Ch%d'%i,20+i,2,.6,[met.mat,ink]) for i in range(6)]
        def d():
            while 1:
                v=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))
                if .2<v.length<1: return v.normalized()
        for i in range(n):
            o=link(bpy.data.objects.new('Chunk%d'%i,ms[i%6])); so=o.modifiers.new('O','SOLIDIFY'); so.thickness=.05; so.offset=1; so.use_flip_normals=True; so.use_rim=False; so.material_offset=1
            s.ch.append((o,d(),r.uniform(16,52),r.uniform(.35,1.9)*(1.4 if i<8 else .8),V((r.uniform(-5,5),r.uniform(-5,5),r.uniform(-5,5))),d()*r.uniform(1,5)))
        m,nt=newmat('Puff'); oi=nt.nodes.new('ShaderNodeObjectInfo'); lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5
        q=T.mix_rgba(nt); nt.links.new(T._maprange(nt,lw.outputs['Facing'],.52,.55),q.inputs[0]); nt.links.new(oi.outputs['Color'],q.inputs[6]); k=T.mix_rgba(nt,'MULTIPLY',1); nt.links.new(oi.outputs['Color'],k.inputs[6]); k.inputs[7].default_value=(.8,.38,.3,1); nt.links.new(k.outputs[2],q.inputs[7]); emit(nt,q.outputs[2])
        pm=[puff_mesh('Pf%d'%i,50+i,[m]) for i in range(5)]
        for me in pm: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        for i in range(np_): s.pf.append((link(bpy.data.objects.new('Puff%d'%i,pm[i%5])),d(),r.uniform(3,24),r.uniform(2.2,6.2),r.uniform(0,.22),r.uniform(.9,1.9),r.uniform(0,6)))
        s.hide()
    def hide(s,v=True):
        for x in s.ch+s.pf: x[0].hide_render=v
    COL=[(0,(1,1,.9)),(.12,(1,.86,.32)),(.3,(1,.42,.1)),(.55,(.72,.12,.12)),(.8,(.24,.07,.2)),(1,(.13,.06,.19))]
    def set(s,c,t,push=V((0,0,0))):
        s.hide(False); out=[]
        for o,d,v,sz,w,off in s.ch:
            k=(1-math.exp(-2.2*t))/2.2*2.0; o.location=c+off+d*v*k+push*k+V((0,0,-9*t*t)); o.rotation_euler=w*t; o.scale=(sz*max(.05,1-.12*t),)*3; out.append((o.location.copy(),(d*v*2*math.exp(-2.2*t)+push+V((0,0,-10*t))),sz))
        for o,d,v,sz,dl,life,rt in s.pf:
            a=(t-dl*.5)/(life*1.45)
            if a<=0 or a>=1: o.hide_render=True; continue
            k=(1-math.exp(-4*t))/4*3; o.location=c+d*v*k+push*k*.6+V((0,0,2.5*t)); g=sz*min(1,(a/.18))**.5*(1-max(0,(a-.45)/.55)**1.6); o.scale=(g,)*3; o.rotation_euler=(rt+t,rt,t*.7)
            C=s.COL
            for i in range(len(C)-1):
                if C[i][0]<=a<=C[i+1][0]: f=(a-C[i][0])/(C[i+1][0]-C[i][0]); o.color=tuple(C[i][1][j]*(1-f)+C[i+1][1][j]*f for j in range(3))+(1,); break
        return out
# ------------------------------------------------------------------ hero: maths-only pose solver
def D(f=0.,l=0.,u=0.): return V((l,-f,u))           # forward / hero's left / up  (body space)
REST=dict(hips=(0,0,0),spine=(0,0,0),chest=(0,0,0),neck=(0,0,0),head=(0,0,0),curl=(0,0,0),uaL=D(.05,.35,-1),faL=D(.25,.15,-1),uaR=D(.05,-.35,-1),faR=D(.25,-.15,-1),
          thL=D(.03,.09,-1),shL=D(-.05,.05,-1),thR=D(.03,-.09,-1),shR=D(-.05,-.05,-1),stR=1.,ftL=0.,ftR=0.,fiL=.35,fiR=.35,dz=0.,spL=0.,spR=0.)
def P(base=REST,**k): d=dict(base); d.update(k); return d
def mixp(a,b,t):
    o={}
    for k in a:
        x,y=a[k],b[k]
        if isinstance(x,V): x,y=x.normalized(),y.normalized(); q=x.rotation_difference(y); o[k]=Quaternion(q.axis,q.angle*t)@x
        elif isinstance(x,tuple): o[k]=tuple(i+(j-i)*t for i,j in zip(x,y))
        else: o[k]=x+(y-x)*t
    return o
def ez(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def eo(t,p=3): t=max(0,min(1,t)); return 1-(1-t)**p
def ei(t,p=3): t=max(0,min(1,t)); return t**p
def lp(a,b,t): return a+(b-a)*t
def back(t,s=1.9): t=max(0,min(1,t))-1; return 1+(s+1)*t**3+s*t*t
def seq(t,keys):
    """keys [(time,pose,ease)] ease applies to the segment that ends at that key"""
    if t<=keys[0][0]: return keys[0][1]
    for a,b in zip(keys,keys[1:]):
        if t<=b[0]: return mixp(a[1],b[1],b[2]((t-a[0])/(b[0]-a[0])))
    return keys[-1][1]
class Hero:
    def __init__(s):
        s.h=outfit.build(); s.rig=s.h['rig']; s.root=s.h['root']; s.root.rotation_mode='QUATERNION'; B=s.rig.data.bones
        s.rest={b.name:b.matrix_local.copy() for b in B}; s.par={b.name:(b.parent.name if b.parent else None) for b in B}; s.rel={n:(s.rest[s.par[n]].inverted()@m if s.par[n] else m) for n,m in s.rest.items()}
        s.face(); s.last=None; s.st=1.
        for k in ('tank','pants'):
            o=s.h['clothes'][k]; m=o.modifiers.new('Sm','SMOOTH'); m.factor=.5; m.iterations=12; i=o.modifiers.find('Outline'); o.modifiers.move(len(o.modifiers)-1,i)
        for o in s.h['collection'].all_objects:
            md=o.modifiers.get('Outline') if o.type=='MESH' else None
            if md: o['outline_base']=md.thickness*1.45
    def face(s):
        h=s.h; m=h['materials']; hd,col=h['head'],h['collection']; n=40; ink=T.flat('GrInk','#2a1a38'); dk=T.flat('GrDk','#7a1f33'); tg=T.flat('GrTg','#ff8a86'); wh=m['white']
        def lay(cx,cy,w,ht,top):     # D-shaped open smile (corners up)
            b=[]
            for k in range(n):
                a=2*math.pi*k/n; x,y=math.cos(a),math.sin(a); u=x*w; b.append((cx+u,cy+(y*ht if y<0 else y*top)+.016*(x*x)))
            return H._fan_pts((cx,cy-.1*ht),b,3)
        tp=H._polar_topo(n,3); c=-.088; big=[lay(0,c,.067,.062,.010),lay(0,c,.060,.055,.005)]
        teeth=[(-.050+.1*k/15,c+.004+.016*((-.05+.1*k/15)/.067)**2) for k in range(16)]; th=H._ribbon_pts([(a,b-.010) for a,b in teeth],[.017]*16); tf=H._ribbon_topo(16)
        tong=H._polar_pts((0,c-.038),H._ell_r(.028,.013),1,n,3)
        L_=[(big[0],tp,0,.0036),(big[1],tp,1,.0050),(tong,tp,2,.0058),(th,tf,3,.0062)]; cen=(0,c)
        s.grin=H._decal('Hero_Grin',[([cen]*len(p),f,mi,o) for p,f,mi,o in L_],{'grin':[p for p,_,_,_ in L_]},[ink,dk,tg,wh],hd,col)
        # sweat bead: built at the face centre, then swung around the head to slide
        R=.030; ctr=(0,-.35*R); o1=[(a*1.24,ctr[1]+(b-ctr[1])*1.2) for a,b in H._teardrop(0,0,R)]
        Ls=[(H._fan_pts(ctr,o1,2),H._polar_topo(n,2),0,.0060),(H._fan_pts(ctr,H._teardrop(0,0,R),3),tp,1,.0068),(H._polar_pts((-.3*R,-.45*R),H._ell_r(.17*R,.28*R),1,16,1),H._polar_topo(16,1),2,.0076)]
        s.drop=H._decal('Hero_Drop',Ls,None,[m['sweat_ink'],m['sweat'],wh],hd,col); s.drop.rotation_mode='XYZ'; s.drop.hide_render=True
    def sweat(s,u=None,v=0,k=1.):
        s.drop.hide_render=u is None
        if u is None: return
        # u>0 = hero's left; angles on the head sphere.  Scaling is about the head centre, so keep it at 1
        s.drop.rotation_euler=Euler((-v/.3,0,u/.3),'XYZ')
    def express(s,name='neutral',amt=1.,grin=0.,blink=0.,look=0.):
        key=(name,round(amt,2),round(grin,2),round(blink,2),round(look,2))
        if key==s.last: return
        s.last=key; H.set_expression(s.h,name,None,amt); H.set_blink(s.h,blink); H.set_look(s.h,look)
        s.grin.data.shape_keys.key_blocks['grin'].value=grin; s.grin.hide_render=grin<.02
        for k in ('mouth','teeth','tooth_lines','tongue'):
            if k in s.h['face']: s.h['face'][k].hide_render=grin>=.02
    def solve(s,p,ground=True):
        M={}; bas={}
        def fin(n,A,rot):            # rot = wanted posed rotation (rig space)
            q=(A.to_3x3().to_quaternion().inverted()@rot).normalized(); bas[n]=q; M[n]=A@q.to_matrix().to_4x4()
        for n in s.rest:
            rl=s.rel[n]
            if n in ('forearm.R','hand.R') and p['stR']!=1: rl=rl.copy(); rl.translation.y*=p['stR']
            A=(M[s.par[n]]@rl) if s.par[n] else rl; Aq=A.to_3x3().to_quaternion()
            if n in ('hips','spine','chest','neck','head','curl'):
                e=Euler([math.radians(x) for x in p[n]],'XYZ').to_quaternion(); rq=s.rest[n].to_3x3().to_quaternion(); pq=M[s.par[n]].to_3x3().to_quaternion()@s.rest[s.par[n]].to_3x3().to_quaternion().inverted(); fin(n,A,pq@e@rq); continue
            sd=n[-1]; k={'upper_arm':'ua','forearm':'fa','thigh':'th','shin':'sh'}.get(n[:-2])
            if k:
                y=Aq@V((0,1,0)); fin(n,A,y.rotation_difference(p[k+sd].normalized())@Aq); continue
            if n[:-2]=='foot': fin(n,A,Euler((math.radians(p['ft'+sd]),0,0)).to_quaternion()@s.rest[n].to_3x3().to_quaternion()); continue
            if n[:-2]=='shoulder': up=p['sp'+sd]; fin(n,A,Euler((0,math.radians(-up if sd=='L' else up),0)).to_quaternion()@Aq); continue
            if n[:2]=='f_':
                _,f,sg=n[:-2].split('_'); a={'1':88,'2':100} if f!='thumb' else {'1':35,'2':55}; bas[n]=Quaternion((1,0,0),math.radians(a[sg]*p['fi'+sd])); M[n]=A@bas[n].to_matrix().to_4x4(); continue
            bas[n]=Quaternion(); M[n]=A
        dz=p['dz']
        if ground: dz+=getattr(s,'ank',.075)-min(M['shin.'+x].translation.z+(M['shin.'+x].to_3x3()@V((0,s.rig.data.bones['shin.'+x].length,0))).z-.07*abs(math.sin(math.radians(p['ft'+x]))) for x in 'LR')
        s.M=M; s.dz=dz; return bas,dz
    def set(s,p,loc,rot,ground=True):
        """loc = world position of the point on the ground below the hero; rot = yaw degrees or quaternion"""
        bas,dz=s.solve(p,ground); PB=s.rig.pose.bones
        for n,q in bas.items(): PB[n].rotation_quaternion=q
        PB['upper_arm.R'].scale=PB['forearm.R'].scale=(1,p['stR'],1)
        q=rot if isinstance(rot,Quaternion) else Quaternion((0,0,1),math.radians(rot)); s.q=q; s.loc=V(loc)+q@V((0,0,dz))
        s.root.location=s.loc; s.root.rotation_quaternion=q; k=s.st; s.root.scale=(k**-.5,k**-.5,k)
    def pt(s,bone,along=1.): v=s.M[bone]@V((0,along*s.rig.data.bones[bone].length,0)); k=s.st; return s.loc+s.q@V((v.x*k**-.5,v.y*k**-.5,v.z*k))
L1_,L2_=.3153,.2715
def leg2(f,u):
    """ankle target relative to the hip (forward, up) -> thigh / shin directions (forward, up); knee bends forward"""
    d=min(math.hypot(f,u),(L1_+L2_)*.998); d=max(d,.10); a=math.atan2(f,-u); c=(L1_**2+d*d-L2_**2)/(2*L1_*d); th=a+math.acos(max(-1,min(1,c)))
    kx,ky=L1_*math.sin(th),-L1_*math.cos(th); k=d/max(1e-6,math.hypot(f,u)); fx,ux=f*k,u*k; return (math.sin(th),-math.cos(th)),((fx-kx)/L2_,(ux-ky)/L2_)
def runpose(ph,cyc=3.2,lean=24,amp=1.):
    """sprint pose at phase ph (cycles).  cyc = metres travelled per cycle: the stance foot moves back at exactly body speed, so it never slides"""
    o={}; F0,ST=.33,.74; sf=min(.40,ST/cyc); w2=4*math.pi*(ph-sf/2); hip=.555-.035*math.cos(w2)
    for sd,off,sx in (('L',0,1),('R',.5,-1)):
        q=(ph+off)%1.
        if q<sf: k=q/sf; f=F0-ST*k; h=.075+.075*max(0,(k-.55)/.45)**1.5; pit=-14+14*min(1,k/.25) if k<.25 else 58*max(0,(k-.45)/.55)**1.3
        else:
            k=(q-sf)/(1-sf); e=k*k*(3-2*k); f=(F0-ST)+ST*e+.10*math.sin(math.pi*k)*(1 if k>.4 else k/.4)+(-.10*math.sin(math.pi*min(1,k*2.2)) if k<.4545 else 0); h=.15+(.075-.15)*k+.40*amp*math.sin(math.pi*min(1,k**.72))**1.2; pit=58+30*math.sin(math.pi*min(1,k*2))*(k<.5)-72*max(0,(k-.35)/.65)**.9
        t_,s_=leg2(f,h-hip); o['th'+sd]=D(t_[0],.10*sx,t_[1]); o['sh'+sd]=D(s_[0],.03*sx,s_[1]); o['ft'+sd]=pit
        b=math.radians(-62*amp*math.cos(2*math.pi*(q-.04))-6); o['ua'+sd]=D(math.sin(b),.30*sx,-math.cos(b)); e=b+math.radians(88+22*math.cos(2*math.pi*(q-.54))); o['fa'+sd]=D(math.sin(e),-.16*sx,-math.cos(e))
    w=math.cos(2*math.pi*(ph-.04)); return P(hips=(lean*.4,3*math.sin(2*math.pi*ph),-10*w),spine=(lean*.3,0,7*w),chest=(lean*.35,0,15*w),head=(-lean*.72,0,-9*w),curl=(-32+12*math.sin(w2),0,6*w),fiL=.95,fiR=.95,dz=hip-.66,**o)
class Chips:
    """little concrete bits: ballistic flight, bounce with energy loss, spin that dies on the floor"""
    def __init__(s,n=22):
        r=random.Random(7); T.OUTLINE_EVEN=True; a=T.toon('Chip','#a79cc9',rim=True); s.o=[]
        for i in range(n):
            k=r.uniform(.035,.11); o=T.prim('cube','Chip%d'%i,a,(0,0,0),(k,k*r.uniform(.6,1),k*r.uniform(.5,.9)),outline=.012); th=i/n*6.283+r.uniform(-.2,.2); s.o.append((o,V((math.cos(th),math.sin(th),0))*r.uniform(1.1,3.4),r.uniform(2.6,6.2),k,V((r.uniform(-14,14),r.uniform(-14,14),0))))
        T.OUTLINE_EVEN=False; s.hide()
    def hide(s):
        for x in s.o: x[0].hide_render=True
    def set(s,c,t,k=1.):
        for o,h,v,sz,w in s.o:
            o.hide_render=t<=0; g=11.; vz=v*k; z=0; q=t; T_=0; hv=1.; dist=.30/max(.3,k)
            while True:
                tf=2*vz/g
                if q<tf or vz<.25: break
                dist+=tf*hv; q-=tf; vz*=.38; hv*=.55
            if vz>=.25: z=vz*q-.5*g*q*q; dist+=q*hv; spin=t
            else: spin=.0
            o.location=V(c)+h*k*dist+V((0,0,sz*.8+max(0,z))); o.rotation_euler=tuple(w*min(t,1.1)) if spin else (0,0,w.x)
