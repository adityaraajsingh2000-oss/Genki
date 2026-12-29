# cold-open fight (24 fps):  python fight.py <W|V|X|Y> plate | fg f0 f1 step pct samples [outdir]
# W wind-up behind the noodle bowl, V launch into the lens, X tiny man / huge rock, Y the fist.  Ends one frame before contact.
import sys,os,time,json; sys.path.insert(0,'/root/w/proj/demo'); from city import *
from bpy_extras.object_utils import world_to_camera_view as w2c
FPS=24; N=dict(W=54,V=20,X=36,Y=38); SH=sys.argv[1]; mode=sys.argv[2]; fgm=mode=='fg'; O='/root/w/proj/demo/fight/'; os.makedirs(O,exist_ok=True); Y0=40.
T.reset_scene(); sc=bpy.context.scene; R_=sc.render
import re
_s=open('/root/w/proj/demo/shots.py').read()
for k in ('STAND','CROUCH','FLY','WIND','PUNCH','TUCK','EXT','LAND'):
    m=re.search(r'^%s=P\(.*$'%k,_s,re.M); exec(m.group(0)) if m else None
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_end=6000; cd.clip_start=.03
def look(p,tg,roll=0.): return (V(tg)-V(p)).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))
def ei(k,n=3.): return max(0,min(1,k))**n
def eo(k,n=3.): return 1-(1-max(0,min(1,k)))**n
FI=None
GO=40            # W: the frame he leaves the ground
MD=MDIR; SKYP=V((0,60,140))                      # where the two meet (only sky around)
SIDE=MD.cross(V((0,0,1))).normalized(); UP=SIDE.cross(MD).normalized()
def flyq(roll=0.):                              # body axis (local +Z) along the flight, face (-Y local) toward `down-camera`
    z=MD.normalized(); y=(UP*1.).normalized(); x=y.cross(z).normalized(); return Matrix((x,y,z)).transposed().to_quaternion()@Quaternion((0,0,1),math.radians(roll))
def cama(f):
    t=f/FPS
    if SH=='W': k=ez(f/GO); c=V((lp(.56,.44,k),Y0+3.05-.22*k,lp(.24,.20,k))); return c,look(c,V((.12,Y0,lp(.85,.56,k))),lp(6,-3,k)),lp(24,28,k),lp(2.7,2.5,k),4.
    if SH=='V': c=V((.35,Y0+.6,24.)); return c,look(c,V((0,Y0+.02,0)),lp(-8,18,f/20)),24,lp(20,1.5,ez(f/15)),5.6
    if SH=='X': k=f/N['X']; c=SKYP-MD*lp(26,20,k)+SIDE*72-UP*16; return c,look(c,SKYP+MD*lp(-5,-3,k)+UP*2,lp(-6,-13,k)),lp(22,25,k),75.,11.
    # Y: the rock's point of view, a little below him; then the fist takes the whole lens
    a=ez(f/22); h=ei((f-22)/3.,1.5); c0=SKYP+MD*lp(1.15,.85,a)-UP*.55-SIDE*.5; q0=SKYP-MD*1.5+UP*lp(.10,.20,a); F=FI if FI is not None else SKYP-MD*.6; c1=F+MD*lp(.20,.145,max(0,min(1,(f-25)/12)))-UP*.05-SIDE*.03; q1=F.lerp(SKYP-MD*1.4,.10); c=c0.lerp(c1,h); return c,look(c,q0.lerp(q1,h),lp(8,-15,h)),lp(30,19,h),lp(2.2,.30,h),lp(2.8,9.,h)
def camera(f):
    global CQ
    p,q,l,fo,fs=cama(f); cam.location=p; cam.rotation_euler=q.to_euler(); cd.lens=l; cd.dof.use_dof=True; cd.dof.focus_distance=fo; cd.dof.aperture_fstop=fs; CQ=q
def pr(p): v=w2c(sc,cam,V(p)); return [v.x*1920,(1-v.y)*1080,v.z]
STREET=SH in 'WV'
if not fgm:
    street.sky_night()
    if STREET: street.build_street()
    if SH=='Y':       # the sleeping city far below him
        g=street.G(); r=random.Random(8); g.box(-900,900,-1500,60,-2,0,'#3a3444')
        for i in range(-11,12):
            for j in range(26):
                x,y=i*34+r.uniform(-4,4),40-j*38+r.uniform(-5,5); w,d=r.uniform(10,14),r.uniform(12,16); h=r.uniform(12,46)*(1.5 if r.random()<.12 else 1); g.box(x-w,x+w,y-d,y+d,0,h,street.WALLS[r.randrange(7)])
                for _ in range(16): a=x+r.uniform(-.9,.75)*w; z=r.uniform(2,h-3); g.box(a,a+r.uniform(1.5,3),y+d,y+d+.15,z,z+2.,r.choice(['#ffcf72','#ffb86a','#9fd8ff']),.9)
                for _ in range(3): a=x+w+r.uniform(1,5); b=y+r.uniform(-18,18); g.box(a,a+1.2,b,b+2.4,.1,.5,r.choice(['#ffd890','#ff7a5a','#fff0d0']),1.)
        g.make('Below',nmat('BelowN'),None if 0 else street.nink(),0)
night(sc,(-MD*.35+SIDE*.75+UP*.55).normalized() if SH=='X' else MDIR); L.render_settings(sc,'preview'); R_.use_compositing=False; sc.eevee.use_overscan=False
if not fgm:
    PL=dict(W=(20,1350,2500,1500),V=(8,1150,2100,1500),X=(18,1400,2400,1500),Y=(10,1000,2300,1500)); F_,fp,w,h=PL[SH]; camera(F_); l0,s0=cd.lens,cd.dof.aperture_fstop; ps=float(os.environ.get('PS','1'))
    if SH=='W': CQ=look(cam.location,(-.1,Y0,.95)); cam.rotation_euler=CQ.to_euler()
    R_.resolution_percentage=int(100*ps); R_.resolution_x,R_.resolution_y=w,h; cd.sensor_fit='HORIZONTAL'; cd.lens=fp*36/w; cd.dof.aperture_fstop=max(.05,s0*cd.lens/l0); sc.eevee.use_shadows=True; sc.eevee.taa_render_samples=10; t=time.time(); R_.filepath=O+'p_%s.png'%SH; bpy.ops.render.render(write_still=True); json.dump(dict(R=[list(r) for r in CQ.to_matrix()],f=fp,w=w,h=h),open(O+'p_%s.json'%SH,'w'))
    if STREET: depth.sun_mask(sc,T); sc.eevee.taa_render_samples=6; R_.filepath=O+'p_%s_sun.png'%SH; bpy.ops.render.render(write_still=True)
    print('PLATE',SH,round(time.time()-t),flush=True); sys.exit()
f0,f1,st,pct,smp=[int(x) for x in sys.argv[3:8]]; out=sys.argv[8] if len(sys.argv)>8 else 'fg'
hold=[]
if STREET:
    me=bpy.data.meshes.new('HG'); me.from_pydata([(-5,Y0-30,.004),(5,Y0-30,.004),(5,Y0+12,.004),(-5,Y0+12,.004)],[],[(0,1,2,3)]); hm,_=newmat('Hold'); me.materials.append(hm); hold=[link(bpy.data.objects.new('HG',me))]
he=Volt(); depth.glossy_eyes(T,he); _ex=he.express
def snap(name='neutral',amt=1.,grin=0.,blink=0.,look=0.):
    _ex(name,amt,grin,1. if blink>.35 else 0.,look)
    for k in ('catch_L','catch_R'): he.h['face'][k].hide_render=blink>.35
he.express=snap; bw=bowl() if SH=='W' else None; met=Meteor2() if SH=='X' else None
ld=bpy.data.lights.new('Glow','POINT'); ld.color=T.lin('#58c8ff')[:3]; ld.shadow_soft_size=.15; ld.use_shadow=False; gl=link(bpy.data.objects.new('Glow',ld))
photo.rest([o for o in bpy.data.objects if o not in hold])
if STREET: depth.cast_shadows(sc,T,hold)
for o in bpy.data.objects:
    if o.type=='MESH' and o.modifiers.get('Outline'): o.modifiers.remove(o.modifiers['Outline'])
R_.film_transparent=True; R_.image_settings.color_mode='RGBA'; sc.eevee.use_shadows=True; sc.eevee.taa_render_samples=smp; R_.resolution_percentage=pct; os_=O+out+'/'+SH; os.makedirs(os_,exist_ok=True)
def shiver(f,a): return V((a*math.sin(f*2.9),a*.6*math.sin(f*4.1+1),0))
for f in range(f0,min(f1,N[SH]),st):
    fn=os_+'/%04d.png'%f
    if os.path.exists(fn) and os.path.exists(fn[:-3]+'json'): continue
    fx={}; hp=True; en=0.
    if SH=='W':      # slow, slow, slow ... gone
        k=ez((f-4)/20); d=.5*(f-24)/16 if f>24 else 0; p=mixp(P(STAND,uaL=D(.05,.26,-1),faL=D(.18,.05,-1)),P(LAND,head=(-58,0,0)),k); hp=f>=22; en=ez((f-20)/18); he.express('angry' if f>=15 else 'neutral',blink=1. if 11<=f<=13 else 0)
        if f>24: p['chest']=(12+7*ez(d*2),0,8)
        he.st=1-.07*ez((f-26)/12) if f<GO else 1.45; g=max(0,f-GO); he.set(p if f<GO else EXT,V((0,Y0,0 if f<GO else .35+2.6*g+3*g*g))+shiver(f,.010*en if f<GO else 0),180); fx['gone']=f-GO
        hop=max(0,f-GO-1)/FPS; z=max(0,1.5*hop-4.9*hop*hop) if hop<.31 else 0; bw.location=(.56,Y0+1.98,.088+z); bw.rotation_euler=(.20*math.sin(hop*30)*math.exp(-hop*5)*(hop>0),.16*math.sin(hop*26)*math.exp(-hop*5)*(hop>0),2.3)
    if SH=='V':
        k=ei((f-3)/13.,1.5); z=21.6*(1-(1/21.6)**k)*1.05 if f<17 else 27.; he.express('angry'); he.st=1+.35*min(1,max(0,(f-3)/4)); p=CROUCH if f<3 else EXT; he.set(p,V((.02+.30*k,Y0+.45*k,z)),180-40*k,ground=f<3); en=1.; fx['go']=f-3; fx['z']=z
    if SH=='X':
        k=f/N['X']; met.crack.outputs[0].default_value=.06; met.set(SKYP+MD*lp(39,23,ei(k,1.4))+SIDE*0,MD,f/FPS*.8,spin=(.5+.42*k,.9,.4-.60*k),scale=3.5); s=-46+26*k+15*ei((k-.72)/.28,2); he.express('angry'); he.st=1.12; he.set(P(EXT,uaL=D(-.4,.3,-1),faL=D(-.3,.1,-1)),SKYP+MD*(s-1),flyq(20*k),False); en=1.
        fx['met']=pr(met.root.location); fx['edge']=pr(V(met.root.location)+UP*7*3.5)
    if SH=='Y':
        a=ez(f/22); h=ei((f-22)/3.,1.4); ln=math.radians(lp(40,56,h)); z=UP*math.cos(ln)+MD*math.sin(ln); y=-(MD*math.cos(ln)-UP*math.sin(ln)); q=Matrix((y.cross(z),y,z)).transposed().to_quaternion(); bd=q.inverted()@MD; X=lambda x,u,b: bd*b+V((x,0,u))
        w0=P(FLY,uaR=X(-.90,.12,-.42),faR=X(-.22,.95,.05),uaL=X(.62,-.55,.62),faL=X(-.10,.25,1.),head=(-34,0,lp(-18,-24,a)),chest=(-6,0,lp(22,44,a)),spine=(0,0,lp(8,16,a)),hips=(4,0,lp(8,18,a)),thL=X(.25,-.75,.35),shL=X(.0,-.5,-.9),thR=X(-.2,-.8,-.55),shR=X(0,-.2,-1.),fiR=1.,fiL=.5)
        hit=P(w0,uaR=X(-.06,.02,1.),faR=X(.02,.0,1.),uaL=X(.75,.15,-.7),faL=X(.35,-.3,-.8),chest=(2,0,-38),spine=(0,0,-16),hips=(4,0,-18),head=(-46,0,34),stR=1.5,fiL=1.)
        he.express('angry'); he.st=1.; he.set(mixp(w0,hit,h),SKYP-MD*(1.55-.10*a)-z*1.2+shiver(f,.006*(1-h)),q,False); FI=he.pt('hand.R',.9); en=1.; fx['h']=h
    volt.power(he.h,hp); camera(f); bpy.context.view_layer.update(); gl.location=he.pt('head',1.05)+he.q@V((0,-.25,.15)); ld.energy=6*en*(.75+.25*math.sin(f*2.3)); fi=he.pt('hand.R',1.1); fx.update(cam=dict(R=[list(r) for r in CQ.to_matrix()],f=cd.lens/36*1920),en=en,fist=pr(fi),fist1=pr(fi+cam.matrix_world.to_3x3().col[1]*.12),head=pr(he.pt('head',.7)),head1=pr(he.pt('head',.7)+cam.matrix_world.to_3x3().col[1]*.3),foot=pr((0,Y0,0)),foot1=pr((1,Y0,0)),hl=pr(he.pt('hand.L',1.)),vp=pr(V(cam.location)-MD*2000 if SH=='Y' else he.loc+MD*400),van=pr(he.loc))
    q=time.time(); R_.filepath=fn; bpy.ops.render.render(write_still=True); json.dump(fx,open(fn[:-3]+'json','w')); print('F',SH,f,round(time.time()-q,1),flush=True)
print('DONE',SH)
