# Common bench for the whole-frame scenes (set + people rendered together), 24 fps, 1920x1080
import sys,os; sys.path.insert(0,'/root/w/proj/demo'); from kitchen import *; from station import *; import kitchen,station,home,time
FPS=24; O='/root/w/proj/demo/ch2/'; os.makedirs(O,exist_ok=True); V=mathutils.Vector if 'mathutils' in globals() else V
T.reset_scene(); sc=bpy.context.scene; R_=sc.render; cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_start=.05; cd.clip_end=20000; cd.dof.use_dof=True
def start(KEY,sun=5.2,sky=.42,angle=.8,scol='#ffd9a0',wcol='#8f9fd8',hcol='#c9b4cc',gcol='#8a6a70'):
    KEY=V(KEY).normalized(); lights(sc,KEY); L.render_settings(sc,'preview'); depth.light(sc,T,sun=sun,sky=sky,angle=angle,scol=scol,wcol=wcol,hcol=hcol,gcol=gcol); R_.use_compositing=False; sc.eevee.use_overscan=False; sc['key_dir']=tuple(KEY); return KEY
def look(p,tg,roll=0.): return (V(tg)-V(p)).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))
def nobag(v): [setattr(o,'hide_render',True) for n in ('C_Bag','C_Flap','C_Buckle','C_Strap') for o in named(v,n)]
def noshoes(v): [setattr(o,'hide_render',True) for n in ('V_Shoe','V_Sole','V_Laces','V_Toe','V_Screw','C_Sock','C_Toe') for o in named(v,n)]
def volt19(burnt=False,shoes=True):
    v=courier(burnt); nobag(v); unstick(v); slim(v); v.kk=1.
    if not shoes: noshoes(v); tuck(v)
    return v
def damp(t,w=9.,z=4.): return 0. if t<0 else math.exp(-z*t)*math.sin(w*t)
def show(v,on): v.h['collection'].hide_render=not on
def plamp(name,loc,e,c='#ffce86',r=.15,typ='POINT',rot=None,shadow=True):
    l=bpy.data.lights.new(name,typ); l.energy=e; l.color=T.lin(c)[:3]; l.use_shadow=shadow
    if typ=='AREA': l.size=r
    else: l.shadow_soft_size=r
    o=link(bpy.data.objects.new(name,l)); o.location=loc
    if rot: o.rotation_euler=rot
    return l
def boots(n,c='#ffc93a',s='#e2574c'): bt,bs=tn('W_Boot',c,c),tn('W_BootS',s,s); return [boot('wb%d_%d'%(n,i),1 if i else -1,bt,bs) for i in (0,1)]
def wear(BO,v,yaw,tilt=0.):
    for i,s in enumerate('RL'): q=rpt(v,'shin.'+s); BO[i].location=(q.x,q.y+.02,max(0,q.z-.10)); BO[i].rotation_euler=(tilt,0,math.radians(yaw+8*(1 if s=='L' else -1))); BO[i].scale=(1.62,1.55,1.40)
def obj(fn,name,loc=(0,0,0),ol=0):
    g=G(); fn(g); o=g.make(name,dmat('DSet'),dink(),ol); o.location=loc; return o
def stick(o,a,b): o.location=a; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(V(b)-V(a)).to_track_quat('Z','Y')
def glowmat(name,c,e):
    m,nt=newmat(name); n=nt.nodes.new('ShaderNodeEmission'); n.inputs[0].default_value=T.lin(c); n.inputs[1].default_value=e; q=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(n.outputs[0],q.inputs[0]); return m,n
class Strike:
    """lightning along a path of points: four shapes shown in turn, plus one flash light"""
    def __init__(s,pts,w=.04,light=None,e=900,seed=31,fork=5):
        s.b=[[bolt3(seed+i*7+j,a,b,w,fork) for j,(a,b) in enumerate(zip(pts,pts[1:]))] for i in range(4)]; s.e=e; s.l=plamp('Flash',light or pts[-1],0,'#8cd9ff',.25)
    def upd(s,u,d=.21):
        for i,B in enumerate(s.b):
            for o in B: o.hide_render=not(0<=u<d and int(u*24)%4==i)
        s.l.energy=s.e*max(0,1-u/(d+.05))*(.55+.45*(int(u*24)%2==0)) if 0<=u<d+.05 else 0.
def finish(vs):
    photo.rest([o for o in bpy.data.objects if o.type=='MESH']); bpy.context.view_layer.update(); c=set()
    for v in vs: c|=set(v.h['collection'].all_objects)
    ink.ink(T,cam,c,[(v.h['collection'],v.h['head']) for v in vs])
def go(SH,N,frame,vs):
    """frame(f) -> camera position, rotation, lens, focus distance, f-stop"""
    finish(vs); f0,f1,st,pct,smp=[int(x) for x in sys.argv[2:7]]; out=sys.argv[7]; R_.resolution_x,R_.resolution_y,R_.resolution_percentage=1920,1080,pct; R_.image_settings.color_mode='RGB'; sc.eevee.taa_render_samples=smp; sc.eevee.use_shadows=True; os.makedirs(O+out+'/'+SH,exist_ok=True); t0=time.time(); n=0
    for f in range(f0,min(f1,N-1)+1,st):
        p=O+out+'/'+SH+'/%04d.png'%f
        if os.path.exists(p) and not os.environ.get('REDO'): continue
        c_,q,l,foc,fs=frame(f); cam.location=c_; cam.rotation_euler=q.to_euler(); cd.lens=l; cd.dof.focus_distance=foc; cd.dof.aperture_fstop=fs; bpy.context.view_layer.update(); R_.filepath=p; bpy.ops.render.render(write_still=True); n+=1
    print('OK',SH,n,'frames',round((time.time()-t0)/max(1,n),1),'s each')
SQ=dict(thL=D(.02,.16,-1),shL=D(-.03,.05,-1),thR=D(.02,-.16,-1),shR=D(-.03,-.05,-1))          # legs, standing square
import json
LIP=json.load(open('/root/w/proj/demo/lip1.json'))
def talk(v,who,T):                       # mouth shapes follow the recorded voice.  who: H hero, R Ren, P Pim; T = seconds in the voice track
    i=int(T*24); x=LIP[i] if 0<=i<len(LIP) else ['',0]; y=max((LIP[j][1] for j in range(max(0,i-1),min(len(LIP),i+1)) if LIP[j][0]==who),default=0)
    H.set_talk(v.h,None if x[0]!=who or y<.018 else ('a' if y>.085 else 'e' if (i//2)%3 else 'o' if 0 else 'a'),min(1.,.35+y*5))
class Bulbs:
    """light bulbs hanging from the ceiling, in groups that can be lit one by one"""
    def __init__(s,pts,zc,groups=6):
        s.e=[]; s.l=[]; g=G(); GR=[G() for _ in range(groups)]; s.n=groups; cen=[[] for _ in range(groups)]
        for i,(x,y,z) in enumerate(pts):
            g.cyl(x,y,z+.13,zc,.004,'#3a2f4a',5); g.cyl(x,y,z+.05,z+.135,.026,'#c9a46a',10,.018); q=i%groups; n=14; pr=[(.022,.055),(.030,.03),(.046,.0),(.052,-.03),(.044,-.062),(.022,-.082),(.004,-.088)]; P_=[(x+r_*math.cos(6.2832*k/n),y+r_*math.sin(6.2832*k/n),z+dz) for r_,dz in pr for k in range(n)]; GR[q].poly(P_,[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k)[::-1] for j in range(len(pr)-1) for k in range(n)],'#ffffff'); cen[q].append(V((x,y,z)))
        g.make('BulbTops',dmat('DSet'),dink(),0)
        for q in range(groups):
            m,nt=newmat('Glass%d'%q); p=nt.nodes.new('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=T.lin('#dfe6f2'); p.inputs['Roughness'].default_value=.08; p.inputs['Metallic'].default_value=.35; p.inputs['Emission Color'].default_value=T.lin('#ffd27a'); p.inputs['Emission Strength'].default_value=0; o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(p.outputs[0],o.inputs[0]); me=bpy.data.meshes.new('Glass'); me.from_pydata(GR[q].v,[],GR[q].f); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); ob_=link(bpy.data.objects.new('Glass',me)); ob_.visible_shadow=False; s.e.append(p.inputs['Emission Strength']); c=sum(cen[q],V())/max(1,len(cen[q])); s.l.append(plamp('BL%d'%q,(c.x,c.y,c.z-.15),0,'#ffd28a',.5,shadow=False))
    def lit(s,k,e=5.,w=14):              # k: list of brightness per group
        for i in range(s.n): v=k[i] if i<len(k) else 0; s.e[i].default_value=e*v; s.l[i].energy=w*v
class Wire:
    """a cable whose points can be moved every frame"""
    def __init__(s,name,n,r,mat,m=6): s.n,s.m,s.r=n,m,r; s.me=bpy.data.meshes.new(name); s.me.from_pydata([(0,0,0)]*(n*m),[],[(i*m+k,i*m+(k+1)%m,(i+1)*m+(k+1)%m,(i+1)*m+k) for i in range(n-1) for k in range(m)]); s.me.polygons.foreach_set('use_smooth',[True]*len(s.me.polygons)); s.me.materials.append(mat); s.o=link(bpy.data.objects.new(name,s.me))
    def set(s,a,b,sag=.2,side=V((0,0,0))):
        a,b=V(a),V(b); L_=[a.lerp(b,i/(s.n-1))+V((0,0,-sag))*4*(i/(s.n-1))*(1-i/(s.n-1))+side*math.sin(3.1416*i/(s.n-1)) for i in range(s.n)]; c=[]
        for i,p in enumerate(L_):
            d=(L_[min(i+1,s.n-1)]-L_[max(i-1,0)]).normalized(); u=d.cross(V((0,1,0) if abs(d.y)<.9 else (1,0,0))).normalized(); w=d.cross(u)
            for k in range(s.m): q=p+(u*math.cos(6.2832*k/s.m)+w*math.sin(6.2832*k/s.m))*s.r; c+=[q.x,q.y,q.z]
        s.me.vertices.foreach_set('co',c); s.me.update()
def onbone(v,bone,p):                    # a point given in the rest pose, carried by a bone
    x=v.M[bone]@(v.rig.data.bones[bone].matrix_local.inverted()@V(p)); return v.loc+v.q@(x*getattr(v,'kk',1.))
def text(name,s,size,mat,loc=(0,0,0),rot=(math.pi/2,0,0),font=None,align='CENTER'):
    c=bpy.data.curves.new(name,'FONT'); c.body=s; c.size=size; c.align_x=align; c.align_y='CENTER'; c.extrude=.0008; o=bpy.data.objects.new(name,c)
    if font: c.font=font
    c.materials.append(mat); link(o); o.location=loc; o.rotation_euler=rot; o.visible_shadow=False; return o
def wearsit(BO,v,yaw):                   # boots that follow the shin, for sitting
    for i,s in enumerate('RL'):
        a=rpt(v,'shin.'+s); u=(rpt(v,'shin.'+s,0.)-a).normalized(); BO[i].rotation_mode='QUATERNION'; BO[i].rotation_quaternion=V((0,0,1)).rotation_difference(u)@Quaternion((0,0,1),math.radians(yaw+8*(1 if s=='L' else -1))); BO[i].location=a-u*.10+V((0,.02,0)); BO[i].scale=(1.62,1.55,1.40)
from face import *
