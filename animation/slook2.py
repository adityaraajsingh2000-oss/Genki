import sys,time; sys.path.insert(0,'/root/w/proj/demo'); from station import *
T.reset_scene(); sc=bpy.context.scene; R_=sc.render; t=time.time(); n=sys.argv[1]; day_sky(); build_station(crater=n in 'cd'); door(); set_clock(clock_hands(),4,44); cups(); print('built',round(time.time()-t,1),flush=True)
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_start=.05; cd.clip_end=12000
lights(sc,SDIR); L.render_settings(sc,'preview'); R_.use_compositing=False; sc.eevee.taa_render_samples=6; sc.eevee.use_shadows=True; T.screen_space_outlines(cam,.55)
C_=dict(a=((36,-15,-3),(0,-14,-3.5),18),b=((2.9,-.2,1.5),(0,3,1.75),30),c=((-1.6,-4.4,.35),(0,3,1.35),26),d=((3.2,-16,6),(-.3,2,1.2),24))[n]
p,t_,l=C_; cam.location=p; cam.rotation_euler=(V(t_)-V(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l; R_.resolution_x,R_.resolution_y=1440,810; R_.resolution_percentage=70; R_.filepath='/root/w/proj/t/s_%s.png'%n; t=time.time(); bpy.ops.render.render(write_still=True); print('render',n,round(time.time()-t,1))
