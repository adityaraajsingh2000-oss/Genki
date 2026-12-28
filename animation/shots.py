# usage: python shots.py <A..K> still 0.2,1.0 [pct] [samples]   |   python shots.py <A..K> anim [f0-f1]
import sys,time,json; sys.path.insert(0,'/root/w/proj/demo')
from world import *
from bpy_extras.object_utils import world_to_camera_view as w2c
NAME,MODE=sys.argv[1],sys.argv[2]; ARG=sys.argv[3] if len(sys.argv)>3 else ''; PCT=int(sys.argv[4]) if len(sys.argv)>4 else 100; SMP=int(sys.argv[5]) if len(sys.argv)>5 else 12
DUR=dict(A=2.6,B=1.8,C=1.7,D=2.5,E=1.3,F=2.25,G=1.35,H=1.0,I=.95,J=2.05,K=2.4)
T.reset_scene(); sc=bpy.context.scene; he=Hero(); build_sky(); build_city(); blob=build_roof(); met=Meteor(); boom=Boom(met) if NAME in 'ABFJK' else None; chips=Chips() if NAME in 'ABFK' else None
L.setup_lighting(sc,world=True); L.render_settings(sc,'final'); r_=sc.render; r_.use_compositing=False; r_.use_motion_blur=False; r_.resolution_percentage=PCT
sc.eevee.use_overscan=False; sc.eevee.use_shadows=False; bpy.data.objects['Light_Sun'].data.use_shadow=False; sc.eevee.taa_render_samples=SMP; r_.filter_size=1.4; r_.use_persistent_data=True
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_end=6000; cd.clip_start=.05; cam.rotation_mode='QUATERNION'
sm=lambda f,a,s=1.:V((math.sin(f*41+s)*a,math.sin(f*33+2*s)*a*.6,math.sin(f*53+3*s)*a))
def shoot(p,tg,lens,roll=0,sh=0,t=0,key=None):
    p,tg=V(p),V(tg); q=(tg-p).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))
    if sh: o=sm(t,sh); p=p+q@V((o.x,o.z,0)); q=q@Quaternion((0,0,1),o.y*.06)
    cam.location=p; cam.rotation_quaternion=q; cd.lens=lens
    k=q@V(key or (-.62,.42,.66)); sc['key_dir']=tuple(k.normalized()); bpy.context.view_layer.update()
def px(p):
    v=w2c(sc,cam,V(p)); return [v.x*1920,(1-v.y)*1080,v.z]
def rad(p,r):                      # on-screen radius in pixels
    return r/max(.1,(V(p)-cam.location).length)*cd.lens/36*1920
def fistpt(s='R'): return he.pt('hand.'+s,.75)
def nomet(): met.set((0,0,0),(0,0,1),0,vis=False)
def shadow(x,y,z,h):
    blob.hide_render=h>5 or h<-.2; k=1/(1+.5*max(0,h)); blob.location=(x,y,z+.02); blob.scale=(.46*k,.40*k,1)
def dust(c,t,n=26,s=1.,life=.8,col=((.97,.91,1.),(.72,.60,.84)),v=V((0,0,0))):
    """ring of dust: blasted out along the floor, slowed by air drag, curls up and dies"""
    boom.hide()
    for i,(o,d,_,sz,dl,lf,rt) in enumerate(boom.pf[:n]):
        a=t/(life*(.65+.45*((i*7)%5)/4))
        if a<=0 or a>=1: continue
        o.hide_render=False; th=i/n*6.283+rt*.08; sp=(3.9 if i%3 else 2.7)*s; R=.35*s+sp*(1-math.exp(-5.5*t))/1.35; g=s*(.13+.06*((i*5)%4)/3)*(1.+1.5*eo(a))*min(1,a/.08)**.5*(1-a)**.75
        o.location=V(c)+V((math.cos(th)*R,math.sin(th)*R,g*.45+s*.55*a*a*(1+.6*math.sin(i*3))))+v*(1-math.exp(-3*t))/3; o.scale=(g*1.2,g*1.2,g*.95); o.rotation_euler=(rt,rt*2,rt+a*1.5); f=min(1,a*1.3); o.color=tuple(col[0][k]*(1-f)+col[1][k]*f for k in range(3))+(1,)
def air(c,t,s=1.,life=.42,n=72):
    """air-splash crown: a pressure ring in real perspective (projected 3D points), drawn in post"""
    if not 0<=t<life: return None
    a=t/life; R=s*(.5+4.6*eo(a,2.6)); h=s*.95*math.sin(min(1,a*1.25)*math.pi)**.8*(1-a*.4); c=V(c); r=random.Random(3); lo=[];hi=[];sp=[]
    for i in range(n):
        th=i/n*6.283; e=V((math.cos(th),math.sin(th),0)); k=.75+.5*r.random(); lo.append(px(c+e*R*.90)); hi.append(px(c+e*(R*1.04)+V((0,0,h*.30*k))))
        if i%2: sp.append((px(c+e*R*(.98+.1*r.random())+V((0,0,h*.35))),px(c+e*R*(1.12+.30*r.random())+V((0,0,h*(.7+.9*r.random()))))))
    return dict(lo=lo,hi=hi,sp=sp,a=(1-a)**1.1,w=max(1.5,rad(c,.06*s)))
def sst(t,t0,sq=.86,stv=1.22):
    """squash in the tuck, stretch on the push-off, then settle"""
    if t<t0-.20: return 1.
    if t<t0-.05: return lp(1,sq,ez((t-t0+.20)/.12))
    if t<t0+.05: return lp(sq,stv,ez((t-t0+.05)/.08))
    s_=t-t0-.05; return 1+(stv-1)*math.exp(-5.5*s_)*math.cos(s_*9)
def runtab(v,dt=1/240,n=1200):
    x=0;ph=0;o=[]
    for i in range(n): o.append((x,ph)); vv=v(i*dt); x+=vv*dt; ph+=vv*dt/(1.5+.13*vv)
    return lambda t:(lambda f,i:(lp(o[i][0],o[i+1][0],f-i),lp(o[i][1],o[i+1][1],f-i)))(max(0,min(n-2,t/dt)),int(max(0,min(n-2,t/dt))))
CYC=lambda v:1.5+.13*v
def arms(p,**k): return P(p,**k)
# ---------------------------------------------------------------- pose library
STAND=P(uaL=D(-.12,.34,-1),uaR=D(-.12,-.34,-1),faL=D(.28,.05,-1),faR=D(.28,-.05,-1),thL=D(.02,.17,-1),thR=D(.02,-.17,-1),shL=D(-.04,.06,-1),shR=D(-.04,-.06,-1))
HIPS=P(STAND,uaL=D(-.35,.8,-.75),faL=D(.35,-.85,-.35),uaR=D(-.35,-.8,-.75),faR=D(.35,.85,-.35),fiL=.75,fiR=.75,spL=4,spR=4)
CROUCH=P(hips=(38,0,0),spine=(14,0,0),chest=(10,0,0),head=(-48,0,0),thL=D(.85,.28,-.42),shL=D(-.62,.02,-.8),thR=D(.85,-.28,-.42),shR=D(-.62,-.02,-.8),uaL=D(-.85,.4,-.35),faL=D(-.5,.2,-.6),uaR=D(-.85,-.4,-.35),faR=D(-.5,-.2,-.6),fiL=.9,fiR=.9,curl=(20,0,0))
LEAP=P(hips=(8,0,0),chest=(-10,0,0),head=(-22,0,0),uaL=D(-.35,.55,-.85),faL=D(-.35,.35,-.9),uaR=D(.2,-.3,1),faR=D(.1,-.05,1),fiL=1.,fiR=1.,thL=D(.75,.12,-.6),shL=D(-.5,.05,-.85),thR=D(-.25,-.1,-1),shR=D(-.5,-.05,-.85),ftL=30,ftR=55,curl=(-35,0,0))
FALL=P(hips=(12,0,0),head=(4,0,0),uaL=D(-.1,.9,.75),faL=D(.0,.35,1),uaR=D(-.1,-.9,.75),faR=D(.0,-.35,1),thL=D(.75,.3,-.65),shL=D(-.4,.05,-.9),thR=D(.35,-.3,-.9),shR=D(-.75,-.05,-.65),ftL=20,ftR=35,fiL=.2,fiR=.2,curl=(45,0,0))
LAND=P(hips=(42,0,0),spine=(16,0,0),chest=(12,0,8),head=(-52,0,0),thL=D(.88,.5,-.05),shL=D(-.28,.05,-1),thR=D(.5,-.75,-.42),shR=D(-.95,-.05,-.38),ftR=48,uaR=D(.45,-.35,-.85),faR=D(.12,.12,-1),fiR=1.,uaL=D(-.75,.75,.25),faL=D(-.55,.55,.5),fiL=.3,curl=(-40,0,0))
FLY=P(hips=(10,0,25),spine=(0,0,12),chest=(-8,0,18),head=(-38,0,-42),uaR=D(-.75,-.75,.25),faR=D(.15,-.35,1),fiR=1.,uaL=D(.9,.25,.05),faL=D(.95,-.05,.35),fiL=.35,thL=D(.7,.15,-.6),shL=D(-.75,.05,-.6),thR=D(-.35,-.15,-.95),shR=D(-.75,-.05,-.7),ftL=35,ftR=60,curl=(-40,0,0))
WIND=P(FLY,chest=(-10,0,34),uaR=D(-1.,-.5,.12),faR=D(-.2,-.35,.95))
PUNCH=P(hips=(18,0,-22),spine=(6,0,-14),chest=(4,0,-24),head=(-24,0,46),uaR=D(1,-.05,.10),faR=D(1,0,.10),fiR=1.,uaL=D(-.8,.55,-.25),faL=D(-.25,.35,-.6),fiL=1.,thL=D(-.15,.12,-1),shL=D(-.75,.05,-.7),thR=D(.55,-.15,-.8),shR=D(-.75,-.05,-.55),ftL=60,ftR=40,spR=0,curl=(-55,0,0))
VICT=P(hips=(-4,0,0),chest=(-6,0,-8),head=(-6,0,8),uaR=D(.10,-.80,.85),faR=D(.05,-.16,1),fiR=1.,uaL=D(-.3,.8,-.75),faL=D(.35,-.85,-.35),fiL=.8,spR=16,thL=D(.05,.26,-1),thR=D(.02,-.26,-1),shL=D(-.04,.12,-1),shR=D(-.04,-.12,-1))
PUMP=P(chest=(4,0,0),uaL=D(.55,.42,-.75),faL=D(.35,-.12,1),uaR=D(.55,-.42,-.75),faR=D(.35,.12,1),fiL=1.,fiR=1.,spL=9,spR=9)
ld=lambda t:t
YX=Quaternion((0,0,1),math.pi/2)
def lean(a,yaw=90,roll=0): return Quaternion((0,0,1),math.radians(yaw))@Quaternion((1,0,0),math.radians(a))@Quaternion((0,1,0),math.radians(roll))
MET_FAR=V((330,82,172)); HITC=V((62,9,46))
# ---------------------------------------------------------------- shots
TUCK=P(CROUCH,hips=(44,0,0),spine=(20,0,0),chest=(16,0,0),head=(-66,0,0),uaL=D(-1,.35,.12),faL=D(-.9,.15,.25),uaR=D(-1,-.35,.12),faR=D(-.9,-.15,.25),thL=D(.95,.22,-.12),shL=D(-.72,.02,-.69),thR=D(.95,-.22,-.12),shR=D(-.72,-.02,-.69),ftL=16,ftR=16,curl=(35,0,0))
EXT=P(hips=(4,0,0),chest=(-12,0,0),head=(-20,0,0),uaL=D(.12,.28,1),faL=D(.1,.02,1),uaR=D(.12,-.28,1),faR=D(.1,-.02,1),fiL=1.,fiR=1.,thL=D(-.12,.09,-1),shL=D(-.18,.03,-1),thR=D(-.20,-.09,-1),shR=D(-.30,-.03,-1),ftL=66,ftR=66,spL=14,spR=14,curl=(-50,0,0))
RA=runtab(lambda t:9.5+4*min(1,t/.6)); AL=1.30; AP=1.02; AX=-68.2
def A(t):
    fx={}; nomet(); s=t-AL; g=44.; vz=66.; he.express('angry',.85); boom.hide(); chips.hide()
    if t<AL:                                             # run-up, gather step, deep tuck
        d1=RA(AP)[0]; tt=min(t,AP); x,ph=RA(tt); y0=AX-.55-d1; y=y0+x; v=9.5+4*min(1,tt/.6); p=runpose(ph+.30,CYC(v),24)
        if t>AP-.10: hop=P(FALL,uaL=D(-.9,.5,-.3),faL=D(-.7,.3,-.4),uaR=D(-.9,-.5,-.3),faR=D(-.7,-.3,-.4),hips=(20,0,0),head=(-30,0,0),dz=-.02); p=mixp(p,hop,ez((t-AP+.10)/.10))
        if t>AP: y=AX-.55+.55*eo((t-AP)/.16); p=seq(t,[(AP,p,ez),(AP+.15,TUCK,eo),(AL-.045,P(TUCK,hips=(47,0,0)),ez),(AL,EXT,ei)])
        he.st=sst(t,AL); hp=V((-8.6,y,-42)); he.set(p,hp,180,t>AP+.02); shadow(-8.6,y,-42,0)
    else:                                                # ballistic flight, constant gravity
        P_=lambda q:V((lp(-8.6,-6,q/1.9),AX+36*q,-42+vz*q-.5*g*q*q)); hp=P_(s); blob.hide_render=True; he.st=sst(t,AL)
        p=seq(s,[(0,EXT,ez),(.34,EXT,ez),(.72,LEAP,ez),(1.9,P(LEAP,uaL=D(-.2,.9,-.4),faL=D(-.1,.6,.2),uaR=D(-.1,-.9,.4),faR=D(0,-.4,1)),ez)]); he.set(p,hp,lean(lp(24,2,ez(s/1.1)),180),False)
        dust((-8.6,AX,-42),s,30,1.25,1.0); chips.set((-8.6,AX,-42),s,1.15)
    a=ez((t-AL+.02)/1.35); c0=V((-10.9,-79.6,-41.15)).lerp(V((-11.3,-75.2,-41.5)),ez(t/AL)); h_=(hp if t<AL else P_(max(0,s-.03)))+V((0,0,1.0)); cp=c0.lerp(h_+V((-5.5,-9.5,1.2-2.5*(1-a))),ez((s-.10)/.75))
    f0=V((-6.2,-62,-37.2)); near=V((-7.4,AX+1,-40.1)); tg=f0.lerp(near,ez((t-.45)/.6)).lerp(h_+(V((-6,0,0))-h_).normalized()*3.2*ez((s-.35)/.8)+V((0,0,.5)),ez((s-.01)/.22))
    shoot(cp,tg,lp(22,lp(25,24,a),ez((t-.5)/.6)),roll=-3+5*a,sh=.14*math.exp(-6*s) if s>0 else .008,t=t)
    if s>=0:
        fx['air']=air((-8.6,AX,-41.95),s,1.15); fx['lines']=dict(c=px(hp+V((0,0,.8))),a=.8*math.exp(-1.8*s)); fx['trail']=[px(P_(max(0,s-i*.016))+V((0,0,.7))) for i in range(13)]
    return fx
def B(t):
    fx={}; nomet(); ti=.26; tau=max(0,ti-t); z=20*tau+16.5*tau*tau; C=V((-6,0,0)); he.st=1.12 if t<ti else 1-.16*math.exp(-9*(t-ti))*math.cos((t-ti)*16)
    p=seq(t,[(0,FALL,ez),(ti,P(FALL,thL=D(.3,.2,-1),thR=D(.2,-.2,-1),shL=D(-.1,0,-1),shR=D(-.1,0,-1)),ei),(ti+.07,LAND,eo),(ti+.13,P(LAND,hips=(46,0,0)),ez),(.86,P(LAND,hips=(40,0,0),head=(-50,0,0)),ez),(1.34,P(STAND,chest=(-7,0,0),head=(4,0,0),fiL=1.,fiR=1.),lambda q:back(q,.8)),(1.8,P(STAND,chest=(-3,0,0),head=(-3,0,0),fiL=.9,fiR=.9),ez)])
    he.set(p,C+V((0,0,z)),22,t>ti); he.express('angry',.9 if t<1.0 else .9*(1-ez((t-1.)/.2)),grin=ez((t-1.12)/.12)); shadow(-6,0,0,z)
    if t>ti: dust(C,t-ti,30,1.0,.95); chips.set(C,t-ti,1.)
    else: boom.hide()
    u=ez((t-.7)/.9); shoot(V((-3.1,-4.0,.42)).lerp(V((-3.6,-3.7,.95)),u),V((-6,0,.95+min(z,4)*.35)).lerp(V((-5.9,0,1.12)),u),lp(23,27,u),roll=5*(1-u),sh=.16*math.exp(-7*(t-ti)) if t>ti else .01,t=t)
    if t<ti: fx['vlines']=.9
    if ti<=t<ti+.30: fx['lines']=dict(c=px(C+V((0,0,.6))),a=1-(t-ti)/.30)
    fx['air']=air(C+V((0,0,.05)),t-ti,.95)
    return fx
def C(t):
    fx={}; q=.62; tap=max(0,math.sin((t)*2*math.pi*3.2)) if t<.95 else 0; hd=ez((t-1.0)/.22)
    p=mixp(P(HIPS,ftR=-20*tap,head=(2,0,-16+5*math.sin(t*3)),curl=(6*math.sin(t*9),0,0)),P(HIPS,head=(-26,0,8),chest=(-5,0,0),uaL=D(-.2,.45,-1),faL=D(.3,.1,-1),fiL=.2,curl=(24*math.exp(-3*max(0,t-1.05))*math.sin(t*22),0,0)),hd)
    he.express('neutral'); he.set(p,(-6,0,0),88); shadow(-6,0,0,0)
    g=ez((t-.62)/.5); m=MET_FAR+V((140,45,120))*(1-ez((t-.6)/1.6)); met.set(m,m-V((0,0,0)),t,scale=2.6,vis=t>.6)
    shoot(V((-10.6,-2.5,1.30)).lerp(V((-9.7,-2.2,1.2)),t/1.7),V((6,3.0,4.6)),21,sh=.015*g,t=t,key=(-.75,.35,.5))
    if t>.6: fx['flare']=dict(c=px(m),r=130*g+420*math.exp(-((t-.80)/.10)**2),a=g); fx['warm']=dict(c=px(m),a=.35*g)
    return fx
def D_(t):
    fx={}; nomet(); tr=ez((t-.55)/.22); wow=ez((t-.98)/.10); g=back((t-1.38)/.20,2.2) if t>1.38 else 0; hop=abs(math.sin((t-1.5)*math.pi*3.1))*math.exp(-1.1*(t-1.5)) if t>1.5 else 0
    p=mixp(P(STAND,head=(1,0,-6)),P(STAND,head=(-15,4,26),chest=(-3,0,6)),tr); p=mixp(p,P(PUMP,head=(-15,7,25),chest=(-4,0,8)),back((t-1.42)/.24,1.4) if t>1.42 else 0); p['dz']=.05*hop; p['curl']=(26*math.sin(t*26)*(math.exp(-4*abs(t-.72))+math.exp(-3*max(0,t-1.4))*(t>1.4)),0,0)
    bl=max(math.exp(-((t-.36)/.045)**2),math.exp(-((t-1.33)/.05)**2),math.exp(-((t-2.25)/.045)**2))
    nm='neutral' if t<.9 else 'surprised'
    he.express(nm,wow if nm!='neutral' else 1,grin=max(0,min(1.12,g)),blink=bl,look=ez((t-.45)/.10)*(1 if t<2.6 else 0)); yaw=72; he.set(p,(-6,0,0),yaw); shadow(-6,0,0,0)
    if t>.80: k=(t-.80)/1.7; he.sweat(-.150-.03*k,.140-.095*(ez(k*.9)*.75+.25*k)); 
    else: he.sweat(None)
    F=V((math.sin(math.radians(yaw)),-math.cos(math.radians(yaw)),0)); Lf=V((-F.y,F.x,0))
    u=ez(t/2.5); c=V((-6,0,1.36)); shoot(c+F*lp(2.25,1.72,u)+Lf*.28+V((0,0,-.18)),c+Lf*.13+V((0,0,-.02-.05*hop)),lp(34,36,u),roll=-4*ez((t-1.3)/.3),sh=.004+.012*g*math.exp(-3*max(0,t-1.4)),t=t,key=(-.62+1.24*0,.42,.66))
    fx['warm']=dict(c=[2050,60,1],a=.55*tr*(1+.15*math.sin(t*31))); 
    if t>1.38: fx['spark']=dict(c=px(he.pt('head',.45)),r=rad(c,.42),a=max(0,1-(t-1.38)/.5),k=(t-1.38)/.5)
    return fx
def E(t):
    fx={}; he.express('neutral'); he.set(P(HIPS,head=(-26,0,0)),(12,0,0),90); blob.hide_render=True; u=t/1.3
    m=V((172,62,128)).lerp(V((104,34,76)),u**1.15); met.set(m,m,t,scale=1.+.0*u)
    cp=m+V((12,27,15)).lerp(V((20,20,14)),u); shoot(cp,(m*.62+V((6,0,0))*.38).lerp(m*.72+V((6,0,0))*.28,u),21,roll=-10+7*u,sh=.28,t=t,key=(-.5,.2,.85))
    fx['fire']=dict(c=px(m),r=rad(m,met.R),a=.5); fx['lines']=dict(c=px(m-m*.4),a=.4); fx['embers']=dict(c=px(m),v=[a-b for a,b in zip(px(m+m.normalized()*10)[:2],px(m)[:2])],a=1.); return fx
FV=lambda t:21*(1-math.exp(-t/.34)); RF=runtab(FV); FS=.26; FP=1.60; FL=1.86; FX0=-7.2
def fxp(t):
    if t<FS: return FX0
    if t<FP: return FX0+RF(t-FS)[0]
    return FX0+RF(FP-FS)[0]+1.7*eo((t-FP)/.20)
def F(t):
    fx={}; he.express('angry',.9,grin=1. if t<.2 else 0); x=fxp(min(t,FL)); xe=fxp(FL); s=t-FL; he.st=sst(t,FL,.85,1.24); boom.hide(); chips.hide(); JP=lambda q:V((xe+15*q,0,30*q-15*q*q))
    SET=P(CROUCH,hips=(48,0,0),head=(-60,0,0),thL=D(.9,.15,-.35),shL=D(-.62,0,-.78),thR=D(-.25,-.15,-1),shR=D(-.86,0,-.5),ftR=50,uaL=D(-.75,.35,-.35),faL=D(-.1,.2,-1),uaR=D(.7,-.3,-.5),faR=D(.8,.15,.5),curl=(18,0,0))
    if t<FP:
        q=max(0,t-FS); v=FV(q); p=runpose(RF(q)[1]+.02,CYC(v),lp(44,26,ez(q/.6)))
        if t<FS+.13: p=mixp(SET if t<FS else P(SET,hips=(40,0,0)),p,ez(q/.13)); p['dz']=p['dz'] if t>=FS else -.0
        if t<FS: p=seq(t,[(0,P(SET,hips=(38,0,0)),ez),(FS-.06,SET,ez),(FS,P(SET,hips=(46,0,0)),ez)])
        if t>FP-.09: p=mixp(p,P(FALL,uaL=D(-.9,.5,-.3),faL=D(-.7,.3,-.4),uaR=D(-.9,-.5,-.3),faR=D(-.7,-.3,-.4),hips=(18,0,0),head=(-30,0,0)),ez((t-FP+.09)/.09))
        he.set(p,(x,0,0),90,t<FS+.10); shadow(x,0,0,0)
    elif t<FL:
        p=seq(t,[(FP,P(FALL,hips=(18,0,0),head=(-30,0,0)),ez),(FP+.15,TUCK,eo),(FL-.045,P(TUCK,hips=(47,0,0)),ez),(FL,EXT,ei)]); he.set(p,(x,0,0),90); shadow(x,0,0,0)
    else: hp=JP(s); he.set(seq(s,[(0,EXT,ez),(.22,EXT,ez),(.5,LEAP,ez)]),hp,lean(26),False); shadow(20,0,0,9); dust((xe,0,0),s,34,1.2,.9); chips.set((xe,0,0),s,1.1)
    if t<FL:
        for i in range(30):                              # dust kicked back by each push-off
            tb=FS+.02+i*.044; a=(t-tb)/.45
            if 0<a<1 and tb<FP+.12:
                o,d,_,_,_,_,rt=boom.pf[i]; o.hide_render=False; xb=fxp(tb)-.35; g=(.16+.09*(i%3==0))*(1+1.3*a)*min(1,a/.1)*(1-a)**.7; o.location=(xb-1.5*(1-math.exp(-5*a*.45)),(-.12 if i%2 else .12)+d.y*.3*a,g*.6+.35*a); o.scale=(g*1.25,g,g); o.rotation_euler=(rt,rt+a*2,0); o.color=(.95,.88,1.,1)
    m=V((150,48,105)).lerp(V((112,34,80)),t/2.25); met.set(m,m,t)
    lag=fxp(max(0,min(t,FL)-.05)); u=ez((t-.12)/.5); e=ez((t-1.30)/.5); cx=lp(-5.0,lag+1.1,u) if t<FL else lag+1.1
    b=V((cx+lp(.2,1.0,u),lp(-3.3,-4.7,u),lp(.55,.42,u))); tg=V((lag+lp(.25,1.9,u)-1.0*e,0,lp(.85,1.12,u))); up=ez((s+.01)/.25) if s>0 else 0
    if s>0: b=b+V((-1.8*up,-.8*up,-.1*up))+(JP(max(0,s-.04))-V((xe,0,0)))*.62*ez((s-.04)/.25); tg=tg.lerp(JP(max(0,s-.02))+V((1.5,0,1.0)),up)
    shoot(b,tg,lp(30,22,u)+4*up,roll=lp(2,-7,u),sh=.012+.02*u+(.16*math.exp(-6*s) if s>0 else 0),t=t)
    if t>FS+.15 and s<0: fx['hlines']=min(1,(t-FS-.15)/.3)*(1-.75*ez((t-FP)/.1))
    fx['warm']=dict(c=px(m),a=.35)
    if s>=0: fx['air']=air((xe,0,.05),s,1.1); fx['lines']=dict(c=px(he.pt('chest')),a=max(0,1-s/.45)); fx['trail']=[px(JP(max(0,s-i*.014))+V((0,0,.7))) for i in range(12)]
    return fx
FD=V((.72,.10,.62)).normalized()
def G(t):
    fx={}; nomet(); blob.hide_render=True; u=t/1.35; hp=V((24,1,8)).lerp(V((44,5,29)),u); e=ez((t-.35)/.7)
    p=mixp(P(LEAP,head=(-34,0,0),uaR=D(-.5,-.7,.35),faR=D(.15,-.2,1)),FLY,ez(t/.4)); p=dict(p); p['uaR']=(p['uaR'].normalized()+sm(t,.05*e)); p['curl']=(-40+9*math.sin(t*40),0,0)
    he.express('angry',1.,grin=0); he.set(p,hp,lean(26+3*math.sin(t*4),90),False)
    c=hp+V((0,0,1.05)); shoot(c+V((2.9,-1.7,1.15)).lerp(V((2.1,-1.55,.62)),ez(u)),c+V((0,-.1,.06)).lerp(V((0,-.25,.22)),u),25,roll=lp(12,-4,u),sh=.02+.03*e,t=t)
    f=fistpt(); fx['bolt']=dict(c=px(f),r=rad(f,.12+.17*e),a=.25+.75*e); fx['lines']=dict(c=px(c),a=.6); fx['vig']=.4*e; return fx
def H_(t):
    fx={}; nomet(); blob.hide_render=True; u=t/1.0; hp=V((46,5,31)); e=ei(u,1.6)
    p=P(FLY,chest=(0,0,4),hips=(0,0,4),spine=(0,0,0),head=(-14,0,-14),uaR=D(.45,-.85,-.35),faR=D(.42,.10,1),uaL=D(-.4,.7,-.8),spR=8); p['faR']=p['faR'].normalized()+sm(t,.035*(1+e)); p['curl']=(-40+9*math.sin(t*40),0,0)
    he.express('angry',1.,grin=ez((t-.62)/.1)); he.set(p,hp,lean(10,90),False); f=fistpt(); h=he.pt('head',.45); F_=V((1,0,0))
    c=f.lerp(h,lp(.40,.24,ez(u))); shoot(c+V((lp(1.45,.80,ez(u)),-.34,-.13)),c+V((0,0,.02)),30,roll=lp(-9,4,u),sh=.006+.016*e,t=t)
    fx['bolt']=dict(c=px(f),r=rad(f,.13+.10*e),a=.6+.4*e,conv=1.-u*.5); fx['lines']=dict(c=px(f),a=.8,inv=1); fx['vig']=.75; 
    if t>.91: fx['flash']=(t-.91)/.09
    return fx
TH=.36
SURF=[]
def I(t):
    fx={}; blob.hide_render=True; R=met.R; d=V((.76,.12,.56)).normalized(); hit=t>=TH; s=t-TH; spin0=(.5,.9,.4)
    if not SURF:
        met.set((0,0,0),d,0,spin=spin0); bpy.context.view_layer.update(); M=met.rock.matrix_world.inverted(); ok,l,n,_=met.rock.ray_cast(M@(d*-40),(M.to_3x3()@d).normalized()); SURF.append(-(met.rock.matrix_world@l).dot(d)); print('surf',SURF)
    MC=HITC+d*SURF[0]; push=d*(1.1*eo(s/.55)) if hit else V((0,0,0)); mp=MC+push+(d*(TH-t)*34 if not hit else V((0,0,0)))
    met.crack.outputs[0].default_value=.05+(.15*ei(s/.58,1.3) if hit else 0); met.set(mp,d,t if not hit else TH+s*.4,spin=(spin0[0]+(TH-t)*2.2*(not hit),.9,.4))
    ang=lean(26,90+math.degrees(math.atan2(d.y,d.x))); bd=ang.inverted()@d; HIT=P(PUNCH,uaR=bd,faR=bd,stR=1.5,head=(-34,0,46),uaL=-bd+V((.55,0,.1)),faL=V((-.2,-.5,.8)),thL=-bd+V((.1,0,-.5)),shL=-bd+V((0,0,-.1)),thR=-bd+V((-.1,-1.0,-.6)),shR=-bd+V((0,.1,-.3)))
    p=seq(t,[(0,WIND,ez),(TH-.12,P(WIND,chest=(-12,0,42),hips=(6,0,32)),ez),(TH,HIT,lambda q:ei(q,2.2))])
    he.express('angry',1.); he.st=1. if not hit else 1-.14*math.exp(-10*s); he.set(HIT,(0,0,0),ang,False); off=HITC-d*.02-fistpt()+push
    if not hit: off=off-d*(TH-t)*15-V((0,0,(TH-t)*1.2))
    he.set(p,off+(sm(t,.018) if hit else V((0,0,0))),ang,False); f=fistpt()
    side=V((d.y,-d.x,0)).normalized(); u=ez(t/TH); w=eo(s/.55) if hit else 0
    cp=HITC+side*lp(8.2,lp(5.4,4.5,w),u)-d*lp(5.0,lp(3.3,2.7,w),u)+V((0,0,-1.0)); shoot(cp,HITC-d*lp(1.7,.45,u)+V((0,0,-.05)),25,roll=-13,sh=.02 if not hit else .20*math.exp(-6*s)+.035,t=t)
    fx['bolt']=dict(c=px(f),r=rad(f,.24 if not hit else .19),a=1.); fx['lines']=dict(c=px(HITC),a=1.)
    if hit:
        fx['veins']=dict(c=px(f),m=px(mp),r=rad(mp,R*.98),k=min(1,s/.35),a=1.); fx['fr']=int(round(s*60)); fx['ring']=dict(c=px(f),r=rad(f,.5+7*eo(s/.4)),a=max(0,1-s/.42),flat=.9)
        if s>.5: fx['flash']=(s-.5)/.09
    return fx
def J(t):
    fx={}; met.set((0,0,0),(0,0,1),0,vis=False); blob.hide_render=True; met.crack.outputs[0].default_value=.045; tt=t*.95
    out=boom.set(HITC,tt+.05,push=FD*10); u=t/2.05; hs=1-math.exp(-1.6*t); hp=HITC+FD*(4+30*hs)+V((0,0,-3*t*t)); he.express('angry'); q_=lean(26); b_=q_.inverted()@FD; he.set(P(PUNCH,uaR=b_,faR=b_,stR=1.25,thL=-b_,shL=-b_,thR=-b_+V((0,-.5,-.3)),shR=-b_),hp,q_,False)
    shoot(HITC+V((-21,-33,-9)).lerp(V((-26,-42,-12)),eo(u,2)),HITC+V((3,0,0)).lerp(V((9,0,1)),u),23,roll=lp(-7,2,ez(u)),sh=.9*math.exp(-3.2*t),t=t,key=(.2,.1,.9))
    fx['flash']=max(0,1-t/.16); fx['ring']=dict(c=px(HITC),r=rad(HITC,3+95*eo(t/1.0,2)),a=max(0,1-t/1.0)**.8,flat=.92); fx['ring2']=dict(c=px(HITC),r=rad(HITC,2+60*eo(t/1.3,2)),a=max(0,1-t/1.2)*.8,flat=.35)
    fx['lines']=dict(c=px(HITC),a=max(0,1-t/.7)); fx['chunks']=[(px(a),px(a-b*.09),rad(a,s)) for a,b,s in out if px(a)[2]>0]; fx['fire']=dict(c=px(HITC),r=rad(HITC,20),a=1.3*math.exp(-1.6*t)); c=hp+V((0,0,.9)); fx['bolt']=dict(c=px(c),r=rad(c,1.3),a=1.); fx['trail']=[px(HITC+FD*(4+30*(1-math.exp(-1.6*max(0,t-i*.03))))+V((0,0,.9-3*max(0,t-i*.03)**2))) for i in range(12)]
    return fx
EM=[]
def K(t):
    fx={}; nomet(); ti=.30; tau=max(0,ti-t); z=16*tau+16.5*tau*tau; C=V((-1.2,0,0)); he.st=1.10 if t<ti else 1-.13*math.exp(-9*(t-ti))*math.cos((t-ti)*16)
    p=seq(t,[(0,FALL,ez),(ti,P(FALL,thL=D(.3,.2,-1),thR=D(.2,-.2,-1),shL=D(-.1,0,-1),shR=D(-.1,0,-1)),ei),(ti+.09,P(CROUCH,head=(-34,0,0)),eo),(ti+.30,CROUCH,ez),(ti+.62,VICT,lambda q:back(q,1.5)),(2.4,P(VICT,head=(-9,0,10)),ez)])
    he.set(p,C+V((0,0,z)),16,t>ti); on=ez((t-ti-.40)/.12); he.express('angry' if t<ti+.4 else 'surprised',1. if t<ti+.4 else .55,grin=on,blink=math.exp(-((t-1.62)/.05)**2)); shadow(C.x,0,0,z)
    if t>ti: dust(C,t-ti,26,.85,.8); chips.set(C,t-ti,.8)
    else: boom.hide()
    if not EM:
        a,b=T.flat('EmA','#ff7a2a'),T.flat('EmB','#fff0b0')
        for i in range(16):
            o=T.prim('cone','Em%d'%i,a,(0,0,0),(1,1,1),r1=1,r2=.02,seg=12); h=T.prim('sphere','Eh%d'%i,b,(0,0,0),(1,1,1),seg=12,rings=8); EM.append((o,h))
    r=random.Random(4)
    for o,h in EM:
        x,y,z0,s,sp,w=r.uniform(-230,190),r.uniform(260,360),r.uniform(60,260),r.uniform(.9,2.4),r.uniform(38,62),r.uniform(-1.2,2.5); v=V((-.55,0,-.84)); q=V((x,y,z0))+v*sp*(t+w); o.location=q-v*s*9; o.scale=(s,s,s*9); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(-v).to_track_quat('Z','Y'); h.location=q; h.scale=(s*1.15,)*3
    u=ez((t-.4)/1.6); shoot(V((.9,-3.6,.45)).lerp(V((.35,-2.95,.62)),u),V((-1.0,0,1.1+.22*min(z,4))).lerp(V((-1.12,0,1.36)),u),lp(23,24,u),roll=lp(6,-3,u),sh=.12*math.exp(-7*(t-ti)) if t>ti else .01,t=t)
    if t<ti: fx['vlines']=.8
    fx['air']=air(C+V((0,0,.05)),t-ti,.8)
    if on>0: f=fistpt(); fx['bolt']=dict(c=px(f),r=rad(f,.13),a=.7*on); fx['spark']=dict(c=px(f),r=rad(f,.25),a=max(0,1-(t-ti-.42)/.45),k=(t-ti-.42)/.45)
    return fx
FN=dict(A=A,B=B,C=C,D=D_,E=E,F=F,G=G,H=H_,I=I,J=J,K=K)[NAME]; N=round(DUR[NAME]*60)
shoot((-9.5,-80,-41),(-3,-9,-6),24); T.screen_space_outlines(cam,.55 if NAME not in 'EJ' else .3)
if boom:
    for x in boom.ch: x[0].hide_render=NAME!='J'
if NAME=='K':
    for o in bpy.data.objects:
        if o.name.startswith('Tank'): o.hide_render=True
DROP=NAME!='D'
if DROP: he.sweat(None)
OUT='/root/w/proj/demo/'+os.environ.get('RAW','raw')+'/'+NAME; os.makedirs(OUT,exist_ok=True); ST='/root/w/proj/demo/still'; os.makedirs(ST,exist_ok=True)
def one(f,path,js):
    fx=FN(f/60); json.dump(fx,open(js,'w')); r_.filepath=path; bpy.ops.render.render(write_still=True)
if MODE=='still':
    for a in ARG.split(','):
        f=round(float(a)*60); t=time.time(); b='%s/%s_%03d'%(ST,NAME,f); one(f,b+'.png',b+'.json'); print('R',NAME,f,round(time.time()-t,1),flush=True)
else:
    f0,f1=(int(x) for x in ARG.split('-')) if '-' in ARG else (0,N-1); t=time.time()
    r_.image_settings.compression=15
    for f in range(f0,min(f1,N-1)+1,int(os.environ.get('STEP','1'))):
        b='%s/%04d'%(OUT,f)
        if os.path.exists(b+'.ok'): continue
        one(f,b+'.png',b+'.json'); open(b+'.ok','w').close()
        if f%20==0: print('F',NAME,f,N,round(time.time()-t),flush=True)
    print('DONE',NAME,flush=True)
