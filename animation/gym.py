# Thursdays: Brick's gym and the machine that measures grip.  python gym.py <shot> f0 f1 step pct samples outdir
from cast3 import *; from kit2 import *; from detail import *; from face import *
SH=sys.argv[1]; EDGE=dict(MA=(326.30,331.10),MB=(331.10,335.80),MC=(335.80,339.70),MD=(339.70,343.60),ME=(343.60,346.90),MF=(346.90,350.25),MG=(350.25,353.20),MH=(353.20,355.0),MI=(355.0,358.10)); a_,b_=EDGE[SH]; T0=round(a_*24)/24; N=round(b_*24)-round(a_*24)
start((-.55,-.55,.60),sun=4.0,sky=.50,scol='#ffe2b8',wcol='#8f9fd8',hcol='#c9bcd4',gcol='#8a6a70')
DK='#2f2b40'; ST_='#c8d4d8'; CS=['#e2574c','#ffc93a','#5fae9f','#4a90c8','#f08ab0','#8a5a9c']; PX,PY=1.05,1.75            # where the grip machine stands
def bell(g,x,y,z,c,s=1.,ax='x'):          # dumb-bell lying along x
    g.box(x-.07*s,x+.07*s,y-.013,y+.013,z-.013,z+.013,ST_); [g.box(x+e*.10*s-.035*s,x+e*.10*s+.035*s,y-.05*s,y+.05*s,z-.05*s,z+.05*s,c) for e in (-1,1)]; [g.box(x+e*.142*s-.008,x+e*.142*s+.008,y-.035*s,y+.035*s,z-.035*s,z+.035*s,DK) for e in (-1,1)]
def plate(g,x,y,z,R,c):
    n=26; P_=[(xx,y+R*math.cos(6.2832*k/n),z+R*math.sin(6.2832*k/n)) for xx in (x-.025,x+.025) for k in range(n)]; g.poly(P_,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],c); ring(g,x-.027,y,z,R*.72,.008,'#f1ede0','x',26,5) if 0 else None
def gym(g):
    r=random.Random(3)
    for i in range(9):
        for j in range(9): x,y=-4.5+i,-5.5+j; g.box(x+.008,x+.992,y+.008,y+.992,-.05,0,('#4a4660','#565270')[(i+j)%2])
    g.box(-4.5,4.5,-5.5,3.5,-.12,-.05,'#2a2738'); 
    for j in range(22):                       # brick wall, brick by brick
        z=j*.145
        for i in range(27): x=-4.5+i*.34-(.17 if j%2 else 0); a,b=max(-4.5,x+.006),min(4.5,x+.334); (g.box(a,b,2.98,3.0+.05,z+.006,z+.139,r.choice(('#b8624c','#c06a52','#a85a48','#b0604e','#c47458'))) if b>a else None)
    g.box(-4.5,4.5,3.0,3.1,0,3.2,'#6a4a4c'); g.box(-4.6,-4.5,-5.5,3.1,0,3.2,'#d8c4a0'); g.box(4.5,4.6,-5.5,3.1,0,3.2,'#d8c4a0'); g.box(-4.5,-4.48,-5.5,3.,0,1.0,'#c8584a'); g.box(4.48,4.5,-5.5,3.,0,1.0,'#c8584a'); g.box(-4.5,4.5,2.94,2.985,0,.14,DK)
    [g.box(-4.6,4.6,y,y+.14,3.06,3.22,DK) for y in (-3.6,-1.6,.4,2.4)]; [(g.box(x-.6,x+.6,y-.08,y+.08,2.90,2.97,'#f1ede0'),g.box(x-.55,x+.55,y-.05,y+.05,2.88,2.90,'#fff6d8',1.)) for x in (-2.4,.2,2.8) for y in (-.6,1.4)]
    g.box(-4.485,-4.44,-2.6,1.7,1.15,2.55,DK); g.box(-4.445,-4.43,-2.52,1.62,1.23,2.47,'#a8cfe0')                         # mirror
    # dumb-bell rack under it
    for z in (.35,.75): g.box(-4.35,-3.80,-2.4,1.5,z,z+.04,DK); [(g.box(-4.2,-3.95,-2.2+k*.34-.05,-2.2+k*.34+.05,z+.05,z+.15,CS[(k+int(z*10))%6]),g.box(-4.36,-4.26,-2.2+k*.34-.075,-2.2+k*.34+.075,z+.04,z+.19,CS[(k+int(z*10))%6]),g.box(-3.90,-3.80,-2.2+k*.34-.075,-2.2+k*.34+.075,z+.04,z+.19,CS[(k+int(z*10))%6])) for k in range(11)]
    [g.box(-4.3,-3.85,y-.04,y+.04,0,.8,DK) for y in (-2.35,-.45,1.45)]
    # squat rack and barbell
    [g.box(x-.05,x+.05,y-.05,y+.05,0,2.4,'#e2574c') for x in (-2.95,-1.65) for y in (1.55,2.45)]; g.box(-3.0,-1.6,1.50,1.60,2.32,2.42,'#e2574c'); g.box(-3.0,-1.6,2.40,2.50,2.32,2.42,'#e2574c'); g.box(-3.45,-1.15,1.455,1.485,1.385,1.415,ST_); [plate(g,x,1.47,1.40,R,c) for x,R,c in ((-3.18,.30,'#ffc93a'),(-3.26,.24,'#4a90c8'),(-1.42,.30,'#ffc93a'),(-1.34,.24,'#4a90c8'))]; [g.box(x-.07,x+.07,1.42,1.56,1.30,1.36,DK) for x in (-2.95,-1.65)]
    # juice bar with the blender he comes to mend
    g.box(2.75,4.4,1.55,2.05,0,1.02,'#5fae9f'); g.box(2.68,4.45,1.48,2.10,1.02,1.08,'#8a5a4a'); [g.box(2.85+.39*k,3.17+.39*k,1.535,1.55,.12,.90,'#4f9a8c') for k in range(4)]; g.box(2.9,4.3,2.80,2.98,1.75,1.79,'#8a5a4a'); [g.cyl(3.0+.17*k,2.88,1.79,1.79+q,.05,CS[(k*2)%6],14) for k,q in enumerate((.2,.26,.2,.23,.28,.2,.25))]; [ball(g,3.9+.11*k,1.72,1.13,.055,c,12) for k,c in enumerate(('#e2574c','#ffc93a','#e08a3a'))]; g.cyl(4.05,1.90,1.08,1.30,.07,'#f1ede0',16)
    # heavy bag, bench, kettlebells, ball, towels
    g.cyl(-.55,.35+2.15,1.0,2.05,.19,'#e2574c',20) ; g.cyl(-.55,2.5,1.45,1.55,.195,'#f1ede0',20); [g.cyl(-.55+a,2.5+b,2.05,2.9,.008,ST_,5) for a,b in ((.1,0),(-.1,0),(0,.1))]
    g.box(-3.0,-1.7,-.55,-.15,.40,.50,'#3a3f58'); [g.box(x-.04,x+.04,-.5,-.2,0,.40,ST_) for x in (-2.8,-1.9)]
    for k,(x,c) in enumerate(((.05,'#4a90c8'),(.40,'#ffc93a'))): ball(g,x,2.62,.11,.11,c,16); ring(g,x,2.62,.24,.065,.016,DK,'y',18,8)
    g.box(3.3,4.1,-1.6,-1.0,0,.42,'#d9a066'); g.box(3.42,3.98,-1.52,-1.08,.42,.76,'#c98a5a'); g.box(3.45,3.95,-1.603,-1.598,.12,.30,'#e2574c'); g.box(2.3,2.62,2.55,2.9,0,.55,'#d9a066'); [g.box(2.32,2.60,2.57,2.88,.55+.06*k,.60+.06*k,c) for k,c in enumerate(('#f1ede0','#5fae9f','#f1ede0'))]
    # posters
    for x,z,w,h,c,c2 in ((-3.9,2.1,.34,.48,'#ffc93a','#e2574c'),(2.05,2.15,.36,.50,'#4a90c8','#ffc93a')): g.box(x-w,x+w,2.955,2.985,z-h,z+h,DK); g.box(x-w+.025,x+w-.025,2.945,2.956,z-h+.025,z+h-.025,c); ball(g,x,2.945,z+.20,.10,'#e8b08c',14,1.) if 0 else None; disc(g,x,2.940,z+.20,.095,c2); g.box(x-.20,x+.20,2.938,2.945,z-.16,z+.06,c2); [g.box(x+e*.24-.045,x+e*.24+.045,2.938,2.945,z-.05,z+.24,c2) for e in (-1,1)]
    # the empty wall socket, low, beside the machine
    g.box(PX+.62,PX+.78,2.955,2.985,.36,.52,'#f7f3ea'); disc(g,PX+.70,2.953,.44,.052,'#e0dad0',22); [g.cyl(PX+.70+e*.018,2.950,.434,.446,.006,DK,8) for e in (-1,1)]
def machine(g):                           # red cabinet, silver handle, a face that lights up
    x,y=PX,PY; g.box(x-.30,x+.30,y-.22,y+.24,0,.16,DK); g.box(x-.24,x+.24,y-.16,y+.20,.16,1.18,'#c8372f'); g.box(x-.27,x+.27,y-.19,y+.22,1.14,1.20,'#ffc93a'); g.box(x-.30,x+.30,y-.12,y+.20,1.20,1.86,'#c8372f'); [g.box(x+e*.30-.015,x+e*.30+.015,y-.14,y+.21,1.20,1.86,'#ffc93a') for e in (-1,1)]; g.box(x-.24,x+.24,y-.135,y-.12,1.40,1.72,'#1a1626'); g.box(x-.20,x+.20,y-.17,y-.158,.26,.86,'#e2574c'); [ball(g,x-.24+.08*k,y-.13,1.80,.017,'#fff2b8',10) for k in range(7)]
    g.box(x-.05,x+.05,y-.30,y-.12,1.21,1.25,ST_); [g.box(x+e*.10-.014,x+e*.10+.014,y-.32,y-.29,1.12,1.34,ST_) for e in (-1,1)]; g.cyl(x-.115,y-.305,1.325,1.35,.02,ST_,8); g.box(x-.115,x+.115,y-.322,y-.288,1.325,1.352,ST_); g.box(x-.115,x+.115,y-.322,y-.288,1.105,1.132,DK)
    # the cable: out of the back, along the floor, and nowhere
    P_=[(x+.20,y+.24,.08),(x+.36,y+.40,.012),(x+.52,y+.30,.012),(x+.66,y+.42,.012),(x+.58,y+.62,.012),(x+.46,y+.74,.012),(x+.52,y+.90,.012),(x+.64,y+.92,.012)]; Q=[]
    for i in range(len(P_)-1):
        p0,p1,p2,p3=[V(P_[min(max(j,0),len(P_)-1)]) for j in (i-1,i,i+1,i+2)]
        for q in range(8): u=q/8; Q.append(.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3))
    n=8; vv=[]; ff=[]
    for i,p in enumerate(Q):
        d=(Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]).normalized(); s_=d.cross(V((0,0,1))).normalized(); w_=s_.cross(d); vv+=[tuple(p+s_*.011*math.cos(6.2832*k/n)+w_*.011*math.sin(6.2832*k/n)) for k in range(n)]
    g.poly(vv,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(Q)-1) for k in range(n)],'#ffc93a'); e=Q[-1]; g.box(e.x-.005,e.x+.065,e.y-.030,e.y+.030,0,.045,'#f7f3ea'); [g.box(e.x+.065,e.x+.105,e.y+q-.005,e.y+q+.005,.018,.027,'#e2b04a') for q in (-.014,.014)]
day_sky(); g=G(); gym(g); g.make('Gym',dmat('DSet'),dink(),0); g=G(); machine(g); g.make('Mach',dmat('DSet'),dink(),0); g=G(); g.box(-4.6,4.6,-5.5,3.1,3.2,3.28,'#e8dcc8'); obj(lambda g:(g.box(-4.6,4.6,-5.7,-5.6,0,3.2,'#d8c4a0'),g.box(-4.6,4.6,-5.6,-5.58,0,1.0,'#c8584a'),[(g.box(x-.7,x+.7,-5.6,-5.55,1.3,2.6,DK),g.box(x-.63,x+.63,-5.56,-5.54,1.37,2.53,c)) for x,c in ((-3.,'#bfe4f7'),(-.8,'#bfe4f7'),(3.,'#ffc93a'))],g.box(.5,1.6,-5.6,-5.55,0,2.2,'#4a90c8')),'FrontW').visible_shadow=False; shl=g.make('Ceil',dmat('DSet'),dink(),0); shl.visible_shadow=False
tb=T.flat('SgB','#ffc93a'); text('Nm',"BRICK'S",.46,tb,(.30,2.965,2.52)); text('Nm2','NO PAIN  NO SMOOTHIE',.12,T.flat('SgW','#f7efe0'),(.30,2.965,2.18)); text('Grip','GRIP',.15,T.flat('SgG','#ffc93a'),(PX,PY-.172,.70)); text('Grip2','$4',.15,T.flat('SgG2','#f7efe0'),(PX,PY-.172,.45))
plamp('Fill',(.4,-3.0,2.5),58,'#ffe8cc',1.1); plamp('Fl2',(-2.2,-.8,2.6),30,'#ffe8cc',.8); plamp('Fl3',(3.2,-.6,2.6),26,'#ffe8cc',.8)
LED,LE_=glowmat('Led','#ff5a3a',2.2); NUM={n:text('N%d'%n,'%02d'%n,.27,LED,(PX,PY-.140,1.555)) for n in (0,4,9,12,15,17,18,19)}
BLN=obj(lambda g:(g.cyl(0,0,0,.13,.085,'#e2574c',20,.07),g.cyl(0,0,.13,.16,.06,ST_,18),g.cyl(0,0,.16,.38,.062,'#cfe6ee',20,.085),g.cyl(0,0,.38,.41,.088,DK,20),g.cyl(0,-.077,.055,.06,.0,'#ffc93a',4) if 0 else g.box(-.022,.022,-.088,-.078,.045,.085,'#ffc93a'),g.cyl(0,0,.18,.29,.058,'#f08ab0',18,.074)),'Blend',(3.15,1.72,1.08))
sm_,_=glowmat('Spark','#7fdcff',2.6); SK=[Wire('Sp%d'%i,9,.0022,sm_,5) for i in range(5)]
def sparks(p,t,on,R_=.10):
    rr=np.random.default_rng(int(t*24)//2+5)
    for w in SK:
        w.o.hide_render=on<=0 or rr.random()>on
        if not w.o.hide_render: a=V(rr.normal(size=3)).normalized()*R_*rr.uniform(.4,.8); c=V(rr.normal(size=3)).normalized()*R_; w.set(p+a,p+c,.0,V(rr.normal(size=3))*.03); q=[0.]*(len(w.me.vertices)*3); w.me.vertices.foreach_get('co',q); j=rr.normal(size=(w.n,3))*.12*R_; q=np.array(q).reshape(w.n,w.m,3)+j[:,None,:]; w.me.vertices.foreach_set('co',q.ravel()); w.me.update()
he=Volt(); he.kk=1.; VS=[he]; bk=pm=None; GY=[]
if SH in('MA','MB','MC','MD','ME','MF'): bk=brick(); VS.append(bk)
if SH in('MF','MG','MI'): pm=pim(); VS.append(pm)
if SH in('MA','MF','MI'):
    for i,(sk,hr,jk,pt,fn) in enumerate((('#8a5a44','#241c2c','#ffc93a','#4a4458',vane_hair),('#f0c4a0','#a8553a','#5fae9f','#3f4a68',mara_hair))): v=base(sk,hr,hr,jk,jk,'#f6f4fc',pt,'#f7efe0','#e2574c',fn,None,'Gy%d'%i,('strings','hood')); slim(v,tor=(1.02,.80)[i],arm=(1.05,.66)[i],leg=(1.,.82)[i],sh=.02); v.kk=(1.02,.96)[i]; GY.append(v); VS.append(v)
if SH=='MF': PH=obj(lambda g:(g.box(-.15,.15,-.008,.008,-.078,.078,DK),disc(g,.11,.0095,.045,.016,'#9fd0ea',14)),'Phone')
if pm: NB=obj(lambda g:(g.box(-.075,.075,-.010,.010,-.10,.10,'#e2574c'),g.box(.066,.078,-.012,.012,-.10,.10,'#ffc93a'),[ring(g,-.075,0,z,.012,.0025,ST_,'y',12,5) for z in np.arange(-.085,.09,.028)]),'Note')
if SH in('MB','MC'): BILL=obj(lambda g:g.box(-.075,.075,-.001,.001,-.035,.035,'#8fc48a'),'Bill'); q=text('BT','4',.05,T.flat('BInk','#3f7a4a'),(0,-.0016,0)); q.parent=BILL
HAND=lambda v,s='R',a=.9: rpt(v,'hand.'+s,a); STD=P(P(),**SQ,uaL=D(.10,.32,-1),faL=D(.35,.0,-1),uaR=D(.10,-.32,-1),faR=D(.35,.0,-1),fiL=.4,fiR=.4); HIPS=dict(uaL=D(-.15,.95,-.75),faL=D(.45,-1,-.45),uaR=D(-.15,-.95,-.75),faR=D(.45,1,-.45),fiL=.7,fiR=.7); XARM=dict(uaL=D(.45,.25,-.9),faL=D(.62,-1,.12),uaR=D(.45,-.25,-.9),faR=D(.72,1,.02),fiL=.6,fiR=.6)
GRIP=dict(uaR=D(.52,-.05,-.62),faR=D(1,.28,.02),fiR=1.,uaL=D(.05,.45,-1),faL=D(.4,.10,-.7),fiL=.9); VP=(PX+.02,PY-.86,0)       # at the machine, facing it (rot 180)
def num(n): [setattr(o,'hide_render',q!=n) for q,o in NUM.items()]
def laugh(t,i): return dict(head=(-10+5*math.sin(t*13+i),0,3*math.sin(t*5+i)),spine=(-3+3*math.sin(t*13+i),0,0),chest=(2*math.sin(t*13+i),0,0))
def frame(f):
    t=f/FPS; k=ez(f/N); br=.7*math.sin(t*2.3); T_=T0+t; bl=lambda ts:1. if any(a<=t<a+.11 for a in ts) else 0.; sparks(V((0,0,-9)),t,0); num(0)
    if SH=='MA':                              # Thursday.  he is only here for the blender
        w=ez(t/2.3); on=1-ez((t-2.0)/.3); s=math.sin(t*7.4)*on; x,y=lp(-.4,3.12,w),lp(-1.9,.98,w); q=P(STD,thL=D(.02+.36*s,.12,-1),shL=D(-.10-.10*s,.03,-1),thR=D(.02-.36*s,-.12,-1),shR=D(-.10+.10*s,-.03,-1),uaL=D(-.25*s,.28,-1),uaR=D(.25*s,-.28,-1),spine=(4+br,0,0),head=(0,0,0)); tap=ez((t-3.0)/.2)*(1-ez((t-3.5)/.25)); q=mixp(q,P(STD,uaR=D(.52,-.10,-.75),faR=D(1,.1,.12),fiR=.2,head=(12,0,0)),ez((t-2.6)/.35)); he.set(q,(x,y,0),lp(128,180-36*ez((t-3.6)/.4),ez((t-1.9)/.5))); mood(he,'calm' if t<3.7 else 'smile',blink=bl((1.5,4.2))); sparks(V((3.15,1.72,1.38)),t,.9*tap,.13); BLN.rotation_euler=(0,0,.06*math.sin(t*70)*(t>3.15)); 
        c1=.5+.5*math.sin(t*3.4); rset(GY[0],P(STD,uaL=D(.25,.35,-1),faL=D(lp(.4,.55,c1),0,lp(-1,1.1,c1)),uaR=D(.25,-.35,-1),faR=D(lp(.55,.4,c1),0,lp(1.1,-1,c1)),fiL=.9,fiR=.9),(-2.35,.55,0),24); mood(GY[0],'focus'); h2=.5+.5*math.sin(t*5); rset(GY[1],P(STD,uaL=D(.05,.8+.2*h2,.2),faL=D(.05,.2,1),uaR=D(.05,-.8-.2*h2,.2),faR=D(.05,-.2,1)),(-.75,.95,.05*h2),4,ground=False); mood(GY[1],'happy'); rset(bk,P(STD,**HIPS),(PX+.1,.55,0),40); mood(bk,'smile',blink=bl((2.1,)))
        c_=V((lp(-1.15,-.2,k),lp(-4.9,-4.3,k),lp(1.7,1.55,k))); return c_,look(c_,(lp(-.2,1.75,ez(t/2.8)),1.,lp(1.30,1.22,k))),lp(24,27,k),4.8,5.
    if SH in('MB',):                          # Brick, who named himself
        a=ez((t-1.15)/.3)*(1-ez((t-2.3)/.3)); g_=ez((t-2.75)/.35); q=P(STD,**HIPS,head=(-5,0,0),spine=(-2+br,0,0)); q=mixp(q,P(q,uaR=D(.25,-.5,-1),faR=D(.62,.85,.62),fiR=.3,uaL=D(.25,.5,-1),faL=D(.62,-.85,.62)) if 0 else P(q,uaR=D(.20,-.85,-.25),faR=D(.35,.95,.12),fiR=.1,head=(-9,0,0)),a); q=mixp(q,P(q,uaR=D(.65,-.12,-.42),faR=D(1,-.02,.05),fiR=.7,fiF=0,head=(2,0,-8)) if 0 else P(q,uaR=D(.65,-.12,-.42),faR=D(1,-.02,.05),fiR=.5,head=(2,0,-8)),g_); rset(bk,q,(0,0,0),lp(6,-14,g_)); mood(bk,'proud' if t<2.4 else 'happy',blink=bl((1.0,3.3))); he.set(P(STD,head=(-10,0,0)),(-.72,-.95,0),180-34); mood(he,'flat'); BILL.location=(0,0,-50); c_=V((lp(.62,.42,k),lp(-2.6,-2.25,k),lp(1.18,1.26,k))); return c_,look(c_,(lp(-.02,-.10,k),0,lp(1.40,1.50,k))),lp(29,32,k),2.4,3.2
    if SH=='MC':                              # the machine, and four dollars
        q=P(STD,uaL=D(.15,.85,-.60),faL=D(.35,.75,.30),fiL=.1,head=(0,0,24),spine=(0+br,0,0),uaR=D(.45,-.25,-.8),faR=D(1,.25,.45),fiR=.6); rset(bk,q,(PX-.72,PY-.15,0),16); mood(bk,'happy',blink=bl((1.4,3.0))); BILL.location=HAND(bk,'R',1.25)+V((0,-.01,.035)); BILL.rotation_euler=(0,.12*math.sin(t*6),.2); he.set(P(STD,head=(6,0,14)),(PX+.98,PY-.85,0),-138); mood(he,'puzzled' if t<2.4 else 'smile',blink=bl((1.9,))); c_=V((lp(PX+.35,PX+.10,k),lp(-2.0,-1.55,k),1.45)); return c_,look(c_,(PX-.08,PY,lp(1.30,1.35,k))),lp(27,29,k),3.3,3.6
    if SH=='MD':                              # Brick could fold you
        rset(bk,P(STD,**XARM,head=(12,0,-26),spine=(br,0,0)),(-.42,0,0),16); mood(bk,'smile',blink=bl((1.2,3.1))); he.set(P(STD,head=(-14,0,20),spine=(br,0,0),uaL=D(.18,.35,-1),uaR=D(.18,-.35,-1)),(.52,-.05,0),-14); mood(he,'worried' if t<2.2 else 'scared',blink=bl((.8,2.2))); c_=V((lp(.0,.05,k),lp(-4.2,-3.5,k),lp(1.10,1.30,k))); return c_,look(c_,(.02,0,lp(1.02,1.30,k))),lp(31,34,k),3.8,4.
    if SH in('ME','MF','MG','MI'):
        u=t if SH=='ME' else 9; sq=ez((u-.35)/.5); sh=.006*math.sin(t*62)*sq*(SH=='ME'); he.set(P(STD,**GRIP,head=(8+sh*200,0,0),spine=(6*sq+br*.4,0,0)),(VP[0]+sh*.6,VP[1],0),180)
    if SH=='ME':                              # as hard as he can
        n=[0,0,4,9,12,15,17,18,19][min(8,int(max(0,(t-.55)/.17)))] if t>.55 else 0; num(n); he.set(P(STD,**GRIP,head=(8+sh*200,0,-14),spine=(6*sq,0,0)),(VP[0]+sh*.6,VP[1],0),180); mood(he,'calm' if t<.4 else 'hurt' if t<2.1 else 'worried',blink=1. if .5<t<1.9 else 0.); rset(bk,P(STD,**XARM,head=(4,0,-20)),(PX-.98,PY-.32,0),70); mood(bk,'smile' if t<2.2 else 'happy'); w=ez((t-1.75)/.12)
        if t<1.79: c_=V((lp(PX+1.42,PX+1.30,k),lp(PY-.10,PY-.12,k),1.60)); return c_,look(c_,(PX-.10,PY-.72,1.50)),lp(31,35,ez(t/1.8)),1.65,2.8
        z=ez((t-1.79)/1.5); bk.root.location.z=-50; he.root.location.z=-50; c_=V((lp(PX+.38,PX+.32,z),lp(PY-1.30,PY-1.12,z),1.62)); return c_,look(c_,(PX+.02,PY,1.46)),lp(34,37,z),1.15,3.2
    if SH=='MF':                              # the whole gym laughs.  somebody films it
        num(19); rset(bk,P(STD,uaL=D(.35,.35,-1),faL=D(.8,-.7,-.1),uaR=D(.1,-.5,-1),faR=D(.5,.2,-.9),**laugh(t,0)),(PX-1.02,PY-.40,0),4); mood(bk,'happy'); rset(GY[0],P(STD,uaL=D(.42,.22,-1),faL=D(.9,-.62,-.1),uaR=D(.42,-.22,-1),faR=D(.9,.62,-.1),**laugh(t,2)),(PX+1.02,PY-.35,0),-16); mood(GY[0],'happy'); rset(GY[1],P(STD,uaR=D(.65,-.10,-.10),faR=D(1,.05,.35),uaL=D(.25,.4,-1),faL=D(.8,-.5,-.2),fiR=.6,head=(-2,0,0)),(PX+1.55,PY-1.35,0),-96); mood(GY[1],'happy'); h=HAND(GY[1],'R',1.); PH.location=h+V((0,0,.09)); PH.rotation_euler=(0,0,math.radians(84)); rset(pm,P(STD,head=(-8,0,-52)),(PX-1.62,PY-1.0,0),40); mood(pm,'flat' if t<1.7 else 'puzzled'); he.set(P(STD,head=(16,0,10),spine=(6,0,0),uaL=D(.15,.25,-1),faL=D(.5,-.1,-1),uaR=D(.15,-.25,-1),faR=D(.5,.1,-1)),(PX+.05,PY-1.0,0),12); mood(he,'shy',blink=bl((1.2,2.6))); c_=V((lp(PX+.10,PX-.15,k),lp(-3.1,-2.7,k),lp(1.45,1.40,k))); return c_,look(c_,(PX-.02,PY-.6,lp(1.18,1.20,k))),lp(25,26,k),4.,5.
    if SH=='MG':                              # Pim is looking at the wall
        num(19); he.set(STD,(0,0,-60),0); a=ez((t-1.55)/.5); rset(pm,P(STD,uaL=D(.42,.16,-1),faL=D(1,-.45,.42),uaR=D(.45,-.18,-1),faR=D(.95,.60,.40),head=(lp(-8,14,a),0,lp(22,34,a))),(PX-.55,PY-1.25,0),-10); h=HAND(pm,'L',.9); NB.location=h+V((0,0,.05)); NB.rotation_euler=(math.radians(-48),0,math.radians(170)); mood(pm,'flat' if t<1.2 else 'puzzled' if t<2.35 else 'shock',blink=bl((1.05,2.25))); c_=V((lp(PX-.20,PX-.24,k),lp(PY-2.75,PY-2.45,k),1.14)); return c_,look(c_,(PX-.52,PY-1.25,lp(1.14,1.13,k))),lp(36,40,k),1.25,2.4
    if SH=='MH':                              # the plug, on the floor, a long way from the socket
        num(19); he.set(STD,(0,0,-60),0); c_=V((lp(PX+.18,PX+.36,k),lp(PY-.35,PY-.05,k),lp(.62,.46,k))); return c_,look(c_,(lp(PX+.50,PX+.66,k),PY+1.0,lp(.16,.20,k))),lp(28,33,k),1.2,4.
    num(19)                                   # he can take being laughed at
    for v,p,yw,i in ((GY[0],(PX-.95,PY-.55,0),-4,1),(GY[1],(PX+.95,PY-.50,0),-10,3)): rset(v,P(STD,uaL=D(.42,.22,-1),faL=D(.9,-.62,-.1),uaR=D(.42,-.22,-1),faR=D(.9,.62,-.1),**laugh(t,i)),p,yw); mood(v,'happy')
    he.set(P(STD,uaR=D(.35,-.55,.10) if 0 else D(.10,-.32,-1),head=(4,0,-6),spine=(2+br,0,0)),(PX,PY-1.35,0),4); mood(he,'shy' if t<1.0 else 'smile',blink=bl((.9,2.3))); rset(pm,P(STD,head=(-14,0,34)),(PX-.62,PY-1.55,0),20); mood(pm,'puzzled',blink=bl((1.6,))); h=HAND(pm,'L',.9); NB.location=h+V((0,0,.05)); NB.rotation_euler=(-.4,0,.2); c_=V((lp(PX+.05,PX-.02,k),lp(-2.55,-2.15,k),1.42)); return c_,look(c_,(PX-.12,PY-1.35,1.38)),lp(32,35,k),2.6,3.
go(SH,N,frame,VS)
