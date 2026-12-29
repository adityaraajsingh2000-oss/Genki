# cold open in the real-light look (24 fps).  python cold2.py <shot> plate | fg f0 f1 step pct samples [outdir]
# plate = the empty set, rendered once with real shadows; fg = people / meteor on transparent film
import sys,time,json,inspect; sys.path.insert(0,'/root/w/proj/demo'); from street import *; from city import *; import street,photo,depth
from bpy_extras.object_utils import world_to_camera_view as w2c
FPS=24; N=dict(A=138,B=106,C=84,D=108,E=174,F=96,G=100); WV,WC=.85,1.02   # Volt's calm pace (m/s) and stride (m per cycle)
A1,A2=.4405,.4212
def leg(f,u):
    d=max(.1,min(math.hypot(f,u),(A1+A2)*.998)); a=math.atan2(f,-u); c=(A1**2+d*d-A2**2)/(2*A1*d); th=a+math.acos(max(-1,min(1,c))); kx,ky=A1*math.sin(th),-A1*math.cos(th); k=d/max(1e-6,math.hypot(f,u)); return (math.sin(th),-math.cos(th)),((f*k-kx)/A2,(u*k-ky)/A2)
ARM=dict(uaL=D(.10,.30,-1),faL=D(1,-.30,.30),fiL=.55)
def walk(ph,cyc=WC,bowl=True,**k):
    """relaxed walk: stance foot travels back at exactly body speed (no sliding), heel strike, toe-off, hip sway"""
    o={}; du=.60; ST=cyc*du; F0=.42*ST; w2=4*math.pi*ph; hip=.9475+.0105*math.cos(4*math.pi*(ph-.252))
    for sd,off,sx in (('L',0,1),('R',.5,-1)):
        q=(ph+off)%1.
        if q<du: u=q/du; f=F0-ST*u; r=max(0,(u-.58)/.42); pit=-16*(1-min(1,u/.16))+34*r**1.4; h=.105+.075*r**1.5+.012*(1-min(1,u/.16))
        else: u=(q-du)/(1-du); e=u*u*(3-2*u); f=F0-ST+ST*e; pit=34*(1-u)**1.2-16*u**2+12*math.sin(math.pi*u)*(1-u); h=.180*(1-u)+.117*u+.075*math.sin(math.pi*u)
        a,b=leg(f,h-hip); o['th'+sd]=D(a[0],.075*sx,a[1]); o['sh'+sd]=D(b[0],.02*sx,b[1]); o['ft'+sd]=pit
        b=math.radians(14*-math.cos(2*math.pi*(q-.03))+2); e=b+math.radians(20+10*max(0,math.sin(b)*3)); o['ua'+sd]=D(math.sin(b),.24*sx,-math.cos(b)); o['fa'+sd]=D(math.sin(e),.02*sx,-math.cos(e))
    w=math.cos(2*math.pi*(ph-.03)); r=math.sin(2*math.pi*ph)
    if bowl: o.update(uaL=D(.10+.03*w,.30,-1),faL=D(1,-.30,.30-.02*math.cos(w2)),fiL=.55)
    o.update(hips=(0,2.0*r,-4.5*w),spine=(1,-1.2*r,3*w),chest=(-1,-1.*r,4.5*w),head=(0,0,-4*w),fiR=.45,dz=hip-.965); o.update(k); return P(**o)
STAND=P(thL=D(.05,.10,-1),shL=D(-.03,.05,-1),thR=D(-.02,-.10,-1),shR=D(-.06,-.05,-1),uaR=D(.05,-.26,-1),faR=D(.18,-.05,-1),fiR=.4,**ARM)
_s=inspect.getsource(PP._gait).replace('def _gait','def _rgait').replace('duty = 0.6','duty = 0.38').replace('0.085 * k','0.27 * k').replace('_rx(2)','_rx(9)').replace('_rx(3)','_rx(8)').replace('12 + 22 *','80 + 14 *'); exec(_s,PP.__dict__)
MP=lambda y:V((0,y,0))+MDIR*900
SH=sys.argv[1]; mode=sys.argv[2]; PD=__import__('os').environ.get('PD','p')
T.reset_scene(); sc=bpy.context.scene; street.sky_night(); 
if mode=='plate': street.build_street()
elif SH=='D': street.build_street()
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_end=6000; cd.clip_start=.05
KEY=dict(A=(-.75,-.25,.55),B=(-.3,-.8,.5),C=(.55,.45,.7),D=(-.75,-.25,.55),E=(.65,.60,.5),F=(.65,.60,.5),G=(.55,.70,.55))[SH]
he=bw=met=None; Y0=40.; EYE=None
def vy(f): return Y0+WV*f/FPS
def camrot(yaw,pitch,roll=0.):      # yaw 0 = looking up the street (+Y), positive = to the right
    y,p=math.radians(yaw),math.radians(pitch); return V((math.sin(y)*math.cos(p),math.cos(y)*math.cos(p),math.sin(p))).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))
def look(p,tg,roll=0.): return (V(tg)-V(p)).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))
MY,MP_=math.degrees(math.atan2(MDIR.x,MDIR.y)),math.degrees(math.asin(MDIR.z))
def shotcam(f):                     # -> position, rotation, lens, focus distance, f-stop
    t=f/FPS; T_=N[SH]/FPS
    if SH=='A': k=ez((t-.95)/1.55); return V((.7,33.,.7)),camrot(lp(MY-1,-1,k),lp(MP_+3,15.5,k),lp(-7,0,k)+1.2*math.sin(t*.9)),lp(30,21.5,k),9.,3.2
    if SH=='B': k=ez((t-2.30)/.26); w=k*(1-ez((t-2.56)/.2)); z=lp(24,74,k)*(1+.05*w)*(1+.035*max(0,t-2.5)); return V((0,30,17.)),camrot(lp(0,MY,k),lp(21,MP_+.6,k),lp(5,-4,k)),z,300.,8.
    if SH=='C': return V((2.05,vy(f)+.16,.30)),camrot(-90,0,0),36,2.0,2.2
    if SH=='D': k=ez(t/3.7); y=vy(f); return V((lp(-.62,-.75,k),y-lp(.95,5.0,k),lp(1.34,.50,k))),camrot(lp(24,5.5,k),lp(-6,15,k),lp(4,-2,k)),lp(30,20,k),lp(1.2,5.1,k),2.6
    if SH=='E': a=math.radians(lp(30,-24,ez(t/T_)*.75+.25*t/T_)); y=vy(f); r_=lp(2.55,2.2,t/T_); c=V((r_*math.sin(a),y+r_*math.cos(a),lp(1.42,1.66,t/T_))); rt=V((-math.cos(a),math.sin(a),0)); q=V((0,y,1.52))-rt*.30; return c,look(c,q,lp(-3,3,t/T_)),44,r_,1.6
    if SH=='F': k=t/T_; b=V((-.25,Y0+.33,1.2)) if bw is None else BB+V((0,WV*t,0)); c=b+V((lp(.34,.05,k),.60,lp(.36,.20,k))); return c,look(c,b+V((0,0,.055)),lp(5,-2,k)),50,.70,3.2
    if SH=='G':
        y=vy(f); k=ez((t-2.75)/1.15); c=V((-.42,y+1.55,1.60)); q=V((0,y,1.73)); 
        if EYE is not None: q=q.lerp(EYE,ez((t-2.55)/.75))
        return c,look(c,q,lp(0,-14,k)),52*(30**(k**1.25)),1.6 if EYE is None else (EYE-c).length,1.8*(30**(k**1.25))
def camera(f):
    global CAMQ,CAML
    p,q,l,foc,fs=shotcam(f); cam.location=p; cam.rotation_euler=q.to_euler(); cd.lens=l; cd.dof.use_dof=True; cd.dof.focus_distance=foc; cd.dof.aperture_fstop=fs; CAMQ,CAML=q,l
def caminfo(): m=CAMQ.to_matrix(); return dict(R=[list(r) for r in m],f=CAML/36*1920)
# one big background per shot, wide enough for every pan / tilt / zoom of that shot: (frame for the position, yaw, pitch, focal px, width, height)
PL=dict(A=(0,0,31,1000,2700,2240),B=(0,1,21,1900,2800,1800),C=(42,-90,0,1920,2700,1160),E=(87,177,0,1250,2700,1100),F=(48,None,None,1500,1500,900),G=(48,None,None,1400,1500,960))
R_=sc.render; night(sc); L.render_settings(sc,'preview'); R_.use_compositing=False; sc.eevee.use_overscan=False; sc['key_dir']=tuple(V(KEY).normalized())
O='/root/w/proj/demo/cold2/'; __import__('os').makedirs(O,exist_ok=True)
if mode=='plate':
    F_,yw,pt,fp,w,h=PL[SH]; camera(F_); l0,f0_=cd.lens,cd.dof.aperture_fstop
    if yw is not None: CAMQ=camrot(yw,pt); cam.rotation_euler=CAMQ.to_euler()
    R_.resolution_percentage=int(100*float(__import__('os').environ.get('PS','1'))); R_.resolution_x,R_.resolution_y=w,h; cd.sensor_fit='HORIZONTAL'; cd.lens=fp*36/w; lw=fp*36/1920; cd.dof.aperture_fstop=max(.05,f0_*cd.lens/l0)
    sc.eevee.use_raytracing=True; sc.eevee.ray_tracing_options.resolution_scale='1'
    for s_ in (-1,1):                                    # shop light spilling over the pavement
        for q_ in range(-1,8): l_=bpy.data.lights.new('Spill','AREA'); l_.energy=170; l_.color=T.lin('#ffc27a')[:3]; l_.shape='RECTANGLE'; l_.size,l_.size_y=6.,1.8; l_.use_shadow=False; l_.specular_factor=0; o_=bpy.data.objects.new('Spill',l_); sc.collection.objects.link(o_); o_.location=(s_*8.6,q_*10+2,2.0); o_.rotation_euler=V((-s_,0,-.75)).to_track_quat('-Z','Y').to_euler()
    sc.eevee.use_shadows=True; sc.eevee.taa_render_samples=10; R_.filepath=O+PD+'_%s.png'%SH; t=time.time(); bpy.ops.render.render(write_still=True); json.dump(dict(R=[list(r) for r in CAMQ.to_matrix()],f=fp,w=w,h=h),open(O+PD+'_%s.json'%SH,'w')); depth.sun_mask(sc,T); sc.eevee.taa_render_samples=6; R_.filepath=O+PD+'_%s_sun.png'%SH; bpy.ops.render.render(write_still=True); print('PLATE',SH,round(time.time()-t),flush=True); sys.exit()
f0,f1,st,pct,smp=[int(x) for x in sys.argv[3:8]]; out=sys.argv[8] if len(sys.argv)>8 else 'fg'
bpy.data.objects['Dome'].hide_render=SH!='D'
he=bw=met=None; crowd=[]
if SH in 'CDEFG':
    he=Volt(); depth.glossy_eyes(T,he); bw=bowl(); _ex=he.express
    def snap(name='neutral',amt=1.,grin=0.,blink=0.,look=0.):      # blinks snap shut and open: the half-closed eye shape is ugly
        b=1. if blink>.35 else 0.; _ex(name,amt,grin,b,look)
        for k in ('catch_L','catch_R'): he.h['face'][k].hide_render=b>0
    he.express=snap
if SH in 'ABD':
    met=Meteor2()
    for m in {x for o in [met.rock]+[q[0] for q in met.shell] for x in o.data.materials}:      # far away: tint everything with warm haze
        nt=m.node_tree
        for n in [n for n in nt.nodes if n.type=='EMISSION']:
            c=n.inputs[0]; mx=T.mix_rgba(nt); mx.inputs[0].default_value=.30 if SH!='B' else .22; mx.inputs[7].default_value=T.lin('#ffab7c')
            if c.links: src=c.links[0].from_socket; nt.links.remove(c.links[0]); nt.links.new(src,mx.inputs[6])
            else: mx.inputs[6].default_value=c.default_value
            nt.links.new(mx.outputs[2],c)
r=random.Random(11)
def add(n,ys,v,lane,seed0=0):
    for i in range(n):
        p=PP.build_person('fan',seed=seed0+i,sex='mf'[i%2],coat=['jacket','hoodie','tee','jacket'][i%4] if 0 else ['jacket','hoodie'][i%2],expression='surprised'); x=lane(i); crowd.append((p,x,r.uniform(*ys),v*r.uniform(.88,1.12),r.random(),r.uniform(1.05,1.22)))
if SH=='A': add(30,(44,86),4.2,lambda i:(-1)**i*r.uniform(.5,4.7))
if SH=='C': add(16,(Y0-1,Y0+20),4.4,lambda i:[-1.35,-2.1,-2.9,-1.6,1.12,-3.6][i%6],40)
if SH=='D': add(24,(Y0+2.6,Y0+48),4.2,lambda i:(-1)**i*r.uniform(1.2,4.4),40)
if SH=='E': add(12,(Y0-2.5,Y0+24),4.2,lambda i:[-1.6,1.7,-2.4,2.6,-3.4,1.5,3.4,-1.5,2.2,-2.8,1.9,-1.9][i],80)
cx_=dict(A=.7,D=-.72).get(SH)
if cx_ is not None: crowd=[(p,(cx_+1.12*(1 if x>cx_ else -1) if abs(x-cx_)<1.12 else x),y,v,q,z) for p,x,y,v,q,z in crowd]      # nobody runs through the lens
hold=[]
if SH!='D':
    me=bpy.data.meshes.new('HG'); me.from_pydata([(-5,Y0-30,.004),(5,Y0-30,.004),(5,Y0+70,.004),(-5,Y0+70,.004)],[],[(0,1,2,3)]); hm,_=newmat('Hold'); me.materials.append(hm); hold=[link(bpy.data.objects.new('HG',me))]
photo.rest([o for o in bpy.data.objects if o not in hold])
if hold: depth.cast_shadows(sc,T,hold)
import ink
_c=set(he.h['collection'].all_objects) if he else set()
for p_ in crowd: _c|=set(p_[0]['root'].children_recursive)
ink.ink(T,cam,_c,[(he.h['collection'],he.h['head'])] if he else [])
R_.film_transparent=True; R_.image_settings.color_mode='RGBA'; sc.eevee.use_shadows=True; sc.eevee.taa_render_samples=smp
if SH=='D': R_.film_transparent=False; R_.image_settings.color_mode='RGB'; sc.eevee.use_shadows=True;
R_.resolution_percentage=pct; os_=O+out+'/'+SH; __import__('os').makedirs(os_,exist_ok=True)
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
    t=f/FPS; fx={'sh':[]}
    if SH in 'CDEFG':                              # Volt first: some cameras follow his hands and eyes
        y=vy(f); ph=t*WV/WC+.1; w=walk(ph); bl=0.; h=w['head']
        if SH=='E': lk=ez((t-.5)/.5)*(1-ez((t-1.9)/.5))+ez((t-4.7)/.5)*(1-ez((t-6.3)/.5)); bl=max(max(0,1-abs(t-b)/.09) for b in (.55,2.45,4.75,6.4)); sh_=ez((t-3.0)/.35)*(1-ez((t-4.0)/.4)); w['head']=(h[0]+14*lk,h[1]+4*sh_,h[2]-9*lk); w['spL']=w['spR']=7*sh_
        if SH=='G': k=ez((t-1.05)/.75); bl=max(max(0,1-abs(t-b)/.09) for b in (.45,1.25)); w['head']=(lp(17,-11,k),0,h[2]*(1-ez((t-2.3)/.4))+lp(-9,2,k))
        he.express('neutral',blink=bl); he.set(w,(0,y,0),180,ground=False); bowlset()
        if SH=='F' and f==f0: he.set(walk(.1),(0,Y0,0),180,ground=False); bowlset(); BB=bw.location.copy(); he.set(w,(0,y,0),180,ground=False); bowlset()
        bpy.context.view_layer.update()
        if SH=='G': dg=bpy.context.evaluated_depsgraph_get(); eo_=he.h['face']['eye_L'].evaluated_get(dg); EV=[eo_.matrix_world@v.co for v in eo_.data.vertices]; EYE=sum(EV,V())/len(EV)
    camera(f); bpy.context.view_layer.update(); fx['cam']=caminfo()
    if met:
        sc_={'A':4.6,'B':8.2,'D':4.6}[SH]*(1+.03*t); base=V(cam.location); c=base+MDIR*900; met.set(c,V((.55,.35,.78)),t,(t*.22,t*.16,.4),scale=sc_); fx['met']=pr(c); fx['metr']=7*sc_/900*CAML/36*1920
    for p,x,y_,v,ph,stp in crowd:
        yy=y_-v*t; p['root'].location=(x,yy,0); cl=cam.location; hid=(SH in 'AD' and yy<cl.y+.5) or (SH=='E' and (V((x,yy,1.2))-V((cl.x,cl.y,1.2))).length<1.0) or (SH=='E' and abs(yy-vy(f))<.75 and abs(x)<1.0)
        for o in p['root'].children_recursive: o.hide_render=hid
        if hid: continue
        A,hd=PP._rgait(p,(ph+v*t/(2*stp))%1,stp,1.5); PP._apply(p,A,hd)
        pass
    if SH=='F': fx['tip']=pr(bw.matrix_world@V((.13,-.04,.158)))
    if SH=='G': E_=[pr(v) for v in EV]; xs=[e[0] for e in E_]; ys=[e[1] for e in E_]; fx['eye']=[(min(xs)+max(xs))/2,(min(ys)+max(ys))/2,(max(xs)-min(xs))/2,(max(ys)-min(ys))/2]
    q=time.time(); R_.filepath=fn; bpy.ops.render.render(write_still=True); json.dump(fx,open(fn[:-3]+'json','w')); print('F',SH,f,round(time.time()-q,1),flush=True)
print('DONE',SH)
