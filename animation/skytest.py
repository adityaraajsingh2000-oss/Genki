import sys; sys.path.insert(0,'/root/w/proj/demo'); from station import *
T.reset_scene(); sc=bpy.context.scene; day_sky(); L.render_settings(sc,'preview'); cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_end=15000; cd.lens=26; R=sc.render; R.use_compositing=False; R.resolution_x,R.resolution_y=960,540; R.resolution_percentage=100; sc.eevee.taa_render_samples=2
for i,yaw in enumerate((-47,0,60,130)):
    q=V((math.sin(math.radians(yaw)),math.cos(math.radians(yaw)),.22)).to_track_quat('-Z','Y'); cam.rotation_euler=q.to_euler(); R.filepath='/tmp/sky%d.png'%i; bpy.ops.render.render(write_still=True)
