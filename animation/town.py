# The roof at 4:44, and the street outside the gym.  python town.py <shot> f0 f1 step pct samples outdir
from cast3 import *; from kit2 import *; from detail import *; from face import *; import street
SH=sys.argv[1]; EDGE=dict(RA=(304.90,308.20),RB=(308.20,311.0),RC=(311.0,315.25),RD=(315.25,317.70),RE=(317.70,321.20),RF=(321.20,323.70),RG=(323.70,326.30),VA=(358.10,360.85),VB=(360.85,363.05),VC=(363.05,365.15),VD=(365.15,367.10),VE=(367.10,372.80),VF=(372.80,376.90),VG=(376.90,378.45)); a_,b_=EDGE[SH]; T0=round(a_*24)/24; N=round(b_*24)-round(a_*24)
ROOF=SH[0]=='R'; VOID=SH=='VE'; CS=['#e2574c','#ffc93a','#5fae9f','#4a90c8','#f08ab0','#8a5a9c','#f1ede0']; WALLS=['#e8a06a','#d98a7a','#8a9ad0','#e8d0a0','#a87a9a','#7fb0a8','#c8685a','#f0e4d4']
if ROOF: start((-.62,-.38,.50),sun=5.2,sky=.55,scol='#ffdca0',wcol='#8fa8e0',hcol='#c9c4dc',gcol='#8a7a80')
elif VOID: start((-.3,-.8,.5),sun=.0,sky=.03,scol='#ffe2b0',wcol='#4a5a9a',hcol='#3a3a5c',gcol='#1a1a30')
else: start((-.55,-.60,.50),sun=4.6,sky=.52,scol='#ffc890',wcol='#8f9fd8',hcol='#c9b8d0',gcol='#8a6a78')
he=Volt(); he.kk=1.; VS=[he]; HAND=lambda v,s='R',a=.9: rpt(v,'hand.'+s,a); STD=P(P(),**SQ,uaL=D(.10,.32,-1),faL=D(.35,.0,-1),uaR=D(.10,-.32,-1),faR=D(.35,.0,-1),fiL=.4,fiR=.4); SITZ=.02; SIT=dict(thL=D(1,.14,-.10),shL=D(.10,.0,-1),thR=D(1,-.14,-.10),shR=D(.10,.0,-1))
def CLM():
    m,nt=newmat('ClM'); ge=nt.nodes.new('ShaderNodeNewGeometry'); d=T._vm(nt,'DOT_PRODUCT',ge.outputs['Normal'],V((-.6,-.35,.72))).outputs['Value']; r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.30; e[0].color=T.lin('#b4cbee'); e[1].position=.62; e[1].color=T.lin('#ffffff'); nt.links.new(T._maprange(nt,d,-1,1,0,1),r.inputs[0]); emit(nt,r.outputs[0]); return m
def tower(g,x,y,w,d,h,c,r,z0=-22.):          # a city block with real windows, ledges and roof clutter
    g.box(x-w/2,x+w/2,y-d/2,y+d/2,z0,h,c); dk=[k*.6 for k in T.lin(c)[:3]]; g.box(x-w/2-.15,x+w/2+.15,y-d/2-.15,y+d/2+.15,h-.5,h,dk); n=max(2,int(w/1.9)); gl=r.choice(('#9fd0ea','#7fb0d8','#ffe2a0'))
    zz=max(z0,h-16.)
    while zz<h-2.2:
        for k in range(n): a=x-w/2+w*(k+.5)/n; g.box(a-.52,a+.52,y-d/2-.05,y-d/2,zz,zz+1.35,'#f1ede0'); g.box(a-.42,a+.42,y-d/2-.08,y-d/2-.04,zz+.1,zz+1.25,gl if r.random()<.7 else '#ffe2a0',.15); g.box(a-.6,a+.6,y-d/2-.16,y-d/2,zz-.1,zz,dk)
        g.box(x-w/2-.08,x+w/2+.08,y-d/2-.1,y-d/2,zz-.55,zz-.42,dk); zz+=2.4
    k=r.random(); 
    if k<.35: [g.cyl(x+a,y+b,h,h+1.4,.08,'#5a4a4a',6) for a in (-.7,.7) for b in (-.7,.7)]; g.cyl(x,y,h+1.3,h+3.2,1.1,'#a86c44',18); g.cyl(x,y,h+3.2,h+4.2,1.2,'#5a3a34',18,.05)
    elif k<.7: g.box(x-.9,x+.9,y-.7,y+.7,h,h+1.2,'#b8b4c0'); g.cyl(x+.2,y-.1,h+1.2,h+1.3,.5,'#4a465a',16)
    else: g.cyl(x,y,h,h+4.5,.05,'#8a86a0',6); ball(g,x,y,h+4.5,.12,'#e2574c',10)
if ROOF:
    day_sky(); r=random.Random(21); g=G()
    for i in range(9): x=-19+i*4.8; tower(g,x+r.uniform(-.4,.4),11+r.uniform(0,2),4.1,4,r.uniform(-4.5,1.6),WALLS[i%8],r)
    for i in range(13): x=-46+i*7.6; tower(g,x,27+r.uniform(0,5),6.4,6,r.uniform(1.,9.5),WALLS[(i*3+1)%8],r)
    for i in range(11): x=-90+i*18; tower(g,x,66+r.uniform(0,14),12,10,r.uniform(8,26),['#9fb0d8','#b0a8d0','#a8c0d8'][i%3],r)
    for s in (-1,1): [tower(g,s*(12.5+j*8.),-2+j*3.,5,6,r.uniform(-3.,3.),WALLS[(j*2+3+s)%8],r) for j in range(3)]
    g.make('City',dmat('DSet'),dink(),0); g=G(); X,Y0,Y1=4.4,-3.6,4.2
    g.box(-X,X,Y0,Y1,-.3,0,'#a89a98'); [g.box(-X+.02+i*1.1,-X+1.09+i*1.1,Y0+.02+j*1.1,Y0+1.09+j*1.1,0,.006,r.choice(('#b0a4a0','#a89a98','#b8aca6'))) for i in range(8) for j in range(7)]
    for a in ((-X,X,Y1-.22,Y1),(-X,-X+.22,Y0,Y1),(X-.22,X,Y0,Y1)): g.box(*a,0,.52,'#c8685a'); g.box(a[0]-.05,a[1]+.05,a[2]-.05,a[3]+.05,.52,.60,'#f1ede0')
    # stair hut with the door he uses
    g.box(1.75,3.75,1.7,3.5,0,2.55,'#e8c890'); g.box(1.6,3.9,1.55,3.65,2.55,2.70,'#c8685a'); g.box(2.25,3.15,1.64,1.71,0,2.08,'#f1ede0'); g.box(2.32,3.08,1.636,1.641,.01,2.01,'#1c1830'); DOORP=(2.32,1.665,0); ring(g,2.7,1.60,2.30,.12,.015,'#5a4a4a','y',18,6); [g.box(1.75+.25*k,1.752+.25*k+.006,1.695,1.70,0,2.55,'#c8a870') for k in range(8)]
    g.box(-3.7,-2.7,2.3,3.3,0,.85,'#b8b4c0'); [g.box(-3.62,-2.78,2.285,2.30,.12+.09*k,.16+.09*k,'#7a7688') for k in range(7)]; g.cyl(-3.2,2.8,.85,.95,.38,'#4a465a',22); [g.box(-3.2-.34,-3.2+.34,2.78+a,2.80+a,.95,.965,'#c8d4d8') for a in (-.2,0,.2)]
    for x,y,h in ((-1.55,3.4,1.25),(-1.25,3.5,.95),(.85,3.45,1.10)): g.cyl(x,y,0,h,.085,'#8a7a78',16); g.cyl(x,y,h,h+.05,.13,'#6a5a5c',16); g.cyl(x,y,h+.12,h+.20,.17,'#6a5a5c',16,.03); g.cyl(x,y,0,.06,.15,'#6a5a5c',16)
    g.cyl(-2.15,3.6,0,2.3,.022,'#5a5468',8); ring(g,-2.15,3.46,1.9,.27,.018,'#f1ede0','y',24,6); disc(g,-2.15,3.47,1.9,.27,'#d8d4e0',26); ball(g,-2.15,3.26,1.9,.03,'#e2574c',8)
    g.cyl(-4.0,-.6,.0,1.9,.03,'#7a5a4a',8); g.cyl(-4.0,3.2,.0,1.9,.03,'#7a5a4a',8); g.box(-4.004,-3.996,-.6,3.2,1.84,1.848,'#f1ede0')
    for y,c,w,h in ((-.2,'#e2574c',.42,.62),(.45,'#f1ede0',.55,.80),(1.15,'#ffc93a',.40,.58),(1.75,'#4a90c8',.5,.74),(2.45,'#f08ab0',.4,.6)): g.box(-4.005,-3.990,y,y+w,1.86-h,1.86,c); [g.box(-4.02,-3.98,y+q*w-.015,y+q*w+.015,1.82,1.90,'#c98a5a') for q in (.1,.9)]
    for x,y,s in ((3.5,-.2,.9),(3.75,.55,1.1),(-1.95,2.85,.8)): leafpot(g,x,y,0,.17*s,int(x*9)+30,'#c8574f',.30*s,.40*s)
    g.box(-.62,.62,.62,1.14,.39,.47,'#8a5a4a'); [g.box(-.62,.62,.62+.18*k,.62+.18*k+.15,.47,.50,'#b87850') for k in range(3)]; [g.box(s*.50-.04,s*.50+.04,.66,1.10,0,.39,'#5a3a34') for s in (-1,1)]     # his bench
    g.box(1.10,1.50,.75,1.15,0,.30,'#d9a066'); g.cyl(1.24,.92,.30,.40,.05,'#e2574c',14); ring(g,1.305,.92,.35,.028,.008,'#e2574c','y',12,5)
    disc(g,0,0,0,.0,'#000000',3) if 0 else None; q=random.Random(5); [g.cyl(.0+.62*q.random()*math.cos(a),-1.1+.62*q.random()*math.sin(a),.006,.0085,.22*q.uniform(.5,1.),'#4a3f4c',14) for a in np.arange(0,6.28,.35)]      # years of scorch
    g.make('Roof',dmat('DSet'),dink(),0)
    def pig(g): ball(g,0,0,.09,.075,'#8a8aa8',12,.8); ball(g,0,-.075,.165,.038,'#6a7a9a',10); g.cyl(0,-.11,.158,.165,.006,'#ffc93a',6); g.box(-.03,.03,.05,.15,.08,.10,'#6a6a8a'); [g.box(s*.025-.004,s*.025+.004,-.004,.004,0,.04,'#e2574c') for s in (-1,1)]
    PG=[obj(pig,'Pig%d'%i,(x,4.09,.60)) for i,x in enumerate((-.6,-.15,1.1))]; PG[1].rotation_euler=(0,0,1.2); PG[2].rotation_euler=(0,0,-.8)
    DR=obj(lambda g:(g.box(0,.76,-.03,.0,.02,2.0,'#4a90c8'),g.box(.08,.68,-.036,-.03,.2,.9,'#3a78b0'),g.box(.08,.68,-.036,-.03,1.05,1.85,'#3a78b0'),ball(g,.67,-.06,1.0,.03,'#ffc93a',10)),'Door',DOORP)
    if SH=='RE':                              # a cloud shaped like the mountain, with two small people on it
        def cl(g):
            q=random.Random(4)
            for i in range(330): a=q.uniform(-1,1); top=(1-abs(a))**.8; z=top*q.uniform(.0,1.); rr=q.uniform(.9,1.7)*(1.15-.6*z); ball(g,a*17,q.uniform(-1,1),z*11.5,rr*1.3,'#ffffff',14,.75)
        CL=obj(cl,'Cloud',(2.,140,50)); CL.data.materials.clear(); CL.data.materials.append(CLM()); CL.visible_shadow=False; CL.scale=(1.45,1,2.3); CL.location.z=46
        def two(g):
            for x,h,c in ((-1.05,2.9,0),(1.05,3.3,0)): g.cyl(x,0,0,h*.62,.62,'#3f5a9a',12,.40); ball(g,x,0,h*.80,.62,'#3f5a9a',14)
            g.poly([(-.35,-.1,1.7),(-.35,-.1,1.95),(2.7,-.1,3.6),(2.85,-.1,3.2)],[(0,1,2,3),(3,2,1,0)],'#3f5a9a') if 0 else None
        TW=obj(two,'Two',(2.,138.5,61.6)); TW.data.materials.clear(); TW.data.materials.append(glowmat('TwM','#4f6cae',.9)[0]); TW.visible_shadow=False; TW.scale=(1.7,)*3; TW.location.z=72.5; ARM=obj(lambda g:g.cyl(0,0,0,2.6,.16,'#4f6cae',8),'Arm',(1.05,0,1.9)); ARM.parent=TW; ARM.rotation_euler=(0,.75,0); ARM.data.materials.clear(); ARM.data.materials.append(bpy.data.materials['TwM'])
    plamp('Fill',(.2,-3.0,2.2),30,'#ffe8cc',.9)
if not ROOF and not VOID:
    day_sky(); r=random.Random(9); g=G()
    g.box(-16,16,-3.0,2.6,-.12,0,'#c8bcb4'); [g.box(-16+i*.9+.01,-16+i*.9+.89,-3.0+j*.93+.01,-3.0+j*.93+.92,0,.005,r.choice(('#d0c4bc','#c8bcb4','#c0b2ac'))) for i in range(36) for j in range(6)]; g.box(-16,16,-3.18,-3.0,-.12,.02,'#a89ca0'); g.box(-16,16,-12,-3.18,-.14,-.10,'#5a5468'); [g.box(x,x+1.1,-7.1,-6.98,-.10,-.095,'#f1ede0') for x in np.arange(-16,16,2.2)]
    SIG=[]; NM=('DONUTS','BOOKS',"BRICK'S GYM",'RADIO','CAKES','TAXI')
    for i,x in enumerate((-13.2,-8.0,-2.6,2.9,8.1,13.2)):
        c=WALLS[(i*3+2)%8]; w=5.1; c2=CS[(i*2)%6]; dk=[k*.55 for k in T.lin(c)[:3]]; h=(7.2,8.4,7.6,9.0,7.0,8.0)[i]; g.box(x-w/2,x+w/2,2.75,7,0,h,c); g.box(x-w/2,x+w/2,2.6,2.76,h-.4,h,dk); [g.box(x-w/2,x+w/2,2.735,2.75,.9+k*.32,.915+k*.32,dk) for k in range(int((h-1)/.32))]
        g.box(x-w/2+.1,x-w/2+.3,2.62,2.78,0,3.0,dk); g.box(x+w/2-.3,x+w/2-.1,2.62,2.78,0,3.0,dk); g.box(x-w/2+.3,x+.55,2.70,2.78,0,.62,dk); g.box(x-w/2+.35,x+.50,2.69,2.755,.62,2.30,'#f1ede0'); g.box(x-w/2+.43,x+.42,2.66,2.70,.70,2.22,'#ffe0a0',.35)
        for k in range(9): a=x-w/2+.62+k*.26; q=r.uniform(.18,.6); g.box(a,a+.18,2.63,2.665,.72,.72+q,CS[(k+i)%7])
        g.box(x+.85,x+1.85,2.69,2.76,0,2.30,'#f1ede0'); g.box(x+.93,x+1.77,2.66,2.70,.05,2.22,c2); g.box(x+1.02,x+1.68,2.64,2.665,1.0,2.1,'#bfe4f7',.2); ball(g,x+1.68,2.62,.95,.035,'#ffc93a',10)
        n=10; [g.poly([(x-w/2+.2+(w-.4)*k/n,2.70,3.0),(x-w/2+.2+(w-.4)*(k+1)/n,2.70,3.0),(x-w/2+.2+(w-.4)*(k+1)/n,1.75,2.50),(x-w/2+.2+(w-.4)*k/n,1.75,2.50),(x-w/2+.2+(w-.4)*k/n,1.75,2.32),(x-w/2+.2+(w-.4)*(k+1)/n,1.75,2.32)],[(0,1,2,3),(3,2,1,0),(3,2,5,4),(4,5,2,3)],c2 if k%2 else '#f7efe0') for k in range(n)]
        for z in np.arange(4.3,h-1.4,1.9):
            for k in (-1.5,0,1.5): g.box(x+k-.48,x+k+.48,2.68,2.75,z,z+1.25,'#f1ede0'); g.box(x+k-.40,x+k+.40,2.655,2.69,z+.08,z+1.17,r.choice(('#9fd0ea','#ffe2a0','#7fb0d8')),.12); g.box(x+k-.55,x+k+.55,2.55,2.75,z-.10,z,dk)
        m,e=glowmat('SigM%d'%i,CS[(i*2+1)%6],.55); b=G(); b.box(x-2.0,x+2.0,2.56,2.70,3.12,3.82,'#ffffff'); o=b.make('Sg%d'%i,m,dink(),0); o.visible_shadow=False; g.box(x-2.08,x+2.08,2.60,2.72,3.04,3.90,dk); tm,te=glowmat('SgT%d'%i,'#2a2350',1.); text('SgTx%d'%i,NM[i],.46 if len(NM[i])<8 else .40,tm,(x,2.55,3.47)); SIG.append((m,e,te))
    g.box(-16,16,2.95,7,0,6.6,'#5a4a5c')
    for x in (-7.4,-3.1,5.6): g.cyl(x,-2.6,0,3.6,.05,'#3a3f58',10); g.cyl(x,-2.6,0,.4,.10,'#3a3f58',12,.06); ball(g,x,-2.6,3.75,.19,'#ffe2a0',14); g.cyl(x,-2.6,3.92,4.0,.2,'#3a3f58',14,.04)
    g.cyl(4.6,1.9,0,.8,.24,'#5fae9f',18,.27); ring(g,4.6,1.9,.8,.28,.02,'#3a3f58','z',20,6); g.box(-6.9,-5.5,1.7,2.1,.42,.48,'#b87850'); g.box(-6.9,-5.5,2.08,2.14,.62,.95,'#b87850'); [g.box(x,x+.06,1.72,2.12,0,.44,'#3a3f58') for x in (-6.8,-5.66)]; g.cyl(-3.9,1.9,0,.62,.13,'#e2574c',16); ball(g,-3.9,1.9,.66,.13,'#e2574c',14); g.cyl(-3.9,1.72,.40,.41,.05,'#ffc93a',12)
    g.make('Street',dmat('DSet'),dink(),0); g=G(); street.car(g,0,0,'#ffc93a'); CAR=g.make('Car',dmat('DSet'),dink(),0); CAR.location=(3.6,-4.35,-.10); CAR.rotation_euler=(0,0,math.radians(90)); hm,HE=glowmat('HL','#fff6d8',0.); HB=obj(lambda g:[g.box(a-.22,a+.22,2.12,2.17,.60,.82,'#ffffff') for a in (-.62,.62)],'HLs'); HB.data.materials.clear(); HB.data.materials.append(hm); HB.parent=CAR; g=G(); street.car(g,0,0,'#5fae9f'); o=g.make('Car2',dmat('DSet'),dink(),0); o.location=(-5.8,-4.35,-.10); o.rotation_euler=(0,0,math.radians(90)); plamp('Fill',(.2,-4.,2.6),50,'#ffe0c0',1.2)
sm_,_=glowmat('Spark','#7fdcff',2.6); SK=[Wire('Sp%d'%i,9,.0024,sm_,5) for i in range(6)]
def sparks(p,t,on,R_=.10,sq=1.):
    rr=np.random.default_rng(int(t*24)//2+3)
    for w in SK:
        w.o.hide_render=on<=0 or rr.random()>on
        if not w.o.hide_render: a=V(rr.normal(size=3)).normalized()*R_*rr.uniform(.4,.8); c=V(rr.normal(size=3)).normalized()*R_; w.set(p+a,p+c,.0,V(rr.normal(size=3))*.03); q=[0.]*(len(w.me.vertices)*3); w.me.vertices.foreach_get('co',q); j=rr.normal(size=(w.n,3))*.12*R_; q=np.array(q).reshape(w.n,w.m,3)+j[:,None,:]; w.me.vertices.foreach_set('co',q.ravel()); w.me.update()
if SH in('RB',): ST=Strike([(.6,1.5,16),(.2,-.6,8),(0,-1.1,1.98)],w=.09,light=(0,-1.9,2.6),e=700)
pm=None; TE=[]
if SH in('VA','VC','VF','VG'):
    pm=pim(); VS.append(pm); NB=obj(lambda g:(g.box(-.075,.075,-.010,.010,-.10,.10,'#e2574c'),g.box(.066,.078,-.012,.012,-.10,.10,'#ffc93a'),g.box(-.070,.070,-.014,-.010,-.094,.094,'#fffdf2'),[g.box(-.055,.05,-.0150,-.014,.07-.028*k,.073-.028*k,'#4a90c8') for k in range(6)],[ring(g,-.075,0,z,.012,.0025,'#c8d4d8','y',12,5) for z in np.arange(-.085,.09,.028)]),'Note'); PC=obj(lambda g:(g.cyl(0,0,.015,.13,.006,'#ffc93a',8),g.cyl(0,0,0,.015,.001,'#f3c9a0',8,.006),g.cyl(0,0,.13,.145,.0065,'#f08ab0',8)),'Penc')
if SH in('VA','VC'):
    for i,(sk,hr,jk,bd,pt,fn) in enumerate((('#f0c4a0','#d99a3a','#8a5a9c','#5a3a70','#3f4a68',mara_hair if 0 else brick_hair),('#b87a58','#241c2c','#e08a3a','#a85a20','#4a4458',vane_hair))): v=base(sk,hr,hr,jk,bd,'#f6f4fc',pt,'#e2574c' if i else '#4a90c8','#f7efe0',fn,None,'Te%d'%i,('strings',)); slim(v,tor=.92,arm=.80,leg=.92,sh=.03); v.kk=1.05-.02*i; TE.append(v); VS.append(v)
    PAGE=obj(lambda g:(g.box(-.068,.068,-.001,.001,-.19,0,'#fffdf2'),[g.box(-.052,.05,-.0018,-.001,-.03-.027*k,-.027-.027*k,'#4a90c8') for k in range(6)]),'Page')
if SH in('VF','VG'):                          # four shoes, still smoking
    def shoe(g,c):
        ball(g,0,-.06,.052,.054,c,30,.72); ball(g,0,-.015,.056,.051,c,30,.85); ball(g,0,.045,.064,.050,c,30,.95); W_='#e6e6f2'
        for y,q in ((-.062,.058),(-.02,.054),(.02,.052),(.048,.054)): g.cyl(0,y,0,.024,q,W_,28)
        ring(g,0,.045,.106,.036,.008,W_,'z',22,8); [g.cyl(0,-.058+.022*k,.090+.005*k,.0905+.005*k,.0,W_,4) if 0 else ball(g,q*.016,-.055+.022*k,.092+.005*k,.0075,W_,10) for k in range(3) for q in (-1,0,1)]
    SHO=[obj(lambda g,c=c:shoe(g,c),'Sh%d'%i,p) for i,(c,p) in enumerate((('#4a90c8',(-.80,-.55,0)),('#4a90c8',(-.62,-.50,0)),('#e2574c',(-.22,-.42,0)),('#e2574c',(-.05,-.50,0))))]; [setattr(o,'rotation_euler',(0,0,a)) for o,a in zip(SHO,(.2,-.12,.1,-.25))]; [setattr(o,'scale',(1.35,)*3) for o in SHO]; smk,_=glowmat('Smk','#d8d4e8',.62); SM_=[Wire('Smo%d'%i,26,.0075,smk,8) for i in range(4)]; [setattr(w.o,'visible_shadow',False) for w in SM_]; [[setattr(p,'use_smooth',True) for p in o.data.polygons] for o in SHO]
if SH=='VB':
    he_ph=base('#b87a58','#241c2c','#241c2c','#e08a3a','#a85a20','#f6f4fc','#4a4458','#e2574c','#f7efe0',vane_hair,None,'Te1',('strings',)); slim(he_ph,tor=.92,arm=.80,leg=.92,sh=.03); VS.append(he_ph); PM,PE_=glowmat('Scr','#16203a',1.); PH=obj(lambda g:(g.box(-.078,.078,-.008,.008,-.15,.15,'#2a2438'),g.box(-.070,.070,-.0095,-.008,-.135,.135,'#16203a')),'Phone'); BM,BE=glowmat('BatM','#6be27a',1.4); FR=obj(lambda g:[g.box(*q,-.0110,-.0098,*z,'#ffffff') for q,z in (((-.046,.046),(.032,.036)),((-.046,.046),(.076,.080)),((-.046,-.042),(.032,.080)),((.042,.046),(.032,.080)),((.047,.054),(.047,.065)))],'BFr'); FR.data.materials.clear(); FR.data.materials.append(BM); FR.parent=PH; sc_=obj(lambda g:g.box(-.070,.070,-.0097,-.0085,-.135,.135,'#ffffff'),'Scrn'); sc_.data.materials.clear(); sc_.data.materials.append(PM); sc_.parent=PH; LV=obj(lambda g:g.box(0,.078,-.0110,-.0098,.037,.075,'#ffffff'),'BLv',(-.039,0,0)); LV.data.materials.clear(); LV.data.materials.append(BM); LV.parent=PH; TX={}
    for n in (64,78,91,100,103,107,110): TX[n]=text('Pc%d'%n,'%d%%'%n,.056,BM,(0,-.0112,-.022)); TX[n].parent=PH
if VOID:                                      # the dark room in his head: bulbs come on, one by one, to three hundred
    r=random.Random(8); PT=[(-.62,-.10,1.62),(.66,.05,1.80),(-.30,.55,2.22)]
    for i in range(297):
        while 1:
            q=V((r.uniform(-6.5,6.5),r.uniform(.8,9.),r.uniform(.3,4.6)))
            if all((q-V(a)).length>.42 for a in PT): break
        PT.append(tuple(q))
    PT=PT[:3]+sorted(PT[3:],key=lambda p:(V(p)-V((0,0,1.6))).length); GRP=[[p] for p in PT[:3]]; k=3
    for n in (4,8,14,22,32,44,56,60,57): GRP.append(PT[k:k+n]); k+=n
    BE_=[]; tops=G()
    for i,gp in enumerate(GRP):
        m,e=glowmat('Bv%d'%i,'#ffd890',.05); b=G()
        for x,y,z in gp: tops.cyl(x,y,z+.12,z+6,.004,'#3a2f4a',4); tops.cyl(x,y,z+.05,z+.13,.026,'#c9a46a',10,.020); ball(b,x,y,z-.02,.056,'#ffffff',14,1.15)
        o=b.make('Bu%d'%i,m,dink(),0); o.visible_shadow=False; c=sum((V(p) for p in gp),V((0,0,0)))/len(gp); BE_.append((e,plamp('Bl%d'%i,tuple(c) if len(gp)<2 else (c.x*.2,.3+.35*(i-3),2.7),0,'#ffd28a',.1 if len(gp)<2 else .8,shadow=False),len(gp)))
    tops.make('Tops',dmat('DSet'),dink(),0); plamp('Rim',(0,-2.4,2.4),7,'#8fa0ff',.8)
GL=plamp('Gl',(0,0,-9),0,'#8fdcff',.15,shadow=False)
GLO=bpy.data.objects['Gl']
def notebook(v,wr,t,yaw): h=HAND(v,'L',.9); NB.location=h+V((0,0,.05)); NB.rotation_euler=(math.radians(-48),0,math.radians(yaw+180)); r_=HAND(v,'R',1.); PC.location=r_+V((.003*math.sin(t*33)*wr,0,.005*math.sin(t*39)*wr-.035)); PC.rotation_euler=(.35,.45,0)
WRITE=dict(uaL=D(.42,.16,-1),faL=D(1,-.45,.42),uaR=D(.45,-.18,-1),faR=D(.95,.60,.45),fiR=.8,fiL=.4)
def walk(t,w=7.4,a=.38): s=math.sin(t*w); return dict(thL=D(.02+a*s,.12,-1),shL=D(-.14-.10*s,.03,-1),thR=D(.02-a*s,-.12,-1),shR=D(-.14+.10*s,-.03,-1),uaL=D(-.30*s,.28,-1),faL=D(.35-.25*s,.0,-1),uaR=D(.30*s,-.28,-1),faR=D(.35+.25*s,.0,-1))
def frame(f):
    t=f/FPS; k=ez(f/N); br=.7*math.sin(t*2.3); T_=T0+t; bl=lambda ts:1. if any(a<=t<a+.11 for a in ts) else 0.; sparks(V((0,0,-9)),t,0); GL.energy=0
    if ROOF: DR.rotation_euler=(0,0,0)
    if SH=='RA':                              # out of the door and to his usual spot
        w=ez((t+.35)/2.7); DR.rotation_euler=(0,0,-1.7*(1-ez((t-1.7)/.8))); x,y=lp(2.70,.0,w),lp(1.35,-1.1,w); on=1-ez((t-2.2)/.25); q=mixp(P(STD,head=(-4,0,0)),P(P(),**walk(t),head=(2,0,0),spine=(4,0,0)),on); q=mixp(q,P(STD,head=(-24,0,0),spine=(-4,0,0)),ez((t-2.5)/.4)); he.set(q,(x,y,0),lp(-48,0,ez((t-2.05)/.35))); mood(he,'calm' if t<2.6 else 'flat',blink=bl((1.2,2.45))); c_=V((lp(-1.9,-1.5,k),lp(-5.0,-4.6,k),1.35)); return c_,look(c_,(lp(1.1,.1,ez(t/2.6)),0,lp(1.20,1.40,k))),lp(27,30,k),4.4,5.
    if SH=='RB':
        u=t-.62; ST.upd(u,.29); hit=ez(u/.06)*(1-ez((u-.32)/.25)); q=mixp(P(STD,head=(-24,0,0),spine=(-4,0,0)),P(STD,uaL=D(.1,.9,-.35),faL=D(.2,.8,.5),uaR=D(.1,-.9,-.35),faR=D(.2,-.8,.5),fiL=.0,fiR=.0,head=(-30,0,0),spine=(-8,0,0)),hit); q=mixp(q,P(STD,head=(6,0,-18),uaR=D(.35,-.35,-1),faR=D(.85,.2,.7),fiR=.1),ez((u-.75)/.35)); he.set(q,(0,-1.1,0),0); mood(he,'flat' if u<0 else 'shock' if u<.36 else 'sleepy' if u<.9 else 'shy',blink=1. if .36<u<.52 else bl((2.3,))); p=(HAND(he,'L')+HAND(he,'R'))/2; sparks(V((0,-1.1,1.3)),t,.8*(u>0)*(1-ez((u-.9)/.6)),.42); [setattr(o,'location',(o.location.x,4.09+6*max(0,u-.05)**1.2,.60+5*max(0,u-.05))) for o in PG]; sh=.03*math.sin(t*70)*max(0,1-u/.4) if u>0 else 0; c_=V((lp(.9,.8,k)+sh,lp(-4.6,-4.3,k),.95)); return c_,look(c_,(0,-1.1,lp(1.55,1.35,ez((u-.4)/.6))),sh*20),lp(28,31,ez((u-.4)/.8)),3.4,5.
    if SH in('RC','RD','RE'):                 # the bench.  nobody sees this part
        hp=P(head=(8,0,0),spine=(10+br,0,0),chest=(4,0,0),uaL=D(.55,.22,-1),faL=D(.95,-.40,-.25),uaR=D(.55,-.22,-1),faR=D(.95,.40,-.25),fiL=.45,fiR=.45,**SIT); LOC=(0,.80,SITZ)
        if SH=='RC' and os.environ.get('SIDE'): he.set(hp,LOC,0); print('FOOT',[tuple(round(x,2) for x in rpt(he,b,0)) for b in ('thigh.L','shin.L','foot.L') if b in he.M],list(he.M)[:30]); return V((2.4,-1.2,.8)),look(V((2.4,-1.2,.8)),(0,.6,.7)),35,3,8
        if SH=='RC': he.set(P(hp,head=(8-10*ez((t-1.6)/1.),0,0)),LOC,0); mood(he,'calm' if t<1.5 else 'soft' if t<3 else 'sad',blink=bl((1.1,3.2))); c_=V((lp(1.0,.3,k),lp(-4.3,-3.5,k),lp(1.6,1.25,k))); return c_,look(c_,(0,.8,lp(1.50,1.18,k))),lp(22,29,k),4.2,5.
        if SH=='RD': u=ez((t-.3)/.7); hh=.045*damp(t-1.0,2.2,2.); he.set(P(hp,uaR=mixp(P(uaR=D(.55,-.22,-1)),P(uaR=D(.45,-.75,-.30-.0)),u)['uaR'] if 0 else D(lp(.55,.42,u),lp(-.22,-.72,u),lp(-1,-.22+hh,u)),faR=D(lp(.95,.95,u),lp(.40,-.10,u),lp(-.25,.0,u)),fiR=lp(.45,.0,u),head=(lp(8,-2,u),0,lp(0,24,u))),LOC,0); mood(he,'soft' if t<1.4 else 'smile',blink=bl((.5,1.9))); c_=V((lp(-.20,-.12,k),lp(-1.95,-1.75,k),1.50)); return c_,look(c_,(-.10,.8,1.35)),lp(31,33,k),2.6,3.2
        he.set(P(hp,head=(-14,0,0),spine=(2+br,0,0)),(0,.80,SITZ),180); mood(he,'soft'); CL.location.x=lp(-9.,-11.,k); TW.location.x=CL.location.x; c_=V((lp(-.25,-.15,k),lp(-2.7,-2.4,k),lp(1.25,1.2,k))); return c_,look(c_,(lp(.45,.38,k),20,lp(7.6,8.2,k))),lp(29,31,k),30,9.
    if SH=='RF':                              # a spark leaves his palm and goes off over the city
        q_=ez((t-1.05)/.7); he.set(P(head=(lp(18,-12,q_),0,lp(8,-30,q_)),spine=(8-6*q_+br,0,0),chest=(3,0,0),uaL=D(.40,.25,-1),faL=D(.9,-.3,-.3),uaR=D(.62,-.12,-.72),faR=D(.95,.30,.42),fiL=.4,fiR=.05,**SIT),(0,.80,SITZ),0); h=HAND(he,'R',1.)+V((0,-.02,.07)); a=max(0,t-.95); p=h+V((1.3*a**1.6,1.1*a**1.5,.75*a+.10*math.sin(a*9))); sparks(p,t,.95,.055); GLO.location=p+V((0,-.08,0)); GL.energy=1.6; mood(he,'focus' if t<1. else 'worried' if t<1.7 else 'scared',look=0,blink=bl((.6,))); c_=V((lp(-.55,-.60,k),lp(-1.35,-1.55,k),lp(1.60,1.64,k))); return c_,look(c_,(lp(-.05,.12,k),.6,lp(1.38,1.50,k))),lp(32,29,k),1.9,3.
    if SH=='RG':                              # back down, a little too fast
        w=t/N*24; on=ez((t+.5)/2.7); x,y=lp(.1,2.70,on),lp(.05,1.55,on); DR.rotation_euler=(0,0,-1.75*ez((t-1.0)/.5)); he.set(P(P(),**walk(t,10.5,.46),head=(2,0,-60*ez((t-.7)/.3)*(1-ez((t-1.4)/.3))),spine=(9,0,0)),(x,y,0),lp(118,150,on)); mood(he,'scared',blink=bl((.5,1.9))); c_=V((lp(4.0,3.7,k),lp(-2.7,-2.9,k),1.5)); return c_,look(c_,(lp(.9,2.5,ez(t/2.2)),1.1,1.25)),lp(27,29,k),4.4,5.
    if SH=='VA':                              # slowly
        a=ez((t-.75)/1.6); v,w=TE; rset(w,P(STD,uaL=D(.45,.20,-.9),faL=D(1,-.45,.50),uaR=D(.45,-.20,-.9),faR=D(1,.45-.0*a,.50+.75*a),fiL=.6,fiR=.75,head=(8,0,0)),(-.10,-.20,0),14); nl=HAND(w,'L',.95); nr=HAND(w,'R',.95); NB.location=nl+V((-.075,-.02,.05)); NB.rotation_euler=(-.25,0,.24); PAGE.location=NB.location+V((-.02-.12*a,-.03,.10+.20*a)); PAGE.rotation_euler=(-.25+.2*a,.9*a*.35,.24); mood(w,'happy',blink=bl((1.2,))); rset(v,P(STD,head=(6,0,-24),uaR=D(.2,-.4,-1),faR=D(.5,.6,-.2)),(.62,.05,0),-6); mood(v,'happy',blink=bl((.6,2.0))); PC.location=(0,0,-50); rset(pm,P(P(),**SQ,uaL=D(.62,.22,.25),faL=D(.8,.0,.8),uaR=D(.62,-.22,.25),faR=D(.8,.0,.8),fiL=.05,fiR=.05,head=(-18,0,0)),(-.98,-.42,.03*abs(math.sin(t*8))),66,ground=False); mood(pm,'worried' if t<1. else 'sad',blink=bl((1.6,))); he.set(STD,(0,0,-60),0); c_=V((lp(-.72,-.58,k),lp(-2.75,-2.35,k),1.30)); return c_,look(c_,(lp(-.16,-.18,k),0,lp(1.33,1.40,k))),lp(29,33,k),2.5,3.4
    if SH=='VB':
        v=he_ph; rset(v,P(STD,uaR=D(.50,-.12,-.85),faR=D(1,.35,.62),fiR=.55,head=(16,0,-6)),(0,0,0),0); mood(v,'happy' if t<.8 else 'puzzled' if t<1.45 else 'scared'); he.set(STD,(0,0,-60),0); h=HAND(v,'R',.95); PH.location=h+V((.03,-.055,.10)); PH.rotation_euler=(-.10,0,.0); n=64 if t<.25 else 78 if t<.45 else 91 if t<.65 else 100 if t<1.35 else 103 if t<1.5 else 107 if t<1.65 else 110; [setattr(o,'hide_render',q!=n) for q,o in TX.items()]; LV.scale=(min(n,112)/100,1,1); hot=max(0,(n-100)/10); PE_.inputs[1].default_value=1+3*hot; BE.inputs[1].default_value=1.4+4*hot; BE.inputs[0].default_value=[a+(b-a)*hot for a,b in zip(T.lin('#6be27a'),T.lin('#ffffff'))]; sparks(PH.location+V((0,-.02,0)),t,.8*(t>1.35),.17); p=PH.location; c_=V((p.x+lp(.10,.04,k),p.y-lp(.74,.58,k),p.z+.06)); return c_,look(c_,(p.x,p.y,p.z+.02)),40,lp(.74,.58,k),3.2
    if SH=='VC':                              # every sign burns white, a car starts by itself
        a=ez((t-.15)/.7); fl=(.75+.25*(int(t*24)%3>0)); [(e.inputs[1].__setattr__('default_value',.55+7*a*fl),e.inputs[0].__setattr__('default_value',[q+(1-q)*.8*a for q in T.lin(CS[(i*2+1)%6])[:3]]+[1.])) for i,(m,e,te) in enumerate(SIG)]; HE.inputs[1].default_value=9*ez((t-.7)/.08); CAR.location.z=-.10+.012*math.sin(t*60)*(t>.7); tr=.012*math.sin(t*55); he.set(P(STD,uaL=D(.16,.42,-1),faL=D(.5,.05+tr*4,-1),uaR=D(.16,-.42,-1),faR=D(.5,-.05-tr*4,-1),fiL=1.,fiR=1.,head=(10,0,0),spine=(4+br,0,0)),(0,-1.4,0),0); mood(he,'mad',blink=0.); p=HAND(he,'L') if int(t*12)%2 else HAND(he,'R'); sparks(p,t,.95,.13); GLO.location=(0,-2.0,1.2); GL.energy=9*a; v,w=TE; rset(w,P(STD,uaL=D(.4,.5,-.3),faL=D(.6,.4,.8),uaR=D(.4,-.5,-.3),faR=D(.6,-.4,.8),head=(-6,0,0)),(1.35,.75,0),-36); mood(w,'scared'); rset(v,P(STD,uaL=D(.3,.5,-.5),faL=D(.6,.2,.9),head=(-6,0,0)),(2.0,.95,0),-50); mood(v,'shock'); rset(pm,P(STD,head=(-14,0,0)),(-1.15,.35,0),36); mood(pm,'shock'); NB.location=(.9,.2,.02); NB.rotation_euler=(-1.5,0,.6); PC.location=PAGE.location=(0,0,-50); PAGE.location=(.6,.0,.02); PAGE.rotation_euler=(-1.5,0,-.4); c_=V((lp(-.7,-.6,k),lp(-5.6,-5.0,k),lp(.85,.95,k))); return c_,look(c_,(.25,0,lp(1.62,1.60,k))),lp(24,26,k),4.,6.
    if SH=='VD':                              # he shuts his eyes
        [e.inputs[1].__setattr__('default_value',5*(1-.0*t)) for m,e,te in SIG]; tr=.010*math.sin(t*50)*(1-.5*k); c=ez((t-.45)/.12); he.set(P(STD,head=(6+tr*60,0,0),spine=(4+br,0,0),uaL=D(.45,.25,-.95),faL=D(1,-.42+tr*3,.35),uaR=D(.45,-.25,-.95),faR=D(1,.42-tr*3,.35),fiL=.75,fiR=.75),(0,-1.4,0),0); mood(he,'mad' if t<.45 else 'hurt',blink=c); p=(HAND(he,'L')+HAND(he,'R'))/2; sparks(p,t,.85*(1-.5*k),.16); GLO.location=p+V((0,-.2,.1)); GL.energy=4*(1-.4*k); c_=V((lp(.12,.06,k),lp(-3.35,-2.85,k),1.55)); return c_,look(c_,(0,-1.4,lp(1.42,1.55,k))),lp(33,37,k),lp(1.95,1.45,k),2.8
    if VOID:                                  # one.  two.  three ... three hundred
        ts=[1.02,1.52,2.02]+[2.95+.24*i for i in range(9)]; nl=0
        for i,(e,l,n) in enumerate(BE_): a=ez((t-ts[i])/.10); a*=1+.5*max(0,1-abs(t-ts[i]-.12)/.15); e.inputs[1].default_value=.05+2.4*a; l.energy=(9 if n<2 else 5)*a
        q=P(STD,head=(4-5*ez((t-3)/2),0,0),spine=(3+br,0,0),uaL=D(.40,.22,-1),faL=D(1,-.50,-.05),uaR=D(.40,-.22,-1),faR=D(1,.50,-.05),fiL=.15,fiR=.15); he.set(q,(0,0,0),0); op=t>N/24-.55; mood(he,'hurt' if t<1.5 else 'calm' if t<4.4 else 'soft',blink=0. if op else 1.); w=ez((t-2.4)/2.6); c_=V((lp(.0,.0,w),lp(-1.75,-4.3,w),lp(1.62,1.72,w))); return c_,look(c_,(0,0,lp(1.62,1.72,w))),lp(33,25,w),lp(1.7,4.2,w),lp(2.2,6.,w)
    if SH in('VF','VG'):
        for i,w in enumerate(SM_):
            b=SHO[i].location+V((0,.05,.15)); w.set(b,b+V((.03,0,.52)),0,V((0,0,0))); q=[0.]*(len(w.me.vertices)*3); w.me.vertices.foreach_get('co',q); q=np.array(q).reshape(w.n,w.m,3); u=np.linspace(0,1,w.n)[:,None]; c=q.mean(1,keepdims=True); q=c+(q-c)*(np.sin(math.pi*np.clip(u*.92+.05,0,1))**.7*1.5)[:,:,None]; q[:,:,0]+=.075*u*np.sin(u*9-t*3.2+i*1.7); w.me.vertices.foreach_set('co',q.ravel()); w.me.update()
        if SH=='VF':
            z=ez((t-1.7)/.8); he.set(P(STD,head=(22,0,16),spine=(6+br,0,0)),(.62,.95,0),-20); mood(he,'puzzled' if t<2.6 else 'shy',blink=bl((2.0,3.4))); rset(pm,P(P(),**{**SQ,**WRITE},head=(22-14*ez((t-2.8)/.4),0,-20)),(-.55,.85,0),14); mood(pm,'shock' if t<2.6 else 'focus',blink=bl((2.2,3.5))); notebook(pm,1. if t>2.9 else 0,t,14); c_=V((lp(-.75,-.35,z),lp(-1.55,-3.9,z),lp(.38,1.25,z))); return c_,look(c_,(lp(-.42,.02,z),lp(-.46,.6,z),lp(.10,.80,z))),lp(36,29,z),lp(1.12,3.6,z),4.
        he.set(P(STD,head=(16,0,40)),(.52,.95,0),-24); mood(he,'shy'); rset(pm,P(P(),**{**SQ,**WRITE},head=(6-12*ez(t/.4),0,0)),(-.35,.75,0),6); mood(pm,'proud',blink=bl((.9,))); talk(pm,'P',T_); notebook(pm,1. if t>.9 else 0.,t,6); c_=V((lp(-.52,-.48,k),lp(-.72,-.62,k),1.14)); return c_,look(c_,(-.30,.75,1.12)),lp(36,38,k),1.45,2.8
go(SH,N,frame,VS)
