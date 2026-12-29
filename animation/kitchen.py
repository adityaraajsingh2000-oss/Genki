# The kitchen (chapter 2): +Y wall with counter, window and clock; the ceiling lamp hangs over the middle of the floor
from cast3 import *; from home import *; from station import tuft
def kitchen(g):
    WT,WD='#f7efe0','#8a5a4a'; TE='#5fae9f'; r=random.Random(5)
    g.box(-3.2,3.2,-3.4,1.6,-.10,0,'#e9dcc6')
    for i in range(13):                                                            # checker tiles
        for k in range(10):
            if (i+k)%2: x,y=-3.2+i*.5,-3.4+k*.5; g.box(x+.004,min(3.2,x+.496),y+.004,min(1.6,y+.496),0,.003,'#7fb0b8')
    g.box(-3.2,-.95,1.6,1.72,0,2.75,'#ffe2a8'); g.box(.25,3.2,1.6,1.72,0,2.75,'#ffe2a8'); g.box(-.95,.25,1.6,1.72,0,1.18,'#ffe2a8'); g.box(-.95,.25,1.6,1.72,2.16,2.75,'#ffe2a8')
    for i in range(26):                                                            # splash-back tiles
        for k in range(2):
            x=-3.18+i*.2
            if not (-.98<x<.24 and k==1): g.box(x+.004,x+.196,1.588,1.602,.95+k*.125,1.071+k*.125,'#ffffff' if (i*3+k)%7 else '#f3b0a0')
    g.box(-3.2,3.2,1.57,1.72,2.63,2.72,WT)
    for a,b,c,d in ((-1.04,-.93,1.10,2.24),(.23,.34,1.10,2.24)): g.box(a,b,1.55,1.74,c,d,WT)
    g.box(-1.10,.40,1.50,1.74,1.06,1.13,WT); g.box(-1.06,.36,1.55,1.74,2.14,2.25,WT); g.box(-.37,-.33,1.61,1.66,1.13,2.15,WT); g.box(-.95,.25,1.61,1.66,1.62,1.655,WT)
    for sx in (-1,1):                                                              # gathered curtains
        n=40; xs=[(-.35+sx*(.62-.30*q/n)) for q in range(n+1)]; P_=[]
        for z,p in ((2.22,1.),(1.75,1.),(1.30,.62)): P_+=[(-.35+sx*(.64-(.30*p)*q/n),1.515+.022*math.sin(q*.95)*(1.2-.2*p),z+(.03*math.sin(q*.5) if z<1.4 else 0)) for q in range(n+1)]
        F=[(a*(n+1)+q,a*(n+1)+q+1,(a+1)*(n+1)+q+1,(a+1)*(n+1)+q) for a in range(2) for q in range(n)]; g.poly(P_,F+[f[::-1] for f in F],'#e2574c')
    g.box(-1.10,.40,1.50,1.525,2.225,2.245,'#ffd27a')
    g.box(-2.3,1.72,.98,1.6,.10,.88,TE); g.box(-2.3,1.72,1.03,1.6,0,.10,'#3a4a5a'); g.box(-2.33,1.75,.94,1.6,.88,.93,WD)                 # counter
    for i in range(6):
        x=-2.27+i*.665; g.box(x,x+.62,.965,.985,.14,.62,'#78c4b2'); g.box(x+.05,x+.57,.955,.97,.19,.57,TE); g.box(x,x+.62,.965,.985,.66,.85,'#78c4b2'); g.box(x+.24,x+.38,.930,.945,.745,.765,'#ffd27a'); g.box(x+.53,x+.55,.930,.945,.36,.50,'#ffd27a')
    g.box(-.78,.08,1.06,1.46,.905,.934,'#c9d2dc'); g.box(-.74,.04,1.10,1.42,.915,.937,'#8f9cab'); g.cyl(-.35,1.50,.93,1.18,.016,'#c9d2dc',10); g.poly([(-.35+dx,1.50-.17*q/6,1.18+.05*math.sin(3.14*q/6)+dz) for q in range(7) for dx,dz in ((-.014,0),(.014,0),(.014,.026),(-.014,.026))],[(q*4+j,q*4+(j+1)%4,q*4+4+(j+1)%4,q*4+4+j) for q in range(6) for j in range(4)],'#c9d2dc')     # sink, tap
    for a,b in ((-2.3,-1.16),(.46,1.72)):                                          # wall cupboards with a plate shelf below
        g.box(a,b,1.28,1.6,1.78,2.50,TE); n=2; w=(b-a)/n; [g.box(a+i*w+.02,a+(i+1)*w-.02,1.262,1.285,1.81,2.47,'#78c4b2') for i in range(n)]; [g.box(a+i*w+.08,a+(i+1)*w-.08,1.254,1.268,1.87,2.41,TE) for i in range(n)]; [g.cyl(a+w+s*.055,1.245,2.02,2.05,.016,'#ffd27a',8) for s in (-1,1)]
    g.box(-2.3,-1.16,1.34,1.6,1.46,1.49,WD)
    for i,c in enumerate(('#e2574c','#ffc93a','#4a6aa8','#f7efe0')): x=-2.14+i*.27; g.cyl(x,1.47,1.49,1.60,.052,c,16,.046); g.box(x+.045,x+.085,1.462,1.478,1.515,1.575,c)
    for i,c in enumerate(('#c8574f','#e8d0a0','#5a9478')): x=-2.10+i*.20; g.cyl(x,1.40,.93,1.16-.04*i,.075-.006*i,c,20); g.cyl(x,1.40,1.16-.04*i,1.185-.04*i,.079-.006*i,WD,20)            # tins
    g.cyl(-1.32,1.30,.93,1.09,.10,'#e2574c',24,.075); g.cyl(-1.32,1.30,1.09,1.115,.05,'#3a3346',16); g.box(-1.24,-1.16,1.285,1.315,1.02,1.05,'#e2574c')                                    # kettle
    g.cyl(.40,1.34,.93,1.02,.05,'#c8574f',14,.064)                                 # herb pot
    for i in range(26): a=r.uniform(0,6.28); l=r.uniform(.05,.13); x,y=.40+.025*math.cos(a),1.34+.025*math.sin(a); g.poly([(x,y,1.01),(x+l*.5*math.cos(a)-.02*math.sin(a),y+l*.5*math.sin(a)+.02*math.cos(a),1.03+l),(x+l*math.cos(a),y+l*math.sin(a),1.02+l*1.4),(x+l*.5*math.cos(a)+.02*math.sin(a),y+l*.5*math.sin(a)-.02*math.cos(a),1.03+l)],[(0,1,2,3),(3,2,1,0)],r.choice(['#4f8a45','#6aa552','#3f7440']))
    g.box(1.92,2.78,.86,1.6,.05,2.02,'#ffb8a0'); g.box(1.92,2.78,.835,.87,.07,1.28,'#ffcbb6'); g.box(1.92,2.78,.835,.87,1.31,2.00,'#ffcbb6'); [g.box(1.99,2.02,.79,.835,a,b,'#c9d2dc') for a,b in ((.85,1.20),(1.38,1.62))]                 # fridge
    for x,z,w,h,c in ((2.20,1.52,.26,.30,'#fff8ea'),(2.42,1.00,.20,.16,'#ffe0a0'),(2.16,.92,.18,.22,'#a8cfe8')): g.box(x,x+w,.826,.836,z,z+h,c); g.cyl(x+w/2,.822,z+h-.03,z+h-.01,.014,'#e2574c',8)
    for px,c,h in ((2.27,'#4a6aa8',.15),(2.37,'#ffc93a',.09)): g.box(px,px+.05,.818,.827,1.56,1.56+h,c); g.box(px+.008,px+.042,.816,.827,1.56+h,1.60+h,'#f3c9a0')                                 # her drawing: him and her
    g.poly([(2.385-.02,.819,1.80),(2.345,.819,1.76),(2.39,.819,1.755),(2.36,.819,1.70),(2.425,.819,1.77),(2.385,.819,1.775)],[(0,1,2,3,4,5),(5,4,3,2,1,0)],'#ffc21f')                              # and one yellow zigzag
def tuck(v):
    """trouser legs squeezed so that they fit inside rubber boots"""
    for o in named(v,'V_pants')+named(v,'V_pf'):
        if o.type!='MESH': continue
        for sx in (1,-1):
            vs=[w for w in o.data.vertices if w.co.z<.50 and w.co.x*sx>0]
            if not vs: continue
            lv={}
            for w in vs: lv.setdefault(int(w.co.z*25),[]).append(w)
            for q in lv.values():
                cx,cy=(min(w.co.x for w in q)+max(w.co.x for w in q))/2,(min(w.co.y for w in q)+max(w.co.y for w in q))/2
                for w in q: k=1-.38*ss(.50,.40,w.co.z); w.co.x=cx+(w.co.x-cx)*k; w.co.y=cy+(w.co.y-cy)*k
def wall_clock(x=1.36,z=1.52,y=1.575,R=.155):
    g=G(); n=40
    for k,(rr,c,dy) in enumerate(((R,'#e2574c',0),(R*.86,'#fffaf0',-.018))): g.poly([(x+rr*math.cos(6.2832*i/n),y+dy,z+rr*math.sin(6.2832*i/n)) for i in range(n)]+[(x+rr*math.cos(6.2832*i/n),y+.03,z+rr*math.sin(6.2832*i/n)) for i in range(n)],[tuple(range(n))[::-1],tuple(range(n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,(i+1)%n,i) for i in range(n)],c)
    for i in range(12): a=6.2832*i/12; w=.010 if i%3 else .016; c,s=math.cos(a),math.sin(a); p=lambda u,v:(x+c*u-s*v,y-.021,z+s*u+c*v); g.poly([p(R*.66,-w/2),p(R*.78,-w/2),p(R*.78,w/2),p(R*.66,w/2)],[(0,1,2,3),(3,2,1,0)],'#2a2350')
    g.make('Clock',dmat('DSet'),dink(),0); hs=[]
    for l,w,c in ((R*.45,.016,'#2a2350'),(R*.68,.010,'#2a2350')):
        q=G(); q.poly([(-w/2,0,-.015),(w/2,0,-.015),(w/2,0,l),(-w/2,0,l)],[(0,1,2,3),(3,2,1,0)],c); o=q.make('Hand',dmat('DSet'),dink(),0); o.location=(x,y-.024-.003*len(hs),z); hs.append(o)
    return hs
def toaster():
    """chrome toaster; returns (root, two slices)"""
    root=link(bpy.data.objects.new('Toaster',None)); col=bpy.context.scene.collection; m,nt=newmat('Chrome'); p=nt.nodes.new('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=T.lin('#e9c7c0'); p.inputs['Metallic'].default_value=.85; p.inputs['Roughness'].default_value=.22; q=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(p.outputs[0],q.inputs[0])
    b=bmesh.new(); rbox(b,(0,0,.105),(.30,.18,.17),.045); o=H._mesh_obj('ToB',b,col); o.data.materials.append(m); o.parent=root; g=G(); g.box(-.14,.14,-.085,.085,0,.03,'#3a3346'); [g.box(-.105,.105,y-.018,y+.018,.186,.1915,'#1d1630') for y in (-.035,.035)]; g.box(.148,.175,-.02,.02,.12,.14,'#3a3346'); o=g.make('ToK',dmat('DSet'),dink(),0); o.parent=root; S_=[]
    for y in (-.035,.035):
        g=G(); pr=[(-.085,0),(.085,0),(.085,.10),(.098,.125),(.085,.155),(.04,.165),(-.04,.165),(-.085,.155),(-.098,.125),(-.085,.10)]; k=len(pr)
        for s_,c,d in ((1.,'#b9773a',.011),(.84,'#f0c078',.0125)): P_=[(x*s_,yy,(z-.08)*s_+.08) for yy in (-d,d) for x,z in pr]; g.poly(P_,[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)]+[((i+1)%k,k+(i+1)%k,k+i,i) for i in range(k)],c)
        o=g.make('Toast',dmat('DSet'),dink(),0); o.parent=root; o.location=(0,y,.035); S_.append(o)
    return root,S_
def outside():
    """what the window looks at: a clear blue sky"""
    m,nt=newmat('Sky1'); t=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(t.outputs['Object'],s.inputs[0]); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=T.lin('#bfe6ff'); r.color_ramp.elements[1].color=T.lin('#3f9be8'); nt.links.new(T._maprange(nt,s.outputs[2],0,5.,0,1),r.inputs[0]); emit(nt,r.outputs[0]); me=bpy.data.meshes.new('Sky1'); me.from_pydata([(-9,7,-2),(9,7,-2),(9,7,8),(-9,7,8)],[],[(0,1,2,3)]); me.materials.append(m); o=link(bpy.data.objects.new('Sky1',me)); o.visible_shadow=False
    g=G(); r=random.Random(8)
    for i in range(9): x=-4+i*1.05; h=r.uniform(.5,1.1); g.box(x,x+.9,5,5.6,-1,h,r.choice(['#f3b0a0','#ffe0a0','#a8cfe8'])); g.poly([(x-.06,4.95,h),(x+.96,4.95,h),(x+.45,5.3,h+.42)],[(0,1,2),(2,1,0)],'#c8574f')
    g.make('Roofs',dmat('DSet'),dink(),0)
def bolt3(seed,a,b,w=.035,fork=5):
    """one lightning strike as crossed glowing ribbons"""
    r=np.random.default_rng(seed); a,b=np.array(a,float),np.array(b,float); P_=[];F=[]
    def run(p,q,w,d):
        L_=[p,q]; k=np.linalg.norm(q-p)*.17
        for _ in range(5):
            o=[L_[0]]
            for u,v in zip(L_,L_[1:]): o+=[(u+v)/2+r.normal(size=3)*k*np.array([1,.5,.25]),v]
            L_=o; k*=.5
        n=len(L_)
        for ax in ((1,0,0),(0,1,0)):
            s=len(P_)
            for i,u in enumerate(L_): ww=w*(1-.55*i/n if d==0 else 1-i/n)+.0015; P_.extend([tuple(u-np.array(ax)*ww),tuple(u+np.array(ax)*ww)])
            F.extend([(s+2*i,s+2*i+1,s+2*i+3,s+2*i+2) for i in range(n-1)])
        if d<2:
            for _ in range(fork if d==0 else 2): i=int(r.integers(2,n-4)); e=L_[i]+(q-p)*r.uniform(.12,.30)+r.normal(size=3)*np.linalg.norm(q-p)*.16*np.array([1,.6,.3]); run(L_[i],e,w*.45,d+1)
    run(a,b,w,0); me=bpy.data.meshes.new('Bolt'); me.from_pydata(P_,[],F); m=bpy.data.materials.get('BoltM')
    if not m: m,nt=newmat('BoltM'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(.75,.95,1,1); e.inputs[1].default_value=14; q=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],q.inputs[0])
    me.materials.append(m); o=link(bpy.data.objects.new('Bolt',me)); o.visible_shadow=False; o.hide_render=True; return o
