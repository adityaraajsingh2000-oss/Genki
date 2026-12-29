# A normal day (chapter 5): the repair shop.  Volt is 29 now.  python shop.py <shot> f0 f1 step pct samples outdir
from cast3 import *; from kit2 import *; from detail import *; from face import *; from kitchen import toaster,wall_clock
SH=sys.argv[1]; EDGE=dict(SA=(256.25,257.70),SB=(257.70,260.45),SC=(260.45,267.30),SD=(267.30,272.25),SE=(272.25,274.62),SF=(274.62,277.55),SG=(277.55,283.60),SI=(283.60,287.25),SJ=(287.25,296.10),SK=(296.10,298.40),SL=(298.40,303.20),SM=(303.20,304.90)); a_,b_=EDGE[SH]; T0=round(a_*24)/24; N=round(b_*24)-round(a_*24)
start((-.62,-.42,.52),sun=4.6,sky=.50,scol='#ffe2b0',wcol='#8f9fd8',hcol='#c9bcd4',gcol='#8a6a70')
DK='#3f3558'; WD='#8a5a4a'; CS=['#e2574c','#ffc93a','#5fae9f','#4a90c8','#f08ab0','#8a5a9c','#f1ede0']
def tst(g,x,y,z,c,s=1.,rot=0.):          # a little toaster for the shelves
    g.box(x-.12*s,x+.12*s,y-.075*s,y+.075*s,z+.012,z+.15*s,c); g.box(x-.105*s,x+.105*s,y-.062*s,y+.062*s,z+.15*s,z+.168*s,c); [g.box(x-.085*s,x+.085*s,y+q*s-.013*s,y+q*s+.013*s,z+.166*s,z+.1705*s,'#1d1630') for q in (-.028,.028)]; g.box(x-.12*s,x+.12*s,y-.078*s,y+.078*s,z,z+.022*s,'#3a3346'); g.box(x+.12*s,x+.145*s,y-.02*s,y+.02*s,z+.09*s,z+.11*s,'#3a3346'); disc(g,x-.06*s,y-.0765*s,z+.06*s,.018*s,'#f1ede0',12)
def radio(g,x,y,z,c): g.box(x-.15,x+.15,y-.06,y+.06,z,z+.19,c); disc(g,x-.06,y-.063,z+.10,.062,'#3a3346',22); [ring(g,x-.06,y-.066,z+.10,r_,.003,'#c8d4d8','y',22,5) for r_ in (.02,.04)]; g.box(x+.03,x+.13,y-.066,y-.06,z+.11,z+.155,'#ffe9a8',.5); [disc(g,x+.05+.055*k,y-.066,z+.055,.016,'#f7efe0',12) for k in (0,1)]; g.cyl(x+.12,y,z+.19,z+.42,.003,'#c8d4d8',6)
def tv(g,x,y,z,c): g.box(x-.20,x+.20,y-.13,y+.13,z+.03,z+.36,c); g.box(x-.17,x+.08,y-.138,y-.13,z+.07,z+.32,'#2c3444'); g.box(x-.155,x+.065,y-.142,y-.137,z+.085,z+.305,'#9fd8f0',.35); [disc(g,x+.14,y-.136,z+q,.022,'#f7efe0',12) for q in (.26,.19)]; [g.box(x+.11,x+.17,y-.137,y-.13,z+q,z+q+.006,'#3a3346') for q in (.09,.11,.13)]; [g.cyl(x+s*.14,y,z,z+.03,.014,'#3a3346',8) for s in (-1,1)]; [g.poly([(x-.004,y,z+.36),(x+.004,y,z+.36),(x+s*.13+.004,y,z+.56),(x+s*.13-.004,y,z+.56)],[(0,1,2,3),(3,2,1,0)],'#c8d4d8') for s in (-1,1)]
def fan(g,x,y,z,c): g.cyl(x,y,z,z+.02,.075,c,20); g.cyl(x,y,z+.02,z+.16,.012,'#c8d4d8',8); [ring(g,x,y-.03,z+.26,r_,.005,'#c8d4d8','y',28,5) for r_ in (.12,.08,.04)]; [g.poly([(x,y-.02,z+.26),(x+.10*math.cos(a-.35),y-.02,z+.26+.10*math.sin(a-.35)),(x+.11*math.cos(a+.35),y-.02,z+.26+.11*math.sin(a+.35))],[(0,1,2),(2,1,0)],c) for a in (.5,2.6,4.7)]
def shop(g):
    r=random.Random(12)
    for i in range(27): x=-2.7+i*.2; g.box(x,x+.194,-3.4,1.7,-.05,0,r.choice(('#a87850','#9c6c48','#b08058')))
    g.box(-2.7,2.7,-3.4,1.7,-.12,-.05,'#5a3a34'); g.box(-2.7,2.7,1.6,1.7,0,2.9,'#5f9ea0'); g.box(2.6,2.7,-3.4,1.7,0,2.9,'#5f9ea0'); g.box(-2.7,2.6,1.575,1.6,0,.14,'#f1ede0'); [g.box(-2.7+.16*k,-2.7+.16*k+.008,1.588,1.60,.14,2.9,'#4f8a90') for k in range(34)]
    # left wall: big shop window and glass door onto the street
    g.box(-2.7,-2.6,-3.4,1.7,2.25,2.9,'#5f9ea0'); g.box(-2.7,-2.6,-1.35,-1.20,0,2.25,'#e2574c'); g.box(-2.7,-2.6,-2.40,-2.25,0,2.25,'#e2574c'); g.box(-2.7,-2.6,1.45,1.7,0,2.25,'#5f9ea0'); g.box(-2.7,-2.6,-1.20,1.45,0,.70,'#5f9ea0'); g.box(-2.72,-2.55,-1.20,1.45,.68,.75,'#f1ede0'); g.box(-2.68,-2.62,.10,.15,.75,2.25,'#f1ede0'); g.box(-2.70,-2.58,-2.4,1.45,2.20,2.28,'#e2574c'); g.box(-2.7,-2.6,-3.4,-2.40,0,2.25,'#5f9ea0')
    for y,c in ((-.95,'#e2574c'),(-.60,'#ffc93a'),(-.25,'#5fae9f'),(.50,'#f08ab0'),(.85,'#4a90c8')): tst(g,-2.50,y,.75,c,.85)
    # back shelves crowded with mended things
    for z in (1.12,1.56,2.00): g.box(-1.95,1.95,1.28,1.60,z,z+.035,WD); [g.box(x,x+.03,1.34,1.60,z-.10,z,DK) for x in (-1.8,-.6,.6,1.8)]
    x=-1.78
    for z,row in ((1.155,(tst,radio,tst,fan,tst,tv,tst,radio)),(1.595,(radio,tst,tv,tst,radio,tst,fan,tst)),(2.035,(tst,tst,radio,tst,fan,tst,tst,radio))):
        x=-1.72
        for k,fn in enumerate(row): fn(g,x+.03,1.43,z,CS[(k*3+int(z*10))%7]); x+=.49
    # counter with drawers and a brass register
    g.box(-1.7,1.7,.28,.78,0,.90,'#b87850'); g.box(-1.78,1.78,.20,.84,.90,.95,'#6a4438'); [(g.box(-1.62+.66*k,-1.02+.66*k,.262,.282,.12,.80,'#c98a5a'),g.box(-1.56+.66*k,-1.08+.66*k,.255,.264,.18,.74,'#a86c44')) for k in range(5)]; g.box(-1.7,1.7,.262,.28,0,.08,'#5a3a34')
    g.box(1.10,1.50,.42,.76,.95,1.10,'#e2b04a'); g.box(1.14,1.46,.52,.76,1.10,1.30,'#e2b04a'); g.box(1.16,1.44,.49,.53,1.14,1.27,'#2c3444'); [disc(g,1.16+.07*k,.412,1.0+.04*q,.013,'#fff8ea',10) for k in range(5) for q in range(3)]; g.cyl(1.53,.60,1.0,1.18,.012,'#c8d4d8',8); ball(g,1.53,.60,1.19,.025,'#e2574c',10); g.box(1.08,1.52,.40,.43,.955,.995,'#c98a3a')
    disc(g,-1.35,.50,.96,.0,'#ffffff',6) if 0 else None; g.cyl(-1.42,.50,.95,.965,.055,'#c98a3a',20); ball(g,-1.42,.50,.985,.045,'#ffd27a',16,.7); g.cyl(-1.42,.50,1.01,1.03,.008,'#c98a3a',8)       # bell
    # pegboard of tools nobody uses, right wall; stool; doormat; plant
    g.box(2.57,2.60,-.2,1.3,1.0,2.1,'#e8c890'); [g.box(2.565,2.571,-.15+.1*i,-.14+.1*i,1.05+.1*j,1.06+.1*j,'#8a6a4a') for i in range(15) for j in range(11)]
    for i,(y,c) in enumerate(((.0,'#e2574c'),(.25,'#ffc93a'),(.5,'#4a90c8'),(.75,'#5fae9f'),(1.0,'#8a5a9c'))): g.box(2.53,2.565,y-.02,y+.02,1.62,1.80,c); g.box(2.54,2.56,y-.008,y+.008,1.38,1.62,'#c8d4d8'); ball(g,2.53,y,1.83,.012,'#3a3346',8)
    g.box(-2.55,-1.75,-2.25,-1.35,0,.015,'#e2574c'); g.box(-2.48,-1.82,-2.18,-1.42,.015,.018,'#ffc93a'); leafpot(g,2.25,1.30,0,.15,4,'#e2574c',.30,.42); g.box(1.95,2.5,-.9,-.2,0,.45,'#d9a066'); g.box(1.93,2.52,-.92,-.18,.45,.49,WD); tst(g,2.12,-.50,.49,'#5fae9f'); tst(g,2.36,-.62,.49,'#e2574c')
    [g.box(-2.7,2.7,y,y+.12,2.76,2.92,DK) for y in (-2.4,-1.1,.2,1.3)]
def road(g):                             # across the road: the children's hospital
    r=random.Random(3); g.box(-9.0,-3.9,-9,9,-.14,-.10,'#5a5468'); g.box(-3.9,-2.7,-9,9,-.14,0,'#c8bcb4'); [g.box(-6.5,-6.38,y,y+.8,-.10,-.095,'#f1ede0') for y in np.arange(-8,9,1.7)]; g.box(-10.2,-9.0,-9,9,-.14,0,'#c8bcb4')
    g.box(-12.,-10.2,-4.2,5.2,0,6.4,'#f4f0ea'); g.box(-10.25,-10.15,-4.3,5.3,2.55,2.75,'#5fb0a8'); g.box(-12.,-10.2,-9,-4.4,0,5.0,'#e8a06a'); g.box(-12,-10.2,5.4,9,0,5.6,'#8a9ad0')
    for z in (.9,3.2,4.7):
        for k,y in enumerate(np.arange(-3.7,5.,1.05)):
            if not(z<1 and -.4<y<1.4): g.box(-10.22,-10.14,y,y+.70,z,z+1.0,CS[(k+int(z))%6]); g.box(-10.15,-10.12,y+.07,y+.63,z+.07,z+.93,'#bfe4f7',.3)
    g.box(-10.25,-10.10,-.35,1.35,0,2.1,'#5fb0a8'); g.box(-10.12,-10.08,-.25,1.25,.05,2.0,'#d8f0f4',.35); g.box(-10.10,-9.95,.18,.82,2.95,3.10,'#e2574c') if 0 else None; [g.box(-10.10,-10.05,a,b,c,d,'#e2574c') for a,b,c,d in ((.35,.65,5.75,6.25),(.25,.75,5.90,6.10))]
    for y in (-6.,-1.9,3.0,6.8): g.cyl(-9.5,y,0,1.7,.07,'#7a5a4a',8); [ball(g,-9.5+a,y+b,2.0+c,q,'#6aa552',12) for a,b,c,q in ((0,0,.3,.62),(.2,.4,.0,.45),(-.1,-.4,.05,.45))]
day_sky(); g=G(); shop(g); g.make('Shop',dmat('DSet'),dink(),0); g=G(); road(g); g.make('Road',dmat('DSet'),dink(),0); g=G(); g.box(-2.7,2.7,-3.4,1.7,2.92,3.0,'#f1ede0'); shl=g.make('Ceil',dmat('DSet'),dink(),0); shl.visible_shadow=False
plamp('Fill',(.4,-2.7,2.3),46,'#ffe8cc',.9); plamp('Win',(-2.0,-.3,1.8),22,'#dfeaff',.5); hands=wall_clock(.0,2.52,1.57,.16)
class Lamps:                             # every mended lamp hangs from the ceiling and can lean
    def __init__(s):
        r=random.Random(7); s.o=[]; s.p=[]
        for i,(x,y,L_) in enumerate(((-1.75,.55,.62),(-1.15,1.0,.50),(-.62,.45,.72),(.62,.50,.66),(1.15,1.0,.52),(1.70,.45,.70),(-2.1,-.5,.55),(1.35,-.6,.50),(2.1,.3,.60),(-1.3,-.9,.45))):
            c=CS[i%6]; n=20; o=obj(lambda g:(g.cyl(0,0,-L_,0,.006,'#3a2f4a',6),[g.poly([(a*math.cos(6.2832*k/n),a*math.sin(6.2832*k/n),z) for a,z in ((.035,-L_+.02),(.075,-L_-.05),(.15,-L_-.15)) for k in range(n)],[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k)[::d] for j in range(2) for k in range(n) for d in (1,-1)],c)],ring(g,0,0,-L_-.15,.15,.006,'#f7efe0',n=24,m=5)),'Lamp%d'%i,(x,y,2.86)); m,e=glowmat('LG%d'%i,'#ffe2a0',2.4); b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=14,v_segments=10,radius=.052,matrix=Matrix.Translation((0,0,-L_-.10))); me=bpy.data.meshes.new('LB'); b.to_mesh(me); me.materials.append(m); q=link(bpy.data.objects.new('LB',me)); q.parent=o; q.visible_shadow=False; l=plamp('LL%d'%i,(0,0,-L_-.20),3.,'#ffd28a',.12,shadow=False); bpy.data.objects['LL%d'%i].parent=o; s.o.append(o); s.p.append((x,y,L_)); o.rotation_mode='QUATERNION'; e.inputs[1].default_value=2.4; l.energy=3.; setattr(s,'e%d'%i,(e,l))
    def lean(s,to,a,t):
        for i,(o,(x,y,L_)) in enumerate(zip(s.o,s.p)):
            d=V((to[0]-x,to[1]-y,0)); d=d.normalized() if d.length>.05 else V((0,0,0)); k=a*(.62+.10*math.sin(t*3+i))+.012*math.sin(t*1.3+i*1.7); v=(V((0,0,-1))+d*k).normalized(); o.rotation_quaternion=V((0,0,-1)).rotation_difference(v); e,l=getattr(s,'e%d'%i); e.inputs[1].default_value=2.4+2.2*a; l.energy=3.+3.5*a
if SH in('SE','SJ','SL'):              # the front wall, only when the camera looks that way
    def front(g):
        g.box(-2.7,2.7,-3.5,-3.4,0,2.9,'#5f9ea0'); g.box(-2.6,2.7,-3.4,-3.385,0,.14,'#f1ede0'); [g.box(-2.7+.16*k,-2.692+.16*k,-3.402,-3.392,.14,2.9,'#4f8a90') for k in range(34)]
        for x,z,w,h,c,c2 in ((-2.05,1.55,.34,.46,'#ffc93a','#e2574c'),(-1.10,1.62,.30,.30,'#f1ede0','#4a90c8'),(-.2,1.5,.36,.5,'#f08ab0','#8a5a9c')): g.box(x-w,x+w,-3.40,-3.37,z-h,z+h,DK); g.box(x-w+.03,x+w-.03,-3.372,-3.362,z-h+.03,z+h-.03,c); g.box(x-w*.5,x+w*.5,-3.363,-3.355,z-h*.3,z+h*.45,c2); g.box(x-w*.7,x+w*.7,-3.363,-3.355,z-h*.72,z-h*.60,DK)
        g.cyl(-2.35,-3.1,0,.55,.10,'#e2574c',16,.13); [g.cyl(-2.35+.03*k,-3.1+.02*k,.4,.95,.012,c,8) for k,c in ((-1,'#3f7fb8'),(1,'#ffc93a'))]
    obj(front,'Front').visible_shadow=False
LP=Lamps(); he=Volt(); he.kk=1.; VS=[he]; pm=mr=None
if SH in('SD','SE','SF','SM'): pm=pim(); VS.append(pm)
if SH in('SJ','SK','SL','SM'): mr=mara(); VS.append(mr)
CU=[]
if SH=='SC': cc=[('#e8b08c','#5a3a24','#5fae9f','#3f8a80'),('#8a5a44','#1f1a28','#ffc93a','#d99a2a'),('#f0d2bd','#c9ccdc','#8a5a9c','#6a427c')]; CU=[base(a,b,b,c,d,'#f6f4fc','#3f4a68','#5a3f34','#f7efe0',(pim_hair,back_hair if 0 else mara_hair,vane_hair)[i],None,'Cu%d'%i,('strings',)) for i,(a,b,c,d) in enumerate(cc)]; [slim(v,tor=.86,arm=.70,leg=.84,sh=.04) for v in CU]; VS+=CU
TO,SL=toaster(); TO.location=(0,0,-50)
EXT=[]
if SH=='SC': EXT=[obj(lambda g,c=c:tst(g,0,0,0,c,1.05),'Ex%d'%i,(0,0,-50)) for i,c in enumerate(('#e2574c','#5fae9f','#ffc93a'))]
bill=obj(lambda g:g.box(-.075,.075,-.035,.035,0,.002,'#8fc48a'),'Bill') if SH in('SC','SG') else None
if bill: q=text('BT','4',.05,T.flat('BInk','#3f7a4a'),(0,0,.0026),(0,0,0)); q.parent=bill
NB=None
if pm:                                   # her notebook and pencil
    NB=obj(lambda g:(g.box(-.075,.075,-.010,.010,-.10,.10,'#e2574c'),g.box(-.070,.070,-.0115,.0115,-.094,.094,'#fffdf2') if 0 else None,g.box(.066,.078,-.012,.012,-.10,.10,'#ffc93a'),[ring(g,-.075+.0,0,z,.012,.0025,'#c8d4d8','y',12,5) for z in np.arange(-.085,.09,.028)]),'Note'); PC=obj(lambda g:(g.cyl(0,0,.015,.13,.006,'#ffc93a',8),g.cyl(0,0,0,.015,.001,'#f3c9a0',8,.006),g.cyl(0,0,.13,.145,.0065,'#f08ab0',8)),'Penc')
SD_=None
if SH=='SF': SD_=obj(lambda g:(g.cyl(0,0,.0,.12,.018,'#e2574c',14),g.cyl(0,0,.12,.13,.012,'#ffc93a',12),g.cyl(0,0,.13,.30,.006,'#e6eef2',10),g.box(-.010,.010,-.002,.002,.295,.32,'#e6eef2'),g.poly([(.016,-.002,.02),(.10,-.002,-.01),(.10,-.002,-.075),(.03,-.002,-.055)],[(0,1,2,3),(3,2,1,0)],'#fffdf2')),'Driver'); tg=text('Tag','NEW',.026,T.flat('TgI','#e2574c'),(.066,-.004,-.034),(math.pi/2,-.0,0)); tg.parent=SD_
ENV=None
if SH=='SG': ENV=obj(lambda g:(g.box(-.14,.14,-.09,.09,0,.004,'#f7ecd4'),g.box(.092,.128,.044,.080,.004,.0052,'#4a90c8'),g.poly([(-.14,.09,.0048),(.14,.09,.0048),(0,.0,.0052)],[(0,2,1),(0,1,2)],'#e8d8b4')),'Env'); JAR=obj(lambda g:(g.cyl(0,0,0,.16,.07,'#d8ecf0',22),g.cyl(0,0,.16,.185,.074,'#e2574c',22),g.box(-.05,.05,-.073,-.069,.04,.11,'#fffdf2')),'Jar',(.42,.52,.95)); q=text('Rent','RENT',.030,T.flat('RI','#2a2438'),(0,-.074,.075)); q.parent=JAR; TXA=text('Aunt','To my aunt',.026,T.flat('AI','#2a3a8a'),(-.02,-.050,.0056),(0,0,0)); TXA.parent=ENV; ND=[obj(lambda g:(g.box(-.075,.075,-.035,.035,0,.0018,'#8fc48a'),ring(g,0,0,.0016,.016,.0016,'#5f9a5a',n=16,m=4)),'Nd%d'%i) for i in range(8)]
if SH=='SI':
    BIL=obj(lambda g:(g.box(-.22,.22,-.004,.004,-.29,.29,'#fffdf6'),g.box(-.22,.22,-.005,-.004,.20,.29,'#4a6aa8'),[g.box(-.18,.02+.05*(k%3),-.005,-.004,.12-.045*k,.128-.045*k,'#b8b0c8') for k in range(4)],g.box(-.18,.18,-.005,-.004,-.21,-.06,'#ffe9a8')),'BillE'); [setattr(text(n,s_,z,T.flat('Bi'+n,c),p),'parent',BIL) for n,s_,z,c,p in (('b1','CITY ELECTRIC',.046,'#ffffff',(0,-.0062,.245)),('b2','TO PAY',.030,'#2a2438',(-.10,-.0062,-.085)),('b3','0.00',.090,'#e2574c',(.02,-.0062,-.150)))]
sm_,_=glowmat('Spark','#7fdcff',2.6); SK=[Wire('Sp%d'%i,9,.0019,sm_,5) for i in range(5)]
def sparks(p,t,on,R_=.10):
    rr=np.random.default_rng(int(t*24)//2)
    for w in SK:
        w.o.hide_render=on<=0 or rr.random()>on
        if not w.o.hide_render: a=V(rr.normal(size=3)).normalized()*R_*rr.uniform(.4,.8); c=V(rr.normal(size=3)).normalized()*R_; w.set(p+a,p+c,.0,V(rr.normal(size=3))*.03); q=[0.]*(len(w.me.vertices)*3); w.me.vertices.foreach_get('co',q); j=rr.normal(size=(w.n,3))*.012; q=np.array(q).reshape(w.n,w.m,3)+j[:,None,:]; w.me.vertices.foreach_set('co',q.ravel()); w.me.update()
GL=plamp('Gl',(0,0,-9),0,'#8fdcff',.1,shadow=False); HAND=lambda v,s='R',a=.9: rpt(v,'hand.'+s,a)
def clock(h,m): hands[0].rotation_euler=(0,2*math.pi*((h%12)+m/60)/12,0); hands[1].rotation_euler=(0,2*math.pi*m/60,0)
ST=P(P(),**SQ,uaL=D(.10,.32,-1),faL=D(.35,.0,-1),uaR=D(.10,-.32,-1),faR=D(.35,.0,-1),fiL=.4,fiR=.4); REST=dict(uaL=D(.42,.30,-1),faL=D(1,-.35,.10),uaR=D(.42,-.30,-1),faR=D(1,.35,.10),fiL=.3,fiR=.3)     # hands on the counter
HP=(0.,1.02,0.)
def notebook(v,wr,t,yaw):                # writing pose props
    h=HAND(v,'L',.9); NB.location=h+V((0,0,.05)); NB.rotation_euler=(math.radians(-48),0,math.radians(yaw+180)); r_=HAND(v,'R',1.); PC.location=r_+V((.003*math.sin(t*33)*wr,0,.005*math.sin(t*39)*wr-.035)); PC.rotation_euler=(.35,.45,0)
WRITE=dict(uaL=D(.42,.16,-1),faL=D(1,-.45,.42),uaR=D(.45,-.18,-1),faR=D(.95,.60,.45),fiR=.8,fiL=.4)
def frame(f):
    t=f/FPS; k=ez(f/N); br=.7*math.sin(t*2.3); T_=T0+t; bl=lambda ts:1. if any(a<=t<a+.11 for a in ts) else 0.; LP.lean((0,0),0,t); sparks(V((0,0,-9)),t,0); GL.energy=0; clock(8,0); hp=P(ST,**REST,spine=(6+br,0,0),head=(4,0,0))
    if SH=='SA':                         # he wipes the counter, in the same place as every other day
        w=math.sin(t*7); he.set(P(hp,uaR=D(.55,-.25+.25*w,-.8),faR=D(1,.10+.35*w,-.10),head=(10,0,6)),HP,0); mood(he,'calm',blink=bl((.8,))); clock(6,59); c_=V((lp(-.55,-.35,k),lp(-3.2,-2.9,k),1.55)); return c_,look(c_,(0,.6,lp(1.38,1.36,k))),lp(25,27,k),3.8,4.
    if SH=='SB':                         # a slice of bread between two palms: seven o'clock
        TT=1.55; u=t-TT; q=P(ST,uaL=D(.45,.28,-1),faL=D(1,-.50,.45),uaR=D(.45,-.28,-1),faR=D(1,.50,.45),fiL=.05,fiR=.05,spine=(3+br,0,0),head=(18-8*ez(u/.3),0,0)); he.set(q,HP,-6); m_=(HAND(he,'L',.9)+HAND(he,'R',.9))/2; TO.location=(0,0,-50); s=SL[0]; s.parent=None; SL[1].location=(0,0,-60); s.location=m_+V((0,-.0,.0+.10*max(0,math.sin(3.14*min(1,max(0,u)/.42))))); s.scale=(1.15,)*3; s.rotation_euler=(0,0,math.radians(84)) if 0 else (0,0,math.radians(-6)); g_=ez((t-.45)/.5)*(1-ez(u/.1)); sparks(m_+V((0,0,.08)),t,.55*g_,.11); GL.energy=1.1*g_; bpy.data.objects['Gl'].location=m_+V((0,-.12,.08)); mood(he,'sleepy' if t<TT-.1 else 'smile',blink=bl((.8,2.2))); BRD(ez((t-.5)/.95)); clock(7,0); c_=V((lp(.18,.10,k),lp(-.75,-.62,k),1.58)); return c_,look(c_,(0,1.0,lp(1.42,1.44,k))),lp(35,37,k),1.55,2.6
    if SH=='SC':                         # one customer after another, the same three seconds each time
        P0=(1.42,3.55,5.0); sg=0 if t<2.05 else 1 if t<4.05 else 2; t0=(0,2.05,4.05)[sg]; L_=(2.05,2.0,2.80)[sg]; u=t-t0; tap=ez((u-.62)/.14)*(1-ez((u-1.0)/.18)); 
        for i,v in enumerate(CU):
            on=i==sg; a=ez(u/.30) if on else 0; e=ez((u-(L_-.32))/.32) if on and sg<2 else 0; rset(v,P(ST,uaR=D(.45,-.2,-.85),faR=D(1,.1,-.02),uaL=D(.42,.25,-.9),faL=D(1,-.1,-.05),head=(6,0,0)) ,((-.62+(1-a)*-.0,-.42-.55*(1-a)-.0,0) if on else (0,0,-60)),128); v.loc=v.loc; mood(v,'puzzled' if u<.8 else 'happy') if on else None; ob=EXT[i]; ob.location=(-.26,.47-.32*(1-a),.952+.03*tap) if on else (0,0,-50); ob.rotation_euler=(0,0,.12*math.sin(u*50)*(1 if .72<u<.95 else 0))
        hq=mixp(P(hp,head=(10,0,8)),P(hp,uaR=D(.72,-.10,-.55),faR=D(1,.25,-.02),fiR=.5,fiF=0,head=(16,0,10)) if 0 else P(hp,uaR=D(.72,-.05,-.55),faR=D(1,.28,-.02),fiR=.5,head=(16,0,10)),tap); he.set(hq,(0,1.02,0),-14); mood(he,'calm' if u<1.0 else 'soft',blink=bl((1.6,3.7,5.6))); p=V((-.26,.47,1.14)); sparks(p,t,.9*tap,.12); GL.energy=6*tap; bpy.data.objects['Gl'].location=p+V((0,-.1,.15)); w=ez((t-5.55)/.3); bill.location=V((-.45,.1,1.12)).lerp(V((.10,.40,.955)),w) if t>5.4 else (0,0,-50); bill.rotation_euler=(0,0,.35); clock(8,5+sg*17); c_=V((lp(.62,.74,k),lp(-1.35,-1.15,k),1.62)); return c_,look(c_,(lp(-.15,-.11,k),.85,lp(1.32,1.30,k))),lp(30,32,k),2.2,3.4
    if SH in('SD','SE'):                 # two buns, red glasses, then the whole investigation
        up=ez((t-1.55)/.45) if SH=='SD' else 1.; w=SH=='SD' and t>2.4; q=P(P(),**SQ,head=(-4,0,0),spine=(3+br,0,0)); q=mixp(q,P(q,**WRITE,head=(12,0,0)),ez((t-2.45)/.3)*(1-ez((t-4.1)/.3)) if SH=='SD' else 0); q=mixp(P(q,**{**WRITE}),q,1.) if SH=='SD' else P(q,uaL=D(.42,.16,-1),faL=D(1,-.45,.35),uaR=D(.62,-.25,-.55),faR=D(.92,.18,.42),fiR=.75,head=(-6,3*math.sin(t*4),0))
        rset(pm,q,(-.46,-.02,lp(-.62,.02,up)),180-60,ground=False); PB_=lp(-.62,.02,up); mood(pm,'focus' if SH=='SD' else 'stern' if t<1.75 else 'proud',blink=bl((2.3,3.9) if SH=='SD' else (.25,1.9))); talk(pm,'P',T_); notebook(pm,1. if SH=='SD' and 2.6<t<4.1 else 0.,t,120); 
        if SH=='SD':
            hq=P(hp,head=(16-6*ez((t-2.)/.4),0,-20*ez((t-2.)/.4)),uaR=D(.42,-.25,-.95),faR=D(1,.25,.02)); he.set(hq,(.30,1.02,0),-14); mood(he,'calm' if t<2. else 'puzzled',blink=bl((1.1,2.9,4.4))); TO.location=(.22,.52,.952); c_=V((lp(-1.45,-1.25,k),lp(-1.35,-1.05,k),lp(1.58,1.66,k))); clock(8,40); return c_,look(c_,(lp(-.12,-.18,k),.45,lp(1.20,1.18,k))),lp(29,32,k),1.9,3.6
        he.set(P(hp,head=(2,0,0)),(.72,1.12,0),-40); mood(he,'worried'); TO.location=(.22,.52,.952); clock(8,41); c_=V((lp(.10,.06,k),lp(1.0,.92,k),1.34)); return c_,look(c_,(-.46,0,lp(1.17,1.18,k))),lp(34,36,k),1.2,2.6
    if SH=='SF':                         # a brand-new screwdriver, held like a fish
        a=ez((t-.25)/.4); q=P(hp,uaR=D(.45,-.35,-.75),faR=D(.62,.22,.95),fiR=.75,head=(2,0,8)); he.set(mixp(P(hp),q,a),HP,-4); h=HAND(he,'R',.9); u=V((.10,-.12,1)).normalized(); SD_.location=h-u*.05; SD_.rotation_euler=(.12+.08*math.sin(t*3),.10,0); tw=ez((t-1.3)/.3); mood(he,'happy' if t<1.35 else 'soft' if t<2.2 else 'worried',blink=bl((1.2,2.5))); rset(pm,P(P(),**SQ,**WRITE,head=(10,0,0)),(-.95,.98,.0),-10); mood(pm,'flat'); notebook(pm,1.,t,-10); clock(9,10); c_=V((lp(-.10,-.16,k),lp(-1.25,-1.05,k),1.48)); return c_,look(c_,(lp(-.30,-.34,k),1.0,lp(1.30,1.29,k))),lp(33,34,k),2.1,3.6
    if SH=='SG':                         # half in the envelope, half in the jar
        he.set(P(hp,uaL=D(.50,.25,-.9),faL=D(1,-.40,.0),uaR=D(.50,-.25,-.9),faR=D(1,.40,.0),head=(26,0,0)),(0,1.05,0),0); mood(he,'soft' if t<3.9 else 'worried',blink=bl((1.7,3.8))); ENV.location=(-.30,.42,.952); ENV.rotation_euler=(0,0,.12); JAR.location=(.36,.50,.952); bill.location=(0,0,-50); TO.location=(0,0,-50); TXA.hide_render=True
        for i,o in enumerate(ND):
            s0=V((.02+.004*(i%2),.40,.953+.0022*i)); r_=i>=4; j=i-4 if r_ else i; ta=(.45+.30*(3-j)) if not r_ else (3.95+.30*(3-j)); a=ez((t-ta)/.34); e=V((-.30,.47,.956)) if not r_ else V((.36,.50,1.10)); o.location=s0.lerp(e,a)+V((0,0,.12*math.sin(3.14*a))); o.rotation_euler=(1.3*a if r_ else 0,0,.1*(i%3-1)); o.hide_render=a>=1
        clock(12,40); c_=V((lp(.02,.06,k),lp(-.72,-.60,k),1.78)); return c_,look(c_,(lp(-.04,.08,k),.62,lp(1.04,1.05,k))),lp(31,33,k),1.45,4.2
    if SH=='SI':
        he.set(P(hp,uaL=D(.55,.30,-.75),faL=D(1,-.35,.62),uaR=D(.55,-.30,-.75),faR=D(1,.35,.62),head=(8,0,0)),(0,1.05,0),0); m_=(HAND(he,'L',.9)+HAND(he,'R',.9))/2; BIL.location=m_+V((.0,-.05,.02)); BIL.rotation_euler=(-.10,0,.02*math.sin(t*1.4)); mood(he,'puzzled' if t<1.7 else 'smile',blink=bl((.7,2.0))); clock(12,58); c_=V((.03,lp(-1.05,-.45,ez((t-.2)/2.4)),lp(1.46,1.24,ez((t-.2)/2.4)))); return c_,look(c_,(0,.8,lp(1.42,1.16,ez((t-.2)/2.4)))),lp(35,38,k),lp(1.6,1.05,ez((t-.2)/2.4)),4.
    if SH=='SJ':                         # ten past one.  the bell, the light, Mara
        w=ez((t-.7)/2.0); st_=math.sin(t*7.4)*(1-ez((t-2.5)/.25))*ez((t-.6)/.2); hold=dict(uaL=D(.45,.20,-1),faL=D(1,-.30,.12),uaR=D(.45,-.20,-1),faR=D(1,.30,.12),fiL=.3,fiR=.3); dn=ez((t-3.2)/.4); q=P(P(),**hold,thL=D(.02+.32*st_,.12,-1),shL=D(-.12-.08*st_,.03,-1),thR=D(.02-.32*st_,-.12,-1),shR=D(-.12+.08*st_,-.03,-1),spine=(3+br,0,0),head=(0,0,-6)); q=mixp(q,P(q,uaL=D(.10,.30,-1),faL=D(.3,-.05,-1),uaR=D(.35,-.25,-1),faR=D(.95,.20,.30),fiR=.15),ez((t-3.7)/.4)); x=lp(-2.15,-.42,w); y=lp(-1.75,-.20,w); yw=lp(128,112,ez((t-2.0)/.6)); x=lp(-2.15,-.55,w); rset(mr,q,(x,y,0),yw); h=(HAND(mr,'L',.9)+HAND(mr,'R',.9))/2; TO.location=h.lerp(V((-.12,.46,.952)),dn) if dn<1 else (-.12,.46,.952); TO.location=V(TO.location)+(V((0,0,-.09)) if dn<.01 else V((0,0,0))); TO.rotation_euler=(0,0,math.radians(lp(yw-180,0,dn))); mood(mr,'smile' if t<4.2 else 'happy' if t<6.0 else 'shy',blink=bl((1.3,3.4,5.2,7.6))); s_=ez((t-.9)/.4); he.set(P(hp,head=(6-6*s_,0,-26*s_*(1-.6*w)-10*w),spine=(6-5*s_+br,0,0)),(.10,1.02,0),-8); mood(he,'calm' if t<1.0 else 'shy',blink=bl((.95,2.7,4.6,7.0))); LP.lean((x,y),.22*ez((t-2.4)/1.2),t); clock(13,10); q_=ez(t/2.8)
        if t<2.83: he.set(P(hp,head=(0,0,0)),(1.75,1.06,0),-60); c_=V((lp(.95,.80,q_),lp(1.12,1.02,q_),lp(1.60,1.54,q_))); return c_,look(c_,(lp(-1.95,-.85,q_),lp(-1.5,-.35,q_),lp(1.18,1.30,q_))),lp(29,32,q_),lp(3.6,2.0,q_),3.2
        he.set(P(hp,head=(-1+br,0,-24),spine=(1,0,0)),(.42,1.02,0),-30); c_=V((lp(.55,.38,k),lp(-2.15,-1.95,k),lp(1.52,1.48,k))); return c_,look(c_,(lp(-.10,-.06,k),.42,lp(1.30,1.32,k))),lp(31,34,k),2.6,4.
    if SH=='SK':                         # a perfectly good toaster
        he.set(P(hp,head=(10,0,0)),(.0,1.02,0),0); mood(he,'shy'); rset(mr,P(ST,head=(4,0,0)),(-.75,-.30,0),150); mood(mr,'smile'); TO.location=(0,.46,.952); TO.rotation_euler=(0,0,.15); u=t-1.15; SL[0].location.z=SL[1].location.z=.035+(.10*max(0,math.sin(3.14*min(1,u/.35))) if 0<u<.35 else 0)+(.045 if u>.1 else 0); clock(13,11); c_=V((lp(-.14,.10,k),lp(-.42,-.36,k),1.22)); return c_,look(c_,(0,.46,1.07)),lp(44,46,k),.88,2.6
    if SH=='SL':                         # coffee?  every lamp in the place has an opinion
        L1=ez((t-2.0)/1.3); q=P(ST,uaR=D(.45,-.22,-1),faR=D(1,.15,.30),fiR=.2,uaL=D(.35,.25,-1),faL=D(.85,-.45,.05),head=(-2,5*ez((t-1.)/.5),6),spine=(4+br,0,0)); rset(mr,q,(-.55,-.16,0),112 if t>=2.3 else 132); mood(mr,'smile' if t<.8 else 'shy' if t<2.3 else 'happy',blink=bl((.6,2.6,4.1))); he.set(P(hp,spine=(2+br,0,0),head=(-2,0,-14)),(.42,1.02,0),-30); mood(he,'shy' if t<2.2 else 'scared',blink=bl((1.2,3.1))); LP.lean((-.46,-.16),L1*1.15,t); TO.location=(.16,.48,.952); TO.rotation_euler=(0,0,.15); clock(13,12); w=ez((t-2.3)/2.2)
        if t<2.3: he.loc; he.set(P(hp),(1.6,1.1,0),-60); z_=ez(t/2.3); c_=V((lp(.62,.50,z_),lp(1.02,.90,z_),1.52)); return c_,look(c_,(-.52,-.16,1.40)),lp(37,40,z_),1.55,2.4
        c_=V((lp(.62,.70,w),lp(-2.35,-2.75,w),lp(1.42,1.30,w))); return c_,look(c_,(lp(-.10,-.06,w),.35,lp(1.50,1.66,w))),lp(29,26,w),lp(2.6,3.,w),4.
    if SH=='SM':
        LP.lean((-.46,-.16),1.15*(1-ez((t-.75)/.3))+.18*damp(t-1.0,9,3),t); he.set(P(hp,uaL=D(.72,.30,.12),faL=D(.35,-.95,.18),fiL=.9,head=(14+4*damp(t-.25,18,4),0,-10),spine=(8,0,0)),(.42,1.02,0),-24); mood(he,'hurt' if t<1.0 else 'sad',blink=1. if .15<t<.8 else 0.); rset(mr,P(ST,head=(4,0,0)),(-.55,-.16,0),112); mood(mr,'worried'); rset(pm,P(P(),**SQ,**WRITE,head=(12,0,0)),(1.02,1.0,.0),-34); mood(pm,'flat'); notebook(pm,1.,t,-34); TO.location=(.16,.48,.952); clock(13,13); c_=V((lp(.42,.46,k),lp(-1.25,-1.15,k),1.50)); return c_,look(c_,(.52,1.0,1.36)),33,2.2,3.4
if SH=='SB':                             # bread turning to toast: the slice's own colours are blended every frame
    me=SL[0].data; at=me.color_attributes[0] if me.color_attributes else None; C0=[0.]*(4*len(at.data)) if at else []; 
    if at: at.data.foreach_get('color',C0); C0=np.array(C0).reshape(-1,4); W0=np.array(list(T.lin('#fff3da')))
def BRD(a):
    if at: C=C0.copy(); C[:,:3]=W0[:3]*(C0[:,:3]/C0[:,:3].max())**.25*(1-a)+C0[:,:3]*a; at.data.foreach_set('color',C.ravel()); me.update()
go(SH,N,frame,VS)
