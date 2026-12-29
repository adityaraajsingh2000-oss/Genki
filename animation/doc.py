# Low iron: the doctor.  DA the good doctor, DB the monitor reads zero, DC she hits it and it plays the radio, DD unplugged, still playing, DE one word on the pad
from kit2 import *; from detail import *; import cast3
from cast3 import base,mara_hair,specs
SH=sys.argv[1]; N=dict(DA=109,DB=73,DC=122,DD=57,DE=123)[SH]; T0=dict(DA=131.20,DB=135.74,DC=138.78,DD=143.86,DE=146.24)[SH]
start((-.50,-.62,.60),sun=3.4,sky=.62,angle=.6,scol='#fff2dc',wcol='#9fb8e0',hcol='#d0e0dc',gcol='#8a9a98')
def office(g):
    r=random.Random(6); W='#bfe0d4'; DK='#3f6a70'
    g.box(-3.2,3.2,1.6,1.7,0,2.8,W); g.box(-3.3,-3.2,-3.4,1.7,0,2.8,'#b0d6cc'); g.box(3.2,3.3,-3.4,1.7,0,2.8,'#b0d6cc'); g.box(-3.2,3.2,1.585,1.6,0,.95,'#7fb8ae'); g.box(-3.2,3.2,1.565,1.6,.93,.98,'#f7f3ea'); g.box(-3.2,3.2,1.575,1.6,0,.12,'#f7f3ea')
    [g.box(x,x+.008,1.578,1.586,.12,.93,'#5f9a92') for x in np.arange(-3.1,3.2,.31)]
    for i in range(-8,9):
        for j in range(-9,5): g.box(i*.4-.2,i*.4+.196,j*.4-.2,j*.4+.196,-.05,0,'#f1ede0' if (i+j)%2 else '#a9cfc8')
    g.box(-3.2,3.2,-3.4,1.6,-.10,-.05,'#5f7a80')
    # window with blinds, left
    g.box(-2.75,-1.55,1.56,1.60,1.20,2.42,'#f7f3ea'); g.box(-2.67,-1.63,1.548,1.565,1.28,2.34,'#a8dcff',.75); [g.box(-2.68,-1.62,1.50,1.54,z,z+.018,'#fff8ea') for z in np.arange(1.62,2.34,.055)]; g.box(-2.72,-1.58,1.48,1.56,2.34,2.42,'#ffe0a0'); g.cyl(-1.66,1.49,1.35,2.34,.006,'#fff8ea',6); leafpot(g,-2.45,1.50,1.24,.055,3,'#e2574c',.10,.17); g.box(-2.80,-1.50,1.42,1.60,1.18,1.235,'#f7f3ea')
    # eye chart
    g.box(-1.33,-.83,1.572,1.60,1.22,2.12,'#3a4a5c'); g.box(-1.30,-.86,1.565,1.575,1.25,2.09,'#fffdf4')
    for row,(z,s,n) in enumerate(((1.98,.13,1),(1.82,.10,2),(1.68,.075,3),(1.56,.055,4),(1.46,.042,5),(1.38,.030,6),(1.31,.022,7))):
        for k in range(n):
            x=-1.08+(k-(n-1)/2)*s*1.45; c='#2a2438'; h=s/2; q=(row*3+k)%4; g.box(x-h,x-h+s*.2,1.558,1.566,z-h,z+h,c)
            for zz in ((.4,0,-.4),(.4,0),(.4,-.4),(-.4,))[q]: g.box(x-h,x+h,1.558,1.566,z+zz*s-s*.1,z+zz*s+s*.1,c)
    # poster: the heart
    g.box(-.60,.12,1.572,1.60,1.18,2.12,'#e2574c'); g.box(-.56,.08,1.565,1.575,1.22,2.08,'#fff1dc'); hx=[(.017*13*math.sin(a)**3*1.05-.24,1.555,.0165*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))*1.0+1.68) for a in [6.2832*k/60 for k in range(60)]]; g.poly(hx,[tuple(range(60)),tuple(range(60))[::-1]],'#e2574c'); [g.box(-.30+.09*k,-.255+.09*k,1.546,1.556,1.80+.02*(k%2),2.02-.03*(k%2),c) for k,c in enumerate(('#4a7ac8','#e2574c'))]; g.box(-.246,-.234,1.548,1.556,1.45,1.86,'#a83a3a'); g.box(-.38,-.10,1.548,1.556,1.70,1.712,'#a83a3a'); [(g.box(-.52,-.40,1.552,1.560,z,z+.012,'#8a7a8a'),g.box(-.08,.04,1.552,1.560,z+.05,z+.062,'#8a7a8a')) for z in (1.35,1.55,1.80)]
    # three diplomas
    for x,z,w,h in ((.52,1.92,.46,.34),(1.02,1.98,.36,.28),(.62,1.50,.34,.26)): g.box(x-w/2,x+w/2,1.57,1.60,z-h/2,z+h/2,'#c98a3a'); g.box(x-w/2+.03,x+w/2-.03,1.562,1.572,z-h/2+.03,z+h/2-.03,'#fffaf0'); [g.box(x-w*.30,x+w*.30,1.556,1.563,z+h*q,z+h*q+.007,'#6a5a7a') for q in (.20,.08,-.04)]; disc(g,x+w*.26,1.555,z-h*.24,.022,'#e2574c',14)
    # counter, cabinets, sink on the right
    g.box(1.25,3.18,1.05,1.58,.10,.88,'#e8f0ea'); g.box(1.22,3.2,1.02,1.60,.88,.93,DK); [(g.box(x+.02,x+.46,1.035,1.055,.16,.62,'#d2e4dc'),g.box(x+.02,x+.46,1.035,1.055,.66,.84,'#d2e4dc'),g.box(x+.18,x+.30,1.015,1.035,.735,.755,'#c98a3a'),g.box(x+.39,x+.41,1.015,1.035,.36,.50,'#c98a3a')) for x in (1.26,1.74,2.22,2.70)]
    g.box(1.35,3.18,1.28,1.58,1.92,2.55,'#e8f0ea'); [(g.box(x+.02,x+.44,1.265,1.285,1.95,2.52,'#d2e4dc'),g.box(x+.06,x+.40,1.255,1.268,2.0,2.47,'#9fd0dc',.12),g.box(x+.40,x+.42,1.245,1.265,2.05,2.18,'#c98a3a')) for x in (1.36,1.82,2.28,2.74)]
    for i,(x,c,h) in enumerate(((1.42,'#e2574c',.20),(1.56,'#ffc93a',.16),(1.70,'#5fae9f',.22),(1.84,'#fff8ea',.15),(1.99,'#8a5a9c',.19))): g.cyl(x,1.40,.93,.93+h,.050,'#d8ecf0',16); g.cyl(x,1.40,.935,.93+h*.7,.052,c,16); g.cyl(x,1.40,.93+h,.955+h,.054,DK,16)
    ring(g,2.50,1.32,.94,.17,.018,'#c8d4d8',n=28,m=6); g.cyl(2.50,1.32,.925,.938,.165,'#a8b8bc',28); g.cyl(2.50,1.50,.93,1.20,.014,'#c8d4d8',10); g.box(2.488,2.512,1.34,1.51,1.19,1.212,'#c8d4d8'); g.box(2.78,2.96,1.35,1.52,.93,1.12,'#ffc93a'); g.box(2.80,2.94,1.36,1.50,1.12,1.18,'#fff8ea')
    # her two books, standing where everyone can see them
    for x,c in ((3.02,'#e2574c'),(3.12,'#4a6aa8')): g.box(x-.04,x+.04,1.18,1.42,.93,1.27,c); g.box(x-.041,x+.041,1.176,1.181,1.12,1.20,'#ffe9c0')
    # curtain on a rail, scale, bin, stool
    n=60; P_=[(-3.05+.013*k,.98+.045*math.sin(k*.75),z) for z in (2.42,.38) for k in range(n)]; F=[(k,k+1,n+k+1,n+k) for k in range(n-1)]; g.poly(P_,F+[f[::-1] for f in F],'#ffe0a0'); g.box(-3.2,-.9,.97,.99,2.44,2.465,'#c8d4d8'); [ring(g,-3.0+.13*k,.98,2.44,.022,.004,'#c98a3a','x',12,5) for k in range(6)]
    g.cyl(2.55,.55,0,.38,.13,'#5f8fc0',22,.16); ring(g,2.55,.55,.38,.16,.012,'#3f6a9a'); g.cyl(1.72,.45,.52,.60,.19,'#e2574c',28); g.cyl(1.72,.45,.12,.52,.028,'#c8d4d8',12); [stool_leg(g,1.72,.45,a) for a in [6.2832*k/5 for k in range(5)]]
    [g.box(-3.2,3.2,y,y+.10,2.72,2.80,'#f7f3ea') for y in (-1.4,-.2,1.0)]
def stool_leg(g,x,y,a): c,s=math.cos(a),math.sin(a); g.poly([(x-.018*s,y+.018*c,.14),(x+.018*s,y-.018*c,.14),(x+.25*c+.014*s,y+.25*s-.014*c,.06),(x+.25*c-.014*s,y+.25*s+.014*c,.06)],[(0,1,2,3),(3,2,1,0)],'#c8d4d8'); ball(g,x+.25*c,y+.25*s,.035,.035,'#2c3444',10)
def bed(g):
    g.box(-1.75,.15,.10,.86,.52,.66,'#4a90a8'); g.box(-1.72,.12,.08,.88,.655,.672,'#fffdf4'); g.box(-1.80,.20,.06,.90,.44,.53,'#c8d4d8'); [(g.cyl(x,y,.08,.45,.024,'#c8d4d8',12),ball(g,x,y,.045,.045,'#2c3444',12)) for x in (-1.68,.08) for y in (.14,.82)]; n=20; P_=[(-1.62+.30*u,.48+.30*v,.672+.085*(1-u**4)*(1-v**4)) for u in np.linspace(-1,1,n) for v in np.linspace(-1,1,n)]
    P_=[(-1.45+.22*u,.48+.30*v,z) for u,v,z in [(u,v,.672+.11*(1-u**4)*(1-v**4)) for u in np.linspace(-1,1,n) for v in np.linspace(-1,1,n)]]; g.poly(P_,[(i*n+k,(i+1)*n+k,(i+1)*n+k+1,i*n+k+1) for i in range(n-1) for k in range(n-1)],'#ffe0a0'); g.cyl(.10,.95,.6,1.9,.012,'#c8d4d8',8)
MX,MY,MZ=.62,.62,1.02
def cart(g):
    [(g.cyl(MX+a,MY+b,.06,.86,.016,'#c8d4d8',10),ball(g,MX+a,MY+b,.035,.035,'#2c3444',10)) for a in (-.24,.24) for b in (-.17,.17)]; g.box(MX-.28,MX+.28,MY-.20,MY+.20,.84,.87,'#c8d4d8'); g.box(MX-.28,MX+.28,MY-.20,MY+.20,.34,.37,'#c8d4d8'); g.box(MX-.20,MX+.05,MY-.12,MY+.12,.37,.47,'#e2574c'); g.box(MX+.08,MX+.22,MY-.10,MY+.10,.37,.52,'#ffe0a0')
def monitor(g):                          # origin: centre bottom
    g.box(-.30,.30,-.17,.18,0,.46,'#f1ede0'); g.box(-.28,.13,-.19,-.17,.05,.42,'#2c3444'); g.box(.15,.285,-.182,-.17,.05,.42,'#c8d4d8'); [g.cyl(0,0,0,0,0,'#fff',3) for _ in ()]
    for z,c in ((.35,'#e2574c'),(.25,'#ffc93a')): disc(g,.218,-.192,z,.036,'#3a4354',20); disc(g,.218,-.200,z,.028,c,20)
    [g.box(.165+.036*k,.193+.036*k,-.195,-.18,.15,.18,c) for k,c in enumerate(('#5fae9f','#4a90c8','#e2574c'))]; [g.box(.165,.27,-.190,-.18,z,z+.008,'#5f7a80') for z in (.07,.085,.10,.115)]; g.box(-.14,.14,-.05,.05,.46,.475,'#c8d4d8'); [g.box(x-.012,x+.012,-.012,.012,.46,.52,'#2c3444') for x in (-.13,.13)]; g.box(-.14,.14,-.015,.015,.515,.545,'#2c3444')
g=G(); office(g); bed(g); cart(g); g.make('Office',dmat('DSet'),dink(),0)
plamp('Fill',(.2,-2.6,2.3),40,'#fff0d8',.9); plamp('Win',(-2.1,1.0,1.9),18,'#cfe6ff',.4); plamp('Mon',(MX-.05,.10,1.25),3,'#8affb8',.15,shadow=False)
mo=obj(monitor,'Monitor',(MX,MY,.87)); gm,ge=glowmat('Trace','#5cffa0',2.2); gd,_=glowmat('Digit','#ffd24a',2.); gr,_=glowmat('RedG','#ff5a6a',1.6); SCR=lambda x,z,y=-.1925:mo.location+V((x,y,z))
def child(o): o.parent=mo; return o
tr=Wire('Trace',110,.0036,gm,5); child(tr.o); zero=child(text('Zero','0',.16,gd,(.045,-.194,.30))); lab=child(text('Lab','HEART',.040,gm,(-.20,-.194,.375))); fm=child(text('FM','FM 98.4',.052,gd,(-.075,-.194,.36))); bars=[]
for i in range(9): b=bpy.data.objects.new('Bar%d'%i,bpy.data.meshes.new('Bar')); b.data.from_pydata([(-.015,0,0),(.015,0,0),(.015,0,1),(-.015,0,1)],[],[(0,1,2,3),(3,2,1,0)]); b.data.materials.append((gm,gd,gr)[i//3]); link(b); child(b); b.location=(-.245+.042*i,-.194,.075); b.visible_shadow=False; bars.append(b)
def note(c,heart=False):
    m,_=glowmat('Note'+c,c,1.3); b=bmesh.new()
    if heart: vs=[b.verts.new((.0042*16*math.sin(a)**3,0,.0042*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)))) for a in [6.2832*k/40 for k in range(40)]]; b.faces.new(vs)
    else:
        b.faces.new([b.verts.new((.030*math.cos(a)-.008*math.sin(a),0,.021*math.sin(a)+.008*math.cos(a))) for a in [6.2832*k/20 for k in range(20)]]); b.faces.new([b.verts.new(p) for p in ((.021,0,.0),(.030,0,.0),(.030,0,.125),(.021,0,.125))]); b.faces.new([b.verts.new(p) for p in ((.030,0,.125),(.066,0,.085),(.062,0,.060),(.030,0,.095))])
    me=bpy.data.meshes.new('Note'); b.to_mesh(me); me.materials.append(m); o=link(bpy.data.objects.new('Note',me)); o.visible_shadow=False; return o
NT=[note(c,h) for c,h in (('#ff6a8a',True),('#ffd24a',False),('#5cc8ff',False),('#ff6a8a',True),('#8aff9a',False),('#ffd24a',False),('#5cc8ff',False))]
he=volt19(False,False); BO=boots(0)
dc=base('#8a5a44','#2a2230','#d8d8e4','#fbfaff','#e2e4f0','#5fb0a8','#3f4a68','#3a2f3c','#f7efe0',mara_hair,None,'Dc',('hood','strings')); unstick(dc); slim(dc,tor=.78,arm=.58,leg=.80,sh=.055); specs(dc,tn('Dc_ShoeF','#3a3448','#3a3448'),.080,.0075); dc.kk=.98
b=bmesh.new(); n=80; R3=[(1.07,.172,.146),(.95,.186,.162),(.80,.205,.182),(.66,.222,.200)]; vs=[[b.verts.new((rx*math.sin(a),-ry*math.cos(a)+.006,z)) for a in [.22+(2*math.pi-.44)*k/n for k in range(n+1)]] for z,rx,ry in R3]; [b.faces.new((vs[i][k],vs[i][k+1],vs[i+1][k+1],vs[i+1][k])) for i in range(3) for k in range(n)]; rigid(dc,'Dc_Tails',b,tn('Dc_JacketC','#fbfaff','#fbfaff'),'hips',.006)      # white coat
b=bmesh.new(); H.tube(b,[(-.075,.05,1.47),(-.095,-.05,1.44),(-.078,-.128,1.34),(-.03,-.150,1.25),(.02,-.152,1.235),(.06,-.146,1.27),(.088,-.118,1.36),(.09,-.03,1.45),(.07,.055,1.47)],.0085,8); bmesh.ops.create_uvsphere(b,u_segments=14,v_segments=8,radius=.026,matrix=Matrix.Translation((-.005,-.158,1.235))); rigid(dc,'Dc_Steth',b,tn('Dc_ShoeS','#4a6aa8','#4a6aa8'),'chest',.003)
wm=T.flat('WireM','#e9eef6'); CO=['#e2574c','#ffc93a','#4a90c8','#5fae9f','#ffffff']; WR=[]; PD=[]
random.seed(4); SP=[(x,z) for z,xs in ((1.42,(-.045,.045)),(1.35,(-.070,0,.070)),(1.27,(-.055,.02,.075)),(1.19,(-.06,.0,.06))) for x in xs]
for i,(x,z) in enumerate(SP): WR.append(Wire('W%d'%i,26,.0048,T.flat('WireM%d'%(i%5),CO[i%5]),6)); PD.append(obj(lambda g:(disc(g,0,-.003,0,.020,'#fffdf4',16),disc(g,0,-.006,0,.010,CO[i%5],12)),'Pad%d'%i))
CB=Wire('Cable',40,.009,T.flat('CableM','#2c3444'),8); plug=obj(lambda g:(g.cyl(0,0,-.035,.035,.024,'#2c3444',14),[g.cyl(a,0,.035,.070,.005,'#c98a3a',8) for a in (-.010,.010)]),'Plug')
pad=obj(lambda g:(g.box(-.105,.105,-.008,.008,-.14,.14,'#c98a5a'),g.box(-.095,.095,-.012,-.008,-.13,.115,'#fffdf4'),g.box(-.04,.04,-.016,-.004,.115,.15,'#c8d4d8'),[g.box(-.085,.085,-.0128,-.012,z,z+.002,'#a8cfe8') for z in np.arange(-.11,.10,.026)]),'Pad'); im=T.flat('InkM','#2a3a8a'); word=text('Word','SPINACH',.043,im,(0,-.0145,.0)); word.parent=pad; und=obj(lambda g:g.box(-.085,.085,-.0145,-.013,-.045,-.040,'#e2574c'),'Und'); und.parent=pad; pen=obj(lambda g:(g.cyl(0,0,.012,.15,.007,'#e2574c',10),g.cyl(0,0,0,.012,.001,'#2a2438',10,.007)),'Pen')
SEAT=.672+.075-.93; HP=(-.55,.24,SEAT); DP=(1.22,.12,0)
SIT=dict(thL=D(1,.16,-.06),thR=D(1,-.16,-.06)); HB_=dict(uaL=D(.05,.30,-1),faL=D(.42,-.02,-1),uaR=D(.05,-.30,-1),faR=D(.42,.02,-1),fiL=.4,fiR=.4)
STD=P(head=(4,0,0),thL=D(.02,.12,-1),shL=D(-.03,.03,-1),thR=D(.02,-.12,-1),shR=D(-.03,-.03,-1),uaL=D(.25,.22,-1),faL=D(.95,-.55,.05),uaR=D(.10,-.25,-1),faR=D(.5,.1,-1),fiL=.35,fiR=.3)
def music(t,on):
    for i,o in enumerate(NT):
        u=((t*.42+i/7.)%1.) if on else -1; o.hide_render=u<0 or t-u/.42<0
        if u>=0: a=i*2.4; o.location=(MX-.12+.10*math.sin(a)+.20*math.sin(u*5+a)*u-(.25*u if i%2 else -.22*u),MY-.24-.10*u,1.36+.62*u); q=ez(u/.12)*(1-ez((u-.78)/.22)); o.scale=(q*1.15,)*3; o.rotation_euler=(0,.35*math.sin(u*9+a),0)
def frame(f):
    t=f/FPS; k=ez(f/N); lin=f/N; br=.7*math.sin(t*2.4); bl=lambda ts:1. if any(a<=t<a+.11 for a in ts) else 0.; T_=T0+t
    GO=.75 if SH=='DB' else -9; HIT=.78 if SH=='DC' else -9; UN=.62 if SH=='DD' else -9; on=SH!='DA' and (SH!='DB' or t>GO); rad=SH in('DD','DE') or (SH=='DC' and t>HIT); sw=math.sin(t*3.6)*(1. if rad else 0.)
    kick=damp(t,1,1)*0+.10*math.sin(t*2.6); sit=dict(SIT,shL=D(.02+.5*kick,.02,-1),shR=D(.02-.5*kick,-.02,-1)); hp=P(head=(5,0,-8),spine=(4+br,0,0),chest=(2,0,0),spL=-3,spR=-3,**HB_,**sit); dp=P(STD,spine=(2+br*.6,0,0)); dy=-78; de,he_='calm','calm'; pad.hide_render=word.hide_render=und.hide_render=pen.hide_render=SH not in('DA','DE'); wk=0.; jol=0.; plug_at=V((MX+.52,1.50,.36)); hyaw=8; dloc=V(DP)
    if SH=='DA':                         # she reads her chart, nods, reaches for the switch
        n_=.5*math.sin(t*7)*ez((t-1.3)/.3)*(1-ez((t-2.3)/.3)); w=ez((t-3.1)/.7); dp=P(dp,head=(18*(1-w)+5*n_,0,12*w),faL=D(.95,-.60,.18)); dp=mixp(dp,P(dp,uaR=D(.80,.10,-.55),faR=D(1,.25,.10)),w); hp['head']=(6-4*ez((t-1.)/.5),0,-14*ez((t-1.)/.5)); de='proud' if t<3.1 else 'focus'; he_='soft' if t>1.2 else 'worried'
    if SH=='DB': dp=mixp(P(dp,uaR=D(.80,.10,-.55),faR=D(1,.25,.10),head=(4,0,10)),P(dp,head=(10,0,10),spine=(9,0,0)),ez((t-1.1)/.5)); de='puzzled' if t>1.3 else 'focus'
    if SH=='DC':
        w=ez((t-.10)/.38)*(1-ez((t-(HIT-.10))/.10)); h=ez((t-HIT+.10)/.10)*(1-ez((t-1.25)/.4)); dp=mixp(dp,P(dp,uaR=D(.15,-.45,.95),faR=D(.35,.25,1.),spine=(-4,0,0),fiR=1.),w); dp=mixp(dp,P(dp,uaR=D(.80,.15,.02),faR=D(.95,.42,-.30),spine=(10,0,0),fiR=1.),h); jol=damp(t-HIT,38,6); q=ez((t-1.7)/.4); dp['head']=(4+2*sw*q,6*sw*q,10-22*q*ez((t-3.0)/.5)); hp['head']=(3,7*sw*q,-8-10*q); hp['spine']=(4+br,2.5*sw*q,0); he_='puzzled' if t<HIT else 'shock' if t<1.6 else 'puzzled' if t<2.4 else 'smile'; de='mad' if t<HIT+.12 else 'puzzled' if t<1.0 else 'shock' if t<2.2 else 'flat' if t>3. else 'puzzled'
    if SH=='DD':
        a=ez((t-.05)/.35); b=ez((t-UN)/.22); dloc=V((1.42,.42,0)); dy=-62; dp=mixp(dp,P(dp,uaR=D(.35,-.35,-1),faR=D(.55,-.35,-.75),spine=(12,0,0),fiR=.9),a); dp=mixp(dp,P(dp,uaR=D(.55,-.45,-.35),faR=D(.55,-.10,.95),spine=(1,0,0),fiR=.9),b); dp['head']=(6-4*b,3*sw*b,-6*b); hp['head']=(3,6*sw,-26*ez((t-1.1)/.3)); hp['spine']=(4+br,2.2*sw,0); de='focus' if t<UN+.25 else 'shock' if t<1.75 else 'flat'; he_='smile' if t<1.1 else 'puzzled'
    if SH=='DE':
        tn_=ez((t-2.75)/.40); dloc=V((.98,-.16,0)); dy=-58; dp=P(dp,uaL=D(.42,.12,-1),faL=D(1,-.42,.30),uaR=D(.45,-.18,-1),faR=D(.95,.62,.38),head=(20,0,0),fiR=.8); wk=1-ez((t-2.3)/.3); dp=mixp(dp,P(dp,uaL=D(.62,.02,-.80),faL=D(.95,-.42,.28),uaR=D(.1,-.25,-1),faR=D(.5,.1,-1),head=(2,0,0)),tn_); de='focus' if t<2.6 else 'proud' if t<3.6 else 'happy'; he_='puzzled'; hp['head']=(3,6*sw*(1-tn_),-30); hp['spine']=(4+br,2*sw*(1-tn_),0)
    rset(he,hp,HP,hyaw,ground=False); wearsit(BO,he,hyaw); dc.set(dp,dloc,dy) if False else rset(dc,dp,dloc,dy); mood(he,he_,blink=bl((.9,2.9,4.3))); mood(dc,de,blink=bl((.5,2.6,4.0)))
    mo.location=V((MX+.018*jol,MY,.87+abs(.02*jol))); mo.rotation_euler=(0,.07*jol,0); [setattr(o,'hide_render',not on or rad) for o in (tr.o,zero,lab)]; [setattr(o,'hide_render',not rad) for o in [fm]+bars]
    if on and not rad:                   # flat green line, drawn from the left
        u=min(1,(t-GO)/.45) if SH=='DB' else 1; c=[]; X0,X1=-.262,-.262+.375*max(.02,u)
        for i in range(tr.n):
            x=lp(X0,X1,i/(tr.n-1)); z=.15+.0015*math.sin(x*60+t*9)
            for q in range(5): c+=[x,-.194+.0036*math.cos(1.2566*q),z+.0036*math.sin(1.2566*q)]
        tr.me.vertices.foreach_set('co',c); tr.me.update(); zero.hide_render=u<1 or (SH=='DB' and t<1.9 and int(t*8)%2==1)
    if rad: [setattr(b,'scale',(1,1,.03+.19*abs(math.sin(t*(5.1+.7*i)+i*1.9))*(.55+.45*math.sin(t*7.2)))) for i,b in enumerate(bars)]
    music(t-(HIT if SH=='DC' else -4),rad)
    for i,(x,z) in enumerate(SP): p=onbone(he,'chest' if z>1.24 else 'spine',(x,-.118,z)); PD[i].location=p; PD[i].rotation_euler=(0,0,math.radians(hyaw)); WR[i].set(p+V((0,-.006,0)),mo.location+V((-.29,-.12+.02*(i%6),.10+.05*(i//6))),.16+.018*(i%5),V((0,-.10-.012*(i%4),0)))
    if SH=='DD': h=rpt(dc,'hand.R',.9); plug_at=plug_at.lerp(h,ez((t-.45)/.18)); plug.rotation_euler=(lp(-1.57,-.3,ez((t-UN)/.25)),0,0); 
    elif SH=='DE': plug_at=V((MX+.45,.45,.03)); plug.rotation_euler=(1.4,0,.6)
    else: plug.rotation_euler=(-1.57,0,0)
    plug.location=plug_at; CB.set(mo.location+V((.20,.18,.08)),plug_at+V((0,-.03,0)),.30 if SH!='DE' else .02)
    if SH in('DA','DE'):
        h=rpt(dc,'hand.L',.75); fw=V((math.sin(math.radians(dy)),-math.cos(math.radians(dy)),0)); 
        if SH=='DA': pad.location=h+V((0,0,.05))+fw*.02; pad.rotation_euler=(math.radians(-38),0,math.radians(dy+180)); word.hide_render=und.hide_render=pen.hide_render=True
        else:
            tn_=ez((t-2.75)/.40); pad.location=h+V((0,0,.06+.03*tn_))+fw*(.02+.03*tn_); pad.rotation_euler=(math.radians(lp(-42,0,tn_)),0,math.radians(lp(dy+180,-24+360,tn_))); word.hide_render=und.hide_render=t<2.6; r_=rpt(dc,'hand.R',.9); pen.location=r_+V((.004*math.sin(t*31)*wk,0,.006*math.sin(t*37)*wk-.05)); pen.rotation_euler=(.35,.45,0); pen.hide_render=t>2.8
    if SH=='DA': c_=V((lp(-.25,.12,k),lp(-3.35,-3.0,k),1.42)); return c_,look(c_,(lp(.10,.28,k),.3,lp(1.12,1.10,k))),lp(29,31,k),3.2,3.6
    if SH=='DB': c_=V((lp(.34,.50,k),lp(-1.10,-.62,k),lp(1.24,1.16,k))); return c_,look(c_,(lp(.72,.62,k),.45,lp(1.14,1.10,k))),lp(36,40,k),(V((MX,MY,1.1))-c_).length,2.6
    if SH=='DC': c_=V((lp(.10,.20,k),lp(-2.35,-2.15,k)+.02*jol,1.36+.012*jol)); return c_,look(c_,(.40,.35,1.18+.01*jol)),lp(31,33,k),2.5,3.6
    if SH=='DD': c_=V((lp(.02,.10,k),-2.45,1.30)); return c_,look(c_,(.44,.4,1.10)),lp(33,34,k),2.7,3.6
    tn_=ez((t-2.75)/.6); c_=V((lp(-.10,.10,k),lp(-1.62,-1.45,k),lp(1.42,1.38,k))); return c_,look(c_,(lp(.82,.76,tn_),-.12,lp(1.45,1.45,tn_))),lp(33,35,k),lp(1.75,1.5,tn_),2.6
go(SH,N,frame,[he,dc])
