# Chapter 1 cast: courier Volt (before / after the first strike), Oma Ren, the goat, parcel + rubber boots
from street import *
import depth; depth.install(T)
import vhair
sh=H._shade_for; ss=H._sstep
tn=lambda n,c,s_,**k:T.toon(n,c,shade=sh(c,s_),rim=True,**k)
def soot(col,amt=.52,sc=7.):          # scorched cloth: hard-edged dark patches
    def f(nt):
        tc=nt.nodes.new('ShaderNodeTexCoord'); ns=T.noise(nt,sc,tc.outputs['Object'],3.); m=T.mix_rgba(nt); nt.links.new(T._maprange(nt,ns.outputs[0],amt,amt+.015),m.inputs[0]); m.inputs[6].default_value=T.lin(col); c=T.lin(col); m.inputs[7].default_value=(c[0]*.16+.012,c[1]*.16+.010,c[2]*.16+.018,1); return m.outputs[2]
    return f
_mats=volt.mats
def patched(fix,hairfn=None,gap=None):
    """run volt.build() with other materials / hair / jacket opening, then restore everything"""
    def mm():
        m=_mats(); fix(m); return m
    old=(volt.mats,H.make_materials,vhair.calm,vhair.superh,volt.GAP); volt.mats=mm; H.make_materials=mm
    if hairfn: vhair.calm=hairfn; vhair.superh=lambda c,M,t=0.:[]
    if gap: volt.GAP=gap
    try: v=Volt()
    finally: volt.mats,H.make_materials,vhair.calm,vhair.superh,volt.GAP=old
    _ex=v.express
    def snap(name='neutral',amt=1.,grin=0.,blink=0.,look=0.):
        b=1. if blink>.35 else 0.; _ex(name,amt,grin,b,look)
        for k in ('catch_L','catch_R'): v.h['face'][k].hide_render=b>0
    v.express=snap; depth.glossy_eyes(T,v); return v
def hide(v,*ks):
    for k in ks:
        o=v.h['clothes'].get(k); 
        if o: o.hide_render=True; o.hide_viewport=True
def named(v,s): return [o for o in v.h['collection'].all_objects if o.name.startswith(s)]
def kill(L_):
    for o in L_: o.hide_render=True; o.hide_viewport=True; o['off']=1
def shell(v,name,fld,off,mat,on='jacket',ol=.005,sm=3):
    bb=bmesh.new(); bb.from_mesh(v.h['body'].data); col=v.h['collection']; o,l=H._shell(bb,name,fld,off,col); b=bmesh.new(); b.from_mesh(o.data); vv=[x for x in b.verts if not x.is_boundary]
    for _ in range(sm): bmesh.ops.smooth_vert(b,verts=vv,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    b.to_mesh(o.data); b.free(); H.transfer_weights(o,H.make_src(v.h['clothes'][on])); H.deform_with(o,v.rig); T.finish(o,name,mat,(0,0,0),(0,0,0),ol,True,0,v.rig); H._open_shell_outline(o); return o
def rigid(v,name,bm,mat,bone,ol=.005):
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); q=H._mesh_obj(name,bm,v.h['collection']); H.apply_weights(q,[bone],np.ones((len(q.data.vertices),1))); H.deform_with(q,v.rig); T.finish(q,name,mat,(0,0,0),(0,0,0),ol,True,0,v.rig); return q
def rbox(bm,c,s,bev=.012):
    b=bmesh.new(); bmesh.ops.create_cube(b,size=1.); 
    for x in b.verts: x.co=V((x.co.x*s[0]+c[0],x.co.y*s[1]+c[1],x.co.z*s[2]+c[2]))
    bmesh.ops.bevel(b,geom=b.edges[:],offset=bev,segments=2,affect='EDGES'); me=bpy.data.meshes.new('t'); b.to_mesh(me); bm.from_mesh(me); b.free()
def courier(burnt=False):
    O_='#ef6a3a'
    def fix(m):
        m['skin']=tn('C_Skin',depth.SKIN,'#b98aa6'); m['skin_line']=T.flat('C_SkinLine','#b07a72')
        kw=dict(base=soot(O_,.50,5.)) if burnt else {}
        m['jacket']=tn('C_Jacket',O_,'#8f2f4a',**kw); m['band']=tn('C_Band','#7a2f3f','#4a1f38'); m['jink']=T.flat('C_JInk','#4a1626'); m['lining']=tn('C_Lining','#fff0d8','#c9a0a8')
        if burnt: m['pants']=tn('C_Pants','#3d5a80','#24325e',base=soot('#3d5a80',.56,6.)); m['tee']=tn('C_Tee','#f6f4fc','#aaa4d8',base=soot('#f6f4fc',.60,8.))
        else: m['pants']=tn('C_Pants','#3d5a80','#24325e'); m['streak']=m['hair']
        m['shoe2']=tn('C_Shoe2',O_,'#8f2f4a'); m['sole']=tn('C_Sole','#fff0d8','#b79ac0'); m['wrap']=m['skin']
    v=patched(fix); hide(v,'stripe','stripe_e','bolt','bbolt','wrap','wrap_e'); kill(named(v,'V_Palm')+named(v,'V_Screw')+named(v,'V_Wrap')); volt.power(v.h,burnt)
    lea=tn('C_Leather','#8a5a3c','#4f2f48'); n=V((.80,0,.60)).normalized(); p0=V((0,0,1.31))      # strap over his left shoulder, bag at the right hip
    tb=bmesh.new(); tb.from_mesh(v.h['clothes']['jacket'].data); tb2=bmesh.new(); tb2.from_mesh(v.h['clothes']['tee'].data); bv=[H.BVHTree.FromBMesh(x) for x in (tb,tb2)]; e1=V((.62,0,.78)).normalized(); L_=[]; c0=V((-.01,.0,1.27))
    for k in range(44):
        a=6.2832*k/44; d=e1*math.cos(a)+V((0,1,0))*math.sin(a); best=.09
        for B_ in bv:
            for q in np.linspace(.42,.06,40):
                p=c0+d*q
                if abs(p.x)>.200 or p.z>1.545: continue
                h=B_.find_nearest(p,.030)
                if h[0] is not None: best=max(best,q); break
        L_.append(c0+d*(best-.008))
    for _ in range(3): L_=[(L_[i-1]+L_[i]*2+L_[(i+1)%44])/4 for i in range(44)]
    b=bmesh.new(); ax=V((.78,0,-.62)); rg=[]
    for p in L_: o_=(p-c0).normalized(); rg.append([b.verts.new(p+ax*w+o_*t_) for w,t_ in ((-.024,.0),(.024,.0),(.024,.010),(-.024,.010))])
    for i in range(44):
        for j in range(4): b.faces.new((rg[i][j],rg[(i+1)%44][j],rg[(i+1)%44][(j+1)%4],rg[i][(j+1)%4]))
    bmesh.ops.recalc_face_normals(b,faces=b.faces); q=H._mesh_obj('C_Strap',b,v.h['collection']); H.transfer_weights(q,H.make_src(v.h['clothes']['jacket'])); H.deform_with(q,v.rig); T.finish(q,'C_Strap',lea,(0,0,0),(0,0,0),.005,False,0,v.rig)
    b=bmesh.new(); rbox(b,(-.245,.045,.93),(.085,.27,.21),.016); rigid(v,'C_Bag',b,lea,'hips'); b=bmesh.new(); rbox(b,(-.252,.045,.985),(.092,.284,.115),.014); rigid(v,'C_Flap',b,tn('C_Flap','#a87048','#5f3850'),'hips'); b=bmesh.new(); rbox(b,(-.302,.045,.935),(.012,.045,.03),.004); rigid(v,'C_Buckle',b,tn('C_Buckle','#ffd27a','#b8702c'),'hips',.003)
    if burnt:                          # shoes gone: white socks, one big toe out
        for s,sx in (('L',1),('R',-1)):
            kill(v.h['shoes'][s]); x=sx*.124; so=tn('C_Sock.'+s,'#f3efff','#a39bd0')
            b=bmesh.new(); H.loft(b,[(x,.075,.050),(x,.0,.056),(sx*.128,-.09,.042),(sx*.132,-.165,.034)],[(0,.036,.036),(.05,.050,.046),(.12,.042,.046),(.2,.030,.048),(.25,.022,.038)],n=30,segs=26,hint=(0,0,1),round_start=.03,round_end=.03); q=H._mesh_obj('C_SockF.'+s,b,v.h['collection']); T.finish(q,q.name,so,(0,0,0),(0,0,0),.005,True,0,None); H.bone_parent(q,v.rig,'foot.'+s)
            b=bmesh.new(); H.loft(b,[(x,.014,.055),(x,.014,.14),(sx*.120,.010,.235)],[(0,.046,.050),(.09,.044,.046),(.165,.050,.052),(.18,.052,.054)],n=24,segs=26); q=H._mesh_obj('C_SockA.'+s,b,v.h['collection']); T.finish(q,q.name,so,(0,0,0),(0,0,0),.005,True,0,None); H.bone_parent(q,v.rig,'shin.'+s)
            if sx>0:
                b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=20,v_segments=12,radius=1.); 
                for w in b.verts: w.co=V((x-.012+w.co.x*.020,-.186+w.co.y*.030,.036+w.co.z*.020))
                q=H._mesh_obj('C_Toe',b,v.h['collection']); T.finish(q,q.name,v.h['materials']['skin'],(0,0,0),(0,0,0),.004,True,0,None); H.bone_parent(q,v.rig,'foot.'+s); v.toe=q
        ink=T.flat('C_Soot','#5a4640')         # soot smudges on the cheeks and forehead
        hd,col=v.h['head'],v.h['collection']; r=random.Random(5)
        for i,(cu,cv,w,h_) in enumerate(((.165,-.075,.030,.017),(-.19,-.03,.022,.026),(-.115,.150,.030,.013),(.05,-.165,.022,.010),(.20,.045,.014,.018))):
            n_=36; q=[r.uniform(0,6.28) for _ in range(3)]; P_=[(cu+w*math.cos(a)*(1+.20*math.sin(3*a+q[0])+.13*math.sin(5*a+q[1])),cv+h_*math.sin(a)*(1+.20*math.sin(2*a+q[2])+.13*math.sin(7*a+q[0]))) for a in [6.2832*k/n_ for k in range(n_)]]
            o=H._face_obj('C_Smudge%d'%i,H._fan_pts((cu,cv),P_,2),H._polar_topo(n_,2),None,.0016,ink,hd,col)
            for w_ in o.data.vertices: w_.co=volt.warp(w_.co)
    return v
# ---------------------------------------------------------------- Oma Ren
def ren_hair(col,M):
    A=bmesh.new(); r=random.Random(5); S=vhair.S; lay=vhair.lay
    vhair.cap(A,1.075,lambda a:.56 if a<.5 else (.56-.80*ss(.5,1.3,a) if a<1.3 else -.24-.36*ss(1.4,2.2,a)))
    for i in range(11): az=-1.35+2.7*i/10; lay(A,az,.60-.42*abs(az)/1.35,az*.45,1.42,.070,.026,rise=.09,flick=-.02)      # swept back to the bun
    for i in range(10): az=1.55+(2*math.pi-3.1)*i/9; lay(A,az,-.42,az+(math.pi-az)*.25,1.25,.080,.028,rise=.07,flick=-.02)
    for sx in (1,-1): lay(A,sx*1.05,.42,sx*1.28,-.34,.026,.015,rise=.05,flick=.02,curl=sx*.12)
    for k in range(3):                                                             # layered bun on top
        b=bmesh.new(); H.loft(b,[V((.125*(1-.25*k)*math.cos(a+k),.125*(1-.25*k)*math.sin(a+k)+.05,.355+.060*k)) for a in [6.2832*j/14 for j in range(15)]],[(0,.062,.055),(.3,.066,.060),(.7,.062,.055)],n=40,segs=16,hint=(0,0,1)); me=bpy.data.meshes.new('t'); b.to_mesh(me); A.from_mesh(me); b.free()
    o=vhair.mass(A,'R_Hair',M['hair'],col,.0115,.0062,9); L_=[o]
    cu=tn('R_Copper','#e08a4a','#8f4238')                                         # hair pins are two little copper lightning rods
    for sx,t in ((1,.42),(-1,-.30)):
        b=bmesh.new(); H.tube(b,[(-sx*.16,.06,.34),(sx*.20,.03,.60)],.0095,10); bmesh.ops.create_uvsphere(b,u_segments=16,v_segments=10,radius=.023,matrix=Matrix.Translation((sx*.165,.034,.575))); H.tube(b,[(sx*.195,.03,.596),(sx*.235,.027,.633)],[.010,.001],10); bmesh.ops.recalc_face_normals(b,faces=b.faces); q=H._mesh_obj('R_Pin',b,col); T.finish(q,'R_Pin',cu,(0,0,0),(0,0,0),.007,True,0,None); L_.append(q)
    return L_
def ren():
    def fix(m):
        m['skin']=tn('R_Skin','#f3dccb','#b98aa6'); m['skin_line']=T.flat('R_SkinLine','#a06a78'); m['hair']=T.toon('R_HairM','#e6e4f2',shade=sh('#e6e4f2','#9a96c8'),rim=True,rim_col='#ffffff',rim_amt=.6); m['streak']=m['hair']
        m['jacket']=tn('R_Knit','#3f7f78','#274a68'); m['band']=tn('R_Band','#2f5f64','#1f3a52'); m['jink']=T.flat('R_JInk','#173240'); m['pants']=tn('R_Skirt0','#6a3f5c','#3f264c'); m['tee']=m['jacket']; m['wrap']=m['skin']
        m['shoe']=tn('R_Boot','#ffc93a','#c07a2c'); m['shoe2']=m['shoe']; m['sole']=tn('R_Sole','#e08a2e','#8f4a30'); m['lining']=m['jacket']
    v=patched(fix,ren_hair,lambda z:-1.); C=v.h['clothes']; hide(v,'stripe','stripe_e','bolt','bbolt','wrap','wrap_e','hood','strings','jf','pf'); kill(named(v,'V_Palm')+named(v,'V_Screw')+named(v,'V_Laces'))
    col=v.h['collection']; sk=tn('R_Skirt','#7a4668','#45284f'); b=bmesh.new()                # long wool skirt with pleats
    H.loft(b,[(0,0,1.07),(0,.005,.60),(0,.01,.20)],[(0,.170,.125),(.10,.205,.165),(.45,.250,.215),(.87,.290,.262)],n=40,segs=96)
    for q in b.verts: a=math.atan2(q.co.y,q.co.x); k=ss(1.0,.35,q.co.z); q.co.x*=1+.035*k*math.sin(a*15); q.co.y*=1+.035*k*math.sin(a*15)
    rigid(v,'R_Skirt',b,sk,'hips',.006); b=bmesh.new(); H.loft(b,[(0,.01,.268),(0,.01,.225)],[(0,.291,.262),(.043,.297,.268)],n=6,segs=96); rigid(v,'R_Hem',b,tn('R_Hem','#ffc93a','#c07a2c'),'hips',.003)
    b=bmesh.new(); H.loft(b,[(0,.012,1.605),(0,.012,1.53),(0,.006,1.38),(0,.0,1.215)],[(0,.090,.088),(.035,.190,.120),(.075,.290,.142),(.13,.338,.165),(.22,.360,.196),(.30,.366,.212),(.385,.370,.222)],n=36,segs=96)   # shawl
    for q in b.verts: a=math.atan2(q.co.y,q.co.x); k=ss(1.45,1.22,q.co.z); q.co.z-=.055*k*abs(math.sin(a*.5+math.pi/4))**2; q.co.x*=1+.02*k*math.sin(a*11); q.co.y*=1+.03*k*math.sin(a*11)
    rigid(v,'R_Shawl',b,tn('R_ShawlM','#e2574c','#8a2c50'),'chest',.006)
    b=bmesh.new(); n=40
    for i in range(n):                                                             # shawl fringe
        a=6.2832*i/n; k=1+.02*math.sin(a*11); p=V((.370*math.cos(a)*k,.222*math.sin(a)*(1+.03*math.sin(a*11)),1.215-.055*abs(math.sin(a*.5+math.pi/4))**2+.004)); H.tube(b,[p,p+V((.01*math.cos(a),.01*math.sin(a),-.045))],[.0065,.0035],6)
    rigid(v,'R_Fringe',b,tn('R_FringeM','#ffd9a0','#c07a6a'),'chest',.003)
    hd=v.h['head']; hd.scale=tuple(x*1.10 for x in volt.HS); hd.location.z-=.012
    gd=tn('R_Gold','#d8953a','#8a4a30'); b=bmesh.new(); E_=volt.warp
    for sx in (1,-1):
        c=(sx*H.EYE_U,H.EYE_V); H.tube(b,[E_(H._proj(c[0]+.074*math.cos(a),c[1]+.074*math.sin(a),.017)) for a in [6.2832*k/40 for k in range(41)]],.0058,8)
        H.tube(b,[E_(H._proj(sx*(H.EYE_U+.074),.045,.017)),E_(H._proj(sx*.30,.045,.022)),E_(H._proj(sx*.42,.03,.012))],.0050,8)
    H.tube(b,[E_(H._proj(u,.05+.012*math.cos(u*60),.020)) for u in np.linspace(-(H.EYE_U-.074),H.EYE_U-.074,8)],.0055,8); q=H._mesh_obj('R_Glasses',b,col); T.finish(q,q.name,gd,(0,0,0),(0,0,0),.0028,True,0,hd)
    gl,nt=newmat('R_Glint'); emit(nt,(lambda n_:(setattr(n_.outputs[0],'default_value',(1,1,1,1)),n_.outputs[0])[1])(nt.nodes.new('ShaderNodeRGB')))
    ln=v.h['materials']['skin_line']
    for i,L_ in enumerate(([(.205,.052),(.235,.066),(.262,.071)],[(.207,.032),(.240,.034),(.268,.030)],[(.060,-.052),(.092,-.082),(.094,-.118)],[(-.045,.165),(0,.171),(.045,.165)],[(-.035,.192),(0,.197),(.035,.192)],[(-.030,-.150),(0,-.146),(.030,-.150)])):
        for sx in ((1,-1) if i<3 else (1,)):
            P_=[(sx*a.x,a.y) for a in H.resample([(x,y,0) for x,y in L_],9)]; o=H._face_obj('R_Wr%d%d'%(i,sx),H._ribbon_pts(P_,H._capw(9,.0050)),H._ribbon_topo(9),None,.0022,ln,hd,col)
            for w in o.data.vertices: w.co=E_(w.co)
    gr=T.flat('R_Brow','#b9b4d4')
    for k in ('brow_L','brow_R'): v.h['face'][k].data.materials[0]=gr
    b=bmesh.new(); q=v.h; ch=tn('R_Watch','#ffd27a','#b8702c')
    for o in named(v,'V_Nose'): o.data.materials[0]=ln
    v.st=.86*1.0; v.kk=.84; return v
def rset(v,p,loc,rot,**k):             # Ren is simply smaller all over
    v.st=1.; v.set(p,loc,rot,**k); q=v.kk; dz=v.loc-V(loc); v.loc=V(loc)+dz*q; v.root.location=v.loc; v.root.scale=(q,)*3
def rpt(v,bone,al=1.): x=v.M[bone]@V((0,al*v.rig.data.bones[bone].length,0)); return v.loc+v.q@(x*getattr(v,'kk',1.))
# ---------------------------------------------------------------- goat
class Goat:
    def __init__(s):
        s.root=link(bpy.data.objects.new('Goat',None)); s.hd=link(bpy.data.objects.new('GoatH',None)); s.hd.parent=s.root; s.hd.location=(0,-.44,.98); s.jaw=link(bpy.data.objects.new('GoatJ',None)); s.jaw.parent=s.hd
        w=tn('G_Wool','#f2ead8','#a99ac8'); d=tn('G_Dark','#5a4a5c','#33284a'); h=tn('G_Horn','#c9a070','#7a5060'); pk=tn('G_Pink','#e8a89a','#a86a86'); ink=T.flat('G_Ink','#1d1630'); wh=T.flat('G_Eye','#ffd35a'); col=bpy.context.scene.collection
        def add(n,f,m,ol,par):
            b=bmesh.new(); f(b); bmesh.ops.recalc_face_normals(b,faces=b.faces); o=H._mesh_obj(n,b,col); T.finish(o,n,m,(0,0,0),(0,0,0),ol,True,0,par); return o
        def body(b):
            H.loft(b,[(0,.46,.80),(0,.15,.76),(0,-.20,.78),(0,-.42,.92)],[(0,.13,.14),(.10,.205,.205),(.35,.235,.225),(.62,.225,.225),(.85,.175,.185),(1.0,.13,.13)],n=40,segs=30,hint=(1,0,0),round_start=.08,round_end=.06)
            r=random.Random(3)
            for i in range(46):         # shaggy coat locks along the belly and flanks
                y=r.uniform(-.34,.42); sx=r.choice((-1,1)); p=V((sx*r.uniform(.12,.215),y,r.uniform(.58,.80))); H.loft(b,[p,p+V((sx*.012,.02,-.08)),p+V((-sx*.01,.035,-.12))],[(0,.042,.024),(.07,.036,.020),(.13,.002,.002)],n=6,segs=10)
            H.loft(b,[(0,.45,.86),(0,.54,.95),(0,.58,1.04)],[(0,.05,.04),(.1,.06,.045),(.2,.01,.01)],n=10,segs=14)
        o=add('G_Body',body,w,.0,s.root); H._remesh(o,.013,3); m=o.modifiers.new('Outline','SOLIDIFY'); m.thickness=.010; m.offset=1; m.use_flip_normals=True; m.use_rim=False; m.material_offset=1; o.data.materials.clear(); o.data.materials.append(w); o.data.materials.append(T.ink_for(w)); o['outline_base']=.010; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons))
        for sx in (1,-1):
            for y in (-.27,.32): add('G_Leg',lambda b:H.loft(b,[(sx*.12,y,.66),(sx*.115,y+(.03 if y>0 else 0),.36),(sx*.115,y,.09)],[(0,.075,.085),(.2,.048,.055),(.32,.040,.042),(.57,.032,.034)],n=20,segs=18),w,.008,s.root); add('G_Hoof',lambda b:H.loft(b,[(sx*.115,y,.10),(sx*.115,y-.012,.0)],[(0,.036,.040),(.1,.046,.055)],n=8,segs=18),d,.007,s.root)
        add('G_Head',lambda b:H.loft(b,[(0,.12,-.10),(0,.03,.10),(0,-.10,.13),(0,-.27,.045)],[(0,.10,.11),(.15,.098,.105),(.28,.105,.100),(.40,.082,.080),(.50,.066,.062)],n=40,segs=28,hint=(1,0,0),round_start=.03,round_end=.05),w,.010,s.hd)
        add('G_Muz',lambda b:H.loft(b,[(0,-.20,.082),(0,-.290,.036)],[(0,.070,.052),(.10,.064,.046)],n=14,segs=22,hint=(1,0,0),round_end=.04,round_start=.02),pk,.006,s.hd)
        add('G_Jaw',lambda b:H.loft(b,[(0,-.07,.035),(0,-.25,-.020)],[(0,.060,.040),(.1,.056,.032),(.19,.044,.026)],n=16,segs=20,hint=(1,0,0),round_end=.04,round_start=.02),w,.006,s.jaw)
        add('G_Beard',lambda b:H.loft(b,[(0,-.20,-.03),(0,-.215,-.11),(0,-.18,-.19)],[(0,.036,.030),(.08,.032,.026),(.16,.004,.004)],n=12,segs=14),w,.006,s.jaw)
        for sx in (1,-1):
            add('G_HornO',lambda b:H.loft(b,[(sx*.045,.02,.19),(sx*.075,.05,.31),(sx*.11,.15,.39),(sx*.14,.27,.37)],[(0,.036,.036),(.13,.032,.032),(.26,.022,.022),(.40,.004,.004)],n=30,segs=16),h,.007,s.hd)
            add('G_Ear',lambda b:H.loft(b,[(sx*.085,.0,.14),(sx*.16,.0,.13),(sx*.245,.01,.085)],[(0,.026,.016),(.08,.044,.018),(.17,.006,.006)],n=12,segs=14,hint=(0,0,1)),w,.007,s.hd)
            def e(b,r_,o_): bmesh.ops.create_uvsphere(b,u_segments=20,v_segments=12,radius=1.); [setattr(q,'co',V((sx*(.078+o_)+q.co.x*.022,-.115+q.co.y*r_[0],.155+q.co.z*r_[1]))) for q in b.verts]
            for n_,r_,o_,m_ in (('G_E0',(.036,.036),.004,ink),('G_E1',(.029,.029),.0085,wh),('G_E2',(.020,.0075),.0125,ink)): q=add(n_,lambda b:e(b,r_,o_),m_,0,s.hd)
            s.lid=getattr(s,'lid',[])+[add('G_Lid',lambda b:e(b,(.039,.039),.0165),w,.004,s.hd)]; add('G_Nos',lambda b:(bmesh.ops.create_uvsphere(b,u_segments=12,v_segments=8,radius=1.),[setattr(q,'co',V((sx*.026+q.co.x*.009,-.304+q.co.y*.008,.046+q.co.z*.006))) for q in b.verts]),ink,0,s.hd)
        s.scale=1.
    def set(s,loc,rot,yaw=0.,pitch=0.,chew=0.,blink=False,roll=0.,k=1.,lean=0.):
        s.root.location=loc; s.root.rotation_euler=(lean,0,math.radians(rot)); s.root.scale=(k,)*3; s.hd.rotation_euler=(math.radians(pitch),math.radians(roll),math.radians(yaw)); s.jaw.location=(.016*math.sin(chew),0,-.010*(1-math.cos(chew))); 
        for l in s.lid: l.hide_render=not blink
# ---------------------------------------------------------------- props
def boot(name,sx,mat,sole):
    """one rubber boot, origin at the heel on the ground, toe toward -Y"""
    root=link(bpy.data.objects.new(name,None)); col=bpy.context.scene.collection
    def add(P_,K_,m,ol,**k): b=bmesh.new(); H.loft(b,P_,K_,**k); bmesh.ops.recalc_face_normals(b,faces=b.faces); o=H._mesh_obj(name,b,col); T.finish(o,name,m,(0,0,0),(0,0,0),ol,True,0,root); return o
    add([(0,.03,.07),(0,-.04,.075),(sx*.006,-.13,.058),(sx*.012,-.225,.044)],[(0,.050,.044),(.06,.062,.056),(.15,.048,.060),(.24,.034,.050),(.27,.026,.042)],mat,.0055,n=36,segs=30,hint=(0,0,1),round_start=.03,round_end=.04)
    add([(0,.0,.06),(0,.006,.18),(0,.0,.33)],[(0,.058,.062),(.10,.055,.060),(.20,.062,.066),(.27,.066,.070)],mat,.0055,n=30,segs=36); add([(0,.0,.318),(0,.0,.342)],[(0,.069,.073),(.024,.069,.073)],sole,.004,n=6,segs=36)
    add([(0,.0,.3405),(0,.0,.3435)],[(0,.058,.062),(.003,.058,.062)],T.flat(name+'In','#6a3a20'),0,n=3,segs=36); add([(0,.050,.016),(0,-.05,.015),(sx*.012,-.255,.018)],[(0,.016,.045),(.08,.016,.056),(.2,.016,.058),(.30,.016,.044)],sole,.0045,n=30,segs=28,hint=(0,0,1),expo=4.,round_start=.03,round_end=.04); return root
def parcel(opened=False,burnt=False,sz=(.36,.27,.20)):
    """origin = centre of the box; long side on X"""
    root=link(bpy.data.objects.new('Parcel',None)); col=bpy.context.scene.collection; x,y,z=[q/2 for q in sz]; kw=dict(base=soot('#d9a066',.56,6.)) if burnt else {}; card_=tn('P_Card','#d9a066','#8f5a5c',**kw); tape=tn('P_Tape','#ffe9c0','#b98a86'); lab=tn('P_Label','#ffffff','#b0a8d8'); red=T.flat('P_Red','#ef5a4a'); ink=T.flat('P_Ink','#3b3158')
    def add(n,c,s,m,ol=.004,bev=.004,rot=(0,0,0),piv=None):
        b=bmesh.new(); rbox(b,c,s,bev); bmesh.ops.recalc_face_normals(b,faces=b.faces); o=H._mesh_obj(n,b,col); T.finish(o,n,m,piv or (0,0,0),rot,ol,False,0,root); return o
    if not opened:
        add('P_Box',(0,0,0),sz,card_,.006); add('P_TapeT',(0,0,z+.0008),(sz[0]+.004,.050,.0035),tape,0,.001); add('P_TapeL',(x+.0008,0,z-.035),(.0035,.050,.07),tape,0,.001); add('P_TapeR',(-x-.0008,0,z-.035),(.0035,.050,.07),tape,0,.001)
        for sy in (-1,1): add('P_Lab',(-.06,sy*(y+.0010),.01),(.14,.0035,.095),lab,.002,.001); [add('P_Ln',(-.075,sy*(y+.0032),.035-.018*k),(.085-.02*(k%2),.002,.006),ink,0,.0005) for k in range(3)]; add('P_St',(-.012,sy*(y+.0032),.035),(.026,.002,.03),red,0,.0005)
        add('P_FlapS',(0,0,z+.0002),(sz[0],.002,.0014),ink,0,.0004)
    else:
        t=.006
        for sx in (-1,1): add('P_S',(sx*(x-t/2),0,0),(t,sz[1],sz[2]),card_,.004,.001); add('P_F',(sx*.065,0,0),(.13,sz[1]-.01,t),card_,.004,.001,(0,math.radians(sx*38),0),(sx*x,0,z))
        for sy in (-1,1): add('P_S',(0,sy*(y-t/2),0),(sz[0],t,sz[2]),card_,.004,.001); add('P_F',(0,sy*.05,0),(sz[0]-.01,.10,t),card_,.004,.001,(math.radians(-sy*32),0,0),(0,sy*y,z))
        add('P_Bot',(0,0,-z+t/2),(sz[0],sz[1],t),tn('P_In','#b27a52','#6a4058'),0,.001)
    return root

def slim(v,tor=.76,arm=.60,leg=.78,sh=.050):
    """nineteen, a skinny kid: warp the finished rest pose AND the bones with the same map, so every pose still works"""
    ip=lambda z,P_: float(np.interp(z,[p[0] for p in P_],[p[1] for p in P_]))
    AX=((.95,.318),(1.08,.296),(1.20,.277),(1.33,.250),(1.45,.224),(1.50,.20)); AY=((.95,-.012),(1.08,.012),(1.20,.026),(1.33,.02),(1.45,.012)); LX=((.07,.122),(.30,.117),(.525,.112),(.80,.100),(1.0,.088)); LY=((.07,.016),(.30,.004),(.525,-.014),(.80,-.004),(1.0,0))
    def torso(c): return V((c.x*tor,c.y*(tor+.05),c.z))
    def warm(c,k): s=1 if c.x>0 else -1; a,b=ip(c.z,AX),ip(c.z,AY); return V((s*(a-sh+(abs(c.x)-a)*k),b+(c.y-b)*k,c.z))
    def wleg(c,k): s=1 if c.x>0 else -1; a,b=ip(c.z,LX),ip(c.z,LY); return V((s*(a*.93+(abs(c.x)-a)*k),b+(c.y-b)*k,c.z))
    def wneck(c): return V((c.x*.84,c.y*.86,c.z))
    A=('upper_arm','forearm'); done=set()
    for o in v.h['collection'].all_objects:
        if o.type!='MESH' or o.data.name in done or not any(m.type=='ARMATURE' for m in o.modifiers): continue
        done.add(o.data.name); G={g.index:g.name for g in o.vertex_groups}
        if o.name.startswith(('C_Bag','C_Flap','C_Buckle')):
            for w in o.data.vertices: w.co=V((w.co.x+.034,w.co.y,w.co.z))
            continue
        for w in o.data.vertices:
            c=w.co.copy(); W=dict(t=0,a=0,h=0,l=0,n=0,k=0)
            for q in w.groups:
                b=G[q.group].split('.')[0]; W['a' if b in A else 'h' if b=='hand' or b[:2]=='f_' else 'l' if b in('thigh','shin') else 'n' if b=='neck' else 'k' if b in('head','curl','foot') else 't']+=q.weight
            s=sum(W.values()) or 1; r=V()
            if W['t']: r+=torso(c)*W['t']
            if W['a']: r+=warm(c,arm)*W['a']
            if W['h']: r+=warm(c,1. if c.z<.93 else arm+(1-arm)*(1-ss(.93,.975,c.z)))*W['h']
            if W['l']: r+=wleg(c,leg)*W['l']
            if W['n']: r+=wneck(c)*W['n']
            if W['k']: r+=c*W['k']
            w.co=r/s if sum(W.values()) else c
        o.data.update()
    rig=v.rig; vl=bpy.context.view_layer; old=vl.objects.active; vl.objects.active=rig; rig.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
    for b in rig.data.edit_bones:
        n=b.name.split('.')[0]; s=1 if b.name.endswith('.L') else -1; rl=b.roll
        if n in A or n=='hand' or n[:2]=='f_': d=V((-s*sh,0,0)); h,t=b.head+d,b.tail+d
        elif n=='shoulder': h,t=b.head.copy(),b.tail+V((-s*sh*.85,0,0))
        elif n in('thigh','shin','foot'): h,t=V((b.head.x*.93,b.head.y,b.head.z)),V((b.tail.x*.93,b.tail.y,b.tail.z))
        else: continue
        b.use_connect=False; b.head,b.tail=h,t; b.roll=rl
    bpy.ops.object.mode_set(mode='OBJECT'); vl.objects.active=old
