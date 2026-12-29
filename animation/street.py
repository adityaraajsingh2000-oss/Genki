# night street for the cold open: detailed toon city block lit by the falling meteor (real cast shadows, haze, depth of field)
from world import *
T._light_factor=_LF0 if '_LF0' in globals() else T._light_factor
import world as W, volt, people as PP
T._light_factor=W._LF0
class G:
    """collects coloured boxes / prisms into one mesh; corner colour alpha = glow amount"""
    def __init__(s): s.v=[];s.f=[];s.c=[]
    def poly(s,P,F,col,glow=0.):
        o=len(s.v); s.v+=[tuple(p) for p in P]; c=T.lin(col)[:3] if isinstance(col,str) else tuple(col)
        for f in F: s.f.append(tuple(o+i for i in f)); s.c+=[c+(glow,)]*len(f)
    def box(s,x0,x1,y0,y1,z0,z1,col,glow=0.):
        P=[(x,y,z) for z in (z0,z1) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))]; s.poly(P,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col,glow)
    def cyl(s,x,y,z0,z1,r,col,n=12,r1=None,glow=0.):
        r1=r if r1 is None else r1; P=[(x+q*math.cos(6.2832*k/n),y+q*math.sin(6.2832*k/n),z) for z,q in ((z0,r),(z1,r1)) for k in range(n)]; s.poly(P,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))],col,glow)
    def make(s,name,mat,ink,ol=.02):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f); a=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); a.data.foreach_set('color',np.array(s.c,np.float32).ravel()); me.materials.append(mat); me.materials.append(ink); me.update(); o=link(bpy.data.objects.new(name,me))
        if ol: m=o.modifiers.new('Outline','SOLIDIFY'); m.thickness=ol; m.offset=1; m.use_flip_normals=True; m.use_rim=False; m.use_even_offset=False; m.use_quality_normals=True; m.material_offset=1; o['outline_base']=ol
        return o
WARM,COOL='#ffd2a0','#5f62b8'
def hz(nt,col,amt=1.):
    cd=nt.nodes.new('ShaderNodeCameraData'); f=T._maprange(nt,cd.outputs['View Distance'],14,150,0,.78*amt); m=T.mix_rgba(nt); nt.links.new(f,m.inputs[0]); nt.links.new(col,m.inputs[6]); m.inputs[7].default_value=T.lin('#b0567c'); return m.outputs[2]
def nmat(name='Night'):
    m,nt=newmat(name); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='Col'; lit=T._light_factor(nt,.5,.02)
    a=T.mix_rgba(nt,'MULTIPLY',1); nt.links.new(at.outputs[0],a.inputs[6]); a.inputs[7].default_value=T.lin(WARM); b=T.mix_rgba(nt,'MULTIPLY',1); nt.links.new(at.outputs[0],b.inputs[6]); b.inputs[7].default_value=T.lin(COOL)
    c=T.mix_rgba(nt); nt.links.new(lit,c.inputs[0]); nt.links.new(b.outputs[2],c.inputs[6]); nt.links.new(a.outputs[2],c.inputs[7]); h=hz(nt,c.outputs[2]); g=T.mix_rgba(nt); nt.links.new(at.outputs[1],g.inputs[0]); nt.links.new(h,g.inputs[6]); nt.links.new(at.outputs[0],g.inputs[7]); emit(nt,g.outputs[2]); m['fill']='#8080a0'; return m
def nink():
    m,nt=newmat('NInk'); c=nt.nodes.new('ShaderNodeRGB'); c.outputs[0].default_value=T.lin('#17132f'); emit(nt,hz(nt,c.outputs[0],.9)); m.use_backface_culling=True; return m
WALLS=['#8f7fb8','#b5807f','#7f8dc0','#c09a86','#8c6f9c','#6f86ad','#a9728c']; SIGN=['#ff5d6c','#ffc93a','#48d6c8','#7fa8ff','#ff8f4a','#c58bff']
def sky_night():
    """painted dusk-to-night dome: deep blue above, burning orange around the meteor"""
    m,nt=newmat('NSky'); geo=nt.nodes.new('ShaderNodeNewGeometry'); n=T._vm(nt,'SCALE',geo.outputs['Incoming']); n.inputs[3].default_value=-1; sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(n.outputs[0],sp.inputs[0])
    r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=T.lin('#e0657a'); e[1].color=T.lin('#151a4a')
    for p,c in ((.10,'#b34f86'),(.24,'#6a3f92'),(.45,'#2f2f78')): x=e.new(p); x.color=T.lin(c)
    nt.links.new(sp.outputs[2],r.inputs[0]); d=T._vm(nt,'DOT_PRODUCT',n.outputs[0],MDIR).outputs['Value']; col=r.outputs[0]
    # layered clouds, underlit by the meteor
    pr=nt.nodes.new('ShaderNodeCombineXYZ'); dv=T._m(nt,'ADD',sp.outputs[2],.18); nt.links.new(T._m(nt,'DIVIDE',sp.outputs[0],dv),pr.inputs[0]); nt.links.new(T._m(nt,'DIVIDE',sp.outputs[1],dv),pr.inputs[1])
    for sc,off,lo,ca,cb in ((1.1,3.,.56,'#4a2f86','#ff9a66'),(2.0,9.,.60,'#6a3a8c','#ffc27a')):
        o=T._vm(nt,'ADD',pr.outputs[0],(off,off,off)); ns=T.noise(nt,sc,o.outputs[0],4.); k=T._maprange(nt,ns.outputs[0],lo,lo+.02,0,.85); cm=T.mix_rgba(nt); nt.links.new(T._maprange(nt,d,.70,.99),cm.inputs[0]); cm.inputs[6].default_value=T.lin(ca); cm.inputs[7].default_value=T.lin(cb); q=T.mix_rgba(nt); nt.links.new(k,q.inputs[0]); nt.links.new(col,q.inputs[6]); nt.links.new(cm.outputs[2],q.inputs[7]); col=q.outputs[2]
    for a,b,c,amt in ((.80,1.,'#ff7a4a',.75),(.955,1.,'#ffd38a',.85)): q=T.mix_rgba(nt); f=T._maprange(nt,d,a,b,0,1); nt.links.new(T._m(nt,'MULTIPLY',T._m(nt,'POWER',f,2.),amt),q.inputs[0]); nt.links.new(col,q.inputs[6]); q.inputs[7].default_value=T.lin(c); col=q.outputs[2]
    emit(nt,col); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=2500); me=bpy.data.meshes.new('Dome'); bm.to_mesh(me); me.materials.append(m); o=link(bpy.data.objects.new('Dome',me)); o.visible_shadow=False; return o
MDIR=V((.12,.80,.60)).normalized()             # where the meteor hangs, seen from the street
RICH=True
def room(g,s,y0,y1):
    """a lit shop you can look into: back wall, shelves with goods, lamps, counter, customers.  Light falls off away from the lamps"""
    r=random.Random(int(y0*10)+(7 if s>0 else 0)); X=9.*s; a,b=y0+.6,y1-.6; D_=2.9; wall=r.choice(['#e8a860','#d98a5c','#c9a070','#7fb0a8','#d8c090']); wl=T.lin(wall)[:3]; lamps=[a+(b-a)*(i+.5)/3 for i in range(3)]; gp=lambda d0,d1,ya,yb,z0,z1,c,gl=0.: g.box(min(X+s*d0,X+s*d1),max(X+s*d0,X+s*d1),ya,yb,z0,z1,c,gl)
    li=lambda y,z,d: .16+.95*max(math.exp(-((y-l)**2)*.55-((z-2.35)**2)*.50-(d-1.4)**2*.10) for l in lamps)
    def quad(P,c,d):
        y=sum(p[1] for p in P)/4; z=sum(p[2] for p in P)/4; k=li(y,z,d); g.poly(P,[(0,1,2,3),(3,2,1,0)],tuple(q*k*w for q,w in zip(c,(1.,.93,.82))),.80)
    n=18; m=8; Z=3.02
    for i in range(n):
        ya,yb=a+(b-a)*i/n,a+(b-a)*(i+1)/n
        for j in range(m): za,zb=.12+(Z-.12)*j/m,.12+(Z-.12)*(j+1)/m; quad([(X+s*D_,ya,za),(X+s*D_,yb,za),(X+s*D_,yb,zb),(X+s*D_,ya,zb)],wl if j>2 else [c*.55 for c in wl],D_)
        for j in range(5): da,db=D_*j/5,D_*(j+1)/5; quad([(X+s*da,ya,.12),(X+s*da,yb,.12),(X+s*db,yb,.12),(X+s*db,ya,.12)],T.lin('#b07a52')[:3] if (i+j)%2 else T.lin('#d8b088')[:3],(da+db)/2); quad([(X+s*da,ya,Z),(X+s*da,yb,Z),(X+s*db,yb,Z),(X+s*db,ya,Z)],T.lin('#f0dcb8')[:3],(da+db)/2)
    for y in (a+.01,b-.01):
        for j in range(5):
            for q in range(m): da,db=D_*j/5,D_*(j+1)/5; za,zb=.12+(Z-.12)*q/m,.12+(Z-.12)*(q+1)/m; quad([(X+s*da,y,za),(X+s*db,y,za),(X+s*db,y,zb),(X+s*da,y,zb)],wl,(da+db)/2)
    GC=['#e2574c','#ffc93a','#5fa8a0','#7a5fb0','#f3ead8','#3f7fb8','#6aa85a','#e08a4a','#b04a6a']
    def item(d,y,z,w,h,c): k=li(y,z+h,d); cc=[q*k for q in T.lin(c)[:3]]; gp(d,d+.16,y-w/2,y+w/2,z,z+h,tuple(cc),.72)
    for z in (.75,1.25,1.75):
        gp(D_-.42,D_,a+.1,b-.1,z-.05,z,tuple(q*.5 for q in T.lin('#8a5a3c')[:3]),.6); y=a+.25
        while y<b-.25:
            w=r.uniform(.10,.24); 
            if r.random()<.88: item(D_-.36,y,z,w*.86,r.uniform(.16,.38),r.choice(GC))
            y+=w+.02
    gp(1.2,1.6,a+.5,a+.5+(b-a)*.42,.12,1.0,tuple(q*.45 for q in T.lin('#a8623c')[:3]),.6); gp(1.12,1.68,a+.42,a+.58+(b-a)*.42,1.0,1.06,tuple(q*.8 for q in T.lin('#e8c08a')[:3]),.7)
    for i in range(int((b-a)/.34)): y=a+.25+i*.34; h=r.uniform(.12,.42); item(.12,y,.80,r.uniform(.14,.28),h,r.choice(GC))           # window display
    gp(.05,.42,a,b,.12,.80,tuple(q*.25 for q in wl),.5)
    for l in lamps: g.cyl(X+s*1.4,l,2.62,Z,.012,'#2c2030',5); g.cyl(X+s*1.4,l,2.42,2.62,.20,'#e2574c' if s>0 else '#3f8f86',14,.05); g.cyl(X+s*1.4,l,2.34,2.44,.085,'#fff2c8',10,.10,1.)
    for i in range(r.choice((1,1,2))):                                             # customers, dark against the light
        y=r.uniform(a+.6,b-1.8); d=r.uniform(.8,2.0); c=tuple(q*.30 for q in T.lin(r.choice(GC))[:3]); x=X+s*d; g.cyl(x,y,.12,.85,.13,'#2a2038',10,.15,.4); g.cyl(x,y,.85,1.45,.20,c,12,.17,.6); 
        for k in range(6): t0,t1=-1+k/3,-1+(k+1)/3; g.cyl(x,y,1.66+.17*t0,1.66+.17*t1,.17*math.sqrt(max(0,1-t0*t0))+.001,'#4a2c28' if k>2 else '#8a5a48',12,.17*math.sqrt(max(0,1-t1*t1))+.001,.6)
def facade(g,r,side,y0,y1,h,col,shop):
    """one building front.  side=-1 left / +1 right; the wall plane sits at |x|=9"""
    X=9.*side; s=side; dn=-side; dk=[c*.62 for c in T.lin(col)[:3]]; lt=[min(1,c*1.35) for c in T.lin(col)[:3]]; w=y1-y0
    def bx(d0,d1,a,b,z0,z1,c,gl=0.): xa,xb=X+dn*d0,X+dn*d1; g.box(min(xa,xb),max(xa,xb),a,b,z0,z1,c,gl)
    ROOM=RICH and abs(y0)<75
    if ROOM: room(g,s,y0,y1); g.box(min(X,X+s*12),max(X,X+s*12),y0,y1,3.05,h,col); g.box(min(X+s*3.2,X+s*12),max(X+s*3.2,X+s*12),y0,y1,0,3.05,col); [g.box(min(X,X+s*3.2),max(X,X+s*3.2),p_,q_,0,3.05,col) for p_,q_ in ((y0,y0+.6),(y1-.6,y1))]
    else: g.box(min(X,X+s*12),max(X,X+s*12),y0,y1,0,h,col)
    bx(-.2,.35,y0-.1,y1+.1,h-.1,h+.55,dk); bx(0,.22,y0,y1,4.05,4.4,lt); bx(0,.14,y0,y0+.35,0,h,lt); bx(0,.14,y1-.35,y1,0,h,lt)
    n=max(2,int(w/2.7)); 
    for fl in range(int((h-5)/3.3)+1):
        z=5.1+fl*3.3
        if z+1.9>h: break
        bx(0,.10,y0,y1,z-.45,z-.32,dk)
        for i in range(n):
            c=y0+w*(i+.5)/n; on=r.random()<.42; gl=.92 if on else 0.; wc=r.choice(['#ffcf72','#ffb86a','#ffe2a0','#9fd8ff']) if on else '#3d4380'
            bx(-.02,.05,c-.72,c+.72,z-.02,z+1.95,dk); bx(.05,.08,c-.60,c+.60,z+.10,z+1.85,wc,gl); bx(.08,.12,c-.04,c+.04,z+.1,z+1.85,dk); bx(.08,.12,c-.6,c+.6,z+1.05,z+1.12,dk); bx(0,.26,c-.82,c+.82,z-.16,z-.02,lt)
            q=r.random()
            if on and q<.3: bx(.081,.09,c-.60,c-.25,z+.1,z+1.85,'#c0546a',.5)
            if q>.80: bx(.05,.75,c-.5,c+.5,z-.75,z-.15,'#b9b4d2'); bx(.75,.79,c-.32,c+.32,z-.66,z-.24,'#4a4378')
            elif q>.62:
                bx(.05,1.0,c-.95,c+.95,z-.24,z-.14,dk); bx(.95,1.0,c-.95,c+.95,z+.62,z+.70,'#2c2850')
                for k in range(8): bx(.95,1.0,c-.93+k*.265,c-.90+k*.265,z-.14,z+.62,'#2c2850')
                for k in range(r.randint(1,3)): pc=c-.7+k*.6; bx(.6,.85,pc-.12,pc+.12,z-.14,z+.12,'#b5654a'); bx(.55,.92,pc-.2,pc+.2,z+.12,z+.42,'#3f8f6a')
    # ground floor shop
    sc=r.choice(SIGN) if shop is None else shop[1]; a,b=y0+.6,y1-.6; dr=b-1.5
    bx(0,.12,a,b,.0,.75,dk); ROOM or bx(.02,.07,a,dr-.25,.75,3.0,'#ffdf9a',.88); 
    for k in range(int((dr-a)/1.6)+1): bx(.06,.13,a+k*1.6-.04,a+k*1.6+.04,.75,3.,dk)
    _bx=bx
    def goods(d0,d1,a_,b_,z0,z1,c,gl=0.): None if ROOM else _bx(d0,d1,a_,b_,z0,z1,c,gl)
    for k in range(int((dr-a)/.8)): kk=a+.4+k*.8; hh=r.uniform(.25,.75); goods(.071,.09,kk-.22,kk+.22,.8,.8+hh,r.choice(['#7a4d86','#4b5fa8','#b0566a','#3f7f86']),.6); goods(.071,.09,kk-.18,kk+.18,1.95,1.95+hh*.7,r.choice(['#7a4d86','#4b5fa8','#b0566a']),.6)
    bx(0,.10,dr,b,0,2.7,dk); bx(.10,.13,dr+.15,b-.15,.9,2.5,'#ffd58a',.85) if not RICH else [bx(.10,.13,dr+.15+(b-dr-.30)*i_/6,dr+.15+(b-dr-.30)*(i_+1)/6,.9+.2*j_,1.1+.2*j_,tuple(q*(.16+.42*math.exp(-((i_-2.5)/2.4)**2-((j_-5.5)/3.2)**2)) for q in T.lin('#ffc070')[:3]),.8) for i_ in range(6) for j_ in range(8)]+[bx(.13,.16,dr+.15,b-.15,1.66,1.72,dk),bx(.13,.16,(dr+b)/2-.03,(dr+b)/2+.03,.9,2.5,dk),bx(.13,.15,dr+.30,dr+.72,1.85,2.12,'#f4ecf6',.35)]; bx(.10,.2,dr+.12,dr+.18,1.1,1.5,'#f0e6d0')
    bx(.05,.30,a-.2,b+.2,3.15,3.95,sc,.25); bx(.30,.34,a+.1,b-.1,3.27,3.83,[min(1,c*.55) for c in T.lin(sc)[:3]],.3)
    m=7; w_=(b-a+.4)/m                                 # striped awning
    for k in range(m):
        ya,yb=a-.2+k*w_,a-.2+(k+1)*w_; c=sc if k%2 else '#f4ecf6'; P=[(X+dn*.12,ya,3.12),(X+dn*.12,yb,3.12),(X+dn*1.55,yb,2.62),(X+dn*1.55,ya,2.62),(X+dn*1.55,yb,2.36),(X+dn*1.55,ya,2.36)]
        F=[(0,1,2,3),(3,2,4,5)]; F=F+[f[::-1] for f in F]; g.poly(P,F,c)
    if r.random()<.75:                                 # blade sign
        yy=r.uniform(a,b); z=r.uniform(4.9,6.2); c=r.choice(SIGN); bx(.0,1.35,yy-.05,yy+.05,z+.9,z+1.0,'#2c2850'); bx(.35,1.35,yy-.12,yy+.12,z-1.5,z+.85,'#231f48'); bx(.45,1.25,yy-.15,yy+.15,z-1.4,z+.75,c,.9)
        for k in range(3): bx(.58,1.12,yy-.17,yy+.17,z+.22-k*.68,z+.38-k*.68,'#fff6e0',1.); bx(.75,.93,yy-.17,yy+.17,z+.05-k*.68,z+.55-k*.68,'#fff6e0',1.)
    for k in range(2): p=y0+.15+k*(w-.3); xx=X+dn*.20; g.cyl(xx,p,0,h,.07,dk,8)
    # roof clutter
    for _ in range(2): q=r.uniform(y0+1,y1-2); zz=r.uniform(1,2.6); xx=X+s*r.uniform(1.5,5); g.box(xx-1,xx+1,q-.8,q+.8,h,h+zz,dk)
    if r.random()<.5: xx,q=X+s*3,r.uniform(y0+2,y1-2); g.cyl(xx,q,h+1.2,h+3.4,1.1,'#a85a5a',14); g.cyl(xx,q,h+3.4,h+4.1,1.25,'#4a3a68',14,.1); [g.cyl(xx+i*.7,q+j*.7,h,h+1.3,.07,'#2c2850',6) for i in(-1,1) for j in(-1,1)]
def car(g,x,y,c,d=1):
    b=lambda a0,a1,b0,b1,z0,z1,cc,gl=0.: g.box(x+a0,x+a1,y+min(b0*d,b1*d),y+max(b0*d,b1*d),z0,z1,cc,gl)
    b(-.92,.92,-2.1,2.1,.38,.95,c); b(-.86,.86,-1.95,1.95,.95,1.02,[k*1.2 for k in T.lin(c)[:3]]); dk='#2a2f5c'
    P=[(-.84,-1.45,1.),(.84,-1.45,1.),(.84,1.2,1.),(-.84,1.2,1.),(-.70,-.95,1.55),(.70,-.95,1.55),(.70,.65,1.55),(-.70,.65,1.55)]; g.poly([(x+a,y+b_*d,z) for a,b_,z in P],[f if d>0 else f[::-1] for f in [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]],dk); b(-.72,.72,-.95,.65,1.55,1.61,c)
    if RICH:                                             # glass, doors, trim, handles, bumpers, mirrors, plates
        lt=[min(1,k*1.5) for k in T.lin(c)[:3]]; sh_=[k*.45 for k in T.lin(c)[:3]]
        for e in (-1,1):
            q=lambda y_,z_,o=.012: (x+e*(lp(.84,.70,(z_-1.)/.55)+o),y+d*y_,z_)
            for y0_,y1_,y2_,y3_ in ((-1.30,-.33,-.33,-.88),(-.25,1.05,.58,-.25)): P=[q(y0_,1.05),q(y1_,1.05),q(y2_,1.50),q(y3_,1.50)]; g.poly(P,[(0,1,2,3),(3,2,1,0)],'#5a6a98'); m_=[q(lp(y0_,y1_,.55),1.05,.02),q(lp(y0_,y1_,.72),1.05,.02),q(lp(y3_,y2_,.42),1.50,.02),q(lp(y3_,y2_,.25),1.50,.02)]; g.poly(m_,[(0,1,2,3),(3,2,1,0)],'#a9b8dc')
            b(min(e*.925,e*.94),max(e*.925,e*.94),-2.0,2.0,.80,.825,lt); b(min(e*.92,e*.95),max(e*.92,e*.95),-2.05,2.05,.36,.44,'#2a2840')
            for yy in (-1.22,-.28,.92): b(min(e*.918,e*.928),max(e*.918,e*.928),yy-.009,yy+.009,.46,.94,sh_)
            for yy in (-.48,.72): b(min(e*.925,e*.955),max(e*.925,e*.955),yy,yy+.15,.72,.75,'#d8d4e8')
            b(min(e*.90,e*1.10),max(e*.90,e*1.10),.93,1.06,1.03,1.15,sh_)
            for yy in (-1.35,1.35): n_=14; P=[(x+e*r3,y+d*yy+r2*math.cos(math.pi*k/n_),.36+r2*math.sin(math.pi*k/n_)) for r3 in (.90,.965) for r2 in (.40,.46) for k in range(n_+1)]; m1=n_+1; F=[(m1*2+k,m1*2+k+1,m1*3+k+1,m1*3+k) for k in range(n_)]+[(m1+k,m1+k+1,m1*3+k+1,m1*3+k) for k in range(n_)]; g.poly(P,F+[f_[::-1] for f_ in F],sh_)
        b(-.26,.26,-2.19,-2.17,.50,.64,'#e8e4d0'); b(-.26,.26,2.17,2.19,.44,.56,'#e8e4d0'); b(-.40,.40,2.10,2.13,.62,.78,'#2a2840'); b(-.60,.60,-1.42,-1.0,1.03,1.06,'#5a6a98')
    for a in (-1,1): b(a*.62-.2,a*.62+.2,2.09,2.14,.62,.80,'#fff2c0',1.); b(a*.62-.2,a*.62+.2,-2.14,-2.09,.62,.80,'#ff4a4a',.9)
    b(-.95,.95,2.05,2.18,.36,.52,'#8a86b0'); b(-.95,.95,-2.18,-2.05,.36,.52,'#8a86b0')
    n=16
    for a in (-.93,.71):
        for q in (-1.35,1.35):
            for r_,cc,e in ((.36,'#1b1930',0),(.19,'#a9a5c8',.012)): P=[(x+xx,y+q*d+r_*math.cos(6.2832*k/n),.36+r_*math.sin(6.2832*k/n)) for xx in (a-e,a+.22+e) for k in range(n)]; g.poly(P,[(k,n+k,n+(k+1)%n,(k+1)%n) for k in range(n)]+[tuple(range(n)),tuple(range(2*n-1,n-1,-1))],cc)
def build_street(seed=5):
    r=random.Random(seed); mat,ink=nmat(),nink(); g=G(); f=G()
    f.box(-5.2,5.2,-30,190,-.3,0,'#565a86'); 
    for s in (-1,1):
        f.box(min(s*5.2,s*9.2),max(s*5.2,s*9.2),-30,190,-.3,.16,'#9a92bd'); f.box(min(s*5.05,s*5.35),max(s*5.05,s*5.35),-30,190,-.3,.18,'#c3bcdc')
        for k in range(-20,90): f.box(min(s*5.36,s*9),max(s*5.36,s*9),k*1.5-.012,k*1.5+.012,.155,.163,'#6e6898')
        f.box(s*7.2-.012,s*7.2+.012,-30,130,.155,.163,'#6e6898')
    for k in range(-6,40): f.box(-.08,.08,k*4.2,k*4.2+2.1,.0,.006,'#e6e0f2')
    for k in range(9): f.box(-4.6+k*1.08,-4.6+k*1.08+.6,2.2,5.4,0,.007,'#e6e0f2')
    for x,y,a,b in ((2.4,-3,.9,.5),(-2.6,8,1.1,.7),(1.4,14,.8,.9)): f.box(x-a,x+a,y-b,y+b,0,.004,'#474a75')
    for x,y in ((-1.6,-1.5),(1.9,9.5)): f.cyl(x,y,0,.012,.42,'#3c3f68',20); f.cyl(x,y,.012,.016,.34,'#50547e',20)
    for s in (-1,1):
        y=-22.; i=0
        while y<150:
            w=r.uniform(7.5,11.5); h=r.uniform(10,21) if y<70 else r.uniform(16,34); shop=(0,'#ffc93a') if (s==-1 and y<4<y+w) else None; facade(g,r,s,y,y+w,h,WALLS[(i*3+(s>0)*2)%7],shop); y+=w+(0 if r.random()<.7 else .0); i+=1
        for k in range(-2,9):                             # street furniture
            y=k*11+(3 if s>0 else 0); x=s*5.75; g.cyl(x,y,.16,.5,.13,'#2c2850',10); g.cyl(x,y,.5,5.6,.06,'#2c2850',8); g.box(min(x,x-s*1.5),max(x,x-s*1.5),y-.05,y+.05,5.55,5.65,'#2c2850'); g.box(min(x-s*1.0,x-s*1.75),max(x-s*1.0,x-s*1.75),y-.16,y+.16,5.42,5.56,'#fff0c8',1.)
            yy=y+4; 
            if (k+(s>0))%2: g.box(x-.42,x+.42,yy-.42,yy+.42,.16,.55,'#a5705f'); g.cyl(x,yy,.5,2.5,.09,'#5a3b4c',8,.06)
            else: g.cyl(x,yy,.16,.95,.26,'#3f7a72',12,.30); g.cyl(x,yy,.95,1.05,.33,'#2f5c5c',12)
            if k%3==0: q=y+7.5; g.cyl(x,q,.16,.62,.13,'#e0504f',10); g.cyl(x,q,.62,.74,.17,'#e0504f',10,.06); g.box(x-.24,x+.24,q-.05,q+.05,.42,.54,'#e0504f')
    for x,y,c,d in ((-4.05,11,'#c8485a',1),(-4.05,24,'#5a78c8',1),(4.05,-2.5,'#46a08e',-1),(4.05,17,'#d9a24a',-1),(4.05,31,'#8a5fc0',-1),(-4.05,44,'#d0d0e6',1),(4.05,52,'#c8485a',-1)): car(g,x,y,c,d)
    for k in range(-1,6):                                 # cables across the street with lanterns
        y=k*13+6.; z0=8.4; P=[(-9+18*i/16,y,z0-1.3*(1-((i-8)/8)**2)) for i in range(17)]
        for a,b in zip(P,P[1:]): g.poly([(a[0],y-.012,a[2]),(b[0],y-.012,b[2]),(b[0],y+.012,b[2]+.02),(a[0],y+.012,a[2]+.02)],[(0,1,2,3),(3,2,1,0)],'#1d1a38')
        for i in range(2,16,3): c=SIGN[(i+k)%6]; g.cyl(P[i][0],y,P[i][2]-.42,P[i][2]-.05,.17,c,10,.13,.85)
    for i in range(60):                                   # skyline beyond the street
        x=r.uniform(-120,120); y=r.uniform(155,330); h=r.uniform(30,95)*(1 if abs(x)>14 else .45); w=r.uniform(8,18); h=h if abs(x-y*.114)>48 else min(h,26); g.box(x-w/2,x+w/2,y,y+w,0,h,r.choice(WALLS))
        if RICH:                                         # floors of dim and lit windows, ledges, roof gear
            r2=random.Random(i); hue=r2.choice(['#ffcf72','#ffdf9a','#9fc8ff'])
            nx=int(w/1.5); 
            for fz in range(int((h-3)/2.6)):
                z=2+fz*2.6; lit=r2.random()<.16
                for q in range(nx): a=x-w/2+.35+(w-.7)*q/nx; o_=lit and r2.random()<.8 or r2.random()<.13; g.box(a,a+.85,y-.06,y,z,z+1.5,hue if o_ else '#33305c',.75 if o_ else 0)
            for zc in (h*.33,h*.66,h): g.box(x-w/2-.35,x+w/2+.35,y-.35,y+w+.35,zc-.35,zc+.25,'#5a4468')
            g.box(x-w*.25,x+w*.2,y+1,y+w*.7,h,h+r2.uniform(2,5),'#5a4468'); g.cyl(x+w*.1,y+w*.4,h,h+r2.uniform(7,14),.12,'#2c2850',5); g.cyl(x-w*.32,y+w*.3,h,h+2.4,1.0,'#6a4458',12)
        for _ in range(26): a,z=x+r.uniform(-.42,.38)*w,r.uniform(3,h-3); g.box(a,a+.9,y-.12,y,z,z+1.5,'#ffcf72',.9)
    f.make('Ground',mat,ink,0); g.make('Street',mat,ink,.036)
    lf=G(); 
    tm=T.toon('Leaf','#4f8f7e',shade=H._shade_for('#4f8f7e','#2c4a78'),rim=True,rim_dir=tuple(MDIR)); 
    for s in (-1,1):
        for k in range(-2,9):
            if (k+(s>0))%2: y=k*11+(3 if s>0 else 0)+4; import rich; o=rich.leafy('Tree',k+20*(s>0),mat); o.location=(s*5.75,y,3.4); o.rotation_euler=(0,0,k); o.scale=(1.55,1.55,1.45)
def bowl():
    """noodle bowl + chopsticks; origin at the bowl's rim centre"""
    tn=lambda n,c,s_:T.toon(n,c,shade=H._shade_for(c,s_),rim=True); root=link(bpy.data.objects.new('Bowl',None)); mk=[]
    def lo(n,P,K,m,ol=.004,**k): b=bmesh.new(); H.loft(b,P,K,n=24,segs=36,**k); bmesh.ops.recalc_face_normals(b,faces=b.faces); o=H._mesh_obj(n,b,bpy.context.scene.collection); T.finish(o,n,m,(0,0,0),(0,0,0),ol,True,0,root); mk.append(o)
    red=tn('BwRed','#e2483d','#8a2350'); wh=tn('BwCream','#f8ecd6','#b79ac0'); no=tn('BwNoodle','#ffd98a','#d08a5a'); wd=tn('BwWood','#8a5a3c','#4a2f50')
    lo('BwBody',[(0,0,-.085),(0,0,-.05),(0,0,0)],[(0,.036,.036),(.02,.060,.060),(.05,.082,.082),(.085,.094,.094)],red); lo('BwRim',[(0,0,-.010),(0,0,.004)],[(0,.0955,.0955),(.014,.097,.097)],wh)
    b=bmesh.new(); r=random.Random(2)
    for i in range(16): a=r.uniform(0,6.28); q=r.uniform(.02,.07); H.tube(b,H.resample([(q*math.cos(a+j*.9),q*math.sin(a+j*.9),.008+.014*math.sin(j*1.7+i)+.008) for j in range(6)],24),.0055,7)
    o=H._mesh_obj('BwNoodles',b,bpy.context.scene.collection); T.finish(o,'BwNoodles',no,(0,0,0),(0,0,0),.002,True,0,root)
    b=bmesh.new(); H.tube(b,[(.03,.02,.0),(.12,-.05,.16)],[.0035,.005],8); H.tube(b,[(.02,.03,.0),(.135,-.03,.155)],[.0035,.005],8); o=H._mesh_obj('BwSticks',b,bpy.context.scene.collection); T.finish(o,'BwSticks',wd,(0,0,0),(0,0,0),.002,True,0,root)
    return root
class Volt(W.Hero):
    ank=.105
    def __init__(s):
        s.h=volt.build(); s.rig=s.h['rig']; s.root=s.h['root']; s.root.rotation_mode='QUATERNION'; B=s.rig.data.bones
        s.rest={b.name:b.matrix_local.copy() for b in B}; s.par={b.name:(b.parent.name if b.parent else None) for b in B}; s.rel={n:(s.rest[s.par[n]].inverted()@m if s.par[n] else m) for n,m in s.rest.items()}; s.last=None; s.st=1.; s.face(); volt.seal(s.h)
        for k in ('tee','pants','jacket'): o=s.h['clothes'][k]; m=o.modifiers.new('Sm','SMOOTH'); m.factor=.5; m.iterations=8; o.modifiers.move(len(o.modifiers)-1,o.modifiers.find('Outline'))
def lights(sc,d=None):
    d=(d or MDIR); L.setup_lighting(sc,sun_dir=tuple(d),key_dir=tuple(d),shadow_dir=tuple(d)); sc['key_dir']=tuple(d); sc['shadow_dir']=tuple(d); bpy.data.objects['Light_Sun'].data.use_shadow=True
