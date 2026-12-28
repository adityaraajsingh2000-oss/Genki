# "Volt" - original tall hero: ~5.6 heads, spiky navy hair with an electric streak, open hooded jacket, wraps, joggers, high-tops.
# Same bone names as lib/hero.py so every pose tool keeps working; the library file itself is untouched.
import hero as H, toonlib as T, bpy, bmesh, math, random, numpy as np
from mathutils import Vector as V, Matrix, noise as N
ss=H._sstep; HZ=1.785; HS=(.510,.530,.558)          # head centre height, head scale (library head has R=.30)
H.HAND_SCALE=1.36
K=1.30; H.EYE_U=.102; H.ANGRY_CUT*=K; _es=H._ell_r; _l0,_b0=H._lid_line,H._brow_line          # bigger, readable eyes / brows (judge note)
_e0=H._eye_states
def _eyes():
    H._ell_r=lambda hw,hh,top=None,bot=None,n=2.:_es(hw*K,hh*K,top,(bot[0]*K,bot[1]) if bot else None,n)
    try: return _e0()
    finally: H._ell_r=_es
H._eye_states=_eyes
def _lid(st):
    if st=='angry': return [(u,H.ANGRY_CUT+H.ANGRY_SLOPE*u+.003) for u in np.linspace(-.044,.056,20)],.0115
    c,w=_l0(st); return [(u*K,v*K) for u,v in c],w*1.15
H._lid_line=_lid
def _brow(st): c,w=_b0(st); return [(u*1.04,v+(.020 if st!='angry' else .016)) for u,v in c],w*1.12
H._brow_line=_brow
H._wrist=lambda sx:V((sx*.318,-.012,.955))
H._INFL={"hips":(.17,.12,.11),"spine":(.16,.11,.12),"chest":(.19,.12,.15),"neck":(.06,.06,.07),"head":(.2,.2,.2),"shoulder":(.07,)*3,"upper_arm":(.055,)*3,"forearm":(.045,)*3,"hand":(.04,)*3,"thigh":(.095,)*3,"shin":(.065,)*3,"foot":(.05,)*3}
def table():
    B=[("root",(0,0,0),(0,.3,0),None,False,None),("hips",(0,0,.98),(0,0,1.10),"root",True,None),("spine",(0,0,1.10),(0,0,1.27),"hips",True,None),("chest",(0,0,1.27),(0,0,1.52),"spine",True,None),
       ("neck",(0,.012,1.53),(0,.004,1.655),"chest",True,None),("head",(0,.004,1.655),(0,0,2.0),"neck",True,None),("curl",(0,-.03,1.96),(0,-.03,2.06),"head",False,(0,-1,0))]
    for s,sx in (("L",1),("R",-1)):
        W=H._wrist(sx); F=H._hand_frame(sx)[2]
        B+=[("shoulder."+s,(sx*.04,0,1.505),(sx*.20,.01,1.475),"chest",True,None),("upper_arm."+s,(sx*.222,.012,1.455),(sx*.277,.026,1.20),"shoulder."+s,True,(0,-1,0)),("forearm."+s,(sx*.277,.026,1.20),tuple(W),"upper_arm."+s,True,(0,-1,0)),
            ("hand."+s,tuple(W),tuple(W+F*.075*H.HAND_SCALE),"forearm."+s,True,(-sx,0,0)),("thigh."+s,(sx*.098,0,.965),(sx*.112,-.014,.525),"hips",True,(0,-1,0)),("shin."+s,(sx*.112,-.014,.525),(sx*.122,.016,.105),"thigh."+s,True,(0,-1,0)),("foot."+s,(sx*.122,.016,.105),(sx*.130,-.165,.04),"shin."+s,True,(0,0,1))]
        g=H._hand_geo(sx)
        for f,(p,r) in g["fingers"].items():
            z=tuple(g["N"]) if f!="thumb" else tuple((g["N"]-g["A"]).normalized())
            B+=[("f_%s_1.%s"%(f,s),tuple(p[1]),tuple(p[2]),"hand."+s,True,z),("f_%s_2.%s"%(f,s),tuple(p[2]),tuple(p[-1]),"f_%s_1.%s"%(f,s),True,z)]
    return B
H._bone_table=table
def body_bm():
    bm=bmesh.new(); z0=.86
    tk=[(.86,.10,.085,0),(.93,.158,.112,0),(1.00,.166,.114,0),(1.09,.148,.100,0),(1.17,.139,.096,0),(1.26,.154,.106,-.002),(1.36,.184,.120,-.006),(1.44,.193,.118,-.004),(1.50,.168,.100,.002),(1.545,.112,.080,.006),(1.58,.073,.064,.008),(1.62,.061,.060,.006),(1.72,.058,.058,.002),(1.80,.055,.055,0)]
    H.loft(bm,[(0,0,.86),(0,0,1.17),(0,0,1.45),(0,0,1.80)],[(z-z0,a,b,0,o) for z,a,b,o in tk],n=80,segs=44,expo=2.3,bulges=[(1.38-z0,.06,(.5,-1,0),.07),(1.38-z0,.06,(-.5,-1,0),.07),(.96-z0,.07,(0,1,0),.10)])
    for sx in (1,-1):
        H.loft(bm,[(sx*.02,.012,1.575),(sx*.11,.012,1.535),(sx*.20,.012,1.475)],[(0,.045,.045),(.1,.045,.050),(.2,.058,.058)],n=22,segs=22,hint=(0,0,1))
        W=H._wrist(sx); p=[(sx*.17,.008,1.475),(sx*.224,.012,1.45),(sx*.250,.02,1.33),(sx*.277,.026,1.20),(sx*.296,.012,1.08),tuple(W+V((0,0,-.012)))]
        k=[(0,.062,.062),(.055,.071,.068),(.12,.062,.060),(.19,.054,.056),(.26,.046,.048),(.31,.041,.042),(.355,.049,.046),(.42,.045,.041),(.50,.035,.031),(.56,.031,.027)]
        H.loft(bm,p,k,n=64,segs=30,bulges=[(.19,.055,(0,-1,0),.20),(.16,.06,(0,1,0),.12),(.37,.05,(sx,-.6,0),.12),(.06,.05,(sx,0,.5),.08)])
        lp=[(sx*.088,0,1.0),(sx*.100,-.004,.80),(sx*.112,-.014,.525),(sx*.117,.004,.30),(sx*.122,.016,.07)]
        lk=[(0,.098,.10),(.13,.097,.102),(.27,.082,.088),(.41,.064,.067),(.475,.058,.060),(.55,.056,.060),(.66,.057,.063),(.77,.046,.046),(.93,.037,.040)]
        H.loft(bm,lp,lk,n=64,segs=30,bulges=[(.64,.07,(0,1,0),.18),(.24,.09,(0,-1,0),.08),(.475,.025,(0,-1,0),.08)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bm
def armx(c): return ss(.205,.235,abs(c.x)-.10*max(0,c.z-1.32))       # 0 torso, 1 arm
def fold(c,s=1.):                                                    # cloth creases: ridged noise, stronger near elbows / waist / knees
    q=V((c.x*5,c.y*5,c.z*11)); return (1-abs(N.noise(q))*2.2)*s*.75
GAP=lambda z:.050+.055*ss(1.22,1.56,z)-.012*ss(1.12,1.0,z)
def jacket_f(c,v):
    x=abs(c.x); a=armx(c); hem=c.z-(1.0+.07*a)
    if c.z<1.12 and .18<x<.225: a=float(x>.21); hem=c.z-(1.0+.07*a)
    neck=(math.sqrt((x/.092)**2+((c.y-.012)/.085)**2)-1)*.08 if c.z>1.5 else 1.
    op=max(x-GAP(c.z),(c.y+.0)*2) if a<.5 else 1.
    return min(hem,neck,op,1.62-c.z)
def band_f(c,v):
    x=abs(c.x); a=float(x>.21); lo=1.0+.07*a; return min(c.z-lo+.012,lo+.036-c.z,max(x-GAP(c.z),c.y*2) if a<.5 else 1.)
def tee_f(c,v):
    x=abs(c.x); dz=.075-.03*ss(-.03,.03,c.y); return min(c.z-.985,.185-x+.03*ss(1.3,1.45,c.z),(math.sqrt((x/.082)**2+((c.z-1.60)/dz)**2)-1)*.1,1.60-c.z)
def pants_f(c,v): return min(1.045-c.z,c.z-.15,.215-abs(c.x))
def stripe_f(c,v): return min(1.03-c.z,c.z-.175,.215-abs(c.x),.016-abs(c.y-.004),(v.normal.x*(1 if c.x>0 else -1)-.25)*.1)
def wrap_f(c,v): return min(1.075-c.z,c.z-.945,abs(c.x)-.23)
def clump(bm,p,d,L,w,bend,th=.42,up=None):
    """one tapered anime hair lock: base p, direction d, length L, width w, bend = sideways / gravity vector"""
    p,d,b=V(p),V(d).normalized(),V(bend); pts=[p+d*L*t+b*L*t*t for t in (0,.33,.66,1)]; h=(up or d.cross(V((0,0,1)))); h=h if h.length>1e-3 else V((1,0,0))
    H.loft(bm,pts,[(0,w*.80,w*th),(L*.30,w,w*th),(L*.60,w*.72,w*th*.75),(L*.85,w*.34,w*th*.35),(L*1.04,w*.05,w*.04)],n=18,segs=14,hint=h,expo=1.8)
def hair(col,M):
    R=.30; r=random.Random(4); A=bmesh.new(); B=bmesh.new()
    # scalp shell with a clean hairline
    cap=bmesh.new(); bmesh.ops.create_uvsphere(cap,u_segments=72,v_segments=48,radius=R*1.045)
    def f(c,v):
        az=math.atan2(c.x,-c.y); a=abs(az); line=.50 if a<.55 else (.50-.62*ss(.55,1.25,a) if a<1.25 else -.12-.50*ss(1.45,2.0,a)); return c.z/(R*1.045)-line
    H.cut_field(cap,f); me=bpy.data.meshes.new('t'); cap.to_mesh(me); A.from_mesh(me); cap.free()
    S=lambda az,el,k=1.:V((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*R*k
    def lock(bm,az,el,L,w,lift,sweep,g=0.,th=.42):
        n=S(az,el).normalized(); tx=V((math.cos(az),math.sin(az),0)); up=V((0,0,1)); d=(n*lift+tx*sweep[0]+up*sweep[1]+V((0,1,0))*sweep[2]).normalized(); clump(bm,S(az,el,.93),d,L,w,V((0,0,-g)),th)
    # fringe: big overlapping locks falling over the forehead and swept to his left, one bright streak
    for az,L,w,sw,g,b in ((-1.02,.30,.080,-.25,.10,A),(-.70,.30,.088,.10,.12,A),(-.30,.33,.092,.42,.14,B),(.02,.29,.088,.55,.12,A),(.36,.29,.088,.55,.12,A),(.78,.30,.084,.45,.14,A)): lock(b,az,.86,L,w,.62,(sw,-.62,0),g,.34)
    # crown: locks lie along the skull and sweep to his left and back, tips lifting off
    for az,el,L,w,l,sx_,up,bk in ((-1.25,.80,.34,.110,.55,.10,.30,.35),(-.80,.95,.40,.120,.50,.45,.34,.40),(-.30,1.08,.44,.125,.42,.80,.34,.40),(.35,1.05,.42,.120,.42,.85,.22,.45),(.95,.90,.38,.115,.50,.70,.10,.50)):
        n=S(az,el).normalized(); clump(A,S(az,el,.92),n*l+V((sx_,bk,up)),L,w,V((0,0,-.10)),.40)
    for az,el,L,w,sx_,up in ((-1.9,.95,.42,.125,.10,.35),(-2.6,1.0,.46,.130,.20,.30),(3.05,1.05,.46,.135,.40,.25),(2.3,1.0,.42,.130,.50,.15),(1.6,.90,.38,.120,.55,.05)):
        n=S(az,el).normalized(); clump(A,S(az,el,.92),n*.5+V((sx_,.55,up)),L,w,V((0,0,-.22)),.42)
    for i in range(7): az=1.42+(2*math.pi-2.84)*i/6; lock(A,az,.42,.36*r.uniform(.94,1.06),.118,.72,(r.uniform(-.08,.08),-.10,.42),.20,.40)
    for i in range(6): az=1.62+(2*math.pi-3.24)*i/5; lock(A,az,-.02,.31*r.uniform(.94,1.06),.105,.55,(r.uniform(-.08,.08),-.45,.25),.14,.38)
    for i in range(5): az=2.05+(2*math.pi-4.1)*i/4; lock(A,az,-.36,.23,.085,.35,(r.uniform(-.06,.06),-.85,.05),.05,.36)
    for sx in (1,-1): lock(A,sx*1.36,.26,.27,.058,.16,(-.10*sx,-1.0,0),.0,.42)       # sideburns
    o=[]
    for n,b,m in (('V_Hair',A,M['hair']),('V_HairStreak',B,M['streak'])):
        bmesh.ops.recalc_face_normals(b,faces=b.faces); x=H._mesh_obj(n,b,col); T.finish(x,n,m,(0,0,0),(0,0,0),.0125,True,0,None); H._open_shell_outline(x); o.append(x)
    return o
def warp(p):                                                         # sphere -> face with a jaw and chin (same warp for every face decal)
    z=p.z/.30
    if z<0: k=min(1.2,-z); p=V((p.x*(1-.125*k**1.8),p.y*(1-.07*k**2),p.z*(1+.07*k)))
    return p
def warp_obj(o):
    for v in o.data.vertices: v.co=warp(v.co)
    if o.data.shape_keys:
        for kb in o.data.shape_keys.key_blocks:
            for d in kb.data: d.co=warp(d.co)
def mats():
    m=H._mm0(); sh=H._shade_for; t=T.toon; w='#f6f4fc'; ws=sh(w,'#aaa4d8')
    m.update(skin=t('V_Skin','#efe9f6',shade=sh('#efe9f6','#a79cd6'),rim=True),hair=t('V_Hair','#2b2f63',shade=sh('#2b2f63','#171a40'),rim=True,rim_col='#7f8cff',rim_amt=.6),streak=t('V_Streak','#3fd6ff',shade=sh('#3fd6ff','#2478d0'),rim=True),
      jacket=t('V_Jacket','#2f62e8',shade=sh('#2f62e8','#1b3192'),rim=True),band=t('V_Band','#20264f',rim=True),lining=t('V_Lining','#ffc93a',shade=sh('#ffc93a','#cc7a2a'),rim=True),tee=t('V_Tee',w,shade=ws,rim=True),pants=t('V_Pants','#33344c',shade=sh('#33344c','#1c1c33'),rim=True),
      stripe=t('V_Stripe','#ffc93a',shade=sh('#ffc93a','#b8702c')),wrap=t('V_Wrap','#ffc93a',shade=sh('#ffc93a','#cc7a2a'),rim=True),shoe=t('V_Shoe',w,shade=ws,rim=True),shoe2=t('V_Shoe2','#2f62e8',shade=sh('#2f62e8','#1b3192'),rim=True),sole=t('V_Sole','#ffc93a',shade=sh('#ffc93a','#cc7a2a'),rim=True),
      jink=T.flat('V_JInk','#0f1a52'),tink=T.flat('V_TInk','#6d66a6'),pink=T.flat('V_PInk','#11111f'),wink=T.flat('V_WInk','#8a5220'),bolt=T.flat('V_Bolt','#ffc93a'))
    m['skin_line']=T.flat('V_SkinLine','#7d73b4'); return m
H._mm0=H.make_materials
def shoe(sx,rig,col,M):
    s='L' if sx>0 else 'R'; x=sx*.124; o=[]
    def part(n,P,K,m,ol,e=2.4,rs=.03,re=.04,segs=34):
        b=bmesh.new(); H.loft(b,P,K,n=40,segs=segs,hint=(0,0,1),expo=e,round_start=rs,round_end=re); bmesh.ops.recalc_face_normals(b,faces=b.faces); q=H._mesh_obj(n+'.'+s,b,col); T.finish(q,n+'.'+s,m,(0,0,0),(0,0,0),ol,True,0,None); o.append(q); return q
    up=part('V_Shoe',[(x,.095,.085),(x,.01,.090),(sx*.128,-.09,.070),(sx*.134,-.195,.058)],[(0,.058,.048,-.004),(.05,.066,.056,0),(.12,.062,.060,-.004),(.2,.046,.064,-.014),(.27,.036,.060,-.018),(.31,.031,.050,-.02)],M['shoe'],.0055)
    part('V_Sole',[(x,.108,.020),(x,0,.019),(sx*.128,-.11,.019),(sx*.134,-.212,.024)],[(0,.020,.050),(.06,.020,.060),(.16,.019,.063),(.26,.019,.064),(.33,.019,.052)],M['sole'],.005,4.,.045,.05)
    part('V_Toe',[(sx*.131,-.150,.050),(sx*.133,-.18,.046),(sx*.135,-.214,.038)],[(0,.040,.061),(.03,.036,.060),(.065,.026,.050)],M['shoe2'],.0045,2.4,.004,.03)
    b=bmesh.new(); H.loft(b,[(x,.020,.080),(x,.024,.15),(x,.022,.200)],[(0,.056,.066),(.06,.053,.061),(.12,.056,.063)],n=20,segs=32); bmesh.ops.recalc_face_normals(b,faces=b.faces); q=H._mesh_obj('V_Collar.'+s,b,col); T.finish(q,q.name,M['shoe2'],(0,0,0),(0,0,0),.0055,True,0,None); o.append(q)
    b=bmesh.new(); tb=bmesh.new(); tb.from_mesh(up.data); bv=H.BVHTree.FromBMesh(tb)           # laces
    for i in range(5):
        y=-.045-.022*i; L=[]
        for j in range(9):
            u=-.030+.060*j/8; h=bv.ray_cast(V((x+u,y+.006*(i%2),.4)),V((0,0,-1)))[0]
            if h: L.append(h+V((0,0,.0035)))
        if len(L)>3: H.tube(b,L,.0038,8)
    q=H._mesh_obj('V_Laces.'+s,b,col); T.finish(q,q.name,M['lining'],(0,0,0),(0,0,0),.002,True,0,None); o.append(q)
    for q in o: H.bone_parent(q,rig,'foot.'+s)
    return o
def build():
    sc=bpy.context.scene; col=bpy.data.collections.new('Hero'); sc.collection.children.link(col); M=mats(); root=bpy.data.objects.new('Hero_Root',None); col.objects.link(root); rig=H.build_rig(col); rig.parent=root
    body=H._mesh_obj('V_Body',body_bm(),col); H._remesh(body,.0066,5); P,E=H._mesh_arrays(body.data); nm,W=H.compute_weights(P,E,H._body_bones(table()),power=8,smooth_iter=8); H.apply_weights(body,nm,W)
    kd=H.KDTree(len(P)); [kd.insert(p,i) for i,p in enumerate(P)]; kd.balance(); src=dict(kd=kd,names=nm,W=W); bb=bmesh.new(); bb.from_mesh(body.data); H.deform_with(body,rig); T.finish(body,'V_Body',M['skin'],(0,0,0),(0,0,0),.0055,True,0,rig); H._open_shell_outline(body)
    C={}
    def cloth(k,fld,off,m,ink,r=.0024,pull=.02,sm=6,ol=.0060):
        o,l=H._shell(bb,'V_'+k,fld,off,col); b=bmesh.new(); b.from_mesh(o.data); vv=[x for x in b.verts if not x.is_boundary]
        for _ in range(sm): bmesh.ops.smooth_vert(b,verts=vv,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        b.to_mesh(o.data); b.free(); e=H._edge_lines(l,'V_%sE'%k,col,ink,r); H.transfer_weights(o,src,pull=pull); H.transfer_weights(e,H.make_src(o)); H.deform_with(o,rig); H.deform_with(e,rig); T.finish(o,o.name,m,(0,0,0),(0,0,0),ol,True,0,rig); H._open_shell_outline(o); C[k]=o; C[k+'_e']=e; return o
    def lines(k,on,L,ink,r=.0020):
        o=H._surface_lines(C[on],'V_'+k,L,col,ink,r); H.transfer_weights(o,H.make_src(C[on])); H.deform_with(o,rig); C[k]=o
    cloth('tee',tee_f,lambda c:.010+.003*fold(c),M['tee'],M['tink'],ol=.004)
    cloth('pants',pants_f,lambda c:.016+.016*ss(.95,.72,c.z)*ss(.18,.30,c.z)+.007*fold(c,ss(.98,.8,c.z))-.008*ss(.21,.15,c.z),M['pants'],M['pink'],sm=9)
    cloth('stripe',stripe_f,lambda c:.0195+.016*ss(.95,.72,c.z)*ss(.18,.30,c.z)+.007*fold(c,ss(.98,.8,c.z))-.008*ss(.21,.15,c.z),M['stripe'],M['pink'],r=.0012,sm=0,ol=0)
    def joff(c):
        a=armx(c); return .024+.010*(1-a)*ss(1.35,1.10,c.z)+(-.002+.007*ss(1.30,1.16,c.z))*a+.008*fold(c)-.006*ss(1.13,1.07,c.z)*a
    cloth('jacket',jacket_f,joff,M['jacket'],M['jink'],r=.0032,pull=.03,sm=9,ol=.0068)
    cloth('band',band_f,lambda c:.034,M['band'],M['jink'],r=.0022,pull=.03,sm=3)
    cloth('wrap',wrap_f,lambda c:.006+.0016*math.sin(c.z*330),M['wrap'],M['wink'],r=.0016,sm=0,ol=.004)
    zp=H._edge_lines([l for l in []],'x',col,M['jink']); bpy.data.objects.remove(zp)
    for sx in (1,-1): pass
    lines('jf','jacket',[[(.15,-.2,1.40),(.13,-.2,1.33),(.15,-.2,1.25)],[(-.15,-.2,1.40),(-.13,-.2,1.31)],[(.10,-.2,1.13),(.13,-.2,1.10),(.165,-.2,1.105)],[(-.10,-.2,1.13),(-.13,-.2,1.10),(-.165,-.2,1.105)],[(.06,.2,1.38),(.03,.2,1.25),(.05,.2,1.14)],[(-.09,.2,1.34),(-.07,.2,1.2)]],M['jink'])
    lines('pf','pants',[[(.06,-.2,.93),(.09,-.2,.88),(.10,-.2,.80)],[(-.06,-.2,.93),(-.09,-.2,.88),(-.10,-.2,.80)],[(.08,-.2,.56),(.11,-.2,.54),(.14,-.2,.56)],[(-.08,-.2,.56),(-.11,-.2,.54),(-.14,-.2,.56)],[(.09,-.2,.24),(.12,-.2,.215),(.15,-.2,.23)],[(-.09,-.2,.24),(-.12,-.2,.215),(-.15,-.2,.23)]],M['pink'])
    # hood lying on the shoulders + drawstrings
    b=bmesh.new(); pts=[(.082,-.115,1.485),(.128,-.045,1.555),(.120,.055,1.605),(0,.105,1.615),(-.120,.055,1.605),(-.128,-.045,1.555),(-.082,-.115,1.485)]
    H.loft(b,pts,[(0,.014,.016),(.08,.028,.026),(.18,.040,.036),(.32,.046,.042),(.46,.040,.036),(.56,.028,.026),(.65,.014,.016)],n=60,segs=22,hint=(0,0,1),round_start=.02,round_end=.02)
    H.loft(b,[(0,.10,1.625),(0,.150,1.56),(0,.165,1.47),(0,.150,1.40)],[(0,.09,.04),(.08,.130,.066),(.16,.112,.060),(.24,.050,.030)],n=30,segs=30,hint=(1,0,0),round_end=.05,round_start=.02)
    hd=H._mesh_obj('V_Hood',b,col); H._remesh(hd,.007,8); H.apply_weights(hd,['chest'],np.ones((len(hd.data.vertices),1))); H.deform_with(hd,rig); T.finish(hd,'V_Hood',M['jacket'],(0,0,0),(0,0,0),.0065,True,0,rig); H._open_shell_outline(hd); C['hood']=hd
    b=bmesh.new()
    for sx in (1,-1): H.tube(b,H.resample([(sx*.080,-.132,1.485),(sx*.084,-.150,1.43),(sx*.080,-.153,1.345)],14),.0045,8); H.tube(b,[(sx*.080,-.153,1.350),(sx*.080,-.153,1.322)],.0068,8)
    q=H._mesh_obj('V_Strings',b,col); H.apply_weights(q,['chest'],np.ones((len(q.data.vertices),1))); H.deform_with(q,rig); T.finish(q,'V_Strings',M['lining'],(0,0,0),(0,0,0),.003,True,0,rig); C['strings']=q
    # bolts: small on the tee, large on the back
    from mathutils.geometry import tessellate_polygon as tp
    Z=[(.006,.05),(-.026,-.006),(-.003,-.004),(-.010,-.05),(.027,.012),(.004,.009),(.018,.05)]
    for k,on,cz,sc_,y in (('bolt','tee',1.375,.80,-1),('bbolt','jacket',1.235,2.1,1)):
        tb=bmesh.new(); tb.from_mesh(C[on].data); bv=H.BVHTree.FromBMesh(tb); pb=bmesh.new(); D=[(Z[i][0]+(Z[(i+1)%7][0]-Z[i][0])*j/8,Z[i][1]+(Z[(i+1)%7][1]-Z[i][1])*j/8) for i in range(7) for j in range(8)]
        vs=[]
        for a,c in D: h=bv.ray_cast(V((a*sc_*(1 if y<0 else -1),y*.6,cz+c*sc_)),V((0,-y,0)))[0]; vs.append(pb.verts.new(h+V((0,y*.004,0))))
        for t in tp([[V((a,c,0)) for a,c in D]]):
            try: pb.faces.new([vs[i] for i in t])
            except ValueError: pass
        q=H._mesh_obj('V_'+k,pb,col); q.data.materials.append(M['bolt']); H.transfer_weights(q,H.make_src(C[on])); H.deform_with(q,rig); C[k]=q
    sd=bmesh.new(); H.tube(sd,[(-.196,-.035,1.015),(-.200,-.035,.90)],.0065,8); hdl=bmesh.new(); H.loft(hdl,[(-.194,-.035,1.005),(-.190,-.035,1.05),(-.186,-.035,1.105)],[(0,.013,.013),(.05,.018,.018),(.1,.015,.015)],n=12,segs=12,round_end=.02)   # screwdriver tucked in the waistband
    for n_,b_,m_ in (('V_Screw',sd,M['band']),('V_ScrewH',hdl,M['lining'])): q=H._mesh_obj(n_,b_,col); H.apply_weights(q,['hips'],np.ones((len(q.data.vertices),1))); H.deform_with(q,rig); T.finish(q,n_,m_,(0,0,0),(0,0,0),.004,True,0,rig)
    H._line_defs=lambda s:[[(s*.052,-.03,1.64),(s*.036,-.05,1.60),(s*.014,-.062,1.565)],[(s*.016,-.07,1.545),(s*.06,-.08,1.55),(s*.10,-.07,1.548)]]
    lo=H.build_lines(bb,col,M); H.transfer_weights(lo,src); H.deform_with(lo,rig)
    hands={s:H.build_hand(sx,rig,col,M) for s,sx in (('L',1),('R',-1))}
    for s,sx in (('L',1),('R',-1)):      # palm wrap
        g=H._hand_geo(sx); Pp=g['P']; hs=H.HAND_SCALE; b=bmesh.new(); H.loft(b,[Pp(0,0,-.006),Pp(.002,.001,.02),Pp(0,0,.050)],[(0,.030*hs,.024*hs),(.03*hs,.0375*hs,.0235*hs),(.056*hs,.0400*hs,.0225*hs)],n=12,segs=28,hint=g['A'],expo=2.6); bmesh.ops.recalc_face_normals(b,faces=b.faces); q=H._mesh_obj('V_Palm.'+s,b,col); T.finish(q,q.name,M['wrap'],(0,0,0),(0,0,0),.004,True,0,None); H.bone_parent(q,rig,'hand.'+s)
    shoes={s:shoe(sx,rig,col,M) for s,sx in (('L',1),('R',-1))}
    b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=80,v_segments=48,radius=.30); head=H._mesh_obj('Hero_Head',b,col); T.finish(head,'Hero_Head',M['skin'],(0,0,HZ),(0,0,0),.0105,True,0,None); head.scale=HS; face=H.build_face(head,col,M)
    for ob,q in ((face['mouth'],1.55),):
        c=H._proj(0,-.084,0)
        def big(co):
            d=co-c; r=co.length; return V((c.x+d.x*q,c.y,c.z+d.z*q*.92)).normalized()*r
        for v in ob.data.vertices: v.co=big(v.co)
        for kb in ob.data.shape_keys.key_blocks:
            for d in kb.data: d.co=big(d.co)
    # ears + a hint of a nose
    b=bmesh.new()
    for sx in (1,-1): H.loft(b,[(sx*.275,.035,-.10),(sx*.318,.045,-.02),(sx*.312,.055,.075)],[(0,.018,.030),(.09,.024,.050),(.18,.014,.032)],n=16,segs=18,hint=(1,0,0),round_start=.05,round_end=.05)
    bmesh.ops.recalc_face_normals(b,faces=b.faces); ear=H._mesh_obj('V_Ears',b,col); T.finish(ear,'V_Ears',M['skin'],(0,0,0),(0,0,0),.009,True,0,head)
    ns=H._face_obj('V_Nose',H._ribbon_pts([(.004,-.012),(.013,-.030),(.015,-.040),(.004,-.046)],[.002,.0052,.0060,.002]),H._ribbon_topo(4),None,.0035,M['skin_line'],head,col)
    import vhair; hr=vhair.calm(col,M); hs=vhair.superh(col,M)
    for o in hr+hs: o.parent=head
    for o in hs: o.hide_render=True
    hero=dict(root=root,rig=rig,head=head,body=body,face=face,hands=hands,cuffs={},ankle_cuffs={},shoes=shoes,clothes=C,sash_knot=[],antenna=None,headband=[],tails={},lines=lo,collection=col,materials=M,expressions=('neutral',)+H.EXPRESSIONS,hair=hr,hair_super=hs)
    H._build_v7(hero); hero['_warp']=lambda:[warp_obj(o) for o in [head]+[c for c in head.children if c.type=='MESH' and c not in hr+hs and c!=ear]]
    return hero
def seal(hero):      # call after every extra face decal exists: jaw warp, then pin the head to its bone
    hero['_warp'](); H.bone_parent(hero['head'],hero['rig'],'head')

def power(hero,on):  # swap between the everyday and the electric look
    for o in hero['hair']: o.hide_render=on
    for o in hero['hair_super']: o.hide_render=not on
