# Chapter 2 at home (24 fps, whole frames: set + people).  python ch2.py <shot> f0 f1 step pct samples outdir   |   python ch2.py family
import sys,os; sys.path.insert(0,'/root/w/proj/demo'); from cast3 import *; from home import *; from kitchen import *; from detail import *; import home,time
FPS=24; O='/root/w/proj/demo/ch2/'; os.makedirs(O,exist_ok=True); SH=sys.argv[1]; N=dict(A=112,B=196,C=158,D=74,E=112)
T.reset_scene(); sc=bpy.context.scene; R_=sc.render; KEY=V((-.55,-.70,.46)).normalized(); lights(sc,KEY); L.render_settings(sc,'preview'); depth.light(sc,T,sun=5.2,sky=.42,angle=.8,scol='#ffd9a0',wcol='#8f9fd8',hcol='#c9b4cc',gcol='#8a6a70'); R_.use_compositing=False; sc.eevee.use_overscan=False; sc['key_dir']=tuple(KEY)
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_start=.05; cd.dof.use_dof=True
def look(p,tg,roll=0.): return (V(tg)-V(p)).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))
def nobag(v): [setattr(o,'hide_render',True) for n in ('C_Bag','C_Flap','C_Buckle','C_Strap') for o in named(v,n)]
def finish(vs):
    photo.rest([o for o in bpy.data.objects if o.type=='MESH']); bpy.context.view_layer.update(); c=set()
    for v in vs: c|=set(v.h['collection'].all_objects)
    ink.ink(T,cam,c,[(v.h['collection'],v.h['head']) for v in vs])
if SH=='family':                         # the photo on the wall: mum, dad, him at fourteen, the baby
    depth.light(sc,T,sun=3.6,sky=.8); m,d=mum(),dad(); b_=courier(); nobag(b_); slim(b_); b_.kk=.80; bb=sister(6); bb.kk=.33
    pl=bpy.data.images.load('/root/w/proj/demo/ch1/q_C.png'); mm,nt=newmat('Back'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=pl; emit(nt,t.outputs[0]); me=bpy.data.meshes.new('Back'); me.from_pydata([(-5.2,4,-1.7),(5.2,4,-1.7),(5.2,4,4.35),(-5.2,4,4.35)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(mm); bo=link(bpy.data.objects.new('Back',me)); bo.visible_shadow=False
    pset(m,P(head=(4,0,-10),uaL=D(.05,.25,-1),faL=D(.15,.0,-1),uaR=D(.25,-.55,-1),faR=D(.80,.10,.05),hips=(0,2,0)),(-.42,0,0),6); pset(d,P(head=(4,0,8),uaR=D(.05,-.55,-1),faR=D(.35,.2,-1),uaL=D(.05,.25,-1)),(.40,.06,0),-6); rset(b_,P(head=(0,0,4),uaL=D(-.1,.3,-1),uaR=D(-.1,-.3,-1)),(.05,-.45,0),0); rset(bb,P(uaL=D(.3,.9,.2),uaR=D(.3,-.9,.2),thL=D(.9,.3,-.3),shL=D(.2,.1,-1),thR=D(.9,-.3,-.3),shR=D(.2,-.1,-1)),(-.70,-.20,.80),14,ground=False)
    for v in (m,d,b_,bb): v.express('neutral',grin=1.)
    cam.location=(0,-4.4,1.35); cam.rotation_euler=look(cam.location,(0,0,1.22)).to_euler(); cd.lens=52; cd.dof.use_dof=False; finish([m,d,b_,bb]); R_.resolution_x,R_.resolution_y=1200,900; sc.eevee.taa_render_samples=10; R_.image_settings.color_mode='RGB'; R_.filepath=O+'family.png'; bpy.ops.render.render(write_still=True); print('OK family'); sys.exit()
f0,f1,st,pct,smp=[int(x) for x in sys.argv[2:7]]; out=sys.argv[7]
KIT=SH in 'E'; g=G()
if KIT: kitchen(g); kitchen_more(g); g.make('Kitchen',dmat('DSet'),dink(),0); outside(); q=G(); q.box(3.2,3.32,-3.4,1.72,0,2.72,'#ffe2a8'); q.box(3.17,3.2,-3.4,1.6,0,.12,'#f7efe0'); q.box(-3.32,3.32,-3.4,1.72,2.72,2.80,'#f7efe0'); shl=q.make('Shell',dmat('DSet'),dink(),0); shl.visible_shadow=False; hands=wall_clock(); to,sl=toaster(); to.location=(1.08,1.20,.93)
else: hallway(g); g.make('Hall',dmat('DSet'),dink(),0); photo_print(); hall_extra()
gb=window_gobo(KEY,(.25,1.0,1.35)); bu,be,bl=bulb(); BP=V((.20,-.10,2.62) if KIT else (.35,.25,2.25)); bu.location=BP
ql=bpy.data.lights.new('Lamp','POINT'); ql.energy=7; ql.color=T.lin('#ffbe70')[:3]; ql.shadow_soft_size=.1; qo=link(bpy.data.objects.new('Lamp',ql)); qo.location=(.80,1.12,1.12)
he=sis=None
if SH in 'ACD': he=courier(SH=='A'); nobag(he); unstick(he); slim(he); sis=sister(6)
BO=[]; h2=None
if SH=='E':                              # rubber boots on, breakfast bowl in hand: this time he is ready
    he=courier(); nobag(he); unstick(he); slim(he); h2=courier(True); nobag(h2); unstick(h2); slim(h2); tuck(he); tuck(h2)
    [setattr(o,'hide_render',True) for v_ in (he,h2) for n in ('V_Shoe','V_Sole','V_Laces','V_Toe','V_Screw','C_Sock','C_Toe') for o in named(v_,n)]
    bt,bs=tn('W_Boot','#ffc93a','#c98a3a'),tn('W_BootS','#e2574c','#8a3a5a'); BO=[boot('wb%d'%i,1 if i else -1,bt,bs) for i in (0,1)]
    BLT=[bolt3(31+i,(.20,-.10,3.3),(.20,-.10,1.93),.04) for i in range(4)]; fl_=bpy.data.lights.new('Flash','POINT'); fl_.color=(.55,.85,1); fl_.shadow_soft_size=.25; fo=link(bpy.data.objects.new('Flash',fl_)); fo.location=(.20,-.75,2.35)
    bw=G(); n=28; pr=[(0,.030),(.012,.045),(.05,.082),(.085,.095)]; P_=[(k*math.cos(a),k*math.sin(a),z) for z,k in pr for a in [6.2832*q/n for q in range(n)]]; F=[(q*n+k,q*n+(k+1)%n,(q+1)*n+(k+1)%n,(q+1)*n+k) for q in range(3) for k in range(n)]; bw.poly(P_,F+[f[::-1] for f in F]+[tuple(range(n))[::-1]],'#4a6aa8'); bw.cyl(0,0,.070,.074,.086,'#fff8ea',n); [bw.cyl(.05*math.cos(a)*q,.05*math.sin(a)*q,.074,.084,.014,'#e8a24a',8) for q,a in ((1,0),(1.2,1.3),(.7,2.6),(1.2,3.6),(.9,5.1))]; bowl=bw.make('Bowl',dmat('DSet'),dink(),0)
T_Z=2.35
def flick(t):                            # 1 = steady; dips and surges
    if t<0: return 1.
    k=int(t*24); r=np.random.default_rng(k//2); return float(np.clip(1+.9*math.sin(t*9)*min(1,t*1.5)+r.uniform(-.55,.8)*min(1,t*2),.08,2.6))
def damp(t,w=9.,z=4.): return 0. if t<0 else math.exp(-z*t)*math.sin(w*t)
HUGH=P(head=(30,0,0),neck=(12,0,0),spine=(9,0,0),chest=(6,0,0),thL=D(.05,.10,-1),shL=D(-.03,.03,-1),thR=D(-.02,-.10,-1),shR=D(-.06,-.03,-1),uaR=D(.30,-.30,-1),faR=D(.62,.50,-.62),uaL=D(.30,.30,-1),faL=D(.62,-.50,-.62),fiL=.22,fiR=.22)
OPENH=P(head=(20,0,0),neck=(8,0,0),spine=(12,0,0),chest=(5,0,0),thL=D(.16,.10,-1),shL=D(-.22,.03,-1),thR=D(.10,-.10,-1),shR=D(-.18,-.03,-1),uaR=D(.35,-.75,-1),faR=D(.80,-.25,-.55),uaL=D(.35,.75,-1),faL=D(.80,.25,-.55),fiL=.15,fiR=.15)
HUGS=P(head=(-16,0,34),neck=(-4,0,0),spine=(7,0,0),uaL=D(.85,.62,.06),faL=D(.95,-.34,.05),uaR=D(.85,-.62,.06),faR=D(.95,.34,.05),thL=D(-.10,.08,-1),shL=D(-.16,.02,-1),thR=D(-.10,-.08,-1),shR=D(-.16,-.02,-1),fiL=.2,fiR=.2)
OPENS=dict(uaL=D(.75,.85,.15),faL=D(.85,.45,.20),uaR=D(.75,-.85,.15),faR=D(.85,-.45,.20),head=(-14,0,0))
T_HIT=1.10; SX=.075; V_S=2.5
def frame(f):
    t=f/FPS; T_=N[SH]/FPS; k=t/T_; fl=1.
    if SH=='A':                          # home, singed, one shoulder on the door; a shrug that fools nobody
        a=ez((t-.7)/.55); b=ez((t-1.55)/.45); c=ez((t-3.1)/.5); br=.6*math.sin(t*5)
        lean=P(head=(16-3*a,0,-10*a),neck=(4,0,0),spine=(-7+br,0,0),chest=(-3+br,0,0),thL=D(.16,.08,-1),shL=D(.02,.02,-1),thR=D(.20,-.10,-1),shR=D(.05,-.04,-1),uaL=D(-.20,.30,-1),faL=D(-.05,.10,-1),uaR=D(-.20,-.30,-1),faR=D(-.05,-.10,-1),fiL=.5,fiR=.5)
        up=P(head=(17,0,-14+4*math.sin(t*5)),neck=(6,0,0),spine=(3+br,0,0),chest=(1+br,0,0),thL=D(.05,.10,-1),shL=D(-.03,.03,-1),thR=D(-.02,-.10,-1),shR=D(-.06,-.03,-1),uaR=D(.40,-.95,.20),faR=D(-.25,.62,.85),uaL=D(.10,.42,-1),faL=D(.62,.32,-.30),spL=14*b*(1-c),spR=10*b*(1-c),fiL=.15,fiR=.35)
        he.set(mixp(lean,up,b),(lp(2.42,1.95,a),0.,0),-90+18*b); he.express('surprised' if t<.7 else 'neutral',.5 if t<.7 else 1,blink=1. if .62<t<.76 or 2.55<t<2.66 else 0.,grin=1. if t>1.75 else 0.)
        h_=ez((t-.35)/.5); q=ez((t-2.3)/.5); rset(sis,P(head=(-20*h_,8*q,16*(1-h_)),neck=(-5*h_,0,0),uaL=D(-.12,.30,-1),faL=D(-.05,-.25,-1),uaR=D(-.12,-.30,-1),faR=D(-.05,.25,-1),spine=(-3,0,0),fiL=.5,fiR=.5),(-.10,.10,0),78); sis.express('neutral',blink=1. if 1.30<t<1.40 or 2.05<t<2.15 or 2.75<t<2.85 else 0.)
        c_=V((lp(-1.18,-1.02,k),-1.55,.92)); return c_,look(c_,(lp(.98,1.06,k),.15,1.10)),lp(27,29,k),2.6,2.4,1.
    if SH=='B':                          # the hall is quiet; the photo waits
        e=ez(k); c_=V((lp(-.55,.62,e),lp(-.75,.72,e),lp(1.34,1.60,e))); return c_,look(c_,(lp(.55,.75,e),1.46,lp(1.50,1.62,e)),lp(1.5,0,e)),lp(30,40,e),(V((.75,1.44,1.62))-c_).length,2.0,1.
    if SH=='C':
        sw=damp(t-T_HIT); w=ez((t-T_HIT+.10)/.30); en=ez((t-T_HIT-.25)/.75); sq=ez((t-2.6)/.6)*(1-ez((t-4.6)/.8)); p=mixp(mixp(P(OPENH,uaR=D(.05,-.35,-1),faR=D(.3,-.2,-1),uaL=D(.05,.35,-1),faL=D(.3,.2,-1),head=(16,0,0)),OPENH,ez((t-.25)/.45)),HUGH,en); br=.7*math.sin(t*2.6); p['spine']=(p['spine'][0]-13*sw+2.5*sq+br,0,0); p['chest']=(p['chest'][0]-7*sw+2*sq+br*.6,0,0); p['head']=(p['head'][0]+5*sq,0,-5*sq)
        he.set(p,(.30+.035*max(0,sw),0,0),-90); he.express('neutral',blink=1. if .40<t<.50 or t>2.7 else 0.,grin=1. if t<1.3 else 0.)
        x=SX-max(0,T_HIT-t)*V_S*(1-.12*ez((t-T_HIT+.3)/.3)); ph=(x-SX)/(1.15*sis.kk); r_=mixp(P(),runpose(ph,1.7,15,.85),.62); r_.update(OPENS); s_=mixp(r_,HUGS,w) if t<T_HIT+.3 else dict(HUGS); s_['spine']=(s_['spine'][0]+6*sw+2*sq,0,0); s_['head']=(s_['head'][0]-3*sq,0,s_['head'][2]+3*math.sin(t*1.7)*w); s_['dz']=.035*abs(math.sin(2*math.pi*ph))*(1-w)
        rset(sis,s_,(x,-.02,0),90); sis.express('neutral',blink=1. if t>T_HIT+.15 else 0.,grin=1.)
        fl=flick(t-3.9); c_=V((lp(-.95,-.62,ez(k)),lp(-2.95,-2.05,ez(k)),lp(1.05,1.16,k))); return c_,look(c_,(lp(-.12,.16,ez(t/1.5)),.05,lp(1.05,1.14,ez(k)))),lp(33,38,k),(V((.1,0,1.))-c_).length,1.8,fl
    if SH=='D':                          # his chin on her hair, then the bulb nobody looks at
        br=.7*math.sin(t*2.6); he.set(P(HUGH,spine=(11+br,0,0),head=(34,0,-4)),(.30,0,0),-90); he.express('neutral',blink=1.); rset(sis,P(HUGS,spine=(8,0,0),head=(-18,0,36)),(SX,-.02,0),90); sis.express('neutral',blink=1.,grin=1.)
        e=ez((t-.75)/1.0); fl=flick(t+.8); c_=V((-.62,-1.55,lp(1.18,1.42,e))); return c_,look(c_,V((.14,0,1.24)).lerp(BP+V((0,0,-.05)),e),lp(0,-3,e)),lp(35,50,e),lp(1.7,2.15,e),1.8,fl
    if SH=='E':                          # a very pleased man in rubber boots; one glance at the clock; the ceiling
        a=ez((t-.95)/.35); u=t-T_Z; hit=u>=0; j=damp(u,26,5) if hit else 0; mn=43 if t<1.25 else 44; hands[0].rotation_euler=(0,2*math.pi*(4+mn/60)/12,0); hands[1].rotation_euler=(0,2*math.pi*mn/60,0)
        st_=dict(thL=D(.02,.16,-1),shL=D(-.03,.05,-1),thR=D(.02,-.16,-1),shR=D(-.03,-.05,-1)); eat=.5+.5*math.sin(t*6.5) if t<.95 else 0.; br=.6*math.sin(t*4)
        cal=P(head=(8-6*a,0,26*a),neck=(3,0,6*a),spine=(-3+br,0,0),chest=(-3+br,0,5*a),uaL=D(.28,.42,-1),faL=D(.92,-.42,.10),uaR=D(.35,-.50,-.9),faR=D(.85,.45,.10+.55*eat),fiL=.45,fiR=.75,**st_)
        zp=P(head=(-14+8*j,6*j,0),neck=(-5,0,0),spine=(-6+5*j,3*j,0),chest=(-4,0,0),uaL=D(.10,.95,.25+.15*j),faL=D(.25,.75,.65),uaR=D(.10,-.95,.25-.15*j),faR=D(.25,-.75,.65),fiL=.0,fiR=.0,**st_); aft=P(head=(10,0,0),neck=(4,0,0),spine=(5+br,0,0),chest=(3,0,0),uaL=D(.10,.32,-1),faL=D(.30,.10,-1),uaR=D(.10,-.32,-1),faR=D(.30,-.10,-1),spL=-3,spR=-3,fiL=.5,fiR=.5,**st_)
        p=cal if not hit else mixp(zp,aft,ez((u-.42)/.45)); v=h2 if hit else he; o_=he if hit else h2
        v.h['collection'].hide_render=False; o_.h['collection'].hide_render=True
        v.set(p,(.20,-.10,.02+.10*max(0,1-u/.22)*(u>0)),12-4*a if not hit else 6); v.express('surprised' if hit and u<.55 else 'neutral',1 if hit and u<.55 else .5,blink=1. if (.3<t<.38 or 1.75<t<1.84 or .75<u<.86 or 1.25<u<1.33) else 0.,grin=1. if t<1.35 else 0.)
        for i,s in enumerate('RL'): q=rpt(v,'shin.'+s); BO[i].location=(q.x,q.y+.02,max(0,q.z-.10)); BO[i].rotation_euler=(0,0,math.radians(8*(1 if s=='L' else -1)+8)); BO[i].scale=(1.62,1.55,1.40)
        w_=rpt(he,'hand.L',.62) if not hit else None
        if not hit: bowl.location=(w_.x,w_.y-.035,w_.z+.015); frame.b0=w_
        else: d=min(u,.62); b0=V((.42,-.55,1.22)); bowl.location=(b0.x+.55*d,b0.y-.35*d,max(.03,b0.z+1.6*d-5.6*d*d)); bowl.rotation_euler=(2.6*min(1,d/.5),.5*d,0)
        up=0. if u<.95 else .115*back((u-.95)/.16,2.2); [setattr(o,'location',(0,y,.035+up)) for o,y in zip(sl,(-.035,.035))]
        for i,b in enumerate(BLT): b.hide_render=not(0<=u<.21 and int(u*24)%4==i)
        fl_.energy=(900*max(0,1-u/.26)*(.55+.45*(int(u*24)%2==0)) if 0<=u<.26 else 0.); fl=1. if not hit else (4. if u<.12 else 0.)
        k2=ez(k); sk=.018*math.exp(-u*7) if hit else 0; c_=V((lp(-.42,-.30,k2)+sk*math.sin(f*2.9),lp(-3.35,-3.05,k2),lp(1.18,1.24,k2)+sk*math.sin(f*4.1))); return c_,look(c_,(.50,0,lp(1.24,1.26,k2)),sk*60*math.sin(f*3.3)),25.5,3.1,2.8,fl
if SH=='E': finish([he,h2])
elif he: finish([v for v in (he,sis) if v])
else: finish([])
R_.resolution_x,R_.resolution_y,R_.resolution_percentage=1920,1080,pct; R_.image_settings.color_mode='RGB'; sc.eevee.taa_render_samples=smp; sc.eevee.use_shadows=True; os.makedirs(O+out+'/'+SH,exist_ok=True); t0=time.time(); n=0
for f in range(f0,min(f1,N[SH]-1)+1,st):
    p=O+out+'/'+SH+'/%04d.png'%f
    if os.path.exists(p) and not os.environ.get('REDO'): continue
    c_,q,l,foc,fs,fl=frame(f); cam.location=c_; cam.rotation_euler=q.to_euler(); cd.lens=l; cd.dof.focus_distance=foc; cd.dof.aperture_fstop=fs; be.inputs[1].default_value=5.*fl; bl.energy=11*fl; bpy.context.view_layer.update(); R_.filepath=p; bpy.ops.render.render(write_still=True); n+=1
print('OK',SH,n,'frames',round((time.time()-t0)/max(1,n),1),'s each')
