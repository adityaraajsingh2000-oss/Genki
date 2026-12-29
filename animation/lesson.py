# Eight years on the mountain (chapter 4, the rest).  python lesson.py <shot> ...   |  python lesson.py photo
from hut import *; from cast3 import *; from face import *
SH=sys.argv[1]; EDGE=dict(LA=(173.96,175.62),LB=(175.62,181.95),LC=(181.95,184.15),LD=(184.15,187.20),LE=(187.20,191.33),LF=(191.33,194.70),LG=(194.70,196.80),LH=(196.80,207.65),LI=(207.65,211.10),LJ=(211.10,220.00),LK=(220.00,225.20),LL=(225.20,228.65),LM=(228.65,232.20),LN=(232.20,238.90),LO=(238.90,243.30),LP=(243.30,251.0),LQ=(251.0,256.25))
if SH=='photo':
    start((-.4,-.7,.55),sun=3.6,sky=.8); R_=sc.render; m,d,vn=mum(),dad(),vane(); pl=bpy.data.images.load('/root/w/proj/demo/ch1/q_H.png'); mm,nt=newmat('Back'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=pl; emit(nt,t.outputs[0]); me=bpy.data.meshes.new('Back'); me.from_pydata([(-4.4,3,-1.1),(4.2,3,-1.1),(4.2,3,3.74),(-4.4,3,3.74)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(mm); link(bpy.data.objects.new('Back',me)).visible_shadow=False
    pset(m,P(head=(2,0,-8),uaL=D(.05,.25,-1),uaR=D(.25,-.4,-1),faR=D(.7,.5,-.2)),(-.62,0,0),8); pset(d,P(head=(2,0,6),uaR=D(.05,-.4,-1),uaL=D(.05,.25,-1)),(.02,.05,0),0); pset(vn,P(uaL=D(-.1,.2,-1),faL=D(-.2,-.3,-1),uaR=D(-.1,-.2,-1),faR=D(-.2,.3,-1)),(.72,0,0),-6); mood(m,'happy'); mood(d,'happy'); mood(vn,'smile')
    c_=V((0,-4.4,1.30)); cam.location=c_; cam.rotation_euler=look(c_,(0,0,1.16)).to_euler(); cd.lens=52; cd.dof.use_dof=False; finish([m,d,vn]); R_.resolution_x,R_.resolution_y=1200,900; R_.resolution_percentage=100; sc.eevee.taa_render_samples=10; R_.image_settings.color_mode='RGB'; R_.filepath=O+'ren_photo0.png'; bpy.ops.render.render(write_still=True)
    import cv2; im=cv2.imread(O+'ren_photo0.png'); q=im.astype(np.float32); gr=q.mean(2,keepdims=True); q=q*.78+gr*.12+np.array([14,24,34]); h,w=q.shape[:2]; bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wv; p=wv(sc,cam,rpt(vn,'head',.55)); X,Y=int(p.x*w),int((1-p.y)*h); r=np.random.default_rng(3); im=np.clip(q,0,255).astype(np.uint8); print('face',X,Y)
    for i in range(46): a=r.uniform(-.9,.9)+(1.57 if i%3==0 else .5); L_=r.uniform(50,92); ox,oy=r.uniform(-34,34),r.uniform(-52,52); cv2.line(im,(int(X+ox-L_*math.cos(a)),int(Y+oy-L_*math.sin(a))),(int(X+ox+L_*math.cos(a)),int(Y+oy+L_*math.sin(a))),(225+int(r.integers(0,25)),)*3 if i%5 else (196,206,214),int(r.integers(4,9)),cv2.LINE_AA)
    cv2.imwrite(O+'ren_photo.png',im); print('OK photo'); sys.exit()
a_,b_=EDGE[SH]; T0=round(a_*24)/24; N=round(b_*24)-round(a_*24)
NIGHT=SH in('LF','LJ','LK','LM'); SNOW=SH in('LE','LF','LL','LM'); BUS=SH=='LA'
if NIGHT: start((.45,.62,.50),sun=1.1,sky=.30,scol='#8aa8ff',wcol='#4a5aa8',hcol='#5a5488',gcol='#4a3a50')
elif SNOW: start((.45,.62,.50),sun=2.4,sky=.60,scol='#dfe8ff',wcol='#8fa8dc',hcol='#c8cce0',gcol='#8a7a88')
else: start((.45,.62,.50),sun=4.2,sky=.62,scol='#fff0d0',wcol='#7f98d8',hcol='#d8c0c8',gcol='#8a6a70')
def win(night,snow):                     # the view through the window
    m,nt=newmat('View'); t=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(t.outputs['Object'],s.inputs[0]); r_=nt.nodes.new('ShaderNodeValToRGB'); e=r_.color_ramp.elements; mr=T._maprange(nt,s.outputs[2],.8,2.6,0,1); nt.links.new(mr,r_.inputs[0]); e[0].color=T.lin('#3a4a90' if night else '#dfe8f4'); e[1].color=T.lin('#10163f' if night else '#a8c0de'); emit(nt,r_.outputs[0]); me=bpy.data.meshes.new('View'); me.from_pydata([(-6,5,-1),(8,5,-1),(8,5,6),(-6,5,6)],[],[(0,1,2,3)]); me.materials.append(m); link(bpy.data.objects.new('View',me)).visible_shadow=False
    g=G(); r=random.Random(5); cs=[('#26326e','#2f3f86','#c9d4f4'),('#9fb0cc','#b8c6dc','#ffffff')][0 if night else 1]
    for k,(y,z0,h) in enumerate(((4.6,.6,1.5),(4.2,.4,1.0))):
        x=-5.
        while x<8: w=r.uniform(.8,1.6); q=h*r.uniform(.6,1.1); g.poly([(x-w,y,z0-1),(x,y,z0+q),(x+w,y,z0-1)],[(0,1,2)],cs[k]); g.poly([(x-w*.26,y-.01,z0+q*.62),(x,y-.01,z0+q),(x+w*.26,y-.01,z0+q*.60),(x+.05*w,y-.01,z0+q*.70)],[(0,3,2,1),(0,1,2,3)],cs[2]); x+=w*.8
    if night: [disc(g,r.uniform(-2,4.5),4.8,r.uniform(1.7,3.6),r.uniform(.006,.014),'#ffffff',6) for _ in range(90)]
    g.make('Far',nmat_(night),dink(),0)
def nmat_(night):
    m,nt=newmat('FarM'); a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; emit(nt,a.outputs[0]); return m
if NIGHT or SNOW: win(NIGHT,SNOW)
else: day_sky(); far_ranges(dmat('DFar',False))
FL=[]
if SNOW:
    fm_=T.flat('SnowM','#ffffff' if not NIGHT else '#c8d4ff'); r=random.Random(9)
    for i in range(70): me=bpy.data.meshes.new('Fl'); b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=1,radius=r.uniform(.008,.018)); b.to_mesh(me); me.materials.append(fm_); o=link(bpy.data.objects.new('Fl',me)); o.visible_shadow=False; FL.append((o,r.uniform(-.2,2.4),r.uniform(1.95,3.2),r.uniform(0,2),r.uniform(.25,.5),r.uniform(0,6)))
def snow(t): [setattr(o,'location',(x+.08*math.sin(t*1.3+p),y,.6+((z-t*v)%1.9))) for o,x,y,z,v,p in FL]
HAND=lambda v,s='R',a=.9: rpt(v,'hand.'+s,a)
BO=boots(0); he=volt19(False,False); b1,be1,bl1=bulb1(); CR,CV=V((.30,-.10,.765)),V((-.30,-.10,.765)); SIT=dict(thL=D(1,.14,-.10),shL=D(.02,.0,-1),thR=D(1,-.14,-.10),shR=D(.02,.0,-1)); HOLD=dict(uaL=D(.42,.22,-1),faL=D(1,-.42,.02),uaR=D(.42,-.22,-1),faR=D(1,.42,.02),fiL=.35,fiR=.35); VP=(-.98,0,.60-.93); SPT=P(P(),**SQ,uaL=D(.05,.25,-1),faL=D(.25,.05,-1),uaR=D(.05,-.25,-1),faR=D(.25,-.05,-1),fiL=.4,fiR=.4)
GIVE=dict(uaR=D(.80,-.12,-.42),faR=D(1,.06,.10),fiR=.6); LIFT=dict(uaR=D(.62,-.30,-.45),faR=D(.72,.30,.72),fiR=.55); CUPH=dict(uaL=D(.45,.16,-1),faL=D(1,-.30,.42),uaR=D(.45,-.16,-1),faR=D(1,.30,.42),fiL=.35,fiR=.35)
if BUS:                                  # the back seat of a country bus
    g=G(); r=random.Random(2); [g.box(-1.6+.8*k,-1.6+.8*k+.10,.60,.72,1.0,2.2,'#f1ede0') for k in range(5)]; g.box(-1.6,1.7,.60,.72,0,1.02,'#5fae9f'); g.box(-1.6,1.7,.58,.62,.98,1.04,'#f7efe0'); g.box(-1.6,1.7,.60,.72,2.05,2.5,'#f1ede0'); g.cyl(0,.50,0,.01,.01,'#ffffff',4); g.box(-1.5,1.6,.52,.55,2.02,2.05,'#c8d4d8')
    for x in (-.62,.55): g.box(x-.52,x+.52,.10,.52,.40,.50,'#e2574c'); g.box(x-.52,x+.52,.44,.56,.50,1.12,'#e2574c'); [g.box(x-.50+.17*k,x-.49+.17*k,.43,.445,.52,1.10,'#a83a3a') for k in range(1,6)]; g.box(x-.53,x+.53,.42,.58,1.12,1.16,'#c8d4d8')
    g.box(-2,2,-1.5,.72,-.1,0,'#4a5a60'); g.make('Bus',dmat('DSet'),dink(),0); g=G()
    for k in range(60): x=r.uniform(-9,9); q=r.uniform(.5,1.4); y=r.uniform(4,8); g.cyl(x,y,-1,.9+q*.3,.05,'#7a5a4a',6); ball(g,x,y,1.3+q*.3,q*.5,r.choice(('#6aa552','#5a9548','#7ab55e')),10)
    g.box(-14,14,3,9,-1,.55,'#8ac46a'); hill=g.make('Hills',dmat('DHill',False),dink(),0)
    lampm,lampe=glowmat('BusLamp','#fff0c0',2.); lo=bpy.data.objects.new('BL',bpy.data.meshes.new('BL')); lo.data.from_pydata([(-.5,.45,2.28),(.7,.45,2.28),(.7,.52,2.20),(-.5,.52,2.20)],[],[(0,1,2,3),(3,2,1,0)]); lo.data.materials.append(lampm); link(lo); LMP=plamp('BusL',(0,-.3,2.1),20,'#fff0c0',.3); plamp('Fill',(.3,-2.2,1.9),26,'#dfe8ff',.7); tape=tn('TapeM','#ffc93a','#ffc93a'); TP=[]
    import cast3; cast3.glove(he,'LR',tape)
    b1.location=(0,0,-60); SK=None
else:
    g=G(); hut(g,SH not in('LM','LO')); chair(g,1.02,0,1); chair(g,-1.02,0,-1)
    g.make('Hut',dmat('DSet'),dink(),0); g=G(); g.box(-3.02,3.02,-3.6,1.86,2.72,2.80,'#8a5a4a'); g.make('Roof',dmat('DSet'),dink(),0); g=G(); table(g); TAB=g.make('Table',dmat('DTab'),dink(),0)
    dr=obj(lambda g:(g.box(0,.98,-.03,.03,.02,2.0,'#4a90c8'),[g.box(a,a+.36,-.045,.045,z,z+h,'#6fb0e0') for a in (.09,.53) for z,h in ((.15,.75),(1.05,.80))],[ball(g,.90,s*.06,1.0,.03,'#ffd27a',10) for s in (-1,1)]),'Door',(-2.10,1.74,0))
    e_=.35 if NIGHT else 1.; plamp('Fill',(-.4,-2.9,2.0),46*(.36 if NIGHT else 1),'#ffdcb0' if not NIGHT else '#8a9cff',.8); plamp('Stove',(2.4,.55,.55),16*(1.6 if NIGHT else 1),'#ff9a4a',.2); plamp('Win',(1.05,1.2,1.7),20*(.5 if NIGHT else 1),'#cfe6ff' if not NIGHT else '#8aa8ff',.5); BU=Bulbs(ceiling(),2.72)
rn=None
if SH in('LB','LC','LD','LJ','LK','LL','LP','LQ'): rn=ren(); [setattr(w,'co',V((w.co.x*1.07,w.co.y*1.10,w.co.z+.010*(w.co.z>1.40)))) for n_ in ('R_Shawl','R_Fringe') for q in named(rn,n_) for w in q.data.vertices]
if rn and SH not in('LP','LQ'): [setattr(w,'co',V((w.co.x,w.co.y,max(w.co.z,.84)))) for q in named(rn,'R_Skirt') for w in q.data.vertices]; [setattr(q,'hide_render',True) for q in named(rn,'R_Hem')]
RP=(.98,0,.60-.93*(rn.kk if rn else 1))
c1=c2=None
if SH in('LJ','LK','LL'): c1,c2=cup('Cup1','#4a90a8'),cup('Cup2','#ffc93a'); c1.location=CR; c2.location=CV
def paper(name,w=.30,h=.21,c='#fffdf2'):
    o=obj(lambda g:(g.box(-w/2-.004,w/2+.004,-h/2-.004,h/2+.004,0,.0006,'#a88a6a'),g.box(-w/2,w/2,-h/2,h/2,0,.0012,c),[g.box(-w*.44,w*.44,y,y+.0008,.0012,.0014,'#a8cfe8') for y in np.arange(-h*.40,h*.36,.022)]),name); return o
def letter(o,items):
    """crayon writing: (text, x, y, size, colour)"""
    for i,(s,x,y,z,c) in enumerate(items): q=text('Cr%d'%i,s,z,T.flat('Cr'+c,c),(x,y,.0022),(0,0,random.Random(i*7+len(s)).uniform(-.05,.05)),FNT); q.parent=o
import glob as _gl
FNT=None
CRATE=None
if SH=='LD': CRATE=obj(lambda g:([(g.box(-.30,.30,s*.22-.012,s*.22+.012,z,z+.075,'#d9a066'),g.box(s*.30-.012,s*.30+.012,-.22,.22,z,z+.075,'#c98f55')) for z in (.0,.09,.18) for s in (-1,1)],g.box(-.30,.30,-.22,.22,0,.015,'#c98f55'),[g.box(a-.02,a+.02,b-.02,b+.02,0,.26,'#8a5a3a') for a in (-.28,.28) for b in (-.20,.20)],[(g.cyl(x,y,.235,.27,.018,'#c9a46a',10),g.cyl(x,y,.16,.235,.040,'#dfe6f2',12,.020),ball(g,x,y,.16,.045,'#dfe6f2',12)) for x in np.arange(-.235,.24,.094) for y in (-.15,-.05,.05,.15)]),'Crate')
SHD=[]; 
if SH in('LC','LL'):
    r=random.Random(4); mt=T.flat('ShM','#e8f0ff' if SH=='LC' else '#4a90a8')
    for i in range(34): s=r.uniform(.006,.020); me=bpy.data.meshes.new('Sh'); me.from_pydata([(-s,0,-s*.6),(s,0,-s*.3),(.1*s,.2*s,s)],[],[(0,1,2),(2,1,0)]); me.materials.append(mt); o=link(bpy.data.objects.new('Sh',me)); a=r.uniform(0,6.283); v=r.uniform(.6,2.2); SHD.append((o,V((v*math.cos(a),v*math.sin(a)*.8,r.uniform(.3,2.6))) if SH=='LC' else V((.55*v*math.cos(a),.55*v*math.sin(a),r.uniform(.4,1.3))),r.uniform(4,14)))
def shards(t,p,z0): 
    for o,v,w in SHD: o.hide_render=t<0; q=V(p)+v*max(0,t)+V((0,0,-4.9*max(0,t)**2)); q.z=max(z0,q.z); o.location=q; tt=min(max(t,0),.7); o.rotation_euler=(w*tt,w*.7*tt,0)
pufm,pn=newmat('Puff'),None
PH=None
def framed(loc=None):                    # Ren's photo, a loose framed print (front = -Y)
    g=G(); w,h=.44,.33; g.box(-w/2-.045,w/2+.045,0,.03,-h/2-.045,h/2+.045,'#8a5a4a'); g.box(-w/2-.018,w/2+.018,-.006,.0,-h/2-.018,h/2+.018,'#fff8ea'); g.box(-w/2-.03,w/2+.03,.03,.034,-h/2-.03,h/2+.03,'#c9a07a'); g.box(-.05,.05,.034,.038,.12,.135,'#6a5a7a'); o=g.make('PFrame',dmat('DSet'),dink(),0); m,nt=newmat('PPrint'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load('/root/w/proj/demo/ch2/ren_photo.png'); p=nt.nodes.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value=.4; nt.links.new(t.outputs[0],p.inputs['Base Color']); q=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(p.outputs[0],q.inputs[0]); me=bpy.data.meshes.new('PP'); me.from_pydata([(-w/2,-.008,-h/2),(w/2,-.008,-h/2),(w/2,-.008,h/2),(-w/2,-.008,h/2)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(m); k=link(bpy.data.objects.new('PP',me)); k.parent=o; return o
if SH in('LM','LN'): PH=framed()
if SH=='LH':
    PG=[paper('Pg%d'%i) for i in range(3)]
    letter(PG[0],[('I AM 8!',-.02,.070,.040,'#e2574c'),('I LOST A TOOTH',-.0,-.075,.026,'#4a6aa8')]); letter(PG[1],[('I AM 9',-.055,.070,.036,'#5a9a4a'),('I HATE MATHS',.0,-.075,.027,'#e2574c'),('7 x 8 = NO',.03,.005,.040,'#4a6aa8')]); letter(PG[2],[('I AM 10',-.07,.072,.030,'#8a5a9c'),('DO YOU STILL HAVE THAT COLD?',.0,-.080,.0165,'#2a2438')])
    d=obj(lambda g:(g.poly([(.036*math.cos(a)*(1+.18*math.cos(3*a)),.034*math.sin(a)-.0,.002) for a in [6.283*k/24 for k in range(24)]],[tuple(range(24))],'#fffaf0'),[g.cyl(.036*math.cos(a)*(1+.18*math.cos(3*a)),.034*math.sin(a),.0018,.0026,.0030,'#4a6aa8',6) for a in [6.283*k/90 for k in range(90)]],[ball(g,s*.010,.006,.003,.0032,'#2a2438',8,.3) for s in (-1,1)],[g.cyl(.012*math.cos(a),-.006+.009*math.sin(a),.0018,.0026,.0018,'#e2574c',6) for a in np.linspace(3.4,6.0,20)]),'Tooth',(0,.0,.0005)); d.parent=PG[0]
    def stickman(g,x,h,c,hair): [g.cyl(x+.014*h*math.cos(a),.020+h*.030+.014*h*math.sin(a),.0018,.0026,.0018,c,6) for a in [6.283*k/40 for k in range(40)]]; [g.poly([(x+a[0]*h-.0016,.020+h*a[1],.0024),(x+a[0]*h+.0016,.020+h*a[1],.0024),(x+b[0]*h+.0016,.020+h*b[1],.0024),(x+b[0]*h-.0016,.020+h*b[1],.0024)],[(0,1,2,3),(3,2,1,0)],c) for a,b in (((0,.016),(0,-.020)),((0,-.020),(-.012,-.045)),((0,-.020),(.012,-.045)),((0,.006),(-.018,-.004)),((0,.006),(.018,-.004)))]; [g.poly([(x+(k*.007-.002)*h,.020+h*.042,.0025),(x+(k*.007+.002)*h,.020+h*.042,.0025),(x+k*.009*h,.020+h*.060,.0025)],[(0,1,2),(2,1,0)],hair) for k in (-1,0,1)]
    d=obj(lambda g:(stickman(g,-.085,.85,'#e2574c','#2c3a86'),stickman(g,.085,1.15,'#e27a3a','#2c3a86'),[g.box(x,x+.006,.012,.0135,.0018,.0024,'#b8b0c8') for x in np.arange(-.05,.05,.012)]),'Two',(0,-.0,.0005)); d.parent=PG[2]
BX=None
if SH=='LI':                             # eight years of envelopes that never went anywhere
    BX=obj(lambda g:(g.box(-.24,.24,-.16,.16,0,.010,'#8a5a4a'),[g.box(-.24,.24,s*.16-.008,s*.16+.008,0,.10,'#a8705a') for s in (-1,1)],[g.box(s*.24-.008,s*.24+.008,-.16,.16,0,.10,'#a8705a') for s in (-1,1)],ball(g,0,-.185,.05,.018,'#ffd27a',12)),'Box',(0,-.15,.767)); r=random.Random(5)
    def env(g,c='#fff8ea',st='#e2574c'): g.box(-.085,.085,-.055,.055,0,.004,c); g.poly([(-.085,.055,.0046),(.085,.055,.0046),(0,-.006,.0050)],[(0,2,1),(0,1,2)],'#efe0c4'); g.box(.052,.075,.024,.046,.0046,.0056,st)
    EN=[obj(lambda g:env(g,r.choice(('#fff8ea','#f7ecd4','#ffffff')),r.choice(('#e2574c','#4a90c8','#5fae9f'))),'En%d'%i,(-.13+.26*(i%2)+r.uniform(-.02,.02),-.15+r.uniform(-.05,.05),.779+.0052*(i//2))) for i in range(13)]; [setattr(o,'rotation_euler',(0,0,r.uniform(-.25,.25))) for o in EN]; NEW=obj(lambda g:env(g),'New'); tx=text('ToSis','to my sister',.017,T.flat('InkB','#2a3a8a'),(-.02,-.026,.0056),(0,0,0)); tx.parent=NEW
BAG=None
if SH in('LP','LQ'): BAG=obj(lambda g:(g.box(-.19,.19,-.10,.10,0,.42,'#5f7a4a'),g.box(-.20,.20,-.11,.11,.40,.44,'#4a6038'),g.box(-.14,.14,-.15,-.10,.05,.24,'#6f8a58'),g.box(-.15,.15,-.155,-.10,.22,.26,'#4a6038'),[g.box(x-.02,x+.02,-.16,-.10,.02,.42,'#c98a3a') for x in (-.09,.09)],g.cyl(-.0,.0,.44,.47,.02,'#c98a3a',8),ring(g,0,0,.47,.05,.012,'#c98a3a','y',16,6)),'Bag')
sm_,_=glowmat('Spark','#7fdcff',2.6); SK=[Wire('Sp%d'%i,9,.0019,sm_,5) for i in range(5)]
def sparks(p,t,on,R_=.10):
    rr=np.random.default_rng(int(t*24)//2)
    for w in SK:
        w.o.hide_render=on<=0 or rr.random()>on
        if not w.o.hide_render:
            a=V(rr.normal(size=3)).normalized()*R_*rr.uniform(.4,.8); c=V(rr.normal(size=3)).normalized()*R_; w.set(p+a,p+c,.0,V(rr.normal(size=3))*.03); q=[0.]*(len(w.me.vertices)*3); w.me.vertices.foreach_get('co',q); j=rr.normal(size=(w.n,3))*.012; q=np.array(q).reshape(w.n,w.m,3)+j[:,None,:]; w.me.vertices.foreach_set('co',q.ravel()); w.me.update()
FLS=plamp('Fls',(0,0,1),0,'#ffe6b0',.1,shadow=False)
def glow(k): be1.default_value=2.6*k; bl1.energy=7*k
def held(v,s='R',up=.075): b1.location=HAND(v,s,1.05)+V((0,0,up)); b1.rotation_euler=(0,0,0)
def frame(f):
    t=f/FPS; k=ez(f/N); lin=f/N; br=.7*math.sin(t*2.4); T_=T0+t; bl=lambda ts:1. if any(a<=t<a+.11 for a in ts) else 0.; snow(t+20); sparks(V((0,0,-9)),t,0); FLS.energy=0; glow(0)
    hp=P(head=(6,0,0),spine=(6+br,0,0),chest=(3,0,0),spL=-3,spR=-3,**HOLD,**SIT); rp=P(head=(6,0,0),neck=(3,0,0),spine=(4+br,0,0),**HOLD,**SIT)
    if not BUS: dr.rotation_euler=(0,0,0)
    if BUS:                              # both hands wrapped in yellow tape; the lights go, the engine sighs
        dead=t>.95; q=.35*math.sin(t*23)*(0 if t>1.35 else 1); hill.location=(-(min(t,1.0)*6.+(1-math.exp(-3*max(0,t-1.)))*2.),0,0); rset(he,P(hp,head=(22-10*ez((t-1.05)/.2),0,0),spine=(12+q,0,0),**CUPH),(.0,.14,.50-.93+.075+.004*q),6,ground=False); wearsit(BO,he,6); mood(he,'sad' if t<1.05 else 'guilty',blink=bl((.55,1.45))); lampe.inputs[1].default_value=2. if not dead else 0. if int(t*24)%5 else .8; LMP.energy=20 if not dead else 0
        for s,o in (): h=HAND(he,s,.55); u=(HAND(he,s,1.)-HAND(he,s,0.)).normalized(); o.location=h; o.rotation_mode='QUATERNION'; o.rotation_quaternion=u.to_track_quat('Z','Y')
        sparks(HAND(he),t,.5 if .75<t<1.2 else 0); c_=V((lp(.10,.04,k),-1.55,1.22+.004*q)); return c_,look(c_,(0,.1,1.10)),lp(33,35,k),1.65,2.8
    if SH=='LB':                         # she brings the bulb across the table, sets it in his palm: light it
        a=ez((t-1.6)/.6); b=ez((t-4.55)/.35); c=ez((t-3.3)/.5); q=mixp(rp,P(rp,**GIVE),a*(1-b)); rset(rn,q,RP,-72,ground=False); hq=mixp(hp,P(hp,uaR=D(.70,-.10,-.52),faR=D(1,.12,.05),fiR=.25),c); hq['head']=(12*c+4,0,0); rset(he,hq,VP,72,ground=False); wear(BO,he,72); g0=V((.42,.12,.92)); h=HAND(rn,'R',1.05)+V((0,0,.07)); p=g0.lerp(h,ez((t-1.2)/.3)) if t>1.2 else g0; hv=HAND(he,'R',1.05)+V((0,0,.075)); b1.location=p.lerp(hv,ez((t-4.3)/.35)); talk(rn,'R',T_); mood(rn,'calm' if t<4.8 else 'soft',blink=bl((.9,3.1,6.0))); mood(he,'calm' if t<1.7 else 'puzzled',blink=bl((2.2,5.0))); c_=V((lp(.0,.05,k),lp(-2.9,-2.35,k),lp(1.38,1.32,k))); return c_,look(c_,(0,0,lp(1.12,1.10,k))),lp(31,33,k),2.7,3.6
    if SH=='LC':
        TX=1.05; u=t-TX; hq=P(hp,uaR=D(.70,-.10,-.52),faR=D(1,.12,.18),fiR=.35,uaL=D(.55,.10,-.7),faL=D(1,-.30,.35),fiL=.5); r_=ez(u/.10); hq=mixp(hq,P(hq,spine=(-8,0,0),head=(-10,0,0),uaL=D(.2,.7,-.2),faL=D(.4,.3,.9),uaR=D(.3,-.6,-.4),faR=D(.7,-.1,.75)),r_*(1-.55*ez((u-.45)/.4))); hq['head']=(lp(16,-10,r_),0,0) if u<.5 else (2,0,-10*ez((u-.6)/.3)); rset(he,hq,VP,58,ground=False); wear(BO,he,58); mood(he,'focus' if u<0 else 'shock' if u<.62 else 'flat',blink=1. if 0<u<.13 or .55<u<.63 else 0.); rset(rn,rp,RP,-72,ground=False); mood(rn,'calm'); held(he); p=b1.location.copy(); glow(3.2*max(0,(t-.35)/.7)**2 if u<0 else 0); b1.scale=(1.15,)*3
        if u>=0: shards(u,PX_[0],.775); b1.location.z-=60; FLS.energy=60*max(0,1-u/.14)
        else: PX_[0]=p; shards(-1,p,.775)
        bpy.data.objects['Fls'].location=PX_[0]; s_=.02*math.sin(u*60)*math.exp(-9*max(0,u)) if u>0 else 0; c_=V((.22,lp(-1.95,-1.8,k),1.30+s_)); return c_,look(c_,(-.66,0,1.26+s_)),lp(33,34,k),2.05,2.8
    if SH=='LD':                         # thump: the crate of three hundred
        a=ez((t-.25)/.30); z=lp(1.18,.767,min(1,((t-.25)/.30))**2 if t>.25 else 0); q=P(rp,uaL=D(.72,.25,-.62+.45*(1-a)),faL=D(1,-.10,-.02),uaR=D(.72,-.25,-.62+.45*(1-a)),faR=D(1,.10,-.02),head=(4,0,-18*ez((t-1.6)/.4)),spine=(10*a+2,0,0)); q=mixp(q,P(rp,head=(0,0,-14)),ez((t-1.5)/.4)); jl=damp(t-.55,40,9); CRATE.location=V((.22,-.02,z+.006*abs(jl))); CRATE.rotation_euler=(0,0,.18); rset(rn,q,RP,-60,ground=False); talk(rn,'R',T_); mood(rn,'calm' if t<2.0 else 'soft',blink=bl((1.2,))); rset(he,P(hp,head=(14 if t<1.9 else 4,0,0)),VP,78,ground=False); wear(BO,he,78); mood(he,'shock' if .55<t<1.3 else 'worried'); b1.location=(0,0,-60); c_=V((lp(-1.30,-1.18,k),lp(-1.75,-1.62,k),lp(1.55,1.50,k)+.004*jl)); return c_,look(c_,(lp(.40,.48,k),0,lp(1.12,1.16,k))),lp(33,35,k),2.2,3.2
    if SH=='LE':                         # first winter: a bulb that glows, wavers, and does not explode
        w=ez((t-.7)/1.2); fl=1 if t>2.9 else 1+.35*math.sin(t*19)*(1-ez((t-1.6)/1.2)); rset(he,P(hp,**CUPH,head=(16-6*ez((t-3.0)/.3),0,0)),VP,56,ground=False); wear(BO,he,56); m_=(HAND(he,'L',.9)+HAND(he,'R',.9))/2; b1.location=m_+V((0,0,.10)); b1.scale=(1.15,)*3; glow(.75*w*fl); mood(he,'focus' if t<2.75 else 'happy',blink=bl((1.9,3.4))); c_=V((lp(.40,.22,k),lp(-2.2,-1.75,k),lp(1.34,1.30,k))); return c_,look(c_,(lp(-.05,-.22,k),.05,1.26)),lp(27,29,k),2.0,3.4
    if SH=='LF':                         # third winter, middle of the night, one steady light
        rset(he,P(hp,**CUPH,head=(12,0,0)),VP,52,ground=False); wear(BO,he,52); m_=(HAND(he,'L',.9)+HAND(he,'R',.9))/2; b1.location=m_+V((0,0,.10)); b1.scale=(1.15,)*3; glow(1.15); mood(he,'soft',blink=1. if t>2.5 or .8<t<.91 else 0.); c_=V((lp(.05,.55,k),lp(-1.55,-2.35,k),lp(1.24,1.42,k))); return c_,look(c_,(lp(-.80,-.35,k),.1,lp(1.22,1.22,k))),lp(35,29,k),lp(1.75,2.6,k),2.8
    if SH=='LG':                         # except one day a year: the bulb runs away with him
        rset(he,P(hp,**CUPH,head=(16,0,-8)),VP,56,ground=False); wear(BO,he,56); m_=(HAND(he,'L',.9)+HAND(he,'R',.9))/2; b1.location=m_+V((0,0,.10)); b1.scale=(1.15,)*3; g_=1+3.*ez((t-.35)/1.2)*(.8+.2*math.sin(t*24)); glow(.8*g_); BU.lit([max(0,(g_-1.6)*.5)]*6,4,8); mood(he,'soft' if t<.5 else 'worried' if t<1.3 else 'sad'); L_=LT; L_.location=(-.18,-.22,.768); L_.rotation_euler=(0,0,-.25); c_=V((lp(.32,.26,k),-1.85,lp(1.46,1.42,k))); return c_,look(c_,(-.62,-.02,1.16)),35,1.95,3.2
    if SH=='LH':                         # her letters, one after another on the table
        ST=(.0,2.62,5.05,7.62); st_=[(-.0,.0,.03),(.03,-.02,-.05),(-.01,.01,.02)]; he.set(P(),(0,0,-60),0); [setattr(o,'location',(0,0,-60)) for o in BO]; i=sum(t>=q for q in ST[1:3]) 
        for j,o in enumerate(PG): s0=(1.1,2.55,5.0)[j]-(.9 if j==0 else 0); a=ez((t-s0)/.38); x,y,rz=st_[j]; o.location=(x+(1-a)*(.75 if j%2 else -.75),-.18+y+(1-a)*.10,.7675+.009*j); o.rotation_euler=(0,0,rz+(1-a)*(.9 if j%2 else -.9))
        b1.location=(.27,.02,.80); b1.rotation_euler=(1.35,.0,.6); b1.scale=(1.1,)*3; warm=.55+.16*i+.8*ez((t-8.0)/1.6)*(.85+.15*math.sin(t*21)); glow(warm*.55); z=1.30-.05*k if t<7.6 else lp(1.30-.05*k,1.20,ez((t-7.6)/3)); c_=V((.02,-.34,z)); return c_,look(c_,(.0,-.175,.767),0),lp(34,38,ez((t-7.6)/3)),z-.767,4.
    if SH=='LI':                         # he answers every one, and the drawer keeps them
        a=ez((t-.5)/.9); b=ez((t-2.0)/.5); he.set(P(),(0,0,-60),0); [setattr(o,'location',(0,0,-60)) for o in BO]; NEW.location=V((-.75,-.45,.90)).lerp(V((.01,-.15,.822)),a); NEW.rotation_euler=(.25*(1-a),0,lp(-.9,.06,a)); glow(0); b1.location=(.42,.10,.80); b1.rotation_euler=(1.35,0,.6); glow(.45); c_=V((lp(-.05,.02,k),lp(-.85,-.72,k),lp(1.55,1.42,k))); return c_,look(c_,(.0,-.14,.79)),lp(33,36,k),.92,3.6
    if SH=='LJ':                         # the question he has carried up here every day
        n_=ez((t-3.4)/.5); hq=P(hp,head=(18-14*n_,0,0),uaR=D(.42,-.22,-1),faR=D(1,.42,.02)); hq=mixp(hq,P(hq,uaR=D(.45,-.30,-.8),faR=D(.95,-.05,.25),fiR=.2),ez((t-5.0)/.4)*(1-ez((t-8.0)/.5))); rset(he,hq,VP,60,ground=False); wear(BO,he,60); talk(he,'H',T_); mood(he,'worried' if t<4 else 'sad',blink=bl((1.6,3.3,6.4,8.5))); rset(rn,rp,RP,-78,ground=False); mood(rn,'calm'); glow(0); b1.location=(-.05,.22,.86); glow(.55+.10*math.sin(t*7)*(t>4)); w=ez((t-3.2)/1.2); c_=V((lp(1.02,.62,w)+.0,lp(-1.62,-1.42,w),lp(1.42,1.34,w))); return c_,look(c_,(lp(-.70,-.86,w),0,lp(1.28,1.36,w))),lp(33,38,w),lp(2.3,2.0,w),2.6
    if SH=='LK':                         # she knows.  she looks at the photo; she looks at her tea
        lk=ez((t-.5)/.5)*(1-ez((t-1.9)/.4)); d_=ez((t-3.4)/.4); q=P(rp,head=(10-6*lk+8*d_,0,30*lk),spine=(4+br*1.4,0,0)); q=mixp(q,P(q,**CUPH),1.); rset(rn,q,RP,-66,ground=False); m_=(HAND(rn,'L',.9)+HAND(rn,'R',.9))/2; c1.location=m_+V((0,0,.0)); talk(rn,'R',T_); mood(rn,'worried' if t<2.2 else 'sad' if t<3.4 else 'stern',blink=bl((.45,1.95,3.5,4.6))); rset(he,hp,VP,72,ground=False); wear(BO,he,72); mood(he,'worried'); b1.location=(-.05,.22,.86); glow(.50); c_=V((lp(-.42,-.30,k),lp(-1.35,-1.22,k),1.26)); return c_,look(c_,(lp(.84,.80,k),0,1.18)),lp(37,41,k),1.8,2.4
    if SH=='LL':                         # next winter, the same question: the cup goes
        TD=1.62; TF=TD+.42; u=t-TD; q=P(rp,**CUPH,head=(6,0,0)); h_=ez(u/.12); q=mixp(q,P(q,uaL=D(.42,.35,-.9),faL=D(1,-.12,.35),uaR=D(.42,-.35,-.9),faR=D(1,.12,.35),fiL=.05,fiR=.05,spine=(-2,0,0),head=(2,0,0)),h_); rset(rn,q,RP,-52,ground=False); m_=(HAND(rn,'L',.9)+HAND(rn,'R',.9))/2+V((-.10,-.20,0)); mood(rn,'calm' if t<1.2 else 'scared' if u<1.1 else 'sad',blink=bl((.7,2.95))); mood(he,'worried'); rset(he,P(hp,head=(2,0,0)),VP,72,ground=False); wear(BO,he,72); b1.location=(0,0,-60)
        if u<0: c1.location=(HAND(rn,'L',.9)+HAND(rn,'R',.9))/2; CP_[0]=c1.location.copy(); shards(-1,(0,0,0),0)
        else:
            e0=CP_[0] or V((.55,-.05,.95)); x=V((e0.x-.05,e0.y-.62*min(1,u/.42),e0.z+.25*u-4.9*u*u)); c1.location=x if u<.42 else (0,0,-60); c1.rotation_euler=(3.*u,1.2*u,0); shards(u-.42,(e0.x-.05,e0.y-.62,.03),.012)
        dn=ez((u+.02)/.40); c_=V((.05,-2.35,lp(1.22,1.02,dn))); return c_,look(c_,(lp(.72,.66,dn),lp(0,-.3,dn),lp(1.14,.72,dn))),lp(37,31,dn),2.3,3.4
    if SH=='LM':                         # night; one bulb; he lifts the frame off its nail and turns it to the light
        he.kk=1.; a=ez((t-.9)/.6); b=ez((t-1.9)/.7); st=.85*ez(t/1.0); q=P(SPT,head=(-2,0,0),uaR=D(.65,-.30,.10),faR=D(.80,.20,.55),uaL=D(.40,.20,-.7),faL=D(1,-.15,.55),fiR=.3); q=mixp(P(SPT,uaL=D(.40,.20,-.7),faL=D(1,-.15,.55),head=(0,0,0)),q,a); q=mixp(q,P(q,uaR=D(.45,-.10,-.7),faR=D(1,.25,.32),head=(16,0,-6)),b); he.set(q,(2.22,-.35,0),90-30*b); wear(BO,he,90-30*b); held(he,'L',.085); b1.scale=(1.1,)*3; glow(.95); w0=V((2.93,-.32,1.52)); h=HAND(he,'R',1.)+V((-.02,0,.05)); PH.location=w0.lerp(h,ez((t-1.55)/.25)) if t<1.9 else h; PH.rotation_euler=(0,0,lp(-1.57,-2.35+.0,b)); mood(he,'worried',blink=bl((.7,))); c_=V((lp(1.62,1.80,k),lp(-2.55,-2.30,k),1.44)); return c_,look(c_,(lp(2.40,2.38,k),-.34,1.42)),lp(33,35,k),2.2,2.8
    if SH=='LN':                         # the photo itself; the thumb; the third face
        he.set(P(),(0,0,-60),0); [setattr(o,'location',(0,0,-60)) for o in BO]; PH.location=(0,-1.0,1.3); PH.rotation_euler=(.05*math.sin(t*.7),.02*math.sin(t*.9),.03*math.sin(t*.6)); b1.location=(-.34,-1.35,1.60); b1.location.x+=.02*math.sin(t*1.1); glow(.32+.05*math.sin(t*5)*(t>4.6)); bl1.energy*=.40; e1=ez((t-1.3)/1.1); e2=ez((t-4.25)/.75); tx=lp(lp(0,-.045,e1),.106,e2); tz=lp(lp(1.30,1.375,e1),1.393,e2); zz=lp(lp(.78,.36,e1),.23,e2); c_=V((tx*.9,-1.0-zz,tz)); return c_,look(c_,(tx,-1.,tz)),38,zz,9.
    if SH=='LO':                         # morning: a pale square and a nail; two people being very interested in breakfast
        rset(he,P(SPT,head=(0,0,-22*ez((t-1.9)/.5)),spine=(1+br,0,0)),(2.12,-.62,0),82-40*ez((t-2.1)/.6)); wear(BO,he,82-40*ez((t-2.1)/.6)); mood(he,'worried' if t<1.9 else 'sad',blink=bl((1.0,2.2,3.6))); b1.location=(0,0,-60); c_=V((lp(.72,.86,k),lp(-1.95,-1.72,k),1.46)); return c_,look(c_,(lp(2.52,2.44,k),-.35,1.46)),lp(33,35,k),2.1,3.4
    if SH=='LP':                         # year eight.  she has packed for him
        a=ez((t-.5)/.6); BAG.location=V((.30,-.12,.767)) if t<9 else BAG.location; BAG.rotation_euler=(0,0,.25); q=P(SPT,uaR=D(.75,-.05,-.55),faR=D(1,.25,-.25),uaL=D(.35,.25,-.9),faL=D(.9,-.5,.1),head=(-6,0,-6),spine=(5+br,0,0)); q=mixp(q,P(q,uaR=D(.55,-.3,-.7),faR=D(.9,.1,.5),fiR=.15),ez((t-3.4)/.4)*(1-ez((t-5.7)/.4))); rset(rn,q,(.86,.02,0),-72); talk(rn,'R',T_); mood(rn,'soft' if t<6.2 else 'calm',blink=bl((1.1,3.0,5.3))); hq=P(SPT,head=(8,0,6),spine=(2+br,0,0),uaR=D(.30,-.2,-1),faR=D(.8,.45,-.1),uaL=D(.30,.2,-1),faL=D(.8,-.45,-.1)); rset(he,hq,(-.86,.02,0),62); wear(BO,he,62); talk(he,'H',T_); mood(he,'puzzled' if t<2.4 else 'worried',blink=bl((1.8,4.4,6.0))); b1.location=(0,0,-60); w=ez((t-5.7)/.6); c_=V((lp(-.02,.42,w),lp(lp(-3.05,-2.8,k),-1.62,w),lp(1.45,1.44,w))); return c_,look(c_,(lp(0,-.74,w),0,lp(1.22,1.50,w))),lp(33,37,w),lp(2.9,1.9,w),lp(3.6,2.6,w)
    if SH=='LQ':                         # the kindest thing she ever says, and then the timetable
        q=P(SPT,uaR=D(.30,-.25,-1),faR=D(.8,.5,.05),uaL=D(.30,.25,-1),faL=D(.8,-.5,.05),head=(-8,0,0),spine=(3+br,0,0)); h_=ez((t-1.0)/.5)*(1-ez((t-3.0)/.4)); q=mixp(q,P(q,uaR=D(.80,-.15,.05),faR=D(.95,.15,.40),fiR=.15),h_); rset(rn,q,(.52,.02,0),-68); talk(rn,'R',T_); mood(rn,'soft' if t<3.15 else 'flat' if t<4.6 else 'smile',blink=bl((.8,2.6))); BAG.location=(.30,-.12,-60); rset(he,P(SPT,head=(16,0,0)),(-.24,.10,0),84); wear(BO,he,84); mood(he,'soft'); b1.location=(0,0,-60); c_=V((lp(-.62,-.54,k),lp(-1.25,-1.12,k),1.62)); return c_,look(c_,(.42,.0,lp(1.33,1.36,k))),lp(37,40,k),1.55,2.6
PX_=[V((-.4,-.1,1.))]; CP_=[None]; LT=None
if SH=='LG': LT=paper('LT'); letter(LT,[('I AM 8!',-.02,.060,.036,'#e2574c')])
if SH=='LO' or SH=='LM':                 # the space where it hung
    obj(lambda g:(g.box(2.995,3.0,-.585,-.015,1.31,1.73,'#c98a70'),g.cyl(0,0,0,0,0,'#ffffff',3),g.box(2.95,3.0,-.307,-.293,1.70,1.712,'#c8d4d8')),'Gap')
VS=[he]+([rn] if rn else [])
go(SH,N,frame,VS)
