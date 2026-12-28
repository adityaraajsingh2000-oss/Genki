# cold open (24 fps).  python cold.py <shot> plate | fg f0 f1 step pct samples [outdir]
# plate = the empty set, rendered once with real shadows; fg = people / meteor on transparent film
import sys,time,json,inspect; sys.path.insert(0,'/root/w/proj/demo'); from street import *
from bpy_extras.object_utils import world_to_camera_view as w2c
FPS=24; N=dict(A=132,B=108,C=100,D=174,E=100,F=90)
A1,A2=.4405,.4212
def leg(f,u):
    d=max(.1,min(math.hypot(f,u),(A1+A2)*.998)); a=math.atan2(f,-u); c=(A1**2+d*d-A2**2)/(2*A1*d); th=a+math.acos(max(-1,min(1,c))); kx,ky=A1*math.sin(th),-A1*math.cos(th); k=d/max(1e-6,math.hypot(f,u)); return (math.sin(th),-math.cos(th)),((f*k-kx)/A2,(u*k-ky)/A2)
ARM=dict(uaL=D(.10,.30,-1),faL=D(1,-.30,.30),fiL=.55)
def walk(ph,cyc=1.2,bowl=True,**k):
    """relaxed walk: stance foot travels back at exactly body speed (no sliding), heel strike, toe-off, hip sway"""
    o={}; du=.60; ST=cyc*du; F0=.42*ST; w2=4*math.pi*ph; hip=.925+.018*math.cos(w2-1.25)
    for sd,off,sx in (('L',0,1),('R',.5,-1)):
        q=(ph+off)%1.
        if q<du: u=q/du; f=F0-ST*u; r=max(0,(u-.58)/.42); pit=-16*(1-min(1,u/.16))+34*r**1.4; h=.105+.075*r**1.5+.012*(1-min(1,u/.16))
        else: u=(q-du)/(1-du); e=u*u*(3-2*u); f=F0-ST+ST*e; pit=34*(1-u)**1.2-16*u**2+12*math.sin(math.pi*u)*(1-u); h=.180*(1-u)+.117*u+.075*math.sin(math.pi*u)
        a,b=leg(f,h-hip); o['th'+sd]=D(a[0],.075*sx,a[1]); o['sh'+sd]=D(b[0],.02*sx,b[1]); o['ft'+sd]=pit
        b=math.radians(24*-math.cos(2*math.pi*(q-.03))+2); e=b+math.radians(20+10*max(0,math.sin(b)*3)); o['ua'+sd]=D(math.sin(b),.24*sx,-math.cos(b)); o['fa'+sd]=D(math.sin(e),.02*sx,-math.cos(e))
    w=math.cos(2*math.pi*(ph-.03)); r=math.sin(2*math.pi*ph)
    if bowl: o.update(uaL=D(.10+.03*w,.30,-1),faL=D(1,-.30,.30-.02*math.cos(w2)),fiL=.55)
    o.update(hips=(1,2.2*r,-6*w),spine=(1,-1.2*r,3*w),chest=(2,-1.*r,7*w),head=(0,0,-4*w),fiR=.45,dz=hip-.965); o.update(k); return P(**o)
STAND=P(thL=D(.05,.10,-1),shL=D(-.03,.05,-1),thR=D(-.02,-.10,-1),shR=D(-.06,-.05,-1),uaR=D(.05,-.26,-1),faR=D(.18,-.05,-1),fiR=.4,**ARM)
_s=inspect.getsource(PP._gait).replace('def _gait','def _rgait').replace('duty = 0.6','duty = 0.38').replace('0.085 * k','0.27 * k').replace('_rx(2)','_rx(9)').replace('_rx(3)','_rx(8)').replace('12 + 22 *','80 + 14 *'); exec(_s,PP.__dict__)
MP=lambda y:V((0,y,0))+MDIR*900
SH=sys.argv[1]; mode=sys.argv[2]
T.reset_scene(); sc=bpy.context.scene; sky_night(); 
if mode=='plate' and SH!='B': build_street()
elif mode=='plate': pass
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_end=6000; cd.clip_start=.05
KEY=dict(A=(-.75,-.25,.55),B=(-.3,-.8,.5),C=(-.75,-.25,.55),D=(.65,.60,.5),E=(.65,.60,.5),F=(.55,.70,.55))[SH]
he=bw=met=None; Y0=40.                                              # Volt's mark on the street
def camset(p,tg,lens,foc=None,fs=None,roll=0.):
    cam.location=p; cam.rotation_euler=((V(tg)-V(p)).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))).to_euler(); cd.lens=lens; cd.dof.use_dof=foc is not None
    if foc: cd.dof.focus_distance=foc; cd.dof.aperture_fstop=fs
def vy(f): return Y0+1.2*f/FPS                        # Volt's walk
def camera(f,plate=False):
    if SH=='A': camset((.7,33.,.55),(-.15,45,2.9),24,9,2.4)
    if SH=='B': camset((0,0,1.6),V((0,0,1.6))+MDIR*10,58)
    if SH=='C': camset((-.75,Y0-2.6,1.05),(.25,Y0+8,2.35),26,4.2,2.0)
    if SH=='D': y=vy(f); camset((.55,y+2.35,1.60),(.02,y,1.52),44,2.4,1.5)
    if SH=='E': b=V((-.262,Y0+.335,1.20)) if bw is None else bw.location; camset(b+V((.20,.62,.24)),b+V((0,0,.055)),50,.70,2.8)
    if SH=='F': k=ez(f/N['F']); camset((-.42,Y0+lp(1.62,1.42,k),1.62),(.0,Y0,1.74),52,1.6,1.6)
R_=sc.render; lights(sc); L.render_settings(sc,'preview'); R_.use_compositing=False; sc.eevee.use_overscan=False; sc['key_dir']=tuple(V(KEY).normalized()); T.screen_space_outlines(cam,.55)
O='/root/w/proj/demo/cold/'
if mode=='plate':
    sc.eevee.use_shadows=True; sc.eevee.taa_render_samples=10; R_.resolution_percentage=100; camera(N[SH]-1 if SH=='D' else 0,True); 
    if SH in 'DEF': cd.dof.focus_distance*=1.; 
    R_.filepath=O+'plate_%s.png'%SH; t=time.time(); bpy.ops.render.render(write_still=True); print('PLATE',SH,round(time.time()-t),flush=True); sys.exit()
f0,f1,st,pct,smp=[int(x) for x in sys.argv[3:8]]; out=sys.argv[8] if len(sys.argv)>8 else 'fg'
bpy.data.objects['Dome'].hide_render=True
he=bw=met=None; crowd=[]
if SH in 'CDEF':
    he=Volt(); bw=bowl(); _ex=he.express
    def snap(name='neutral',amt=1.,grin=0.,blink=0.,look=0.):      # blinks snap shut and open: the half-closed eye shape is ugly
        b=1. if blink>.35 else 0.; _ex(name,amt,grin,b,look)
        for k in ('catch_L','catch_R'): he.h['face'][k].hide_render=b>0
    he.express=snap
if SH in 'ABC': met=Meteor()
r=random.Random(11)
def add(n,ys,v,lane,seed0=0):
    for i in range(n):
        p=PP.build_person('fan',seed=seed0+i,sex='mf'[i%2],coat=['jacket','hoodie','tee','jacket'][i%4] if 0 else ['jacket','hoodie'][i%2],expression='surprised'); x=lane(i); crowd.append((p,x,r.uniform(*ys),v*r.uniform(.88,1.12),r.random(),r.uniform(1.05,1.22)))
if SH=='A': add(30,(38,82),4.2,lambda i:(-1)**i*r.uniform(.5,4.7))
if SH=='C': add(24,(Y0+3,Y0+50),4.2,lambda i:(-1)**i*r.uniform(1.25,4.4),40)
if SH=='D': add(9,(Y0+2.5,Y0+22),4.2,lambda i:[-1.5,1.7,-2.4,2.6,-3.4,1.3,3.4,-1.2,2.2][i],80)
print('build done'); R_.film_transparent=True; R_.image_settings.color_mode='RGBA'; sc.eevee.use_shadows=False; sc.eevee.taa_render_samples=smp; R_.resolution_percentage=pct; os_=O+out+'/'+SH; __import__('os').makedirs(os_,exist_ok=True)
def bowlset(dz=0.,tilt=0.): bw.location=he.pt('hand.L',1.1)+he.q@V((-.055,-.045,.07+dz)); bw.rotation_euler=(.05+tilt,0,math.pi+.4)
def pr(p): bpy.context.view_layer.update(); v=w2c(sc,cam,V(p)); return [v.x*1920,(1-v.y)*1080,v.z]
def shadow(x,y,h=1.75):    # soft ground shadow pointing away from the meteor
    P_=[]; n=20; dx,dy=-MDIR.x,-MDIR.y; l=h*1.0
    for k in range(n): a=2*math.pi*k/n; c,s=math.cos(a),math.sin(a); e=l*max(0,-s); P_.append(pr((x+.26*c+dx*e,y+.20*s-e*.88,.0)))
    return P_ if all(q[2]>.05 for q in P_) else None
import os
for f in range(f0,min(f1,N[SH]),st):
    fn=os_+'/%04d.png'%f
    if os.path.exists(fn) and os.path.exists(fn[:-3]+'json'): continue
    t=f/FPS; camera(f); fx={'sh':[]}
    if met:
        g=(1+.10*t) if SH!='B' else 1+.06*t; base=V(cam.location); d=dict(A=V((-.115,.88,.40)),B=MDIR,C=V((.16,.88,.36)))[SH].normalized(); met.set(base+d*900,d+V((.25,.1,.25)),t,(t*.25,t*.18,.4),scale={'A':8.5,'B':12.,'C':8.5}[SH]*g); fx['met']=pr(base+d*900); fx['metr']=abs(pr(base+d*900+V((7*{'A':8.5,'B':12.,'C':8.5}[SH]*g,0,0)))[0]-fx['met'][0])
    for p,x,y,v,ph,stp in crowd:
        yy=y-v*t; p['root'].location=(x,yy,0); hid=(SH in 'AC' and yy<cam.location.y+.35) or (SH=='D' and yy>cam.location.y-.6)
        if SH=='D' and yy<vy(f)+.55 and yy>vy(f)-.6 and abs(x)<.9: hid=True
        for o in p['root'].children_recursive: o.hide_render=hid
        if hid: continue
        A,hd=PP._rgait(p,(ph+v*t/(2*stp))%1,stp,1.5); PP._apply(p,A,hd)
        if SH in 'AC': q=shadow(x,yy); fx['sh']+= [q] if q else []
    if SH=='C':
        y=vy(f); he.express('neutral'); he.set(walk(t/1.0+.1),(0,y,0),180,ground=False); bowlset(); q=shadow(0,y,1.95); fx['sh']+=[q] if q else []; fx['hero']=pr((0,y,1.7))
    if SH=='D':
        y=vy(f); lk=ez((t-.4)/.3)*(1-ez((t-1.7)/.3))+ez((t-4.6)/.3)*(1-ez((t-6.2)/.3)); bl=max([max(0,1-abs(t-b)/.09) for b in (.42,1.72,3.3,4.62,6.25)]); sh_=ez((t-3.2)/.25)*(1-ez((t-4.1)/.3))
        he.express('neutral',blink=bl); w=walk(t+.1); h=w['head']; w['head']=(h[0]+16*lk,h[1]+5*sh_,h[2]-9*lk); w['spL']=w['spR']=9*sh_; he.set(w,(0,y,0),180,ground=False); bowlset(); fx['head']=pr(he.pt('head',.6)); fx['bowl']=pr(bw.location)
    if SH=='E':
        z=.004*math.sin(t*2.2); j=ez((t-2.4)/.2)*(1-ez((t-2.9)/.4)); p=dict(STAND); p['faL']=D(1,-.30,.30+z+.02*j); he.express('neutral'); he.set(p,(0,Y0,0),180); bowlset(.004*j*math.sin(t*70)); E0=globals().setdefault('E0',bw.location.copy()); camset(E0+V((.20,.62,.24)),E0+V((0,0,.055)),50,.70,2.8); fx['tip']=pr(bw.matrix_world@V((.13,-.04,.158))); bpy.context.view_layer.update(); fx['tip']=pr(bw.matrix_world@V((.13,-.04,.158))); fx['nood']=pr(bw.matrix_world@V((0,0,.02)))
    if SH=='F':
        k=ez((t-1.25)/.45); a=ez((t-1.05)/.15)*(1-ez((t-1.25)/.2)); bl=max(max(0,1-abs(t-b)/.09) for b in (.5,1.27,2.75)); p=dict(STAND); p['head']=(lp(20,-13,k)+4*a,0,lp(-10,3,k)); p['chest']=(lp(4,-3,k),0,0); he.express('neutral' if t<1.3 else 'surprised',amt=1. if t<1.3 else .0+.75*ez((t-1.3)/.3),blink=bl); he.set(p,(0,Y0,0),180); bowlset(); fx['head']=pr(he.pt('head',.6))
    q=time.time(); R_.filepath=fn; bpy.ops.render.render(write_still=True); json.dump(fx,open(fn[:-3]+'json','w')); print('F',SH,f,round(time.time()-q,1),flush=True)
print('DONE',SH)
