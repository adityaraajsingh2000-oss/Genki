# new simple outfit (crimson tee, charcoal joggers, white sneakers) - patches hero.py at run time, library file untouched
import hero as H, toonlib as T, math, bmesh
from mathutils import Vector
def tee(co,v):
    x,y,z=abs(co.x),co.y,co.z
    sl=max(.165-x,z-.838)
    dz=.062-.02*H._sstep(-.03,.03,y); neck=math.sqrt((x/.074)**2+((z-1.082)/dz)**2)-1
    return min(z-.612,sl,neck*.1,1.075-z)
def pants(co,v): return min(.68-co.z,co.z-.088,.18-abs(co.x))
def mats_():
    m=_mm(); sh=H._shade_for; tn=T.toon
    m['tank']=tn('Hero_Tank','#e23b43',shade=sh('#e23b43','#9c2040'),rim=True); m['pants']=tn('Hero_Pants','#34324e',rim=True)
    m['shoe']=tn('Hero_Shoe','#f7f5fb',shade=sh('#f7f5fb','#b3a9d6'),rim=True); m['shoe_sole']=tn('Hero_ShoeSole','#e23b43',rim=True)
    m['tank_ink']=T.flat('Hero_TankInk','#5a1026'); m['pants_ink']=T.flat('Hero_PantsInk','#16142a'); m['band']=tn('Hero_Band','#f7f5fb',shade=sh('#f7f5fb','#b3a9d6'),rim=True); m['band_ink']=T.flat('BInk','#5f5596'); return m
def _sm(ob,n=14):
    b=bmesh.new(); b.from_mesh(ob.data); v=[x for x in b.verts if not x.is_boundary]
    for _ in range(n): bmesh.ops.smooth_vert(b,verts=v,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    b.to_mesh(ob.data); b.free(); ob.data.polygons.foreach_set('use_smooth',[True]*len(ob.data.polygons))
_mm=H.make_materials
def clothes(bm,col,m):
    o={}; f=H._sstep
    o['tank'],tl=H._shell(bm,'Hero_Tank',tee,lambda c:.015+.007*f(.90,.62,c.z)*f(.175,.150,abs(c.x))+.009*f(.93,.84,c.z)*f(.165,.19,abs(c.x)),col); _sm(o['tank']); o['tank_lines']=H._edge_lines(tl,'Hero_TankEdge',col,m['tank_ink'],r=.0026)
    o['pants'],pl=H._shell(bm,'Hero_Pants',pants,lambda c:.0095+.008*f(.45,.2,c.z)-.009*f(.15,.09,c.z),col); _sm(o['pants'],5); o['pants_lines']=H._edge_lines(pl,'Hero_PantsEdge',col,m['pants_ink'])
    # small white bolt on the chest
    B=[(.006,.05),(-.026,-.006),(-.003,-.004),(-.010,-.05),(.027,.012),(.004,.009),(.018,.05)]
    tb=bmesh.new(); tb.from_mesh(o['tank'].data); bv=H.BVHTree.FromBMesh(tb); pb=bmesh.new(); C=Vector((0,-.2,.90))
    from mathutils.geometry import tessellate_polygon as tp
    def dense(P,n=6): return [(P[i][0]+(P[(i+1)%len(P)][0]-P[i][0])*k/n,P[i][1]+(P[(i+1)%len(P)][1]-P[i][1])*k/n) for i in range(len(P)) for k in range(n)]
    Q=dense(B); on=lambda a,b,e:(lambda r:r[0]+r[1]*e)(bv.find_nearest(C+Vector((a,0,b))) if False else bv.ray_cast(C+Vector((a,0,b)),Vector((0,1,0))))
    vs=[pb.verts.new(on(a,b,.003)) for a,b in Q]
    for t in tp([[Vector((a,b,0)) for a,b in Q]]):
        try: pb.faces.new([vs[i] for i in t])
        except ValueError: pass
    o['patch']=H._mesh_obj('Hero_TankPatch',pb,col); st=bmesh.new(); H.tube(st,[on(a,b,.003) for a,b in Q],.0017,6,True); o['stitch']=H._mesh_obj('Hero_Stitch',st,col); o['stitch'].data.materials.append(m['tank_ink'])
    o['folds']=H._surface_lines(o['tank'],'Hero_TankFolds',[[(.115,-.1,.95),(.095,-.1,.91),(.1,-.1,.86)],[(-.115,-.1,.95),(-.1,-.1,.90)]],col,m['tank_ink'])
    o['pants_folds']=H._surface_lines(o['pants'],'Hero_PantsFolds',[[(.07,-.1,.57),(.085,-.1,.52),(.08,-.1,.47)],[(-.11,-.1,.56),(-.12,-.08,.50)],[(.085,-.1,.2),(.1,-.1,.16)],[(-.10,-.1,.21),(-.085,-.1,.16)]],col,m['pants_ink'],r=.0015)
    # white drawstring / waistband line for the sash slot, empty meshes keep the library API happy
    e=lambda n:H._mesh_obj(n,bmesh.new(),col)
    o['sash']=e('Hero_Sash')if False else None
    return o
_build=H.build_hero
def build():
    H.make_materials=mats_; H.build_sash_knot=lambda *a:[]
    # keep build_hero intact: give it tiny dummy sash / knee patch pieces, hidden afterwards
    def bc(bm,col,m):
        o=clothes(bm,col,m); d={}
        o['sash'],sl=H._shell(bm,'Hero_Sash',H._sash_field,lambda c:.02,col); o['sash_lines']=H._edge_lines(sl,'Hero_SashEdge',col,m['sash_ink']); o['sash_folds']=H._edge_lines(sl,'Hero_SashF',col,m['sash_ink'])
        o['knee_patch']=H._mesh_obj('Hero_KneePatch',H.bmesh.new(),col) if False else H._edge_lines(sl,'Hero_KP',col,m['pants_ink']); o['knee_stitch']=H._edge_lines(sl,'Hero_KS',col,m['pants_ink']); return o
    H.build_clothes=bc
    mk=H.make_materials
    h=_build(); m=h['materials']; hide=[h['clothes'][k] for k in ('sash','sash_lines','sash_folds','knee_patch','knee_stitch')]
    for g in ('cuffs','ankle_cuffs'):
        for v in h[g].values(): hide+=list(v)
    for o in hide:
        o.hide_render=True; o.hide_viewport=True; o['off']=1
    pt=h['clothes']['patch'].data.materials; pt[0]=m['band']
    return h
