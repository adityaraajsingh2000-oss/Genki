# the army scene (24 fps).  python army.py <L|M|N|O> fg f0 f1 step pct samples outdir   |   python army.py N plate   |   python army.py N sprite
# L launchers on the street, M jets over the roofs, N jets drop missiles, O riding along with one missile
import sys,time,json,os; sys.path.insert(0,'/root/w/proj/demo'); from street import *; from city import *; import street,photo,depth
from bpy_extras.object_utils import world_to_camera_view as w2c
FPS=24; N=dict(L=58,M=60,N=88,O=60); SH=sys.argv[1]; mode=sys.argv[2]; O='/root/w/proj/demo/cold2/'
T.reset_scene(); sc=bpy.context.scene; street.sky_night(); cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_end=6000; cd.clip_start=.05
R_=sc.render; night(sc); L.render_settings(sc,'preview'); R_.use_compositing=False; sc.eevee.use_overscan=False
def camrot(yaw,pitch,roll=0.):
    y,p=math.radians(yaw),math.radians(pitch); return V((math.sin(y)*math.cos(p),math.cos(y)*math.cos(p),math.sin(p))).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))
MY,MP_=math.degrees(math.atan2(MDIR.x,MDIR.y)),math.degrees(math.asin(MDIR.z))
if mode=='plate':                       # clean high sky for the two air shots
    q=camrot(MY,MP_-4); cam.rotation_euler=q.to_euler(); w,h,fp=3300,2300,1500; R_.resolution_x,R_.resolution_y,R_.resolution_percentage=w,h,100; cd.sensor_fit='HORIZONTAL'; cd.lens=fp*36/w; sc.eevee.taa_render_samples=4; R_.filepath=O+'p_N.png'; bpy.ops.render.render(write_still=True); json.dump(dict(R=[list(r) for r in q.to_matrix()],f=fp,w=w,h=h),open(O+'p_N.json','w')); sys.exit()
def hull(name,tile,ro=.42,me=.35,line=.016):   # painted metal: panel seams, streaks, worn edges
    m,nt=newmat(name); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='Col'; tc=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],s.inputs[0]); c=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(s.outputs[1],c.inputs[0]); nt.links.new(T._m(nt,'ADD',s.outputs[0],T._m(nt,'MULTIPLY',s.outputs[2],.8)),c.inputs[1])
    b=nt.nodes.new('ShaderNodeTexBrick'); nt.links.new(c.outputs[0],b.inputs['Vector']); I=b.inputs; I['Scale'].default_value=1.; I['Brick Width'].default_value=tile; I['Row Height'].default_value=tile*.55; I['Mortar Size'].default_value=line*tile; I['Mortar Smooth'].default_value=.2; I['Color1'].default_value=(1,1,1,1); I['Color2'].default_value=(.80,.80,.84,1); I['Mortar'].default_value=(.22,.22,.26,1)
    mu=T.mix_rgba(nt,'MULTIPLY',1); nt.links.new(at.outputs[0],mu.inputs[6]); nt.links.new(b.outputs[0],mu.inputs[7]); n=T.noise(nt,1.,T._vm(nt,'MULTIPLY',tc.outputs['Object'],(5/tile,.7/tile,5/tile)).outputs[0],5); m2=T.mix_rgba(nt,'MULTIPLY',1); nt.links.new(mu.outputs[2],m2.inputs[6]); nt.links.new(T._maprange(nt,n.outputs[0],.3,.7,.72,1.12),m2.inputs[7])
    p=nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(m2.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=ro; p.inputs['Metallic'].default_value=me; nt.links.new(photo.bump(nt,T._m(nt,'SUBTRACT',1.,b.outputs[1]),.5,.02*tile),p.inputs['Normal'])
    e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(at.outputs[0],e.inputs[0]); e.inputs[1].default_value=3.; x=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(at.outputs[1],x.inputs[0]); nt.links.new(p.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(x.outputs[0],o.inputs[0]); return m
def glassm():
    m,nt=newmat('Canopy'); p=nt.nodes.new('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=T.lin('#5a3a1c'); p.inputs['Metallic'].default_value=.9; p.inputs['Roughness'].default_value=.10; o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(p.outputs[0],o.inputs[0]); return m
def flamem():
    m,nt=newmat('Flame'); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='Col'; e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(at.outputs[0],e.inputs[0]); e.inputs[1].default_value=3.2; tr=nt.nodes.new('ShaderNodeBsdfTransparent'); x=nt.nodes.new('ShaderNodeMixShader'); g=nt.nodes.new('ShaderNodeNewGeometry'); f=T._m(nt,'ABSOLUTE',T._vm(nt,'DOT_PRODUCT',g.outputs['Normal'],g.outputs['Incoming']).outputs['Value'])
    nt.links.new(T._m(nt,'MULTIPLY',at.outputs[1],T._m(nt,'POWER',f,1.1)),x.inputs[0]); nt.links.new(tr.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(x.outputs[0],o.inputs[0]); m.surface_render_method='BLENDED'; return m
JM,MM,GM,FM=hull('JetM',1.7),hull('MisM',.9,.38,.15,.010),glassm(),flamem()
class Mo:
    """coloured mesh parts, forward = +Y"""
    def __init__(s): s.v=[];s.f=[];s.c=[];s.m=[]
    def add(s,P,F,col,mat=0,a=0.):
        o=len(s.v); s.v+=[tuple(p) for p in P]; q=T.lin(col)[:3] if isinstance(col,str) else None
        for f in F: s.f.append(tuple(o+i for i in f)); s.m.append(mat); s.c+=[q+(a,)]*len(f) if q else [col[i] for i in f]
    def loft(s,S,col,mat=0,n=28,off=(0,0),cap=True,a=0.):      # S: (y, half width, half height, z, squareness)
        P=[]; 
        for y,w,h,z,p in S:
            for k in range(n): t=2*math.pi*k/n; c,d=math.cos(t),math.sin(t); P.append((off[0]+w*math.copysign(abs(c)**p,c),y,off[1]+z+h*math.copysign(abs(d)**p,d)))
        F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(S)-1) for k in range(n)]
        if cap: F+=[tuple(range(n)),tuple(range((len(S)-1)*n,len(S)*n))]
        s.add(P,F,col,mat,a)
    def fin(s,a,b,c0,c1,sw,th,col,mat=0):     # root point a, tip point b, root/tip chord, tip sweep (backwards), thickness: a real diamond section
        a,b=V(a),V(b); nrm=(b-a).cross(V((0,1,0))).normalized()*th/2; P=[]
        for p,c,y0,k in ((a,c0,0,1.),(b,c1,-sw,.35)):
            P+=[p+V((0,y0,0)),p+V((0,y0-c*.35,0))+nrm*k,p+V((0,y0-c,0)),p+V((0,y0-c*.35,0))-nrm*k]
        s.add(P,[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]+[(4,5,6,7),(3,2,1,0)],col,mat)
    def box(s,x0,x1,y0,y1,z0,z1,col,mat=0,a=0.): s.add([(x,y,z) for z in (z0,z1) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col,mat,a)
    def make(s,name,mats,smooth=35):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f); at=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); at.data.foreach_set('color',np.array(s.c,np.float32).ravel()); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index',s.m); b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(smooth)); me.update(); return me
def flame(L_,r):
    m=Mo(); 
    for k,(ca,cb,l,q,al) in enumerate((('#fff3c4','#ffb23c',.45,.62,1.),('#ffa638','#ff4a12',1.,1.,.75))):
        S=[(0,.85),(-.06,1.05),(-.22,1.),(-.5,.70),(-.8,.32),(-1,.02)]; n=16; P=[(r*q*w*math.cos(6.2832*j/n),y*L_*l,r*q*w*math.sin(6.2832*j/n)) for y,w in S for j in range(n)]; A,B_=np.array(T.lin(ca)[:3]),np.array(T.lin(cb)[:3]); C_=[tuple(A*(1+y)+B_*-y)+(al*max(0,1+y*1.02),) for y,w in S for j in range(n)]
        m.add(P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(S)-1) for j in range(n)],C_)
    return m.make('Fl',[FM],180)
def missile_mesh():
    m=Mo(); r=.115; W_='#e8e6ea'; D_='#3a3c4a'
    m.loft([(1.95,.004,.004,0,1),(1.92,.030,.030,0,1),(1.86,.052,.052,0,1)],'#20222e',1); m.loft([(1.86,.052,.052,0,1),(1.74,.078,.078,0,1),(1.58,.100,.100,0,1),(1.40,.112,.112,0,1)],D_)
    m.loft([(1.40,r,r,0,1),(1.18,r,r,0,1)],W_); m.loft([(1.18,r*1.03,r*1.03,0,1),(1.10,r*1.03,r*1.03,0,1)],'#ffc93a'); m.loft([(1.10,r,r,0,1),(-.55,r,r,0,1)],W_); m.loft([(-.55,r*1.03,r*1.03,0,1),(-.66,r*1.03,r*1.03,0,1)],'#d8402e'); m.loft([(-.66,r,r,0,1),(-1.45,r,r,0,1)],W_); m.loft([(-1.45,r*1.04,r*1.04,0,1),(-1.53,r*1.04,r*1.04,0,1)],D_); m.loft([(-1.53,.098,.098,0,1),(-1.62,.085,.085,0,1),(-1.60,.066,.066,0,1),(-1.50,.05,.05,0,1)],'#23242e',n=20)
    for k in range(4):
        a=math.pi/4+k*math.pi/2; c,d=math.cos(a),math.sin(a); m.fin((c*r*.9,.42,d*r*.9),(c*.36,.42,d*.36),.62,.20,.36,.022,D_); m.fin((c*r*.9,-1.0,d*r*.9),(c*.40,-1.0,d*.40),.46,.26,.20,.024,'#d8402e')
        m.fin((c*r*.9,1.32,d*r*.9),(c*.20,1.32,d*.20),.16,.08,.07,.014,D_)
    for y in (.55,-.25): m.box(-.03,.03,y-.05,y+.05,.10,.145,D_)
    return m.make('Missile',[MM,GM])
def jet_mesh():
    m=Mo(); A='#76808f'; B_='#59626f'; D_='#2b2e3a'
    m.loft([(8.9,.02,.02,-.10,1),(8.6,.10,.10,-.09,1),(7.6,.33,.32,-.05,1),(6.6,.52,.52,.0,1)],B_); m.box(-.014,.014,8.8,9.7,-.115,-.09,D_)
    m.loft([(6.6,.52,.52,.0,1),(5.2,.70,.72,.06,.95),(3.6,.86,.88,.12,.9),(2.4,1.10,.86,.10,.8),(.6,1.42,.84,.06,.7),(-2.4,1.46,.80,.04,.7),(-5.2,1.30,.68,.04,.75),(-6.5,1.08,.56,.04,.8)],A)
    m.loft([(5.9,.06,.05,.50,1),(5.3,.34,.36,.62,1),(4.4,.45,.60,.68,1),(3.4,.45,.62,.70,1),(2.3,.36,.44,.72,1),(1.2,.18,.20,.74,1),(.4,.05,.06,.76,1)],'#ffffff',1,24)
    for y in (4.35,3.0): m.loft([(y+.05,.475,.63,.68,1),(y-.05,.475,.63,.68,1)],D_,0,24)
    m.loft([(1.0,.28,.18,.78,1),(-2.,.36,.22,.74,1),(-5.8,.20,.14,.62,1)],A,0,16)
    for q in (1,-1):
        m.loft([(3.5,.44,.60,-.22,.45),(3.4,.50,.66,-.22,.45),(1.6,.52,.66,-.20,.5),(-1.8,.50,.60,-.12,.6)],B_,0,24,(q*1.12,0)); m.loft([(3.54,.40,.56,-.22,.45),(3.52,.40,.56,-.22,.45)],'#0d0e16',0,24,(q*1.12,0))
        for r0,y0,y1,c in ((.60,-6.2,-6.7,B_),(.56,-6.7,-7.25,D_),(.49,-7.25,-7.7,'#4a3a36')): m.loft([(y0,r0,r0,.04,1),(y1,r0*.93,r0*.93,.04,1)],c,0,26,(q*.66,0))
        m.loft([(-7.71,.40,.40,.04,1),(-7.72,.40,.40,.04,1)],'#ff9a3a',0,26,(q*.66,0),a=1.)
        m.fin((q*1.35,2.9,-.02),(q*5.6,2.9,-.12),5.0,1.25,3.0,.24,A); m.fin((q*.95,5.3,.10),(q*1.62,5.3,.0),3.2,.4,2.5,.10,B_)             # wing, leading-edge extension
        m.fin((q*1.05,-4.7,-.02),(q*3.35,-4.7,-.10),2.5,.85,1.7,.13,A); m.fin((q*1.0,-3.4,.45),(q*1.62,-3.4,2.75),2.7,1.0,1.7,.13,B_); m.fin((q*1.55,-4.95,2.44),(q*1.63,-4.95,2.79),1.2,.95,.10,.15,'#d8402e')
        for x in (2.7,4.0): m.loft([(1.15-abs(x-2.7)*.6,.05,.07,-.24,1),(.6-abs(x-2.7)*.6,.09,.17,-.27,.8),(-1.6-abs(x-2.7)*.6,.09,.17,-.27,.8),(-2.1-abs(x-2.7)*.6,.04,.07,-.24,1)],D_,0,14,(q*x,0))
        m.loft([(1.2,.03,.03,0,1),(.9,.075,.075,0,1),(-1.9,.075,.075,0,1),(-2.1,.05,.05,0,1)],D_,0,12,(q*5.63,-.12)); m.box(q*5.63-.05,q*5.63+.05,.95,1.12,-.17,-.07,'#ff4a4a' if q>0 else '#4affa0',0,1.)
    return m.make('Jet',[JM,GM])
def truck_mesh():
    m=Mo(); G1,G2,D_='#5f6a4a','#4a5439','#25262c'
    m.box(-1.25,1.25,-4.6,4.4,.85,1.12,D_); m.box(-1.28,1.28,2.35,4.5,1.12,2.75,G1); m.box(-1.2,1.2,2.45,4.0,2.75,2.95,G2); m.box(-1.30,1.30,4.5,4.72,.70,1.25,D_)
    for q in (1,-1):
        m.box(q*.35-.45,q*.35+.45 if 0 else q*.35+.45,4.5,4.53,1.95,2.55,'#10131f',0); m.box(q*1.0-.16,q*1.0+.16,4.72,4.76,.85,1.05,'#fff0c0',0,1.); m.box(q*1.0-.16,q*1.0+.16,-4.66,-4.6,.92,1.08,'#ff3a30',0,1.); m.box(q*1.285-.01,q*1.285+.01,2.8,3.7,1.9,2.5,'#10131f',0); m.box(q*1.42-.10,q*1.42+.10,4.1,4.3,1.9,2.4,D_)
        for y in (3.4,-.6,-2.0,-3.4): 
            P=[(q*1.02+dx*q,y+.56*math.cos(6.2832*k/18),.56+.56*math.sin(6.2832*k/18)) for dx in (0,.42) for k in range(18)]; m.add(P,[(k,(k+1)%18,18+(k+1)%18,18+k) for k in range(18)]+[tuple(range(18)),tuple(range(18,36))],'#1b1c22'); P=[(q*1.455,y+.27*math.cos(6.2832*k/12),.56+.27*math.sin(6.2832*k/12)) for k in range(12)]; m.add(P,[tuple(range(12))],'#77806a')
        m.box(q*1.1-.2,q*1.1+.2,.3,2.1,1.12,1.6,G2); m.box(q*1.5-.12,q*1.5+.12,-4.2,-3.9,.1,1.0,D_)
    m.loft([(-1.6,.9,.22,1.3,.8),(-3.6,.9,.22,1.3,.8)],D_)
    return m.make('Truck',[MM,GM])
def pod_mesh():                                # 2 x 3 launch tubes, local +Y = where it shoots, pivot at the rear end
    m=Mo(); G1,G2='#5f6a4a','#4a5439'; m.box(-1.22,1.22,-.3,4.6,-.06,.04,'#25262c')
    for i in range(3):
        for j in range(2):
            x,z=(i-1)*.78,.42+j*.76; m.loft([(4.62,.34,.34,0,.6),(4.5,.36,.36,0,.6),(.0,.36,.36,0,.6)],G1 if (i+j)%2 else G2,0,20,(x,z)); m.loft([(4.64,.27,.27,0,1),(4.63,.27,.27,0,1)],'#0b0c10',0,20,(x,z)); [m.loft([(y+.06,.38,.38,0,.6),(y-.06,.38,.38,0,.6)],'#25262c',0,20,(x,z)) for y in (3.3,1.4)]; m.loft([(3.05,.365,.365,0,.6),(2.95,.365,.365,0,.6)],'#ffc93a',0,20,(x,z))
    return m.make('Pod',[MM])
def ob(name,me,par=None): o=link(bpy.data.objects.new(name,me)); o.parent=par; return o
def face(dr,roll=0.): return V(dr).normalized().to_track_quat('Y','Z')@Quaternion((0,1,0),math.radians(roll))
def setq(o,p,q,s=1.): o.location=p; o.rotation_mode='QUATERNION'; o.rotation_quaternion=q; o.scale=(s,s,s)
def words(s,sz,par):
    c=bpy.data.curves.new('W','FONT'); c.body=s; c.size=sz; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=0; o=link(bpy.data.objects.new('W',c)); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    b=bmesh.new(); b.from_mesh(me); bmesh.ops.triangulate(b,faces=b.faces); [bmesh.ops.subdivide_edges(b,edges=b.edges[:],cuts=1) for _ in range(2)]; r=.1165
    for v in b.verts: x,y=v.co.x,v.co.y; a=y/r; v.co=(-r*math.cos(a),-x,r*math.sin(a))          # hand-painted along the left side of the body
    b.to_mesh(me); m,nt=newmat('Paint'); emit(nt,T.lin('#7c1420') if 0 else _rgb(nt,'#5a0f24')); me.materials.clear(); me.materials.append(m); return ob('Words',me,par)
def _rgb(nt,h): n=nt.nodes.new('ShaderNodeRGB'); n.outputs[0].default_value=T.lin(h); return n.outputs[0]
MIS=missile_mesh(); MFL=flame(2.6,.13)
if mode=='sprite':
    o=ob('m',MIS); setq(o,V((0,0,0)),face((1,0,0))); cd.type='ORTHO'; cd.ortho_scale=4.; cam.location=(0,-10,0); cam.rotation_euler=(math.pi/2,0,0); R_.film_transparent=True; R_.image_settings.color_mode='RGBA'; bpy.data.objects['Dome'].hide_render=True; R_.resolution_x,R_.resolution_y,R_.resolution_percentage=640,160,100; sc.eevee.taa_render_samples=16; R_.filepath=O+'missile.png'; bpy.ops.render.render(write_still=True); sys.exit()
f0,f1,st,pct,smp=[int(x) for x in sys.argv[3:8]]; out=sys.argv[8]
bpy.data.objects['Dome'].hide_render=True
met=None
if SH in 'NO':
    met=Meteor2()
    for m in {x for o in [met.rock]+[q[0] for q in met.shell] for x in o.data.materials}:
        nt=m.node_tree
        for n in [n for n in nt.nodes if n.type=='EMISSION']:
            c=n.inputs[0]; mx=T.mix_rgba(nt); mx.inputs[0].default_value=.22; mx.inputs[7].default_value=T.lin('#ffab7c')
            if c.links: src=c.links[0].from_socket; nt.links.remove(c.links[0]); nt.links.new(src,mx.inputs[6])
            else: mx.inputs[6].default_value=c.default_value
            nt.links.new(mx.outputs[2],c)
class Mi:
    def __init__(s): s.o=ob('Mi',MIS); s.fl=ob('MiF',MFL,s.o); s.fl.location=(0,-1.58,0); s.fl.visible_shadow=False
    def set(s,p,d,roll=0.,burn=1.,sc_=1.,vis=True):
        setq(s.o,p,face(d,roll),sc_); s.o.hide_render=not vis; s.fl.hide_render=not vis or burn<=0; s.fl.scale=(1+.15*random.random(),max(.05,burn)*random.uniform(.8,1.15),1+.15*random.random())
class Jet:
    def __init__(s,me,fl,load=True):
        s.o=ob('Jet',me); s.f=[ob('JF',fl,s.o) for _ in (0,1)]; [setattr(q,'location',V((x*.66,-7.6,.04))) for q,x in zip(s.f,(1,-1))]; [setattr(q,'visible_shadow',False) for q in s.f]; s.p=[V((q*x,-.35-abs(x-2.7)*.6,-.62)) for x in (2.7,4.0) for q in (1,-1)]; s.m=[]
        if load:
            for p in s.p: o=ob('Rk',MIS,s.o); o.location=p; s.m.append(o)
    def set(s,p,d,roll=0.,burn=1.): setq(s.o,p,face(d,roll)); [setattr(q,'scale',(1+.08*random.random(),burn*random.uniform(.88,1.1),1+.08*random.random())) for q in s.f]
if SH in 'MN': JME,JFL=jet_mesh(),flame(6.5,.46); jets=[Jet(JME,JFL) for _ in range(3)]
if SH=='L': TR,PO=truck_mesh(),pod_mesh(); trucks=[(ob('Tr',TR),ob('Po',PO)) for _ in range(3)]; mis=[Mi() for _ in range(9)]
if SH=='N': mis=[Mi() for _ in range(6)]
if SH=='O': mis=[Mi() for _ in range(7)]; words('GO AWAY',.185,mis[0].o).location=(0,.28,0)
fill=link(bpy.data.objects.new('Fill',bpy.data.lights.new('Fill','SUN'))); fill.data.energy=dict(L=1.5,M=1.1,N=1.5,O=1.5)[SH]; fill.data.color=(.80,.78,1.); fill.data.use_shadow=False; fill.data.angle=.4
photo.rest([o for o in bpy.data.objects if o.type=='MESH'])
R_.film_transparent=True; R_.image_settings.color_mode='RGBA'; sc.eevee.use_shadows=True; sc.eevee.taa_render_samples=smp; R_.resolution_x,R_.resolution_y,R_.resolution_percentage=1920,1080,pct; os.makedirs(O+out+'/'+SH,exist_ok=True)
def pr(p): v=w2c(sc,cam,V(p)); return [v.x*1920,(1-v.y)*1080,v.z]
def trail(pts,r0,gr,life):                 # list of (world point, age) -> screen discs, near ones biggest
    o=[]
    for p,a in pts:
        q=pr(p)
        if q[2]>.5 and a<life: o.append([q[0],q[1],(r0+gr*a)*cd.lens/36*1920/q[2],max(0,1-a/life),q[2]])
    return o
UP=V((0,0,1)); SIDE=MDIR.cross(UP).normalized(); LIFT=SIDE.cross(MDIR).normalized()      # flight frame: forward = to the meteor
def fl(x,y,z): return SIDE*x+MDIR*y+LIFT*z
rr=random.Random(5)
for f in range(f0,min(f1,N[SH]),st):
    fn=O+out+'/%s/%04d.png'%(SH,f)
    if os.path.exists(fn) and os.path.exists(fn[:-3]+'json'): continue
    t=f/FPS; random.seed(f); fx=dict(sh=[],tr=[],gl=[]); q0=time.time()
    if SH=='L':
        shk=sum(max(0,1-abs(t-t0-.05)/.25) for t0 in (.45,.85,1.25,1.6)); q=camrot(-1+1.5*t/2.4,lp(13.5,21,ez((t-.5)/1.6)),-3+t); cam.location=(.7,33,.7); lens=25*(1+.02*t); foc=14
    if SH=='M': k=ez((t-.45)/1.2); cam.location=(0,30,17); q=camrot(lp(2,MY,k),lp(33,26,k),lp(-8,5,k)); lens=lp(27,34,k); foc=60
    if SH=='N': k=ez(t/3.6); cam.location=fl(lp(-13.5,-10.5,k),lp(-15.5,-21.,k),lp(1.0,-5.2,k)); q=(fl(lp(1.2,1.5,k),lp(4,30,k),lp(-.2,1.5,k))-V(cam.location)).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(lp(-9,5,k))); lens=lp(33,30,k); foc=16
    if SH=='O': k=ez(t/2.4); a=math.radians(lp(128,152,k)); d_=lp(3.0,3.9,k); cam.location=fl(-d_*math.sin(a),d_*math.cos(a)+.2,lp(-.35,.75,k)); q=(fl(lp(.1,.25,k),lp(.75,3.4,k),lp(.05,.0,k))-V(cam.location)).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(lp(7,-6,k)+.5*math.sin(t*33))); lens=lp(31,28,k); foc=4
    fill.rotation_euler=(q@Quaternion((1,0,0),math.radians(-22))@Quaternion((0,1,0),math.radians(-18))).to_euler(); cam.rotation_euler=q.to_euler(); cd.lens=lens; cd.dof.use_dof=True; cd.dof.focus_distance=foc; cd.dof.aperture_fstop=2.8; bpy.context.view_layer.update(); fx['cam']=dict(R=[list(r) for r in q.to_matrix()],f=lens/36*1920)
    if met: s_=dict(N=5.4,O=lp(7.5,12.5,min(1,t/2.5)**1.6))[SH] if SH=='O' else 5.4*(1+.03*t); base=V(cam.location); c=base+MDIR*900; met.set(c,V((.55,.35,.78)),t,(t*.22,t*.16,.4),scale=s_); fx['met']=pr(c); fx['metr']=7*s_/900*lens/36*1920
    if SH=='L':
        j=0
        for i,((tr,po),(x,y,yaw)) in enumerate(zip(trucks,((-2.15,45.5,5),(2.5,50.,-4),(-1.9,60.,3)))):
            rec=sum(math.exp(-(t-a)*7)*(t>a) for a in ((.45,1.25,2.0),(.85,1.6,2.2),(1.05,1.45,1.9))[i])*.05; rq=Quaternion((0,0,1),math.radians(180+yaw)); setq(tr,V((x,y,-rec*.6)),rq); aim=(V((x+MDIR.x*900,y+900*MDIR.y,900*MDIR.z))-V((x,y,2))).normalized(); pv=V((x,y,1.45))+rq@V((0,-.4 if 0 else -3.9,0)); pv=V((x,y+1.2,1.5)); setq(po,pv-aim*rec*3,face(aim))
            for n_,a in enumerate(((.45,1.25,2.0),(.85,1.6,2.2),(1.05,1.45,1.9))[i]):
                pq=face(aim); s0=pv+pq@V(((n_-1)*.78,2.,1.18 if n_!=1 else .42)); u=t-a; d=22*max(0,u)+70*max(0,u)**2; p=s0+aim*d; mis[j].set(p,aim,40*u,1.2,1.25,u>0 and d<600); j+=1
                if u>0:
                    if d<600: fx['tr'].append(trail([(s0+aim*(d*k/26)+V((rr.uniform(-.1,.1),0,0)),u*(1-(k/26)**.6)) for k in range(26)],.22,1.5,1.7)); fx['gl'].append(pr(p-aim*2.4)+[1.1*lens/36*1920/max(1,(p-V(cam.location)).length)])
                    if u<.30: fx['gl'].append(pr(s0+aim*3)+[(1-u/.3)*5*lens/36*1920/(s0-V(cam.location)).length])
                    b=pv-aim*.4; fx['tr'].append(trail([(b+V((rr.uniform(-1,1)*(1+3*u),rr.uniform(-.3,1.)*(1+3*u),rr.uniform(-1.,.5)+.8*u)),u*.7+rr.random()*.2) for _ in range(9)],.5,1.5,1.7))
            c_=[pr(tr.matrix_world@V((a,b,0)) if 0 else V((x,y,0))+rq@V((a,b,0))) for a,b in ((-1.7,-4.9),(1.7,-4.9),(1.7,6.8),(-1.7,6.8))]; fx['sh'].append([z[:2] for z in c_])
        fx['shk']=shk
    if SH=='M':
        for jt,(x,z,dt,rl) in zip(jets,((2.5,15.5,.0,10),(-9.5,19.,.16,-16),(15.,21.,.30,22))):
            u=t-.42-dt; dr=V((MDIR.x*1.0+(-x*.004),MDIR.y,.26+.10*max(0,u))).normalized(); p=V((x,30,17))+V((0,0,z*.52))+dr*(150*u); jt.set(p,dr,rl*math.cos(u*2.)+4*math.sin(t*9+x),1.); vis=(p-V(cam.location)).dot(q@V((0,0,-1)))>-14; [setattr(o,'hide_render',not vis) for o in [jt.o]+jt.o.children_recursive]
            if u>0:
                for s_ in (1,-1): e=face(dr,rl)@V((s_*.66,-7.9,.04)); fx['gl'].append(pr(p+e)+[1.5*lens/36*1920/max(3,(p+e-V(cam.location)).length)]); fx['tr'].append(trail([(p+face(dr,rl)@V((s_*5.6,-2,-.1))-dr*(k*3.2),k*3.2/150) for k in range(int(min(46,150*u/3.2)))],.06,.9,1.0))
        fx['shk']=sum(1.6*math.exp(-abs(t-.42-d)*4.5) for d in (0,.16,.30))
    if SH=='N':
        P_=[(0,0,0,0),(8.5,-9.5,1.8,5),(-6.5,17.,3.2,-6)]; T0=(1.05,1.30,1.62,1.86); 
        for i,(jt,(x,y,z,rl)) in enumerate(zip(jets,P_)):
            w=fl(x+.25*math.sin(t*1.7+i*2),y+.3*math.sin(t*1.3+i),z+.22*math.sin(t*2.1+i*1.3)); jq=face(MDIR,rl+2*math.sin(t*1.9+i)); setq(jt.o,w,jq); [setattr(g,'scale',(1,random.uniform(.85,1.1),1)) for g in jt.f]
            for s_ in (1,-1): e=w+jq@V((s_*.66,-8.1,.04)); fx['gl'].append(pr(e)+[1.5*lens/36*1920/max(3,(e-V(cam.location)).length)]); fx['tr'].append(trail([(w+jq@V((s_*5.6,-2-k*1.5,-.1)),k*.03) for k in range(22)],.05,.5,.66))
            for n_,a in enumerate(T0 if i==0 else (2.1,2.35)):
                if i==1 and n_>1 or i==2: continue
                u=t-a; m_=mis[n_ if i==0 else 4+n_]; jt.m[n_].hide_render=u>0
                if u<=0: m_.set(V((0,0,0)),MDIR,vis=False); continue
                ig=u-.34; dr=min(u,.6); fwd=0 if ig<0 else 9*ig+62*ig**2; p=w+jq@jt.p[n_]+fl(0,fwd-1.2*min(u,.34),-2.6*dr**1.4); m_.set(p,MDIR+LIFT*(-.05*math.exp(-u*3)),30*u,0 if ig<0 else 1.5,1.,fwd<800)
                if ig>0:
                    fx['gl'].append(pr(p-MDIR*1.9)+[(.62+1.6*max(0,1-ig/.2))*lens/36*1920/max(1,(p-V(cam.location)).length)]); s0=w+jq@jt.p[n_]+fl(0,-1.6,-1.5); fx['tr'].append(trail([(s0.lerp(p-MDIR*1.7,k/40)-fl(0,30*ig*(1-k/40),0),ig*(1-(k/40)**.55)) for k in range(40)],.10,.75,1.6))
    if SH=='O':
        S_=[(0,0,0),(4.6,3.5,1.1),(-1.6,8.5,2.6),(7.5,9.5,-1.8),(2.2,15,3.6),(-6.5,17,-1.6),(11,20,3.)]
        for i,(m_,(x,y,z)) in enumerate(zip(mis,S_)):
            w=fl(x+.10*math.sin(t*3+i*2),y+.35*math.sin(t*1.4+i),z+.10*math.sin(t*2.6+i)); m_.set(w,MDIR+SIDE*.012*math.sin(t*3+i),(4*math.sin(t*2) if i==0 else 25*t+40*i),1.35,1.); fx['gl'].append(pr(w-MDIR*2.)+[.60*lens/36*1920/max(1,(w-V(cam.location)).length)]); fx['tr'].append(trail([(w-MDIR*(1.8+k*.55+.012*k*k)+fl(.05*math.sin(k*.9-t*24),0,.05*math.cos(k*.7-t*24)),k*.022) for k in range(60)],.09,.55,1.35))
        fx['shk']=.22
    R_.filepath=fn; bpy.ops.render.render(write_still=True); json.dump(fx,open(fn[:-3]+'json','w')); print('F',SH,f,round(time.time()-q0,1),flush=True)
print('DONE',SH)
