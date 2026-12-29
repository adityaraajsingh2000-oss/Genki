# the rest of the cast: Mr Vane, Mara, Pim, Brick
from station import *
import ink
lay=lambda *a,**k: vhair.lay(*a,**k)
def back_cap(A,k=1.075,front=.58,side=-.14,nape=.50): vhair.cap(A,k,lambda a:front if a<.6 else (front-(front-side)*ss(.6,1.25,a) if a<1.3 else side-nape*ss(1.4,2.1,a)))
def vane_hair(col,M):
    A=bmesh.new(); back_cap(A,1.065,.66,.02,.46)
    for i in range(9): az=-.78+1.56*i/8; lay(A,az,.62-.10*abs(az),az*.35,1.50,.066,.024,rise=.10+.05*math.cos(az*1.6),flick=-.02)              # combed straight back from a widow's peak
    lay(A,0,.50,0,1.45,.052,.026,rise=.13,flick=-.02)
    for i in range(9): az=1.35+(2*math.pi-2.7)*i/8; lay(A,az,.98,az+(math.pi-az)*.18,-.36,.078,.026,rise=.05,flick=.03)
    o=[vhair.mass(A,'V3_Hair',M['hair'],col,.0115,.0062,4)]; B=bmesh.new()
    for sx in (1,-1): lay(B,sx*1.12,.52,sx*1.75,.02,.044,.020,rise=.085,flick=.01); lay(B,sx*1.18,.34,sx*1.70,-.10,.036,.018,rise=.075,flick=.01)                      # silver temples
    return o+[vhair.mass(B,'V3_HairS',M['streak'],col,.008,.005,2)]
def mara_hair(col,M):
    A=bmesh.new(); back_cap(A)
    for i in range(6): az=-.35-.30*i; lay(A,.22,1.18,az*.9-.05,.42-.10*i,.070,.026,rise=.13,flick=.03,curl=-.10)
    for i in range(4): az=.45+.28*i; lay(A,.28,1.18,az,.50-.14*i,.066,.026,rise=.12,flick=.03,curl=.10)
    for i in range(9): az=1.5+(2*math.pi-3.0)*i/8; lay(A,az,-.30,az+(math.pi-az)*.5,.62,.080,.028,rise=.07,flick=.02)
    for sx in (1,-1): lay(A,sx*1.12,.50,sx*1.26,-.42,.026,.015,rise=.06,flick=.04,curl=sx*.16)
    p=V((0,.26,.20)); r=random.Random(2)                                                   # loose knot at the back
    for i in range(9): a=6.2832*i/9; q=p+V((.085*math.cos(a),.05,.085*math.sin(a))); vhair.ribbon(A,[p+V((.03*math.cos(a),0,.03*math.sin(a))),q+V((0,.055,0)),q+V((.05*math.cos(a+1.2),.02,.05*math.sin(a+1.2)))],.052,.034)
    return [vhair.mass(A,'M_Hair',M['hair'],col,.0115,.0062,4)]
def pim_girl_hair(col,M):
    """short bob, messy fringe, two round buns with yellow ties and escaping strands"""
    A=bmesh.new(); r=random.Random(11); back_cap(A,1.08,.54,-.18,.46); L_=[]
    for i in range(8): az=-.72+1.44*i/7; lay(A,az*.6,1.18,az*1.08,.36+.09*r.random(),.068,.028,rise=.14,flick=.06,curl=r.uniform(-.14,.14))
    for sx in (1,-1): lay(A,sx*1.02,.95,sx*1.14,-.30,.058,.026,rise=.08,flick=.05,curl=-sx*.08); lay(A,sx*1.32,.9,sx*1.45,-.36,.070,.028,rise=.07,flick=.07,curl=-sx*.10)
    for i in range(10): az=1.6+(2*math.pi-3.2)*i/9; lay(A,az,1.0,az+r.uniform(-.1,.1),-.40+.08*(i%2),.082,.030,rise=.08,flick=.10,curl=r.uniform(-.15,.15))
    for sx in (1,-1):
        c=V((sx*.205,.05,.285)); q=(c-V((0,0,0))).normalized(); e1=q.cross(V((0,1,0))).normalized(); e2=q.cross(e1); bmesh.ops.create_uvsphere(A,u_segments=28,v_segments=18,radius=.092,matrix=Matrix.Translation(c))
        for k in range(5): a=6.2832*k/5; vhair.ribbon(A,[c+q*.09,c+q*.05+(e1*math.cos(a)+e2*math.sin(a))*.095,c-q*.03+(e1*math.cos(a+1.1)+e2*math.sin(a+1.1))*.100],.046,.026)
        for k in range(2): a=r.uniform(0,6.28); d=(q+(e1*math.cos(a)+e2*math.sin(a))*.6).normalized(); vhair.ribbon(A,[c+d*.07,c+d*.12,c+d*.165],.020,.014)
        b=bmesh.new(); H.tube(b,[c-q*.066+(e1*math.cos(a)+e2*math.sin(a))*.082 for a in [6.2832*k/28 for k in range(29)]],.017,10); o=H._mesh_obj('S_Tie',b,col); T.finish(o,'S_Tie',tn('Pm_ShoeT','#ffc93a','#ffc93a'),(0,0,0),(0,0,0),.006,True,0,None); L_.append(o)
    return [vhair.mass(A,'P3_Hair',M['hair'],col,.0115,.0062,3)]+L_
def pim_hair(col,M):
    A=bmesh.new(); r=random.Random(11); back_cap(A,1.08,.52,-.10,.44)
    for i in range(8): az=-.75+1.5*i/7; lay(A,az*.6,1.2,az*1.1,.33+.10*r.random(),.070,.030,rise=.17,flick=.10,curl=r.uniform(-.2,.2))
    for i in range(12): az=1.2+(2*math.pi-2.4)*i/11; lay(A,az,1.05,az+r.uniform(-.2,.2),-.28+.12*r.random(),.082,.032,rise=.12,flick=.16,curl=r.uniform(-.2,.2))
    for i in range(9): n=vhair.S(r.uniform(0,6.28),r.uniform(.85,1.45)).normalized(); p=n*.30; d=(n+V((r.uniform(-.5,.5),r.uniform(-.2,.5),.2))).normalized(); vhair.ribbon(A,[p,p+n*.05+d*.04,p+n*.06+d*.12],.056,.036)
    return [vhair.mass(A,'P3_Hair',M['hair'],col,.0115,.0062,3)]
def brick_hair(col,M):
    A=bmesh.new(); back_cap(A,1.05,.60,.10,.30); b=bmesh.new(); H.loft(b,[(0,.03,.17),(0,.03,.30),(0,.03,.44),(0,.03,.475)],[(0,.235,.235),(.13,.250,.245),(.27,.262,.250),(.305,.235,.225)],n=16,segs=40,expo=3.4,hint=(1,0,0)); me=bpy.data.meshes.new('t'); b.to_mesh(me); A.from_mesh(me); b.free()       # flat top
    return [vhair.mass(A,'B3_Hair',M['hair'],col,.0115,.0062,3)]
def base(skin,hair,streak,jacket,band,tee,pants,shoe,sole,fn,gap=None,tag='X',hidek=()):
    def fix(m):
        m['skin']=tn(tag+'_Skin',skin,'#b98aa6'); m['skin_line']=T.flat(tag+'_SkinLine','#a86f68'); m['hair']=tn(tag+'_HairM',hair,hair); m['streak']=tn(tag+'_HairS',streak,streak); m['jacket']=tn(tag+'_Jacket',jacket,jacket); m['band']=tn(tag+'_Band',band,band); m['jink']=T.flat(tag+'_JInk','#241a30'); m['tee']=tn(tag+'_TeeM',tee,tee); m['lining']=m['jacket']; m['pants']=tn(tag+'_Pants',pants,pants); m['wrap']=m['skin']; m['shoe']=tn(tag+'_Shoe',shoe,shoe); m['shoe2']=m['shoe']; m['sole']=tn(tag+'_Sole',sole,sole)
    v=patched(fix,fn,gap); hide(v,'stripe','stripe_e','bolt','bbolt','wrap','wrap_e',*hidek); kill(named(v,'V_Palm')+named(v,'V_Screw')); v.kk=1.; return v
def glove(v,sides,mat):
    """rubber gloves: the hand meshes get another material, and a flared cuff sits over the wrist"""
    for s_ in sides:
        hs=v.h['hands'][s_]; hs=hs if isinstance(hs,(list,tuple)) else list(hs.values()) if isinstance(hs,dict) else [hs]
        for o in hs:
            for q in [o]+list(getattr(o,'children',[])):
                if getattr(q,'type','')=='MESH' and q.data.materials and 'Skin' in (q.data.materials[0].name if q.data.materials[0] else ''): q.data.materials[0]=mat
def specs(v,mat,r=.082,t=.0075,z=.0):
    hd,col=v.h['head'],v.h['collection']; b=bmesh.new(); E_=volt.warp
    for sx in (1,-1):
        c=(sx*H.EYE_U,H.EYE_V+z); H.tube(b,[E_(H._proj(c[0]+r*math.cos(a),c[1]+r*math.sin(a),.019)) for a in [6.2832*k/40 for k in range(41)]],t,8); H.tube(b,[E_(H._proj(sx*(H.EYE_U+r),z+.045,.019)),E_(H._proj(sx*.31,z+.045,.024)),E_(H._proj(sx*.42,z+.03,.012))],t*.85,8)
    H.tube(b,[E_(H._proj(u,z+.05+.012*math.cos(u*60),.021)) for u in np.linspace(-(H.EYE_U-r),H.EYE_U-r,8)],t*.95,8); q=H._mesh_obj('X_Specs',b,col); T.finish(q,q.name,mat,(0,0,0),(0,0,0),.0028,True,0,hd)
def vane():
    v=base('#f0d2bd','#2b2a38','#c9ccdc','#2c2f3e','#1d1f2c','#f1eef6','#23242f','#1c1a26','#4a4654',vane_hair,None,'Vn',('hood','strings')); slim(v,tor=.86,arm=.70,leg=.80,sh=.035)
    coat=tn('Vn_JacketC','#2c2f3e','#2c2f3e'); b=bmesh.new(); n=80; R_=[(1.07,.180,.150,0),(.95,.196,.170,.10),(.70,.225,.205,.16),(.45,.255,.240,.20)]      # long coat, open at the front
    vs=[[b.verts.new((rx*math.sin(a),-ry*math.cos(a)+.006,z)) for a in [g_+(2*math.pi-2*g_)*k/n for k in range(n+1)]] for z,rx,ry,g_ in R_]
    [b.faces.new((vs[i][k],vs[i][k+1],vs[i+1][k+1],vs[i+1][k])) for i in range(3) for k in range(n)]; rigid(v,'Vn_Tails',b,coat,'hips',.006)
    tie=tn('Vn_JacketT','#b8322f','#b8322f'); b=bmesh.new(); H.loft(b,[(0,-.128,1.455),(0,-.158,1.33),(0,-.160,1.20),(0,-.150,1.13)],[(0,.016,.010),(.12,.026,.010),(.25,.036,.010),(.32,.004,.006)],n=18,segs=14); rigid(v,'Vn_Tie',b,tie,'chest',.004)
    glove(v,'R',tn('Vn_ShoeG','#15131c','#15131c')); v.st=1.05; return v
def mara():
    v=base('#e2a98a','#8a3f2a','#a8553a','#f4f0f7','#5fb0a8','#5fb0a8','#5fb0a8','#f7f3fb','#9fb4d8',mara_hair,None,'Mr',('hood','strings')); unstick(v); slim(v,tor=.72,arm=.54,leg=.76,sh=.060)
    b=bmesh.new(); rbox(b,(.070,-.128,1.30),(.055,.012,.078),.004); rigid(v,'Mr_JacketBadge',b,tn('Mr_JacketB','#ffffff','#ffffff'),'chest',.003); b=bmesh.new(); rbox(b,(.070,-.136,1.325),(.040,.006,.014),.002); rigid(v,'Mr_JacketBdg2',b,tn('Mr_JacketB2','#e2574c','#e2574c'),'chest',0); v.kk=.95; return v
def pim():
    """nine, a girl, taking notes"""
    v=base('#c98a62','#241c2c','#241c2c','#6aa84f','#3f7f4a','#f6f4fc','#f2b63c','#e2574c','#f7efe0',pim_girl_hair,lambda z:-1.,'Pm',('strings','hood')); unstick(v); slim(v,tor=.78,arm=.60,leg=.76,sh=.060)
    b=bmesh.new(); H.loft(b,[(0,0,1.12),(0,.005,.90),(0,.01,.70)],[(0,.150,.122),(.20,.205,.178),(.42,.262,.238)],n=30,segs=96)                       # denim pinafore over yellow tights
    for q in b.verts: k=ss(1.08,.70,q.co.z); w=math.atan2(q.co.y,q.co.x); q.co.x*=1+.03*k*math.sin(w*9); q.co.y*=1+.03*k*math.sin(w*9)
    den=tn('Pm_SkirtM','#3f6aa8','#3f6aa8'); rigid(v,'Pm_Skirt',b,den,'hips',.006); b=bmesh.new(); rbox(b,(0,-.138,1.215),(.185,.020,.180),.008); rbox(b,(0,-.150,1.200),(.095,.012,.075),.005); rigid(v,'Pm_SkirtBib',b,den,'spine',.004)
    b=bmesh.new(); [H.tube(b,[(sx*.080,-.150,1.285),(sx*.086,-.146,1.38),(sx*.088,-.090,1.475),(sx*.085,.0,1.515),(sx*.075,.09,1.46),(sx*.060,.125,1.30),(sx*.05,.13,1.10)],.0125,8) for sx in (1,-1)]; rigid(v,'Pm_SkirtStrap',b,den,'chest',.004); b=bmesh.new(); [bmesh.ops.create_uvsphere(b,u_segments=12,v_segments=8,radius=.014,matrix=Matrix.Translation((sx*.080,-.158,1.288))) for sx in (1,-1)]; rigid(v,'Pm_ShoeBt',b,tn('Pm_ShoeB','#ffc93a','#ffc93a'),'chest',.003)
    specs(v,tn('Pm_ShoeF','#e2574c','#e2574c'),.088,.0095); glove(v,'LR',tn('Pm_ShoeG','#ffd84a','#ffd84a')); hd=v.h['head']; hd.scale=tuple(x*1.26 for x in volt.HS); hd.location.z+=.025; v.kk=.72; return v
def brick():
    v=base('#e8b08c','#8a3a24','#8a3a24','#d8483f','#a82f34','#d8483f','#3a3f58','#f1eef6','#c8485a',brick_hair,None,'Bk',('hood','strings','jacket','band','jf','jacket_e','band_e')); kill([o for o in v.h['collection'].all_objects if o.name.startswith(('V_Lining','V_JInk'))]); slim(v,tor=1.22,arm=1.42,leg=1.16,sh=-.045)
    hd,col=v.h['head'],v.h['collection']; b=bmesh.new(); E_=volt.warp                       # moustache
    for sx in (1,-1): H.loft(b,[E_(H._proj(sx*x,y,.022)) for x,y in ((.0,-.035),(.05,-.040),(.105,-.062),(.135,-.045))],[(0,.020,.018),(.05,.026,.022),(.11,.018,.016),(.15,.003,.003)],n=16,segs=14)
    q=H._mesh_obj('Bk_HairT',b,col); T.finish(q,'Bk_HairT',v.h['materials']['hair'],(0,0,0),(0,0,0),.007,True,0,hd); v.st=1.04; v.kk=1.08; return v
def unstick(v):
    """the jacket hem hangs beside the wrists and was partly skinned to them, so it tore when an arm moved: give it back to the hips"""
    for k in ('jacket','band','jf','jacket_e','band_e','tee','tee_e'):
        o=v.h['clothes'].get(k)
        if not o: continue
        G={g.index:g.name for g in o.vertex_groups}; hp=o.vertex_groups.get('hips') or o.vertex_groups.new(name='hips')
        lowv={w.index for w in o.data.vertices if w.co.z<1.19}; nb={i:[] for i in lowv}      # below the armpit body and sleeves are separate tubes
        for e in o.data.edges:
            i,j=e.vertices
            if i in lowv and j in lowv: nb[i].append(j); nb[j].append(i)
        body_=set(); seen=set()
        for i in lowv:
            if i in seen: continue
            q=[i]; seen.add(i); cc=[]
            while q:
                u=q.pop(); cc.append(u)
                for x in nb[u]:
                    if x not in seen: seen.add(x); q.append(x)
            xs=[o.data.vertices[u].co.x for u in cc]
            if min(xs)<.10 and max(xs)>-.10: body_.update(cc)
        for w in o.data.vertices:
            if w.index not in body_: continue
            bad=[(q.group,q.weight) for q in w.groups if G.get(q.group,'').split('.')[0] in('forearm','hand','upper_arm') or G.get(q.group,'')[:2]=='f_']
            if bad: [o.vertex_groups[g].remove([w.index]) for g,_ in bad]; hp.add([w.index],sum(x for _,x in bad),'ADD')
def pset(v,p,loc,rot,**k): v.set(p,loc,rot,**k) if v.kk==1 else rset(v,p,loc,rot,**k)

def mum():
    v=base('#f3cfb4','#2c3a86','#2c3a86','#f4f0f7','#d8d4e8','#ffc93a','#5a4a6c','#8a5a3c','#f7efe0',sis_long,None,'Mu',('hood','strings')); slim(v,tor=.72,arm=.54,leg=.76,sh=.060); v.kk=.96; return v
def dad():
    v=base('#eec3a4','#231f34','#231f34','#ffc93a','#c8852f','#5f8fc0','#4a4a5c','#5a3f34','#f7efe0',pim_hair,None,'Da',('strings',)); slim(v,tor=.92,arm=.78,leg=.88,sh=.03); specs(v,tn('Da_ShoeF','#3a3448','#3a3448'),.080,.0070); v.kk=1.03; return v
def sis_long(col,M):
    from home import sis_hair
    L_=sis_hair(17)(col,M); [setattr(o,'hide_render',True) for o in L_ if 'Tie' in o.name]; return L_[:1]
