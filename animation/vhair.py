# two hair states for Volt: 'calm' = natural layered cut lying on the skull, one merged mass; 'super' = the same hair pulled up by electricity
import hero as H, toonlib as T, bpy, bmesh, math, random
from mathutils import Vector as V
R=.30
def S(az,el,k=1.): return V((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*R*k
def ribbon(bm,pts,w,th,prof=((0,.55),(.25,1),(.55,.92),(.8,.55),(.94,.22),(1,.04))):
    L=sum((pts[i+1]-pts[i]).length for i in range(len(pts)-1)); t0=(pts[1]-pts[0]).normalized(); h=t0.cross(pts[0].normalized()); H.loft(bm,pts,[(L*a,w*k,th*(k**.7)) for a,k in prof],n=30,segs=18,hint=h if h.length>1e-3 else V((1,0,0)),expo=1.9)
def lay(bm,a0,e0,a1,e1,w,th=.032,rise=.15,flick=.0,base=1.05,curl=0.,n=7):
    """a lock that follows the skull from (a0,e0) to (a1,e1); rise = volume, flick = tip leaving the head, curl = sideways hook at the tip"""
    P=[]
    for i in range(n):
        t=i/(n-1); u=t*t*(3-2*t)*.5+t*.5; P.append(S(a0+(a1-a0)*u+curl*t**3,e0+(e1-e0)*t,base+rise*math.sin(math.pi*min(1,t*.9+.12))+flick*t**3))
    ribbon(bm,P,w,th)
def cap(bm,k,line):
    c=bmesh.new(); bmesh.ops.create_uvsphere(c,u_segments=64,v_segments=40,radius=R*k); H.cut_field(c,lambda q,v:q.z/(R*k)-line(abs(math.atan2(q.x,-q.y)))); 
    b=[e for e in c.edges if e.is_boundary]; bmesh.ops.holes_fill(c,edges=b,sides=0); me=bpy.data.meshes.new('t'); c.to_mesh(me); bm.from_mesh(me); c.free()
ss=H._sstep
def mass(bm,name,mat,col,ol,vox=.0062,sm=3):
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=H._mesh_obj(name,bm,col); H._remesh(o,vox,sm); T.finish(o,name,mat,(0,0,0),(0,0,0),ol,True,0,None); H._open_shell_outline(o); return o
def calm(col,M):
    A=bmesh.new(); B=bmesh.new(); r=random.Random(3)
    cap(A,1.07,lambda a:.60 if a<.7 else (.60-.62*ss(.7,1.25,a) if a<1.3 else -.02-.56*ss(1.5,2.15,a)))
    c=(.35,1.22)                                       # crown whorl, a little to his left
    # nape and back: short tapered layers, close to the neck
    for i in range(7): az=2.0+(2*math.pi-4.0)*i/6; lay(A,az,.45,az+r.uniform(-.10,.10),-.52-.16*((i*3)%4)/3,.058,rise=.05,flick=.09,curl=r.uniform(-.1,.1))
    for i in range(7): az=1.70+(2*math.pi-3.4)*i/6; lay(A,az,.90,az+.16,-.18+.12*(i%2),.082,rise=.09,flick=.24,curl=.16)
    for i in range(6): az=1.50+(2*math.pi-3.0)*i/5; lay(A,az+.05,1.22,az+.28,.30+.14*(i%2),.090,.036,rise=.17,flick=.30,curl=.22)
    for sx in (1,-1):
        lay(A,sx*1.30,.95,sx*1.46,-.06,.066,rise=.05,flick=.02); lay(A,sx*1.10,1.05,sx*1.18,.10,.056,rise=.06,flick=.04,curl=sx*.10); lay(A,sx*1.62,1.0,sx*1.80,-.10,.072,rise=.07,flick=.10,curl=sx*.10)
    # side-swept fringe: separated pointed locks, uneven, clear of the eyes and brows
    lay(A,-.62,1.12,-1.12,.34,.060,rise=.12,flick=.09,curl=-.16); lay(A,-.52,1.16,-.80,.47,.060,rise=.17,flick=.08,curl=-.05)
    lay(A,-.40,1.20,-.10,.34,.070,rise=.21,flick=.09,curl=.26); lay(A,-.25,1.22,.34,.48,.072,rise=.23,flick=.10,curl=.24); lay(A,-.05,1.24,.76,.38,.072,rise=.21,flick=.10,curl=.22); lay(A,.25,1.22,1.10,.42,.066,rise=.17,flick=.11,curl=.20)
    lay(B,-.47,1.19,-.52,.40,.052,.024,rise=.225,flick=.10,curl=.12)
    # tousled top: chunky tips lifting off in the wind direction (his left / back)
    for az,el,L,w,dx,dy,dz in ((-.7,1.10,.20,.060,.55,.25,.75),(-.1,1.25,.24,.066,.70,.30,.62),(.7,1.12,.22,.062,.85,.25,.42),(2.4,1.22,.24,.066,.60,.62,.50),(-2.4,1.18,.23,.064,.20,.72,.62),(1.5,.95,.20,.058,.90,.30,.22),(3.1,1.0,.24,.066,.28,.88,.34)):
        n=S(az,el).normalized(); d=V((dx,dy,dz)).normalized(); p0=S(az,el,1.0); ribbon(A,[p0,p0+(n*.45+d*.55)*L*.42,p0+(n*.45+d*.55)*L*.42+d*L*.40,p0+(n*.45+d*.55)*L*.42+d*L*.80+V((0,0,-.10*L))],w,w*.46)
    return [mass(A,'V_Hair',M['hair'],col,.0115),mass(B,'V_HairStreak',M['streak'],col,.009,.005,2)]
def grad(nt):          # navy roots -> electric blue -> white-hot tips, by height above the skull
    g=nt.nodes.new('ShaderNodeTexCoord'); l=nt.nodes.new('ShaderNodeVectorMath'); l.operation='LENGTH'; nt.links.new(g.outputs['Object'],l.inputs[0]); m=nt.nodes.new('ShaderNodeMapRange'); m.inputs[1].default_value=.31; m.inputs[2].default_value=.66; nt.links.new(l.outputs['Value'],m.inputs[0])
    r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=T.lin('#2a3a9a'); e[1].position=1.; e[1].color=T.lin('#f4ffff'); 
    for p,c in ((.30,'#2f6bff'),(.62,'#45d4ff')): x=e.new(p); x.color=T.lin(c)
    nt.links.new(m.outputs[0],r.inputs[0]); return r.outputs[0]
def superh(col,M,t=0.):
    m=T.toon('V_HairSuper','#45a8ff',base=grad,rim=False); ink=None
    A=bmesh.new(); r=random.Random(8); cap(A,1.06,lambda a:.60 if a<.7 else (.60-.62*ss(.7,1.25,a) if a<1.3 else -.02-.50*ss(1.5,2.15,a)))
    def flame(az,el,L,w,lean,wave,ph):
        n=S(az,el).normalized(); up=V((0,.10,1)); P=[]; s=V((math.cos(az),math.sin(az),0))
        for i in range(8):
            q=i/7; d=(n*(1-ss(0,.55,q))+up*ss(0,.55,q)*1.05+s*lean*q); P.append((P[-1]+d.normalized()*L/7) if P else S(az,el,.95)); P[-1]+=s*(math.sin(q*5.2+ph)*wave*q)
        ribbon(A,P,w,w*.40,((0,.7),(.22,1),(.5,.80),(.75,.46),(.92,.18),(1,.03)))
    for az,el,L,w,ln,wv,ph in ((.15,1.12,.80,.150,.20,.050,.3),(-.85,.98,.58,.135,-.26,.045,2.0),(1.0,.95,.62,.135,.34,.045,4.0),(2.5,1.0,.70,.145,.12,.050,1.0),(-2.4,1.0,.64,.140,-.16,.045,3.2),(-1.45,.55,.42,.105,-.34,.030,.8),(1.45,.55,.46,.105,.34,.030,2.6),(3.1,.55,.55,.130,.0,.040,5.0),(2.2,.20,.40,.105,.12,.030,1.7),(-2.2,.20,.38,.105,-.12,.030,4.4)): flame(az,el,L,w,ln,wv,ph)
    for i in range(7): az=1.9+(2*math.pi-3.8)*i/6; lay(A,az,.35,az+.06*(-1)**i,-.50-.10*(i%2),.075,rise=.06,flick=.12,curl=.12*(-1)**i)
    lay(A,-.30,1.10,-.62,.36,.060,.030,rise=.17,flick=.12,curl=-.18); lay(A,.05,1.12,.26,.42,.062,.030,rise=.19,flick=.14,curl=.24); lay(A,.35,1.08,.92,.34,.060,.030,rise=.16,flick=.13,curl=.20)
    for sx in (1,-1): lay(A,sx*1.25,.90,sx*1.45,-.12,.066,rise=.07,flick=.06)
    o=mass(A,'V_HairSuper',m,col,.0115); return [o]
