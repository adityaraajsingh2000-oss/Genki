# mountain weather station for Chapter 1 (clear afternoon): terrain, ridge trail, far ranges, station with a forest of lightning rods
from cast import *
SDIR=V((.52,-.60,.60)).normalized()
import rich
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def fbm(x,y,o=0,oct_=4):
    v=0; a=1.; x=np.asarray(x,float); y=np.asarray(y,float); r=np.random.default_rng(77+o)
    for k in range(oct_):
        px,py,an=r.uniform(0,9,3); c,s=math.cos(an),math.sin(an); u,w=x*c-y*s,x*s+y*c; v=v+a*(1-np.abs(np.sin(u+px+1.3*np.sin(w*.7+py)))*1.0-np.abs(np.sin(w*1.13+py+1.1*np.sin(u*.8)))*.6); x,y=x*2.03,y*2.03; a*=.48
    return v
SL=.42                       # trail slope
def ground(x,y,crater=False):
    """height of the summit terrain (numpy friendly)"""
    x=np.asarray(x,float); y=np.asarray(y,float); n=fbm(x*.16,y*.16); n2=fbm(x*.55,y*.55,3,3)
    d=np.maximum(0,np.hypot(np.maximum(0,np.abs(x)-4.2),np.maximum(0,np.maximum(y-6.5,-y-2.5)))-3.4+1.2*n); p=-(1.25*d+.02*d*d)+n*.9*sm(1,6,d)+n2*.35*sm(.2,2,d)
    tr=1.35+.25*n; r=np.abs(x+.35*np.sin(y*.35)*sm(-9,-14,y)); e=np.maximum(0,r-tr); z0=np.minimum(0,(y+6.6)*SL); rd=z0-(1.05*e+.015*e*e)+n*.8*sm(.5,5,e)+n2*.30*sm(.1,1.5,e)
    rd=np.where(y<0,rd,-999); z=np.maximum(p,rd)
    if crater: q=np.hypot(x,y); a=np.arctan2(y,x); R=1.35+.10*np.sin(a*5)+.07*np.sin(a*9+1); z=z+np.where(q<R,-.46*(1-(q/R)**2)**.8,0)+.17*np.exp(-((q-R-.12)/.20)**2)*(1+.35*np.sin(a*11))
    return z
def trail(y): return float(-.35*math.sin(y*.35)*sm(-9,-14,y)),float(min(0,(y+6.6)*SL))
DAY=dict(w='#fff6e2',c='#8790d2',hz='#a8d0f4',a=60,b=2600,k=.86)
def dhz(nt,col,amt=1.):
    cd=nt.nodes.new('ShaderNodeCameraData'); f=T._m(nt,'POWER',T._maprange(nt,cd.outputs['View Distance'],DAY['a'],DAY['b'],0,1),.55); m=T.mix_rgba(nt); nt.links.new(T._m(nt,'MULTIPLY',f,DAY['k']*amt),m.inputs[0]); nt.links.new(col,m.inputs[6]); m.inputs[7].default_value=T.lin(DAY['hz']); return m.outputs[2]
import photo,depth
CRATER=False
TEXS=dict(DPath=('path',1.5,1.,.03,1.),DWood=('oak',1.1,.8,.006,1.),DStone=('stone',1.5,1.,.05,1.),DRoof=('roof',1.5,1.,.045,.9),DRock=('rface',2.4,1.,.05,1.),DSlab=('grock',.9,1.,.03,.9))
WOOD={'#e9dcc6','#d8c6ae','#f7efe0','#c8574f','#8a5a4a','#3f7fb8'}; STONE={'#a8a0a6'}; ROOF={'#4fa897','#3a8582'}; SLAB={'#8f868e','#bdb4b2','#c4bbb8','#c9c0bd','#b5acae','#d6cdc6','#857ca8'}
class G(G):
    """same collector, but every face also remembers which photographed surface it is made of"""
    def __init__(s): super().__init__(); s.t=[]; s.rock=False
    def poly(s,P,F,col,glow=0.):
        k=5 if s.rock else 0 if not isinstance(col,str) or glow else 2 if col in WOOD else 3 if col in STONE else 4 if col in ROOF else 6 if col in SLAB else 0; s.t+=[k]*len(F); super().poly(P,F,col,glow)
    def make(s,name,mat,ink,ol=.02):
        o=super().make(name,mat,ink,ol); me=o.data
        if mat.name.startswith('DSet') and any(s.t):
            for n in ('DWood','DStone','DRoof','DRock','DSlab'): me.materials.append(bpy.data.materials.get(n) or dmat(n))
            t=np.array(s.t,np.int32); me.polygons.foreach_set('material_index',t); me.polygons.foreach_set('use_smooth',np.zeros(len(t),bool)); me.update()
        return o
def _grey(nt,f): c=nt.nodes.new('ShaderNodeCombineXYZ'); [nt.links.new(f,c.inputs[i]) for i in range(3)]; return c.outputs[0]
def dmat(name,shadow=True,paint=0.):
    """set surfaces: vertex colour + procedural detail (rock strata, soil grain, wood), lit for real, then air between it and the lens"""
    m,nt=newmat(name); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='Col'
    k={'DPath':(.95,0,0,0,0,[((2.2,2.2,2.2),4,.5,.05),((24,24,24),4,.7,.007),((120,120,120),3,.6,.0025)],.12),'DGround':(.95,0,0,0,0,[((.22,.22,.5),9,1.,1.9),((1.3,1.3,2.6),7,.9,.30),((11,11,11),5,.7,.012),((70,70,70),3,.5,.005)],.16),'DFar':(1.,0,0,0,0,[((.012,.012,.02),8,1.,26.),((.06,.06,.09),6,1.,7.)],.20)}.get(name,(.72,0,0,.03,0,[((26,26,2.2),4,.35,.006),((120,120,14),3,.25,.0015)],.13))
    bc=at.outputs[0]; hs=[]; ph=TEXS.get(name)
    if name=='DGround':      # photographed cliff, turf and scorched earth, blended by slope and by the crater
        gp=nt.nodes.new('ShaderNodeNewGeometry'); gs=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(gp.outputs['Normal'],gs.inputs[0]); wob=T.noise(nt,.8,gp.outputs['Position'],5); st=T._maprange(nt,T._m(nt,'ADD',gs.outputs[2],T._m(nt,'MULTIPLY',T._m(nt,'SUBTRACT',wob.outputs[0],.5),.35)),.88,.76,0,1)
        r1,h1=photo.tex(nt,'rface',4.2,'World'); r2,h2=photo.tex(nt,'cliff',17.,'World'); g1,k1=photo.tex(nt,'grass',1.7,'World'); g2,k2=photo.tex(nt,'meadow',7.,'World'); rk=photo.vm(nt,'MULTIPLY',r1,photo.apply(nt,photo.vm(nt,'ADD',(1,1,1),(0,0,0)),r2,.8)); gr=photo.vm(nt,'MULTIPLY',g1,photo.apply(nt,photo.vm(nt,'ADD',(1,1,1),(0,0,0)),g2,.6)); ra=photo.mix(nt,st,gr,rk); ha=photo.mix(nt,st,k1,photo.vm(nt,'ADD',photo.vm(nt,'SCALE',h1,1.),photo.vm(nt,'SCALE',h2,2.6)))
        if CRATER:
            b1,q1=photo.tex(nt,'burnt',1.9,'World'); le=nt.nodes.new('ShaderNodeVectorMath'); le.operation='LENGTH'; nt.links.new(photo.vm(nt,'MULTIPLY',gp.outputs['Position'],(1,1,0)),le.inputs[0]); f=T._maprange(nt,T._m(nt,'ADD',le.outputs['Value'],T._m(nt,'MULTIPLY',wob.outputs[0],1.2)),2.3,3.2,1,0); ra=photo.mix(nt,f,ra,b1); ha=photo.mix(nt,f,ha,q1)
        bc=photo.apply(nt,bc,ra,1.); hs=[(ha,1.,.16)]
    if name=='DFar':
        r1,h1=photo.tex(nt,'far',330.,'World'); r2,h2=photo.tex(nt,'rface',95.,'World'); bw=nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(bc,bw.inputs[0]); am=T._maprange(nt,bw.outputs[0],.45,.85,.95,.18); bc=photo.apply(nt,photo.apply(nt,bc,r1,am),r2,am); hs=[(h1,1.,30.),(h2,1.,9.)]
    if name in('DFar','DGround'): bc=photo.vm(nt,'MULTIPLY',bc,photo.vm(nt,'SCALE',(1.,1.,1.),1.)) if 0 else photo.apply(nt,bc,_grey(nt,rich.cloud_shadow(nt,nt.nodes.new('ShaderNodeNewGeometry').outputs['Position'],.0016 if name=='DFar' else .02,.50 if name=='DFar' else .72)),1.)
    p=depth.surface(nt,T,bc,k,'World',ph=ph,hs=hs,ao=0 if name=='DFar' else .45,aod=.5); p.inputs['Specular IOR Level'].default_value=.2 if name in('DGround','DFar','DPath') else .4
    geo=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(geo.outputs['Position'],sp.inputs[0]); cd=nt.nodes.new('ShaderNodeCameraData')
    f=T._m(nt,'MULTIPLY',T._m(nt,'POWER',T._maprange(nt,cd.outputs['View Distance'],40,2900,0,1),.62),.88); lo=T._maprange(nt,sp.outputs[2],-90,-330,0,.92); f=T._m(nt,'MINIMUM',T._m(nt,'ADD',f,T._m(nt,'MULTIPLY',lo,T._maprange(nt,cd.outputs['View Distance'],60,500,0,1))),.95)
    e=nt.nodes.new('ShaderNodeEmission'); hc=T.mix_rgba(nt); nt.links.new(T._maprange(nt,sp.outputs[2],-420,250,0,1),hc.inputs[0]); hc.inputs[6].default_value=T.lin('#cfe3f4'); hc.inputs[7].default_value=T.lin('#8fbbe8'); nt.links.new(hc.outputs[2],e.inputs[0]); x=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(f,x.inputs[0]); nt.links.new(p.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2])
    g=nt.nodes.new('ShaderNodeEmission'); nt.links.new(at.outputs[0],g.inputs[0]); y=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(at.outputs[1],y.inputs[0]); nt.links.new(x.outputs[0],y.inputs[1]); nt.links.new(g.outputs[0],y.inputs[2]); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(y.outputs[0],o.inputs[0]); m['fill']='#808080'; return m
def dink(): m,nt=newmat('DInk'); c=nt.nodes.new('ShaderNodeRGB'); c.outputs[0].default_value=T.lin('#2a2350'); emit(nt,dhz(nt,c.outputs[0],.9)); m.use_backface_culling=True; m.use_backface_culling_shadow=True; return m
def day_sky():
    m,nt=newmat('DSky'); geo=nt.nodes.new('ShaderNodeNewGeometry'); n=T._vm(nt,'SCALE',geo.outputs['Incoming']); n.inputs[3].default_value=-1; sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(n.outputs[0],sp.inputs[0]); r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0.; e[0].color=T.lin('#d3ecff'); e[1].position=1.; e[1].color=T.lin('#1b56c4')
    for p,c in ((.08,'#a9d8fb'),(.22,'#6db4f4'),(.50,'#3582e4')): x=e.new(p); x.color=T.lin(c)
    nt.links.new(sp.outputs[2],r.inputs[0]); d=T._vm(nt,'DOT_PRODUCT',n.outputs[0],SDIR).outputs['Value']; q=T.mix_rgba(nt); nt.links.new(T._m(nt,'MULTIPLY',T._m(nt,'POWER',T._maprange(nt,d,.55,1,0,1),2.),.55),q.inputs[0]); nt.links.new(rich.cloud_sky(nt,n,sp,r.outputs[0],SDIR),q.inputs[6]); q.inputs[7].default_value=T.lin('#fff3cf'); emit(nt,q.outputs[2])
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=9000); me=bpy.data.meshes.new('Dome'); bm.to_mesh(me); me.materials.append(m); o=link(bpy.data.objects.new('Dome',me)); o.visible_shadow=False; return o
def gridmesh(name,xs,ys,hf,colf,mat,smooth=False):
    X,Y=np.meshgrid(xs,ys); Z=hf(X,Y); nx,ny=len(xs),len(ys); v=np.stack([X,Y,Z],-1).reshape(-1,3); i=np.arange(nx*ny).reshape(ny,nx); a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel(); alt=((np.arange(ny-1)[:,None]+np.arange(nx-1)[None])%2).ravel()
    F=np.concatenate([np.where(alt[:,None],np.stack([a,b,c],1),np.stack([a,b,d],1)),np.where(alt[:,None],np.stack([a,c,d],1),np.stack([b,c,d],1))]); me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],F.tolist())
    P_=v[F]; cen=P_.mean(1); n=np.cross(P_[:,1]-P_[:,0],P_[:,2]-P_[:,0]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; col=colf(cen,n); cv=np.zeros((len(v),3)); cn=np.zeros(len(v)); [(np.add.at(cv,F[:,q],col),np.add.at(cn,F[:,q],1)) for q in range(3)]; cv/=cn[:,None]; C4=np.ones((len(F),3,4),np.float32); C4[...,:3]=cv[F]; C4[...,3]=0; at=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); at.data.foreach_set('color',C4.ravel()); me.materials.append(mat)
    if 1: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.update(); return link(bpy.data.objects.new(name,me))
hx=lambda h:np.array(T.lin(h)[:3])
def summit_col(crater):
    def f(c,n):
        r=np.random.default_rng(4); up=n[:,2]; j=r.uniform(.90,1.09,len(c))[:,None]; N_=fbm(c[:,0]*.4,c[:,1]*.4,9,3)
        g1,g2,rk,rk2,pa=hx('#7da84a'),hx('#5f8f42'),hx('#a09a90'),hx('#78716a'),hx('#cdb083'); k=sm(.70,.86,up+.05*N_)[:,None]; gr=np.where((N_>.1)[:,None],g1,g2); ro=np.where((up>.55)[:,None],rk,rk2); o=ro*(1-.16*(np.sin(c[:,2]*1.25+2.2*N_)>.35))[:,None]*(1-k)+gr*k
        tx=-.35*np.sin(c[:,1]*.35)*sm(-9,-14,c[:,1]); w=np.where(c[:,1]<2.9,np.abs(c[:,0]-np.where(c[:,1]<-9,tx,0))-(.62+.12*N_+.5*sm(-1.5,.8,c[:,1])),9); p=(w<0)&(up>.6); o=np.where(p[:,None],pa,o) if 0 else o
        if crater:
            q=np.hypot(c[:,0],c[:,1]); a=np.arctan2(c[:,1],c[:,0]); lim=1.75+.75*np.abs(np.sin(a*6.5+.4*np.sin(a*3)))**6+.35*np.abs(np.sin(a*4))**3; o=np.where((q<lim)[:,None],hx('#4e4046'),o); o=np.where((q<1.15)[:,None],hx('#30262c'),o); o=np.where((q<.55)[:,None],hx('#5e4844'),o)
        return o*j
    return f
def axis(lo,hi,core0,core1,fine,grow=1.085):
    L_=list(np.arange(core0,core1+1e-6,fine)); s=fine; x=core0
    while x>lo: s*=grow; x-=s; L_.insert(0,x)
    s=fine; x=L_[-1]
    while x<hi: s*=grow; x+=s; L_.append(x)
    return np.array(L_)
def far_ranges(mat):
    r=np.random.default_rng(12); pk=[]
    for i in range(46): a=r.uniform(0,2*math.pi); D_=r.uniform(420,3400); h=r.uniform(-120,40)+D_*r.uniform(.04,.13); pk.append((D_*math.sin(a),D_*math.cos(a),h,r.uniform(1.0,1.55)))
    pk+=[(-1500,250,330,1.25),(-900,-500,60,1.3),(300,2100,420,1.25),(-700,1500,150,1.3),(1300,1300,240,1.2),(900,-900,30,1.3),(-300,-1300,20,1.35),(-2400,-900,360,1.2)]
    def hf(X,Y):
        z=np.full(X.shape,-520.)
        for x,y,h,s in pk: d=np.hypot(X-x,Y-y); z=np.maximum(z,h-d*.62*s/1.2)
        R=np.hypot(X,Y); n=fbm(X*.012,Y*.012,20,5); return np.maximum(z+n*34*sm(-520,-300,z),-430+n*14)-200*(1-sm(60,200,R))-45
    def cf(c,n):
        j=np.random.default_rng(3).uniform(.93,1.06,len(c))[:,None]; z=c[:,2]; up=n[:,2]; N_=fbm(c[:,0]*.02,c[:,1]*.02,31,3); o=np.where((z+30*N_>-250)[:,None],hx('#87837f'),hx('#5a7a48')); o=np.where((z+22*N_<-400)[:,None],hx('#6f9a58'),o); sn=(z+40*N_>25)&(up>.42); return np.where(sn[:,None],hx('#ffffff'),o)*j
    a=np.concatenate([np.linspace(-4200,-1610,110),np.linspace(-1600,1600,380),np.linspace(1610,4200,110)]); return gridmesh('Far',a,a,hf,cf,mat)
def rock_at(g,x,y,z,s,seed,col='#a8a0a6'):
    r=random.Random(seed); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1.); o=V((seed*3.1,seed*1.7,0)); q=Euler((r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,6))).to_matrix(); sc_=V((r.uniform(.8,1.3),r.uniform(.7,1.1),r.uniform(.6,.95)))
    P_=[]; 
    for v in bm.verts: n=v.co.normalized(); k=1+.42*mnoise.noise(n*1.5+o); w=V((round(n.x*k*2.4)/2.4*.35+n.x*k*.65,n.y*k,min(.78,n.z*k))); w=q@V((w.x*sc_.x,w.y*sc_.y,w.z*sc_.z)); P_.append((x+w.x*s,y+w.y*s,z+w.z*s))
    F=[tuple(v.index for v in f.verts) for f in bm.faces]; c=[k*r.uniform(.9,1.08) for k in T.lin(col)[:3]]; g.rock=True; g.poly(P_,F,c); g.rock=False; bm.free()
def tuft(g,x,y,z,s,r):
    for k in range(r.randint(4,7)): a=r.uniform(0,6.28); l=s*r.uniform(.6,1.1); dx,dy=math.cos(a),math.sin(a); w=.012*s/.2; p=(x+dx*.04,y+dy*.04); t=(x+dx*l*.55,y+dy*l*.55,z+l); P_=[(p[0]-dy*w,p[1]+dx*w,z-.02),(p[0]+dy*w,p[1]-dx*w,z-.02),t]; g.poly(P_,[(0,1,2),(2,1,0)],r.choice(['#648c3a','#7fa348','#4d7534','#9dab58','#b3a765']))
def flower(g,x,y,z,h,r):
    c=r.choice(['#e8415f','#ffc21f','#ffffff','#ff7d3a','#d65ad0']); g.cyl(x,y,z-.02,z+h,.006,'#4f8f3c',5); w=r.uniform(.030,.045); ti=r.uniform(-.3,.3)
    for k in range(5): a=6.2832*k/5+ti; dx,dz=math.cos(a),math.sin(a); P_=[(x,y-.012,z+h),(x+w*(dx*.7-dz*.5),y-.030,z+h+w*(dz*.7+dx*.5)),(x+w*1.25*dx,y-.022,z+h+w*1.25*dz),(x+w*(dx*.7+dz*.5),y-.030,z+h+w*(dz*.7-dx*.5))]; g.poly(P_,[(0,1,2,3),(3,2,1,0)],c)
    g.cyl(x,y-.030,z+h-.010,z+h+.010,.012,'#ffb01f',8)
    for q in (-1,1): g.poly([(x,y,z+h*.35),(x+q*.05,y-.02,z+h*.55),(x+q*.02,y,z+h*.62)],[(0,1,2),(2,1,0)],'#5fa83f')
def pine(g,x,y,z,h,r):
    """wind-bent mountain pine: ragged stacked skirts"""
    lx,ly=r.uniform(-.06,.06)*h,r.uniform(-.06,.06)*h; g.cyl(x,y,z-.4,z+h*.3,.035*h,'#5a4232',7); n=6
    for k in range(n):
        u=k/n; zb=z+h*(.14+.80*u); zt=min(z+h*1.02,zb+h*.30); R=h*.25*(1-u)**.85+.03*h; cx,cy=x+lx*u,y+ly*u; m=13; a0=r.uniform(0,6.28); P_=[(cx+lx*.2,cy+ly*.2,zt)]+[(cx+R*(1.12 if j%2 else .72)*r.uniform(.88,1.12)*math.cos(a0+6.2832*j/m),cy+R*(1.12 if j%2 else .72)*r.uniform(.88,1.12)*math.sin(a0+6.2832*j/m),zb-(.05*h if j%2 else 0)) for j in range(m)]+[(cx,cy,zb+.05*h)]
        F=[(0,1+j,1+(j+1)%m) for j in range(m)]+[(m+1,1+(j+1)%m,1+j) for j in range(m)]; g.poly(P_,F,r.choice(['#2f5b3a','#386844','#28502f','#41703f']))
HELD=[]
def build_station(crater=False,far=True,hold=False,near=True,coarse=False):
    """hold=True: everything becomes a hold-out (used while rendering the actors, so the set can hide them)"""
    global CRATER; CRATER=crater; r=random.Random(9); new0=set(bpy.data.objects); mat=dmat('DSet'); gm=dmat('DGround',paint=.05); ink=dink()
    xs=axis(-150,150,-4.6,4.6,.11 if crater else .15); ys=axis(-170,120,-9.5,3.2,.11 if crater else .15); 
    if coarse: xs=np.arange(-70,45,.62); ys=np.arange(-75,45,.62)
    gridmesh('Summit',xs,ys,lambda X,Y:ground(X,Y,crater),summit_col(crater),gm)
    if far and not hold: far_ranges(dmat('DFar',False))
    if not hold:                       # pines and boulders on the flanks: scale, and something between near and far
        wg=G(); rw=random.Random(21); n_=0
        while n_<520:
            x,y=rw.choice((-1,1))*(7.5+rw.expovariate(1/16)),rw.uniform(-95,34); z=float(ground(x,y,crater)); 
            if abs(x)>85 or z>-5.5 or float(fbm(np.array([x*.07]),np.array([y*.07]),44,3)[0])<-.02: n_+=.2; continue
            n_+=1; pine(wg,x,y,z,min(rw.uniform(1.6,4.2),-z*.55),rw)
        for i in range(330): x,y=rw.choice((-1,1))*(4+rw.expovariate(1/12)),rw.uniform(-80,30); z=float(ground(x,y,crater)); (rock_at(wg,x,y,z-.1,rw.uniform(.3,1.3),i+2000,rw.choice(['#a39c92','#8a837b','#968e84'])) if z<-2.5 else 0)
        wg.make('Woods',mat,ink,0)
    pg=G(); rp=random.Random(3); ys_=np.arange(-62,2.4,.16); E_=[]        # sandy path with soft wobbly edges
    for y in ys_:
        n=.10*math.sin(y*1.9)+.07*math.sin(y*4.3+1); m_=.09*math.sin(y*2.3+2)+.06*math.sin(y*5.1); w=.62+.5*float(sm(-1.5,.8,y)); tx=trail(y)[0]; E_.append([(tx-w-n+(2*w+n+m_)*j/6,y) for j in range(7)])
    for a,b in zip(E_,E_[1:]):
        if crater and math.hypot(a[3][0],a[3][1])<2.05: continue
        c=[k*rp.uniform(.96,1.03) for k in T.lin('#cdb083')[:3]]
        for j in range(6): pg.poly([(p[0],p[1],float(ground(p[0],p[1],crater))+.014) for p in (a[j],a[j+1],b[j+1],b[j])],[(0,1,2,3)],c)
    pg.make('Path',dmat('DPath'),ink,0)
    g=G(); zz=lambda x,y:float(ground(x,y,crater))
    # ---- hut: stone base, plank walls, copper roof
    X0,X1,Y0_,Y1_,Z1=-3.1,3.1,3.,7.6,2.75; wd,wd2,tr_='#e9dcc6','#d8c6ae','#f7efe0'; cu,cu2='#4fa897','#3a8582'
    for k in range(13):                                      # front planks leave a hole for the door
        a=X0+(X1-X0)*k/13; b=X0+(X1-X0)*(k+1)/13; c=wd if k%2 else wd2
        if b<=-.52 or a>=.52: g.box(a,b,Y0_,Y0_+.12,.35,Z1,c)
        else:
            if a<-.52: g.box(a,-.52,Y0_,Y0_+.12,.35,Z1,c)
            if b>.52: g.box(.52,b,Y0_,Y0_+.12,.35,Z1,c)
            g.box(max(a,-.52),min(b,.52),Y0_,Y0_+.12,2.2,Z1,c)
    for sx in (X0,X1-.12):
        for k in range(10): a=Y0_+.12+(Y1_-Y0_-.12)*k/10; g.box(sx,sx+.12,a,a+(Y1_-Y0_-.12)/10,.35,Z1,wd if k%2 else wd2)
    g.box(X0,X1,Y1_-.12,Y1_,.35,Z1,wd); g.box(X0-.12,-.56,Y0_-.10,Y1_+.1,-.4,.42,'#a8a0a6'); g.box(.56,X1+.12,Y0_-.10,Y1_+.1,-.4,.42,'#a8a0a6'); g.box(-.56,.56,Y0_+.0,Y1_+.1,-.4,.17,'#8f868e')
    for k in range(13):
        a=X0-.12+k*.49; 
        if a<-.95 or a>.5: g.box(a+.03,a+.42,Y0_-.125,Y0_-.09,-.02+.2*(k%2),.17+.2*(k%2),'#bdb4b2')
    g.box(-.95,.95,Y0_-.62,Y0_+.02,-.2,.15,'#c4bbb8'); g.box(-.42,.42,Y0_-.50,Y0_-.12,.15,.172,'#c8574f'); g.box(-.36,.36,Y0_-.45,Y0_-.17,.17,.178,'#e07a5a')      # step + mat
    ins='#4a3350'; g.box(-.9,.9,Y0_+2.3,Y0_+2.4,.1,2.6,ins); g.box(-.95,-.85,Y0_+.12,Y0_+2.4,.1,2.6,ins); g.box(.85,.95,Y0_+.12,Y0_+2.4,.1,2.6,ins); g.box(-.9,.9,Y0_+.12,Y0_+2.4,2.5,2.62,ins)      # warm hallway behind the door
    for k in range(3): z=1.0+.42*k; g.box(-.84,.84,Y0_+2.0,Y0_+2.3,z,z+.04,'#8a5a4a',.3); [g.box(-.75+j*.21,-.75+j*.21+r.uniform(.08,.16),Y0_+2.02,Y0_+2.2,z+.04,z+.04+r.uniform(.14,.30),r.choice(['#ffcf72','#e0785a','#5fa8a0','#c58bff','#f0e0c0']),.55) for j in range(8)]
    g.box(-.3,.3,Y0_+2.27,Y0_+2.3,2.0,2.32,'#ffd98a',1.)
    for a,b,c,d in ((-.66,-.52,.15,2.34),(.52,.66,.15,2.34),(-.66,.66,2.2,2.36)): g.box(a,b,Y0_-.07,Y0_+.14,c,d,'#c8574f')
    for cx in (-2.0,2.0):                                    # windows with flower boxes
        g.box(cx-.62,cx+.62,Y0_-.06,Y0_,1.0,2.1,'#c8574f'); g.box(cx-.52,cx+.52,Y0_-.062,Y0_-.05,1.1,2.0,'#2f4a63'); [g.poly([(cx+q*.50,Y0_-.068-.012*(k%2),1.12),(cx+q*(.50-.05*(k+0)),Y0_-.068-.012*(k%2),1.12)]+[(cx+q*(.50-.05*(k+1)-.03),Y0_-.068-.012*((k+1)%2),1.98),(cx+q*(.50-.05*k),Y0_-.068-.012*(k%2),1.98)],[(0,1,2,3),(3,2,1,0)],'#f3e6d2') for q in(-1,1) for k in range(1,5)]; g.box(cx-.03,cx+.03,Y0_-.10,Y0_-.05,1.1,2.0,tr_); g.box(cx-.52,cx+.52,Y0_-.10,Y0_-.05,1.52,1.58,tr_)
        g.box(cx-.6,cx+.6,Y0_-.34,Y0_-.06,.78,.98,'#8a5a4a'); [flower(g,cx-.52+k*.095,Y0_-.2+r.uniform(-.08,.08),1.0,r.uniform(.08,.20),r) for k in range(12)]; g.box(cx-.56,cx+.56,Y0_-.30,Y0_-.1,.97,1.01,'#5fa35c')
    if not hold: rich.dress_hut(g,Y0_)
    o=.45; ym=(Y0_+Y1_)/2; zr=4.35                           # gable roof, ridge along X
    for k in range(16):
        a=X0-o+(X1-X0+2*o)*k/16; b=a+(X1-X0+2*o)/16; c=cu if k%2 else cu2
        for ye in (Y0_-o,Y1_+o): P_=[(a,ye,Z1-.22),(b,ye,Z1-.22),(b,ym,zr),(a,ym,zr),(a,ye,Z1-.12),(b,ye,Z1-.12),(b,ym,zr+.1),(a,ym,zr+.1)]; F=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; g.poly(P_,F if ye<ym else [f[::-1] for f in F],c)
    for sx in (X0,X1-.12): g.poly([(sx,Y0_,Z1-.02),(sx,Y1_,Z1-.02),(sx,ym,zr-.02),(sx+.12,Y0_,Z1-.02),(sx+.12,Y1_,Z1-.02),(sx+.12,ym,zr-.02)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],wd2)
    g.cyl(-1.9,ym+.6,3.5,4.95,.20,'#a8a0a6',12); g.cyl(-1.9,ym+.6,4.95,5.1,.26,'#857ca8',12)
    # ---- a silly number of lightning rods
    co,co2='#e08a4a','#b8623c'; RODS=[]
    for i in range(15):
        x=X0+.2+(X1-X0-.4)*(i%8)/7+r.uniform(-.15,.15); y=ym+(-1.25 if i<8 else 1.0)+r.uniform(-.3,.3); z=zr-abs(y-ym)*(zr-Z1+.15)/(ym-Y0_+o); h=z+r.uniform(1.0,2.4); g.cyl(x,y,z-.05,h,.030,co,7); g.cyl(x,y,h,h+.32,.042,co2,7,.002); bz=z+.25; g.cyl(x,y,bz,bz+.12,.085,'#f7efe0',10,.05); RODS.append((x,y,h+.3))
        if i%3==0: bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=.085); g.poly([(x+v.co.x,y+v.co.y,h-.18+v.co.z) for v in bm.verts],[tuple(v.index for v in f.verts) for f in bm.faces],'#ffc27a')
    for x,y,h in ((-3.9,2.2,4.6),(4.0,2.6,5.4),(-4.4,5.4,6.0),(4.6,5.6,4.4),(-5.0,-.6,3.4),(5.0,-.2,3.6)): z=zz(x,y); g.cyl(x,y,z-.2,z+.25,.13,'#a8a0a6',10); g.cyl(x,y,z,z+h,.036,co,8); g.cyl(x,y,z+h,z+h+.45,.052,co2,8,.002); g.cyl(x,y,z+h*.8,z+h*.8+.16,.10,'#f7efe0',10,.06); RODS.append((x,y,z+h+.4))
    x,y=3.0,8.4; z=zz(x,y); g.cyl(x,y,z-.3,z+7.6,.06,tr_,8); [g.box(x-.5,x+.5,y-.02,y+.02,z+q,z+q+.05,tr_) for q in (5.2,6.4)]                  # mast for the anemometer
    # ---- instruments, bench, sign
    x,y=-2.7,-.2; z=zz(x,y); [g.box(x+a-.035,x+a+.035,y+b-.035,y+b+.035,z-.2,z+1.05,tr_) for a in (-.26,.26) for b in (-.2,.2)]; g.box(x-.36,x+.36,y-.28,y+.28,z+1.0,z+1.62,'#ffffff'); [g.box(x-.30,x+.30,y-.30,y-.28,z+1.07+.09*k,z+1.12+.09*k,'#b9b4dc') for k in range(6)]; g.box(x-.44,x+.44,y-.36,y+.36,z+1.62,z+1.70,'#c8574f')
    x,y=3.7,-2.4; z=zz(x,y); g.cyl(x,y,z-.2,z+.9,.05,tr_,8); g.cyl(x,y,z+.9,z+1.28,.12,'#e08a4a',14); g.cyl(x,y,z+1.28,z+1.31,.14,'#b8623c',14)
    g.box(-2.95,-1.15,Y0_-.62,Y0_-.24,.40,.47,'#b27a52'); [g.box(a,a+.08,Y0_-.6,Y0_-.28,-.1,.40,'#8a5a4a') for a in (-2.85,-1.33)]
    x,y=-1.05,-5.6; z=zz(x,y); g.box(x-.04,x+.04,y-.04,y+.04,z-.2,z+1.15,'#8a5a4a'); g.poly([(x-.5,y-.07,z+.80),(x+.42,y-.07,z+.80),(x+.60,y-.07,z+.96),(x+.42,y-.07,z+1.12),(x-.5,y-.07,z+1.12)]+[(x-.5,y-.03,z+.80),(x+.42,y-.03,z+.80),(x+.60,y-.03,z+.96),(x+.42,y-.03,z+1.12),(x-.5,y-.03,z+1.12)],[(0,1,2,3,4),(9,8,7,6,5)]+[(i,5+i,5+(i+1)%5,(i+1)%5) for i in range(5)],'#c08a5a')
    for k in range(3): g.box(x-.4+k*.24,x-.4+k*.24+.18,y-.085,y-.07,z+.93,z+.98,'#fff0d8')
    # ---- clock over the door (hands are drawn with the actors)
    g,g0=G(),g
    ring=lambda R,y,n=32:[(R*math.cos(6.2832*k/n),y,2.68+R*math.sin(6.2832*k/n)) for k in range(n)]; n=32
    for R,ya,yb,c,gl in ((.27,Y0_-.62,Y0_-.0,'#c8574f',0),(.225,Y0_-.635,Y0_-.6,'#fffaf0',.55)): g.poly(ring(R,ya)+ring(R,yb),[tuple(range(n-1,-1,-1))[::-1],tuple(range(n,2*n))[::-1]]+[(k,n+k,n+(k+1)%n,(k+1)%n) for k in range(n)],c,gl)
    for k in range(12): a=6.2832*k/12; c,s_=math.cos(a),math.sin(a); l=.035 if k%3 else .055; q=.012 if k%3 else .018; g.poly([(c*(.205-l)-s_*q,Y0_-.638,2.68+s_*(.205-l)+c*q),(c*.205-s_*q,Y0_-.638,2.68+s_*.205+c*q),(c*.205+s_*q,Y0_-.638,2.68+s_*.205-c*q),(c*(.205-l)+s_*q,Y0_-.638,2.68+s_*(.205-l)-c*q)],[(0,1,2,3),(3,2,1,0)],'#3b3158',.8)
    ck=g; g=g0
    # ---- rocks, stones along the trail, grass
    if near:
        for i in range(120):
            y=r.uniform(-60,5); s=r.choice((-1,1)); tx=trail(y)[0]; x=tx+s*r.uniform(1.25,3.2 if y<-7 else 7.); 
            if y>-3 and abs(x)<2.3: continue
            if abs(x)<3.4 and y>1.8: continue
            if y>-5 and -4<x<-1.6 and False: continue
            rock_at(g,x,y,zz(x,y)-.05,r.uniform(.10,.42)*(1.3 if y<-9 else 1),i,r.choice(['#a39c92','#b5ada2','#8a837b']))
        for i in range(40): y=-6.4-i*1.35; tx=trail(y)[0]; x=tx+r.uniform(-.2,.2); z=zz(x,y); w,d=r.uniform(.42,.58),r.uniform(.24,.32); g.poly([(x+w*math.cos(a)*(1+.1*math.sin(3*a+i)),y+d*math.sin(a),z+d*math.sin(a)*SL+h) for h in (-.10,.035) for a in [6.2832*k/9 for k in range(9)]],[tuple(range(9,18))]+[(k,(k+1)%9,9+(k+1)%9,9+k) for k in range(9)],r.choice(['#c9c0bd','#b5acae','#d6cdc6']))
        if crater:
            for i in range(170): a=r.uniform(0,6.28); q=1.15+abs(r.gauss(0,.65)); x,y=q*math.cos(a),q*math.sin(a); s_=r.uniform(.03,.13)*(1.2 if q<1.8 else .7); (rock_at(g,x,y,zz(x,y)+s_*.2,s_,i+300,r.choice(['#4a3a40','#5c4848','#3a2d36','#6e5a55'])) if y<2.2 else 0)
        for i in range(260): x,y=r.uniform(-7,7),r.uniform(-9,4); s_=r.uniform(.015,.05); (rock_at(g,x,y,zz(x,y),s_,i+700,r.choice(['#b5aaa6','#8f8790','#cbbfae'])) if y<2.2 else 0)
        gg=G()
        for i in range(19000):
            y=r.uniform(-34,6); x=r.uniform(-7,7); 
            if y<-7: x=trail(y)[0]+r.choice((-1,1))*r.uniform(.7,2.2)
            if abs(x)<.9 or (y>2.2 and abs(x)<3.4) or (crater and math.hypot(x,y)<2.6): continue
            tuft(gg,x,y,zz(x,y),r.uniform(.06,.15) if i%9 else r.uniform(.14,.28),r)
            if r.random()<.03: z=zz(x,y); gg.cyl(x,y,z,z+.2,.008,'#5f9c5c',5); gg.cyl(x,y,z+.18,z+.21,.045,r.choice(['#ffffff','#ffd24a','#c58bff']),7,.03)
        gg.make('Grass',mat,ink,0)
    g.make('Station',mat,ink,.0)
    if hold:
        hm,nt=newmat('Hold'); o_=nt.nodes.new('ShaderNodeOutputMaterial'); h=nt.nodes.new('ShaderNodeHoldout'); nt.links.new(h.outputs[0],o_.inputs[0])
        for o in set(bpy.data.objects)-new0:
            if o.type!='MESH': continue
            HELD.append(o)
            for m in list(o.modifiers): o.modifiers.remove(m)
            for i in range(len(o.data.materials)): o.data.materials[i]=hm
    ck.make('Clock',mat,ink,.0); return RODS
def door():
    """door leaf; hinge at x=-.52, opens inward"""
    g=G(); c='#3f7fb8'; g.box(0,1.04,-.03,.03,.17,2.2,c)
    for a,b,z0,z1 in ((.12,.46,.32,1.05),(.58,.92,.32,1.05),(.12,.46,1.2,2.05),(.58,.92,1.2,2.05)): g.box(a,b,-.045,-.03,z0,z1,'#5a9ad0')
    g.cyl(.95,-.065,1.05,1.12,.032,'#ffd27a',10); g.box(.935,.965,-.06,-.02,1.05,1.12,'#d8953a'); g.box(.30,.74,-.052,-.045,1.42,1.62,'#fff0d8'); g.box(.35,.69,-.055,-.052,1.54,1.565,'#3b3158'); g.box(.35,.60,-.055,-.052,1.475,1.50,'#3b3158')
    o=g.make('Door',dmat('DDoor',False),dink(),.0); o.location=(-.52,3.03,0); return o
def clock_hands():
    out=[]; m=T.flat('CkInk','#2b2348'); 
    for l,w in ((.115,.017),(.175,.011)): me=bpy.data.meshes.new('Hand'); me.from_pydata([(-w,0,-.03),(w,0,-.03),(w*.6,0,l),(-w*.6,0,l)],[],[(0,1,2,3)]); me.materials.append(m); o=link(bpy.data.objects.new('Hand',me)); o.location=(0,2.355-.0,2.68); out.append(o)
    out[1].location.y-=.003; return out
def set_clock(h,hr,mn): h[0].rotation_euler=(0,2*math.pi*((hr%12)+mn/60)/12,0); h[1].rotation_euler=(0,2*math.pi*mn/60,0)
def cups():
    root=link(bpy.data.objects.new('Anem',None)); g=G(); g.cyl(0,0,-.1,.1,.05,'#c8574f',10)
    for k in range(3): a=6.2832*k/3; c,s=math.cos(a),math.sin(a); g.poly([(-s*.015,c*.015,0),(c*.6-s*.015,s*.6+c*.015,0),(c*.6+s*.015,s*.6-c*.015,0),(s*.015,-c*.015,0)],[(0,1,2,3),(3,2,1,0)],'#f7efe0'); g.cyl(c*.62,s*.62,-.11,.11,.12,'#e2574c',12,.10)
    o=g.make('Cups',dmat('DCup',False),dink(),.0); o.parent=root; root.location=(3.0,8.4,float(ground(3.0,8.4))+7.7); return root
