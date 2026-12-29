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
