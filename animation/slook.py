import sys,time; sys.path.insert(0,'/root/w/proj/demo'); from street import *
T.reset_scene(); sc=bpy.context.scene; t=time.time(); sky_night(); build_street(); he=Volt(); met=Meteor(); print('built',round(time.time()-t,1))
lights(sc); L.render_settings(sc,'preview'); r_=sc.render; r_.use_compositing=False; r_.resolution_percentage=50; sc.eevee.taa_render_samples=7; sc.eevee.use_overscan=False; sc.eevee.use_shadows=True
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_end=6000; cd.clip_start=.05
met.set(V((0,0,0))+MDIR*900,MDIR+V((.25,.1,.25)),.3,scale=9.)
r=random.Random(3)
N_,F_=sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 50; r_.resolution_percentage=F_
for i in range(18):
    y=r.uniform(2.5,30); x=r.choice([-1,1])*r.uniform(1.3,4.6); p=PP.build_person('fan',location=(x,y,0),rotation_z=r.uniform(-.2,.2),seed=i,sex='mf'[i%2],coat=['jacket','hoodie'][i%2],expression='surprised'); A={}; PP._gait(p,.0 if i%2 else .5,1.25,1.7) if False else PP.pose(p,['walk_a','walk_b'][i%2]); p['root'].rotation_euler.x=-.0
cd.dof.use_dof=True; bw=bowl()
def shot(n,p,tg,lens,foc,fs,key):
    cam.location=p; cam.rotation_euler=(V(tg)-V(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=lens; cd.dof.focus_distance=foc; cd.dof.aperture_fstop=fs; sc['key_dir']=tuple(V(key).normalized()); r_.filepath='/root/w/proj/t/%s.png'%n
    for k in range(1): q=time.time(); bpy.ops.render.render(write_still=True); print(n,k,round(time.time()-q,1),flush=True)
T.screen_space_outlines(cam,.55)
walk=P(thL=D(.42,.06,-1),shL=D(.10,.03,-1),thR=D(-.22,-.06,-1),shR=D(-.62,-.03,-1),ftR=28,ftL=-10,uaL=D(.10,.30,-1),faL=D(1,-.30,.30),uaR=D(.25,-.42,-1),faR=D(1,.50,.55),fiR=.85,fiL=.55,head=(6,0,-5),chest=(2,0,4))
he.express('one_eye_half' if 0 else 'neutral',grin=0); he.set(walk,(-.3,0,0),0)
bw.location=he.pt('hand.L',1.1)+V((-.055,-.045,.07)); bw.rotation_euler=(.05,0,.4)
if N_=='s1': shot('s1',(1.0,-5.4,.55),(.15,4,2.75),25,5.5,2.4,(-.75,-.25,.55))
else: shot('s2',(.75,-2.3,1.72),(-.28,0,1.58),50,2.45,1.6,(-.80,-.35,.45))
