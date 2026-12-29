# The cake (chapter 4, start): her seventh birthday in the hallway.
# PA the warning (his hand, the bulb), PB she runs, he steps back, PC "I've got a cold", PD the slice of cake on the step, PE he leaves; hands taped yellow on the bus
from cast3 import *; import sys
from home import *; from kit2 import *; from detail import *
SH=sys.argv[1]; N=dict(PA=189,PB=132,PC=48,PD=127,PE=50)[SH]; T0=dict(PA=151.20,PB=159.08,PC=164.58,PD=166.58,PE=171.88)[SH]
KEY=start((-.55,-.70,.46)); OUT=SH in('PD','PE')
g=G(); r=random.Random(3)
def balloon(name,c,loc,s=1.):
    def f(g):
        n=22; pr=[(.004,-.150),(.045,-.120),(.088,-.06),(.112,.01),(.105,.075),(.070,.125),(.025,.148),(.002,.150)]; P_=[(a*math.cos(6.2832*k/n),a*math.sin(6.2832*k/n),z) for a,z in pr for k in range(n)]; g.poly(P_,[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(7) for k in range(n)],c); g.cyl(0,0,-.168,-.148,.016,c,8,.005); g.cyl(0,0,-.75,-.165,.0025,'#f7efe0',5); g.poly([(-.040,-.095,.045),(-.022,-.095,.045),(-.022,-.088,.095),(-.040,-.088,.095)],[(0,1,2,3)],'#ffffff')
    o=obj(f,name,loc); o.scale=(s,)*3; return o
BC=['#e2574c','#ffc93a','#5fae9f','#4a90c8','#f08ab0','#8a5a9c']
if not OUT:
    hallway(g); 
    for a,b,z in ((-2.6,-.6,2.20),(-.6,1.5,2.26)):                                         # bunting and a banner with seven flags
        n=11; [g.poly([(lp(a,b,(i+.08)/n),1.42,z-.55*((i+.08)/n)*(1-(i+.08)/n)),(lp(a,b,(i+.92)/n),1.42,z-.55*((i+.92)/n)*(1-(i+.92)/n)),(lp(a,b,(i+.5)/n),1.42,z-.55*.25-.15+.55*((i+.5)/n-.5)**2)],[(0,1,2),(2,1,0)],BC[i%6]) for i in range(n)]
    for k in range(90): x,y=r.uniform(-2.4,2.2),r.uniform(-1.6,1.3); a=r.uniform(0,3); q=.018; g.poly([(x+q*math.cos(a+b),y+q*.6*math.sin(a+b),.030) for b in (0,1.57,3.14,4.71)],[(0,1,2,3)],r.choice(BC))
    g.make('Hall',dmat('DSet'),dink(),0); photo_print(); hall_extra(); window_gobo(KEY,(.25,1.0,1.35)); bu,be,bl=bulb(); bu.location=(.35,.25,2.25); BL=[balloon('Bal%d'%i,BC[i%6],(x,y,z),s) for i,(x,y,z,s) in enumerate(((-2.0,1.15,2.05,1.),(-1.72,1.25,2.25,.9),(-1.45,1.1,1.98,1.05),(1.62,1.15,2.08,1.),(1.85,1.2,2.28,.9),(-.30,1.25,2.30,.8)))]
else:                                    # the front step
    day_sky(); W='#e8c890'
    [g.box(-4,4,1.0,1.1,z,z+.155,W) if z>2.25 else (g.box(-4,-.62,1.0,1.1,z,z+.155,W),g.box(.62,4,1.0,1.1,z,z+.155,W)) for z in np.arange(.20,3.4,.16)]; g.box(-4,4,1.03,1.15,.2,3.4,'#b8925a') if 0 else None; g.box(-4,-.6,1.06,1.2,.2,3.4,'#b8925a'); g.box(.6,4,1.06,1.2,.2,3.4,'#b8925a')
    for a,b,c,d in ((-.64,-.50,.20,2.36),(.50,.64,.20,2.36),(-.70,.70,2.28,2.44)): g.box(a,b,.95,1.12,c,d,'#f7efe0')
    g.box(-.5,.5,1.02,1.06,.20,2.28,'#2f5f98'); g.box(-4,4,.99,1.2,-.1,.21,'#a8988c'); [g.box(x,x+.34,1.00,1.03,z,z+h,'#4a7ab8') for x in (-.42,.08) for z,h in ((.35,.62),(1.10,.45))]; [g.box(x,x+.34,1.00,1.03,1.70,2.10,'#ffe9a8',.7) for x in (-.42,.08)]; ball(g,.42,.97,1.18,.034,'#ffc93a',14); g.box(-.10,.10,.99,1.0,1.60,1.70,'#ffc93a')
    [g.box(-1.0-.12*i,1.0+.12*i,.98-.42*(i+1),.98-.42*i,-.1,.20-.095*i,('#c98a7a','#b87868')[i%2]) for i in range(2)]; g.box(-.42,.42,.62,.94,.20,.212,'#5a8a5a'); g.box(-.38,.38,.65,.91,.212,.216,'#7aae6a')
    n=40; g.poly([(x,y,0) for x,y in ((-14,.99),(14,.99),(14,-9),(-14,-9))],[(3,2,1,0)],'#6fae52'); [g.box(-.62+r.uniform(-.05,.05),.62+r.uniform(-.05,.05),-.02-.62*i-.55,-.02-.62*i,-.05,.025,r.choice(('#d8c4b0','#c9b4a4','#e0d0bc'))) for i in range(12)]
    [tuft(g,x,y,0,r.uniform(.20,.42),r) for x,y in [(r.choice((-1,1))*r.uniform(.8,4.5),r.uniform(-4,.8)) for _ in range(150)]]; [flower(g,x,y,0,r.uniform(.14,.26),r) for x,y in [(r.choice((-1,1))*r.uniform(.85,3.4),r.uniform(.45,.9)) for _ in range(70)]]
    for s in (-1,1):
        g.box(s*2.05-.55,s*2.05+.55,.93,1.0,.95,2.15,'#f7efe0'); g.box(s*2.05-.47,s*2.05+.47,.915,.935,1.03,2.07,'#8ac0e0',.25); g.box(s*2.05-.02,s*2.05+.02,.90,.92,1.03,2.07,'#f7efe0'); g.box(s*2.05-.47,s*2.05+.47,.90,.92,1.52,1.56,'#f7efe0'); g.box(s*2.05-.6,s*2.05+.6,.70,.95,.78,.93,'#8a5a4a'); [flower(g,s*2.05-.5+.11*k,.80,.90,.18,r) for k in range(10)]; leafpot(g,s*.86,.66,.20,.10,int(5+s),'#c8574f',.18,.26)
        [(g.box(s*(1.2+.24*k)-.05,s*(1.2+.24*k)+.05,-2.55,-2.51,.0,.72,'#fffaf0'),g.poly([(s*(1.2+.24*k)-.05,-2.53,.72),(s*(1.2+.24*k)+.05,-2.53,.72),(s*(1.2+.24*k),-2.53,.80)],[(0,1,2),(2,1,0)],'#fffaf0')) for k in range(12)]; g.box(min(s*1.1,s*4),max(s*1.1,s*4),-2.50,-2.47,.22,.29,'#fffaf0'); g.box(min(s*1.1,s*4),max(s*1.1,s*4),-2.50,-2.47,.52,.59,'#fffaf0')
    g.make('Yard',dmat('DSet'),dink(),0); BL=[balloon('Bal%d'%i,BC[i%6],(x,.86,z),s) for i,(x,z,s) in enumerate(((-.82,1.62,1.),(-1.02,1.80,.9),(-.72,1.92,.85),(.84,1.70,.95),(1.02,1.90,.9)))]
he=None; sis=None; BO=[]
he=volt19(False,False); BO=boots(0)
sis=sister(6)
b=bmesh.new(); H.loft(b,[(0,.02,.0),(0,.015,.10),(0,.0,.235)],[(0,.085,.085),(.10,.045,.045),(.235,.003,.003)],n=16,segs=24); hat=T_=None
HT=obj(lambda g:(g.cyl(0,0,0,.24,.088,'#f08ab0',24,.004),[ring(g,0,0,z,.090-.36*z,.007,'#ffc93a',n=24,m=6) for z in (.012,.085,.155)],ball(g,0,0,.245,.026,'#ffc93a',12)),'Hat')
def cake(g):
    n=26; A=.62; R1=.115                                                                 # one big slice: sponge, jam, cream, icing, a candle hole of 7
    P_=lambda R_,z:[(0,0,z)]+[(R_*math.sin(-A/2+A*k/n),-R_*math.cos(-A/2+A*k/n),z) for k in range(n+1)]
    for z0,z1,c in ((.012,.040,'#ffd98a'),(.040,.047,'#e2475c'),(.047,.053,'#fffaf0'),(.053,.082,'#ffd98a'),(.082,.096,'#f7a8c4')):
        a,b=P_(.165,z0),P_(.165,z1); m=len(a); g.poly(a+b,[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]+[tuple(range(m))[::-1],tuple(range(m,2*m))],c)
    g.cyl(0,0,0,.006,.085,'#ffffff',30); g.cyl(0,0,.006,.012,.085,'#ffffff',30,.120); ring(g,0,0,.012,.120,.0035,'#4a90c8',n=32,m=6); [ball(g,.13*math.sin(a),-.13*math.cos(a),.104,.016,'#fffaf0',10) for a in (-.22,0,.22)]; ball(g,0,-.07,.112,.019,'#e2374c',12); g.cyl(0,-.105,.096,.165,.0055,'#5cc8ff',10)
ck=obj(cake,'Cake',(0,.30,.105)); fl,fe=glowmat('Flame','#ffd06a',6.); fo=bpy.data.objects.new('Fl',bpy.data.meshes.new('Fl')); b2=bmesh.new(); bmesh.ops.create_uvsphere(b2,u_segments=12,v_segments=8,radius=.010,matrix=Matrix.Translation((0,-.105,.183))@Matrix.Diagonal((1,1,1.9,1))); b2.to_mesh(fo.data); fo.data.materials.append(fl); link(fo); fo.parent=ck; fo.visible_shadow=False
sm_,se=glowmat('Spark','#7fdcff',2.6); SK=[Wire('Sp%d'%i,9,.0019,sm_,5) for i in range(5)]
def sparks(p,t,on,R_=.13):
    rr=np.random.default_rng(int(t*24)//2)
    for i,w in enumerate(SK):
        w.o.hide_render=on<=0 or rr.random()>on
        if not w.o.hide_render:
            a=V(rr.normal(size=3)).normalized()*R_*rr.uniform(.4,.8); c=V(rr.normal(size=3)).normalized()*R_; w.set(p+a,p+c,.0,V(rr.normal(size=3))*.03)
            q=[0.]*(len(w.me.vertices)*3); w.me.vertices.foreach_get('co',q); j=rr.normal(size=(w.n,3))*.012; q=np.array(q).reshape(w.n,w.m,3)+j[:,None,:]; w.me.vertices.foreach_set('co',q.ravel()); w.me.update()
sl=plamp('SkL',(0,0,1),0,'#9fe0ff',.1,shadow=False)
STD=P(head=(4,0,0),thL=D(.02,.12,-1),shL=D(-.03,.03,-1),thR=D(.02,-.12,-1),shR=D(-.03,-.03,-1),uaL=D(.08,.25,-1),faL=D(.25,.05,-1),uaR=D(.08,-.25,-1),faR=D(.25,-.05,-1),fiL=.4,fiR=.4)
OPENS=dict(uaL=D(.75,.85,.15),faL=D(.85,.45,.20),uaR=D(.75,-.85,.15),faR=D(.85,-.45,.20),head=(-14,0,0))
def hatset(): HT.rotation_mode='QUATERNION'; m=sis.M['head']@sis.rig.data.bones['head'].matrix_local.inverted(); q=(sis.q@m.to_quaternion()); HT.rotation_quaternion=q@Quaternion((1,0,0),math.radians(-10)); a=rpt(sis,'head',0.); HT.location=a+q@V((0,.02,.30*sis.kk+.0))
def frame(f):
    t=f/FPS; k=ez(f/N); br=.7*math.sin(t*2.4); bl=lambda ts:1. if any(a<=t<a+.11 for a in ts) else 0.; ck.hide_render=fo.hide_render=SH!='PD'; fl=1.; yh=0; gl=0.; HT.hide_render=False
    for i,b in enumerate(BL): b.rotation_euler=(.05*math.sin(t*1.1+i),.07*math.sin(t*.9+i*2),0)
    hp=P(STD,spine=(2+br,0,0)); sp=P(uaL=D(.02,.3,-1),faL=D(.2,.0,-1),uaR=D(.02,-.3,-1),faR=D(.2,.0,-1),fiL=.4,fiR=.4,spine=(-2+br,0,0)); hl=V((1.15,.05,0))
    if SH=='PA':                         # he looks at his hands: calm, then not calm
        c1=ez((t-3.7)/.6); w=ez((t-.2)/.7); hp=P(hp,uaL=D(.30,.18,-1),faL=D(1,-.40,.42),uaR=D(.30,-.18,-1),faR=D(1,.40,.42),head=(26-6*c1,0,0),fiL=lp(.55,.1,c1),fiR=lp(.55,.1,c1)); tr_=c1*.012; hl=V((.55+tr_*math.sin(t*41)*.3,.15,0)); yh=-22; show(sis,False); HT.hide_render=True; gl=.10+.9*c1*(.6+.4*math.sin(t*13)); fl=1+1.6*c1*(.5+.5*math.sin(t*11))
        mood(he,('calm' if t<2.4 else 'soft') if t<3.7 else 'worried' if t<4.6 else 'scared',blink=bl((1.2,3.2,5.6))); rset(he,hp,hl,yh); wear(BO,he,yh); h=(rpt(he,'hand.L',.6)+rpt(he,'hand.R',.6))/2; sparks(h+V((0,-.02,.04)),t,.25*w+.75*c1,.10+.06*c1); sl.energy=gl*6; bpy.data.objects['SkL'].location=h+V((0,-.15,.12)); bulbset(fl); c_=V((lp(.32,.38,k),lp(-1.85,-1.62,k),lp(1.42,1.40,k))); return c_,look(c_,(.56,.1,lp(1.40,1.41,k))),lp(33,34,k),1.8,2.4
    if SH=='PB':                         # she runs at him; he steps back (2.6 s, on "You step back")
        TS=2.62; e=ez((t-TS)/.34); V_=2.1; x=-.15-max(0,TS+.15-t)*V_*1.; x=max(x,-1.70) if t<TS+.15 else -.15+.06*ez((t-TS-.15)/.3); mv=t<TS+.15 and x>-1.69; ph=(x+.15)/(1.15*sis.kk); s_=mixp(P(sp),runpose(ph,1.7,15,.85),.62) if mv else P(sp); w=ez((t-.35)/.3); s_=mixp(s_,dict(s_,**OPENS),w); st=ez((t-TS-.25)/.4); s_=mixp(s_,P(sp,uaL=D(.45,.45,-.6),faL=D(.6,.2,-.4),uaR=D(.45,-.45,-.6),faR=D(.6,-.2,-.4),head=(-16,0,0)),st); s_['dz']=.03*abs(math.sin(6.283*ph)) if mv else (.07*abs(math.sin(t*9)) if x<-1 else 0)
        rset(sis,s_,(x,0,0),90-30*ez((t-TS-.3)/.5)); mood(sis,'happy' if t<TS+.4 else 'worried' if t<TS+1.1 else 'sad',blink=bl((.6,4.6))); hl=V((lp(.62,1.22,e),.05,0)); wk=math.sin(e*3.14); hp=P(hp,thL=D(.02+.35*wk,.12,-1),shL=D(-.25*wk,.03,-1),thR=D(.02-.45*wk,-.12,-1),spine=(2-9*e+3*ez((t-3.5)/.5)+br,0,0),head=(20-4*e,0,0)); hp=mixp(hp,P(hp,uaL=D(-.05,.30,-1),faL=D(-.35,-.35,-1),uaR=D(-.05,-.30,-1),faR=D(-.35,.35,-1)),ez((t-TS-.05)/.35)); yh=-90+34*ez((t-TS-.2)/.5); rset(he,hp,hl,yh); wearsit(BO,he,yh); mood(he,'happy' if t<1.5 else 'soft' if t<TS-.5 else 'scared' if t<TS+.9 else 'sad',blink=bl((.9,4.2))); hatset()
        fl=1+2.4*ez((t-1.2)/1.4)*(.75+.25*math.sin(t*17))*(1-.45*ez((t-3.2)/.8)); h=(rpt(he,'hand.L',.6)+rpt(he,'hand.R',.6))/2; sparks(h,t,.5*ez((t-1.6)/.6),.10); sl.energy=2*ez((t-1.6)/.6); bpy.data.objects['SkL'].location=h; bulbset(fl); c_=V((lp(-.35,.05,k),lp(-3.35,-2.75,k),lp(1.22,1.18,k))); return c_,look(c_,(lp(-.30,.42,k),.1,lp(1.18,1.16,k))),lp(27,31,k),2.9,3.
    if SH=='PC':                         # a cough into the elbow that fools nobody but her
        co=damp(t-.35,16,4)*7; w=ez((t-.10)/.25)*(1-ez((t-1.45)/.35)); hl=V((1.22,.05,0)); yh=-62; hp=P(hp,uaL=D(-.05,.30,-1),faL=D(-.35,-.35,-1),head=(14*w+co,0,-14*w),spine=(4+4*w+co*.6,0,0)); hp=mixp(P(hp,uaR=D(-.05,-.30,-1),faR=D(-.35,.35,-1)),P(hp,uaR=D(.72,-.30,.12),faR=D(.35,.95,.18),fiR=.9),w); rset(he,hp,hl,yh); wear(BO,he,yh); mood(he,'worried' if t<.25 else 'soft' if t>1.45 else 'hurt',blink=1. if .25<t<1.0 else 0.); show(sis,False); HT.hide_render=True; sparks(V((0,0,-5)),t,0); sl.energy=0; bulbset(1.6+.3*math.sin(t*17)); c_=V((lp(.28,.32,k),-1.35,1.46)); return c_,look(c_,(1.10,.05,1.46)),37,1.65,2.4
    bulb_=0; sparks(V((0,0,-5)),t,0); sl.energy=0
    if SH=='PD':                         # she nods; puts the slice on the step, where he can reach it; goes back in a little way
        nd=6*math.sin((t-.45)*8)*ez((t-.45)/.15)*(1-ez((t-1.35)/.2)); a=ez((t-2.05)/.6); b=ez((t-3.55)/.5); d=.42*b; y=.60; s_=P(sp,uaL=D(.42,.12,-1),faL=D(1,-.36,.05),uaR=D(.42,-.12,-1),faR=D(1,.36,.05),head=(-8+nd+16*a*(1-b),0,0)); s_=mixp(s_,P(s_,spine=(58,0,0),chest=(18,0,0),thL=D(.06,.13,-1),shL=D(-.10,.03,-1),thR=D(.06,-.13,-1),shR=D(-.10,-.03,-1),uaL=D(.62,.10,-1),faL=D(.75,-.25,-1),uaR=D(.62,-.10,-1),faR=D(.75,.25,-1),head=(-14,0,0)),a*(1-b)); s_=mixp(s_,P(sp,head=(-5,0,0)),b)
        rset(sis,s_,(-.0,y+.12*b,.20),4,ground=True) ; dz=.20; sis.loc=V((sis.loc.x,sis.loc.y,sis.loc.z+0)); mood(sis,'soft' if t<1.4 else 'calm' if t<3.4 else 'smile',blink=bl((1.6,3.0))); hatset(); h=(rpt(sis,'hand.L',.8)+rpt(sis,'hand.R',.8))/2; put=ez((t-2.75)/.2); ck.location=(h+V((0,-.06,-.02))).lerp(V((.0,.34,.105)),put); fo.scale=(1+.15*math.sin(t*19),1,1+.2*math.sin(t*23)); fo.scale=(1,1,1); show(he,False); [setattr(o,'location',(0,0,-60)) for o in BO]; c_=V((lp(-.55,-.35,k),lp(-2.75,-2.25,k),lp(.95,.72,k))); return c_,look(c_,(0,.5,lp(.86,.78,k))),lp(34,35,k),lp(3.1,2.6,k),3.6
    show(sis,False); HT.hide_render=True; ck.hide_render=False                                  # PE: down the path and away, hands pushed into his sleeves, cake in hand?  no: he leaves it a moment, then takes it
    d=t*.95+.4; w=math.sin(t*6.2); hp=P(hp,spine=(8+br,0,0),head=(18,0,0),thL=D(.32*w,.10,-1),shL=D(-.18-.22*max(0,-w),.03,-1),thR=D(-.32*w,-.10,-1),shR=D(-.18-.22*max(0,w),-.03,-1),uaL=D(.35,.10,-1),faL=D(.62,-.85,-.10),uaR=D(.35,-.10,-1),faR=D(.62,.85,-.10),fiL=1.,fiR=1.); rset(he,hp,(.02*w,-1.15-d,0),0); wearsit(BO,he,0); mood(he,'sad',blink=bl((1.1,2.6))); h=(rpt(he,'hand.L',.6)+rpt(he,'hand.R',.6))/2; sparks(h,t,.8,.12); sl.energy=3; bpy.data.objects['SkL'].location=h+V((0,-.1,0)); c_=V((lp(.62,.75,k),-4.9-d*.75,lp(1.15,1.22,k))); return c_,look(c_,(.08,-1.15-d,1.12)),lp(33,36,k),3.2,2.6
def bulbset(e): be.inputs[1].default_value=5.*e; bl.energy=11*e
go(SH,N,frame,[he,sis])
