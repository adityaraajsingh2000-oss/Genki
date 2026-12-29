# Chapter 1 "Late" (24 fps).  python ch1.py <shot> plate | fg f0 f1 step pct samples [outdir]
import sys,time,json,os; sys.path.insert(0,'/root/w/proj/demo'); from station import *
from bpy_extras.object_utils import world_to_camera_view as w2c
FPS=24; N=dict(A=120,B=108,C=92,D=104,E=96,F=84,G=30,H=126,I=168,J=124,K=138,L=96,M=132)
SH=sys.argv[1]; mode=sys.argv[2]; BURNT=SH in 'HIJKLM'; O='/root/w/proj/demo/ch1/'; os.makedirs(O,exist_ok=True)
A1,A2=.4405,.4212; WV,WC=.92,1.02
def leg(f,u):
    d=max(.1,min(math.hypot(f,u),(A1+A2)*.998)); a=math.atan2(f,-u); c=(A1**2+d*d-A2**2)/(2*A1*d); th=a+math.acos(max(-1,min(1,c))); kx,ky=A1*math.sin(th),-A1*math.cos(th); k=d/max(1e-6,math.hypot(f,u)); return (math.sin(th),-math.cos(th)),((f*k-kx)/A2,(u*k-ky)/A2)
def walk(ph,sl=0.,cyc=WC,**k):
    """relaxed walk; sl = slope of the ground (uphill > 0): feet follow the slope, body leans into it"""
    o={}; du=.60; ST=cyc*du; F0=.42*ST; w2=4*math.pi*ph; hip=.9475-.10*sl+.0105*math.cos(4*math.pi*(ph-.252)); sd_=math.degrees(math.atan(sl))
    for sd,off,sx in (('L',0,1),('R',.5,-1)):
        q=(ph+off)%1.
        if q<du: u=q/du; f=F0-ST*u; r=max(0,(u-.58)/.42); pit=-16*(1-min(1,u/.16))*(1-sl)+34*r**1.4; h=.105+.075*r**1.5+.012*(1-min(1,u/.16))
        else: u=(q-du)/(1-du); e=u*u*(3-2*u); f=F0-ST+ST*e; pit=34*(1-u)**1.2-16*u**2+12*math.sin(math.pi*u)*(1-u); h=.180*(1-u)+.117*u+(.075+.10*sl)*math.sin(math.pi*u)
        a,b=leg(f,h+sl*f-hip); o['th'+sd]=D(a[0],.075*sx,a[1]); o['sh'+sd]=D(b[0],.02*sx,b[1]); o['ft'+sd]=pit-sd_
        b=math.radians((14+14*sl)*-math.cos(2*math.pi*(q-.03))+2); e=b+math.radians(20+30*sl+10*max(0,math.sin(b)*3)); o['ua'+sd]=D(math.sin(b),.24*sx,-math.cos(b)); o['fa'+sd]=D(math.sin(e),.02*sx,-math.cos(e))
    w=math.cos(2*math.pi*(ph-.03)); r=math.sin(2*math.pi*ph)
    o.update(hips=(12*sl,2.0*r,-4.5*w),spine=(1+10*sl,-1.2*r,3*w),chest=(-1+8*sl,-1.*r,4.5*w),head=(-20*sl,0,-4*w),fiR=.45,fiL=.45,dz=hip-.965); o.update(k); return P(**o)
STAND=P(thL=D(.05,.10,-1),shL=D(-.03,.05,-1),thR=D(-.02,-.10,-1),shR=D(-.06,-.05,-1),uaR=D(.05,-.26,-1),faR=D(.18,-.05,-1),uaL=D(.05,.26,-1),faL=D(.18,.05,-1),fiR=.4,fiL=.4)
CARRY=dict(uaL=D(-.05,.62,-1),faL=D(.62,-.22,-.75),fiL=.5)
def reach(v,p,sd,tg,pole):
    """bend one arm so that the wrist lands on tg = (forward, his left, up) measured from the floor point under him"""
    v.solve(p,False); a=v.M['upper_arm.'+sd].translation; t=D(*tg)-V((0,0,p['dz'])); L1=v.rig.data.bones['upper_arm.'+sd].length; L2=v.rig.data.bones['forearm.'+sd].length; d=t-a; l=min(d.length,(L1+L2)*.995); n=d.normalized(); q=(L1*L1+l*l-L2*L2)/(2*L1*l); po=D(*pole); po=(po-n*po.dot(n)).normalized(); e=n*L1*q+po*L1*math.sqrt(max(0,1-q*q)); p['ua'+sd]=e; p['fa'+sd]=n*l-e; return p
def camrot(yaw,pitch,roll=0.):
    y,p=math.radians(yaw),math.radians(pitch); return V((math.sin(y)*math.cos(p),math.cos(y)*math.cos(p),math.sin(p))).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))
def look(p,tg,roll=0.): return (V(tg)-V(p)).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))
def vpos(f):                       # Volt on the trail
    t=f/FPS; y={'A':-25.5,'B':-31.,'C':-16.1,'D':-10.6}[SH]+WV*t; x,z=trail(y); return V((x,y,z))
CLK=V((0,2.38,2.68))
def shotcam(f):
    t=f/FPS; T_=N[SH]/FPS; k=ez(t/T_)
    if SH in 'AG': k=ez((t-.5)/3.6) if SH=='A' else 1.; c=V((37,-17.,-2.2)); s=vpos(f)+V((0,.2,1.0)) if SH=='A' else V(); return c,look(c,s.lerp(V((0,-13.6,-2.6)),k),lp(-3,0,k)),lp(62,19.,k),40,8.
    if SH=='B': p=vpos(f); c=p+V((lp(1.75,1.25,k),lp(1.45,1.85,k),lp(1.15,1.45,k))); return c,look(c,p+V((.0,.12,lp(1.42,1.50,k))),lp(-4,2,k)+.5*math.sin(t*2.6)),42,2.1,2.4
    if SH=='C': z=trail(-13.)[1]; c=V((3.75,-13.75,z+.62)); return c,look(c,V((0,lp(-13.45,-13.15,k),z+1.02)),1.5),31,lp(3.2,2.6,ez((t-2.)/.5)),2.8
    if SH=='D': p=vpos(f); k=ez(t/3.9); c=(p+V((.55,-1.35,1.75))).lerp(V((2.1,-13.2,4.3)),k); return c,look(c,(p+V((0,.6,1.45))).lerp(V((-.1,.6,1.5)),ez(t/3.9)),lp(5,-1,k)),lp(30,25,k),lp(1.7,8,k),3.2
    if SH=='E': k=ez((t-2.42)/.24); w=k*(1-ez((t-2.66)/.2)); c=V((2.9,-.15,1.5)); return c,look(c,V((-.05,2.55,1.62)).lerp(CLK,k),lp(0,-5,k)),lp(37+1.5*t,150,k)*(1+.05*w)*(1+.02*max(0,t-2.6)),lp(3.6,3.9,k),lp(2.2,9,k)
    if SH=='F': c=V((lp(.95,.55,k),-1.42,.62)); return c,look(c,V((.02,.15,lp(1.62,1.80,k))),lp(-7,-2,k)),25,2.0,2.2
    if SH=='H': c=V((-1.15,-4.25,.26)); return c,look(c,V((.25,.6,1.18)),0),27,lp(1.75,1.9,k),3.5
    if SH=='I': c=V((.28,-2.3,.66)); return c,look(c,V((.0,.1,.44)),0),lp(34,50,ez(t/T_)),2.4,2.0
    if SH=='J': c=V((lp(.95,1.05,k),-2.25,1.42)); return c,look(c,V((.05,2.6,lp(1.10,1.25,k))),lp(1,-1,k)),lp(33,40,k),4.95,2.2
    if SH=='K': k=ez((t-3.0)/.8); c=V((1.02,1.22,1.45)); return c,look(c,V((.02,2.72,1.50)).lerp(V((-.02,2.45,1.34)),k),0),lp(52,40,k)*(1+.01*t),1.75,2.0
    if SH=='L': c=V((0.,-3.76,1.52)); return c,look(c,V((0,-3.63,.06)),1.5*math.sin(t*.8)),lp(29,35,k),1.45,3.0
    if SH=='M': c=V((2.75,-.35,1.45)); return c,look(c,V((lp(-.02,.0,k),lp(2.0,1.7,k),lp(1.45,1.52,k))),lp(-2,1,k)),lp(35,48,ez(t/T_)),lp(3.3,3.2,k),2.2
PLF=dict(A=(119,1500,2900,1650),B=(54,1700,2500,1500),C=(46,1650,2150,1250),E=(0,2600,3400,2500),F=(42,1333,2500,1640),H=(0,1440,2000,1160),I=(0,2600,2790,1590),J=(60,2000,2350,1350),K=(0,2700,3240,2020),L=(48,1760,2260,1320),M=(60,2400,2800,1600))
T.reset_scene(); sc=bpy.context.scene; R_=sc.render; FULL=SH=='D'; fgm=mode=='fg'
if not fgm or FULL: day_sky()
build_station(crater=BURNT,far=not fgm or FULL,hold=fgm and not FULL,coarse=SH in 'AG' and not fgm)
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_end=15000; cd.clip_start=.05
KEY=dict(A=(.75,-.3,.5),B=(.75,.35,.55),C=(.8,-.35,.5),D=(.6,-.5,.55),E=(.75,-.45,.5),F=(.55,-.65,.5),H=(.5,-.6,.6),I=(.55,-.65,.5),J=(.45,-.65,.6),K=(.60,-.62,.5),L=(.5,-.55,.7),M=(.75,-.45,.5)).get(SH,(.5,-.6,.6))
def camera(f):
    global CAMQ,CAML
    p,q,l,foc,fs=shotcam(f); cam.location=p; cam.rotation_euler=q.to_euler(); cd.lens=l; cd.dof.use_dof=True; cd.dof.focus_distance=foc; cd.dof.aperture_fstop=fs; CAMQ,CAML=q,l
lights(sc,SDIR); L.render_settings(sc,'preview'); depth.light(sc,T); R_.use_compositing=False; sc.eevee.use_overscan=False; sc['key_dir']=tuple(V(KEY).normalized())
an=cups() if (not fgm or FULL) else None
if not fgm:
    F_,fp,w,h=PLF[SH]; camera(F_); l0,s0=cd.lens,cd.dof.aperture_fstop; T.screen_space_outlines(cam,.55)
    if SH=='E': CAMQ=look(cam.location,(-.03,2.5,2.0)); cam.rotation_euler=CAMQ.to_euler()
    R_.resolution_percentage=int(100*float(os.environ.get('PS','1'))); R_.resolution_x,R_.resolution_y=w,h; cd.sensor_fit='HORIZONTAL'; cd.lens=fp*36/w; cd.dof.aperture_fstop=max(.05,s0*cd.lens/l0); sc['key_dir']=tuple(SDIR)
    sc.eevee.use_shadows=True; sc.eevee.taa_render_samples=10; R_.filepath=O+os.environ.get('PD','p')+'_%s.png'%SH; t=time.time(); bpy.ops.render.render(write_still=True); json.dump(dict(R=[list(r) for r in CAMQ.to_matrix()],f=fp,w=w,h=h),open(O+os.environ.get('PD','p')+'_%s.json'%SH,'w')); depth.sun_mask(sc,T); sc.eevee.taa_render_samples=6; R_.filepath=O+os.environ.get('PD','p')+'_%s_sun.png'%SH; bpy.ops.render.render(write_still=True); print('PLATE',SH,round(time.time()-t),flush=True); sys.exit()
f0,f1,st,pct,smp=[int(x) for x in sys.argv[3:8]]; out=sys.argv[8] if len(sys.argv)>8 else 'fg'
he=rn=gt=pc=dr=None; shoes=[]; SHD=[]
he=courier(BURNT)
def split_weights():               # rest pose hangs the cuffs beside the hem: never let one drag the other
    TO=('hips','spine','thigh.L','thigh.R','chest'); FO=('forearm.L','forearm.R','hand.L','hand.R')
    for o in [o for o in bpy.data.objects if o.name in ('V_band','V_jacket')]:
        G={x.index:x.name for x in o.vertex_groups}; vs=o.data.vertices; W_=[{G[q.group]:q.weight for q in v.groups} for v in vs]
        nb=[[] for _ in vs]
        for e in o.data.edges: i,j=e.vertices; nb[i].append(j); nb[j].append(i)
        low=[bool(sum(w.get(k,0) for k in TO) or sum(w.get(k,0) for k in FO)) for w in W_]
        lab=[sum(w.get(k,0) for k in FO)>sum(w.get(k,0) for k in TO) for w in W_]; seen=[False]*len(vs)
        for i in range(len(vs)):       # islands of one label: a small one inside the other cloth was bound to the wrong part
            if seen[i]: continue
            st=[i]; seen[i]=True; isl=[]
            while st:
                a=st.pop(); isl.append(a)
                for b in nb[a]:
                    if not seen[b] and lab[b]==lab[i]: seen[b]=True; st.append(b)
            if len(isl)<250 and any(lab[b]!=lab[i] for a in isl for b in nb[a]):
                for a in isl: lab[a]=not lab[a]
        for i,w in enumerate(W_):
            bad=[k for k in w if k in (TO if lab[i] else FO)]
            if not bad: continue
            keep=sum(x for k,x in w.items() if k not in bad)
            for k in bad: o.vertex_groups[k].remove([i])
            if keep>1e-4:
                for k,x in w.items():
                    if k not in bad: o.vertex_groups[k].add([i],x/keep,'REPLACE')
            else: o.vertex_groups['hips' if not lab[i] else ('forearm.L' if vs[i].co.x>0 else 'forearm.R')].add([i],1,'REPLACE')
split_weights()
for o in bpy.data.objects:          # the bag strap lies on the body only
    if o.name.startswith('C_Strap') and o.type=='MESH':
        G={x.index:x.name for x in o.vertex_groups}
        for v in o.data.vertices:
            w={G[q.group]:q.weight for q in v.groups}; bad=[k for k in w if k.split('.')[0] in ('upper_arm','forearm','hand') or k[:2]=='f_']
            if not bad: continue
            keep=sum(x for k,x in w.items() if k not in bad)
            for k in bad: o.vertex_groups[k].remove([v.index])
            for k,x in w.items():
                if k not in bad and keep>1e-4: o.vertex_groups[k].add([v.index],x/keep,'REPLACE')
            if keep<=1e-4: (o.vertex_groups.get('spine') or o.vertex_groups.new(name='spine')).add([v.index],1,'REPLACE')
if os.environ.get('SLIM','1')=='1': import cast as _c; _c.slim(he)
if SH in 'ABCDEF': pc=parcel()
if SH=='K': pc=parcel(False,True)
if SH in 'JKM': rn=ren()
if SH in 'CH': gt=Goat()
if SH in 'DEFHIJKM': dr=door(); ck=clock_hands(); set_clock(ck,4,43 if SH=='E' else 44)
bt=tn('BtY','#ffc93a','#c07a2c'); bs=tn('BtS','#e08a2e','#8f4a30')
if SH=='L': pc=parcel(True,True); B_=[boot('b1',1,bt,bs),boot('b2',-1,bt,bs)]
if SH=='M': B_=[boot('b1',1,bt,bs),boot('b2',-1,bt,bs)]
if SH=='H':                        # his two empty shoes
    spare=courier(False)
    for s in 'LR':
        e=link(bpy.data.objects.new('ShE'+s,None)); sx=1 if s=='L' else -1; spare.set(STAND,(0,0,0),0); bpy.context.view_layer.update(); piv=V((sx*.128,-.05,0))
        for o in spare.h['shoes'][s]: m=o.matrix_world.copy(); o.parent=None; o.matrix_world=Matrix.Translation(-piv)@m; bpy.context.view_layer.update(); o.parent=e
        ih=T.flat('ShIn','#33284a'); b=bmesh.new(); bmesh.ops.create_circle(b,cap_ends=True,radius=1.,segments=24); [setattr(v,'co',V((v.co.x*.052,v.co.y*.060+.072,.200))) for v in b.verts]; q=H._mesh_obj('ShHole',b,sc.collection); q.data.materials.append(ih); q.parent=e; shoes.append(e)
    for o in spare.h['collection'].all_objects:
        if o.parent not in shoes: o.hide_render=True; o.hide_viewport=True
if SH=='K':                        # her fountain pen
    pen=link(bpy.data.objects.new('Pen',None)); b=bmesh.new(); H.tube(b,[(0,0,0),(0,0,.03),(0,0,.17)],[.002,.009,.010],10); bmesh.ops.recalc_face_normals(b,faces=b.faces); o=H._mesh_obj('PenM',b,sc.collection); T.finish(o,'PenM',tn('PenC','#2f62e8','#1b3192'),(0,0,0),(0,0,0),.003,True,0,pen)
OLK=float(os.environ.get('OLK','1.15'))
import station as _st
if rn:                             # upper sleeves share the shawl's red: where an elbow presses through it reads as a fold
    ja=rn.h['clothes']['jacket']; G={g.index:g.name for g in ja.vertex_groups}; red=bpy.data.materials['R_ShawlM']; ol=ja.modifiers.get('Outline'); n0=len(ja.data.materials)
    ja.data.materials.append(red); k0=len(ja.data.materials)-1
    if ol: ja.data.materials.append(ja.data.materials[ol.material_offset])       # keeps the ink slot right for the new colour
    wt=[sum(q.weight for q in v.groups if G[q.group].split('.')[0] in ('upper_arm','shoulder','chest','spine')) for v in ja.data.vertices]
    for p in ja.data.polygons:
        if sum(wt[v] for v in p.vertices)/len(p.vertices)>.30: p.material_index=k0
    print('SLEEVE',n0,k0,ol.material_offset if ol else None,flush=True)
if OLK:                            # black ink on people and the goat only; props and sets keep their real look
    _cast=set()
    for h_ in (he,rn): _cast|=set(h_.h['collection'].all_objects) if h_ else set()
    _cast|={o for o in bpy.data.objects if o.name.startswith('G_') or any(o==e or o.parent==e for e in shoes)}
    for o in bpy.data.objects:
        if o.type=='MESH' and o.modifiers.get('Outline') and o not in _cast: o.modifiers.remove(o.modifiers['Outline'])
    from mathutils.bvhtree import BVHTree as _B
    for h_ in (he,rn):             # ink fades out where hair meets skin, so the hairline stays clean
        if not h_: continue
        hd=h_.h['head']; bt=_B.FromPolygons([hd.matrix_world@v.co for v in hd.data.vertices],[tuple(p.vertices) for p in hd.data.polygons])
        for o in h_.h['collection'].all_objects:
            if o.type!='MESH' or 'Hair' not in o.name or not o.modifiers.get('Outline'): continue
            g=o.vertex_groups.new(name='ink'); M_=o.matrix_world
            for v in o.data.vertices:
                q=bt.find_nearest(M_@v.co); g.add([v.index],0. if q[0] is None else max(0.,min(1.,(((M_@v.co)-q[0]).dot(q[1])-.012)/.022)),'REPLACE')
            o.modifiers['Outline'].vertex_group='ink'; print('HAIRINK',o.name,flush=True)
    for m in bpy.data.materials:
        if 'ink' in m:
            for n in m.node_tree.nodes:
                if n.type=='EMISSION': n.inputs[0].default_value=T.lin('#0b0912')
for o in bpy.data.objects:
    if o.type=='MESH' and o.modifiers.get('Outline'): o['outline_base']=float(o.get('outline_base',o.modifiers['Outline'].thickness))*OLK
if OLK: T.screen_space_outlines(cam,.80)
else: [o.modifiers.remove(o.modifiers['Outline']) for o in bpy.data.objects if o.type=='MESH' and o.modifiers.get('Outline')]
R_.film_transparent=not FULL; R_.image_settings.color_mode='RGB' if FULL else 'RGBA'; sc.eevee.use_shadows=True; sc.eevee.taa_render_samples=smp; R_.resolution_x,R_.resolution_y=1920,1080; R_.resolution_percentage=pct; os_=O+out+'/'+SH; os.makedirs(os_,exist_ok=True)
def pr(p):
    try: v=w2c(sc,cam,V(p))
    except ZeroDivisionError: return [0,0,-1]
    return [v.x*1920,(1-v.y)*1080,v.z]
def shadow(p,h=1.75,w=.24):
    P_=[]; n=24; d=V((-SDIR.x,-SDIR.y,0))/SDIR.z; u=d.normalized(); s=V((-u.y,u.x,0))
    for k in range(n):
        a=2*math.pi*k/n; c,q=math.cos(a),math.sin(a); g=V(p)+s*w*c+u*w*q+d*h*.92*max(0,q); g=V(p)+ (g-V(p)); 
        g.z=float(ground(g.x,g.y,BURNT)) if (g-V(p)).length<4 else p[2]
        if g.y>2.95 and abs(g.x)<3.2: g.y=2.95
        P_.append(g)
    return P_
def hold_parcel(v,k=1.):           # tucked under his left arm, long side forward
    c=v.M['chest']; pc.rotation_mode='QUATERNION'; o=v.loc+v.q@(c@V((.345,-.015,.02) if 0 else V((0,0,0)))); cq=v.q@c.to_3x3().to_quaternion()@v.rest['chest'].to_3x3().to_quaternion().inverted(); pc.location=o+cq@V(eval(os.environ.get('PCO','(.31,-.095,-.135)'))); pc.rotation_quaternion=cq@Euler((0,math.radians(82),0)).to_quaternion()@Euler((0,0,math.pi/2)).to_quaternion()
bl_=lambda t,L_:max([0]+[max(0,1-abs(t-b)/.09) for b in L_])
G9=9.8
def fall(t,T0,x,y,spin,rest,k=.30):    # a shoe dropping out of the sky, two small bounces
    z0=float(ground(x,y,True)); 
    if t<T0: d=T0-t; return V((x,y,z0+13*d+.5*G9*0)),spin*d*9+rest
    u=t-T0; v=2.0
    for j in range(3):
        tf=2*v/G9
        if u<tf: return V((x+.10*j+.10*u/tf,y+.03*j,z0+v*u-.5*G9*u*u)),rest+spin*(.35-.12*j)*math.sin(math.pi*u/tf)
        u-=tf; v*=.42
    return V((x+.30,y+.09,z0)),rest
import photo,station; photo.rest([o for o in bpy.data.objects if o not in set(station.HELD)])
if not FULL: depth.cast_shadows(sc,T,station.HELD)
for f in range(f0,min(f1,N[SH]),st):
    fn=os_+'/%04d.png'%f
    if os.path.exists(fn) and os.path.exists(fn[:-3]+'json'): continue
    t=f/FPS; fx={'sh':[]}; vp=None; hr=1.95
    if SH in 'ABCD':
        vp=vpos(f); ph=t*WV/WC+.15; sl=SL*(1-ez((vp.y+7.2)/1.0)); w=walk(ph,sl,**CARRY); h=w['head']; bl=bl_(t,(.7,2.6,3.9)); ex=('neutral',1.)
        if SH=='B': lk=ez((t-1.9)/.4)*(1-ez((t-3.4)/.4)); w['head']=(h[0]-3+4*lk,h[1],h[2]+20*lk); he.express('neutral',blink=bl,grin=0)
        elif SH=='C':
            a=ez((t-1.55)/.3)*(1-ez((t-3.0)/.35)); w['head']=(h[0],0,h[2]-42*a); he.express('neutral',blink=bl_(t,(2.75,)),grin=a if a>.05 else 0)
            if a>0: q=w['uaR'],w['faR']; w['uaR']=q[0].normalized().lerp(D(.62,-.75,.05).normalized(),a); w['faR']=q[1].normalized().lerp(D(.42+.34*math.sin(t*15),-.18,1).normalized(),a); w['fiR']=lp(.45,.02,a)
        else: he.express('neutral',blink=bl)
        he.set(w,vp,180,ground=False); hold_parcel(he)
    if SH=='E':
        vp=V((0,2.50,.15)); w=P(STAND,**CARRY); kn=sum(max(0,1-abs(t-b)/.085) for b in (.62,.88,1.14)); a=ez((t-.12)/.36)*(1-ez((t-1.45)/.4)); w['head']=(-2-4*a,0,5*a); w['chest']=(2+1.5*kn,0,6*a); w2=reach(he,P(w),'R',(.30+.115*kn,-.20,1.47),(-.2,-.7,-1)); w['uaR']=w['uaR'].normalized().lerp(w2['uaR'].normalized(),a); w['faR']=w['faR'].normalized().lerp(w2['faR'].normalized(),a); w['fiR']=lp(.4,1.,a); he.express('neutral'); he.set(w,vp,180); hold_parcel(he); set_clock(ck,4,43+back((t-3.05)/.16)*(t>3.05)); dr.rotation_euler=(math.radians(0),0,0); fx['clk']=pr(CLK)
    if SH=='F':
        vp=V((0,.12,0)); u=ez((t-.35)/.7); w=P(STAND,**CARRY); w['head']=(lp(4,-13,u),0,lp(-14,-4,u)+3*math.sin(t*1.3)); w['chest']=(-3*u,0,lp(-6,0,u)); hp=t>2.62; volt.power(he.h,hp); sh_=ez((t-2.62)/.08); w['spL']=w['spR']=12*sh_; he.express('surprised' if hp else 'neutral',blink=bl_(t,(1.35,2.45)),look=0); he.set(w,vp,0); hold_parcel(he); fx['hair']=pr(he.pt('head',1.0)); fx['pop']=t-2.62; dr.rotation_euler=(0,0,0)
    if SH=='H':
        he.set(STAND,(0,60,-90),0)
        for e,T0,x,y,sp,rs in ((shoes[0],1.55,-.62,-2.62,V((1.3,.5,.8)),V((0,0,.55))),(shoes[1],3.95,-1.02,-2.95,V((-1.,.9,-.7)),V((0,0,-.35)))):
            p,q=fall(t,T0,x,y,sp,rs); e.location=p; e.rotation_euler=tuple(q); e.scale=(1.25,)*3; q=shadow((p.x,p.y,float(ground(p.x,p.y,True))),.22,.13*max(.2,1-(p.z)/6)); fx['sh']+=[q] if q and p.z<5 else []
        fx['land']=[t-1.55,t-3.95]; fx['lp']=[pr((-.55,-2.62,.0)),pr((-.95,-2.95,0))]; lk=ez((t-1.72)/.3)*(1-ez((t-2.9)/.4))+ez((t-4.12)/.25)
        z=float(ground(2.15,-.75,True)); gt.set((2.15,-.75,z),-38,yaw=lp(0,-22,lk),pitch=lp(0,10,lk),chew=t*9*(1-(ez((t-1.6)/.1)*(1-ez((t-2.5)/.1)))),blink=bl_(t,(.9,2.75,4.7))>.3,k=.95); q=shadow((2.15,-.75,z),.95,.34); fx['sh']+=[q] if q else []; dr.rotation_euler=(0,0,0)
    if SH=='I':
        vp=V((0,.12,-.42)); br=math.sin(t*2.4); w=P(hips=(-14,0,0),spine=(6,0,0),chest=(8+1.2*br,0,0),head=(2,0,0),thL=D(1,.30,.16),shL=D(1,.05,-.42),thR=D(1,-.34,.10),shR=D(1,-.02,-.36),ftL=-72,ftR=-66,uaL=D(-.10,.36,-1),faL=D(.35,.12,-1),uaR=D(-.10,-.36,-1),faR=D(.35,-.12,-1),dz=-.835,fiL=.25,fiR=.25)
        a1=ez((t-1.95)/.3)*(1-ez((t-3.35)/.25)); a2=ez((t-3.4)/.3)*(1-ez((t-4.55)/.25)); a3=ez((t-4.6)/.3); T9=dict(); pa=lambda o:max(0,math.sin((t-o)*13))
        w['head']=(2+16*a1+22*a2-6*a3,4*a3*math.sin(t*6.5),0)
        base={s:(w['ua'+s],w['fa'+s]) for s in 'LR'}
        def tgt(s,sx):
            hx_=V((.27,sx*.16,.15)); c1=V((.185+.045*pa(0 if s=='L' else .24),sx*(-.03+.02*sx),.56-.09*(int((t-1.95)/.48)%3)*(s=='R')-.05*(int((t-1.95)/.48)%2)*(s=='L'))); c2=V((.34,sx*.13,.46)); c3=V((.17+.03*pa(0),sx*(.155),.90)) if t<5.75 else V((.04,sx*(.15+.04*pa(.1 if s=='L' else .3)),1.17)); q=hx_*(1-a1-a2-a3 if a1+a2+a3<1 else 0)+c1*a1+c2*a2+c3*a3; return q/max(1e-6,(max(0,1-a1-a2-a3)+a1+a2+a3))
        for s,sx in (('L',1),('R',-1)): q=tgt(s,sx); w=reach(he,w,s,(q.x,q.y,q.z),(-.35,sx*1.,-.55)); w['fi'+s]=.12
        ex='surprised' if (t<1.0 or t>4.6) else 'neutral'; he.express(ex,.75 if ex!='neutral' else 1,blink=bl_(t,(.55,.85,1.6,3.0,4.2,5.4,6.4))); he.set(w,vp,0,ground=False); fx['hair']=pr(he.pt('head',1.25)); fx['hz']=pr(he.pt('head',.5)); dr.rotation_euler=(0,0,0)
    if SH in 'JKM':
        op={'J':92*back((t-.45)/.55,1.1),'K':92.,'M':92*(1-ez((t-1.72)/.13))}[SH]; dr.rotation_euler=(0,0,math.radians(op)); rn.h['root'].hide_render=False
    if SH=='J':
        vp=V((0,.10,-.40)); w=P(STAND,uaL=D(.0,.42,-1),faL=D(.25,.22,-1),uaR=D(.0,-.42,-1),faR=D(.25,-.22,-1),chest=(4+math.sin(t*2.2),0,0),head=(-4,0,0)); hr=1.5; he.express('neutral'); he.set(w,vp,180); fx['hair']=pr(he.pt('head',1.3))
        u=ez((t-.75)/.8); d1=ez((t-1.95)/.35)*(1-ez((t-3.3)/.4)); r_=P(STAND,uaL=D(.25,.35,-1),faL=D(.9,-.75,-.35),uaR=D(.25,-.35,-1),faR=D(.9,.75,-.45),head=(lp(0,30,d1)-3*ez((t-3.3)/.4),0,0),chest=(5*d1,0,0),dz=0); ry=lp(3.35,2.78,u); rn.express('neutral',blink=bl_(t,(1.7,3.35,4.5))); r_['hips']=(0,2.5*math.sin(t*8)*(1-u),0); rset(rn,r_,(0,ry,.15),0)
    if SH=='K':
        w1=1-ez((t-1.35)/.4); r_=P(STAND,head=(16*w1+22*ez((t-3.35)/.4)-2,0,8*w1),chest=(3,0,0)); s1=ez((t-3.1)/.35)
        r_=reach(rn,r_,'L',tuple(V((.24,.16,1.18)).lerp(V((.235,.06,1.40)),w1)),(0,1,-.8)); sx_=(t-3.5)*15; sg=(t>3.5)*(t<4.75); q=V((.20,-.10,1.12)).lerp(V((.53+.012*math.sin(sx_*1.7)*sg,-.02-.09*min(1,max(0,(t-3.5)/1.2))*-1+.02*math.sin(sx_)*sg-.05,1.27+.10*ez((t-4.8)/.15))),s1); r_=reach(rn,r_,'R',tuple(q),(0,-1,-.7)); r_['fiR']=.75; r_['fiL']=.55
        rn.express('neutral',blink=bl_(t,(1.2,2.65,5.1))); H.set_talk(rn.h,('a' if int(t*9)%3==0 else 'e' if int(t*9)%3==1 else None) if 1.5<t<2.15 else None,.8); rset(rn,r_,(0,2.72,.15),0)
        hp=rpt(rn,'hand.R',1.0); pen.location=hp+V((.015,-.055,-.085)); pen.rotation_euler=(-.45,.35+.06*math.sin(sx_)*sg,0)
        vp=V((-.02,1.42,0)); o1=ez((t-2.75)/.5); w=P(STAND,chest=(6*o1,0,0)); pz=lp(.70,1.12,o1); 
        for s,sx in (('L',1),('R',-1)): w=reach(he,w,s,(.56,sx*.185,pz-.02),(-.5,sx*.8,-1)); w['fi'+s]=.35
        he.express('neutral'); he.set(w,vp,180); 
        for o in [he.h['head']]+list(he.h['head'].children_recursive): o.hide_render=True
        a,b=he.pt('hand.L',.9),he.pt('hand.R',.9); pc.location=(a+b)/2+V((0,.10,.03)); pc.rotation_euler=(math.radians(-6),0,0); hr=0
    if SH=='L':
        vp=V((0,-4.10,float(ground(0,-4.1,True)))); wg=math.sin(t*9)*(ez((t-2.0)/.2)*(1-ez((t-3.2)/.3))); w=P(STAND,thL=D(.03,.12,-1),thR=D(.03,-.12,-1),shL=D(-.02,.06,-1),shR=D(-.02,-.06,-1),ftL=-7*max(0,wg),ftR=-7*max(0,-wg),uaL=D(-.3,.6,-1),uaR=D(-.3,-.6,-1)); he.express('neutral'); he.set(w,vp,180)
        for o in [he.h['head'],he.h['clothes']['hood'],he.h['clothes']['strings']]+list(he.h['head'].children_recursive): o.hide_render=True
        for o in he.h['collection'].all_objects:
            if o.name.startswith(('V_jacket','V_band','V_tee','V_Body','C_','V_jf')) and not o.name.startswith('C_Sock') and o.name!='C_Toe': o.hide_render=True
        pc.location=(0,-3.37,.11+float(ground(0,-3.37,True))); pc.rotation_euler=(0,0,.05); k=1.; 
        for o,y in zip(B_,(.055,-.062)): o.location=(.115,-3.37+y,.022+float(ground(0,-3.37,True))); o.rotation_euler=(0,0,-math.pi/2+.05)
        q=shadow(tuple(vp),1.6,.24); fx['sh']+=[q] if q else []; q=shadow((0,-3.37,0),.2,.19); fx['sh']+=[q] if q else []; hr=0; vp=None
    if SH=='M':
        vp=V((0,1.62,float(ground(0,1.62,True)))); fl=max(0,1-(t-1.80)/.45)*(t>1.80); tu=ez((t-2.75)/.45); w=P(STAND,chest=(3-7*fl,0,-8*tu),head=(2-6*fl,0,-74*tu),uaL=D(.18,.30,-1),faL=D(.72,.05,-.8),uaR=D(.18,-.30,-1),faR=D(.72,-.05,-.8),fiL=.9,fiR=.9); he.express('surprised' if .15<t<1.9 else 'neutral',.6 if t<1.8 else 1,blink=bl_(t,(1.86,3.5,3.75)))
        H.set_talk(he.h,None); he.set(w,vp,180); fx['hair']=pr(he.pt('head',1.3)); fx['slam']=t-1.85; fx['dr']=pr((0,2.95,1.1))
        for o,s,sx in zip(B_,'LR',(1,-1)): p=he.pt('hand.'+s,.85); o.location=p+V((sx*-.0,.02,-.315)); o.rotation_euler=(.10*math.sin(t*3+sx)+.5*fl,0,math.pi)
        rs=1-ez((t-1.45)/.35); r_=P(STAND,uaL=D(.25,.35,-1),faL=D(.9,-.75,-.35),uaR=D(.25,-.35,-1),faR=D(.9,.75,-.45),head=(-6,0,0)); rn.express('neutral',blink=bl_(t,(.9,))); rset(rn,r_,(0,lp(3.45,2.95,rs) if t<1.86 else 9.,.15),0)
    if SH=='C':
        lk=ez((t-.9)/.4)*(1-ez((t-2.35)/.55)); aw=ez((t-2.35)/.6); z=float(ground(1.15,-12.95)); gt.set((1.15,-12.95,z),8,yaw=lp(0,-28,lk)+66*aw,pitch=-6*lk+4*aw,chew=t*9*(1-.9*lk) if lk<.5 else 0,blink=bl_(t,(1.2,3.3))>.3,k=.92,lean=.8*math.atan(SL)); q=shadow((1.15,-12.95,z),.9,.3); fx['sh']+=[q] if q else []
    camera(f); bpy.context.view_layer.update()
    for k in ('clk','hair','hz','dr'):          # these were measured with the previous camera: measure again
        pass
    if 'clk' in fx: fx['clk']=pr(CLK)
    if 'hair' in fx: fx['hair']=pr(he.pt('head',1.25))
    if 'hz' in fx: fx['hz']=pr(he.pt('head',.5))
    if 'dr' in fx: fx['dr']=pr((0,2.95,1.1))
    if 'lp' in fx: fx['lp']=[pr((-.55,-2.62,.0)),pr((-.95,-2.95,0))]
    if vp is not None and hr and not FULL: q=shadow(vp,hr); fx['sh']+=[q] if q else []
    fx['sh']=[q for q in ([pr(g) if (g-V(cam.location)).dot(CAMQ@V((0,0,-1)))>.05 else [0,0,-1] for g in P_] for P_ in fx['sh']) if all(z[2]>.05 for z in q)]
    fx['cr']=pr((0,0,-.1)); fx['cr1']=pr((0,0,.9)); m=CAMQ.to_matrix(); fx['cam']=dict(R=[list(r) for r in m],f=CAML/36*1920)
    if an: an.rotation_euler=(0,0,t*5)
    q=time.time(); R_.filepath=fn; bpy.ops.render.render(write_still=True); json.dump(fx,open(fn[:-3]+'json','w')); print('F',SH,f,round(time.time()-q,1),flush=True)
print('DONE',SH)
