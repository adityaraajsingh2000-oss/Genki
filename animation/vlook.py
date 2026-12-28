import sys,time; sys.path[:0]=['/root/w/proj/demo','/root/w/proj/lib']
import bpy,math,toonlib as T,lighting as L,hero as H; from mathutils import Vector as V
T.reset_scene(); sc=bpy.context.scene; import volt; t=time.time(); h=volt.build(); volt.seal(h); print('built',round(time.time()-t,1))
g=T.prim('cube','Floor',T.toon('Floor','#b9b2dd'),(0,0,-.05),(6,6,.05)); L.setup_lighting(sc); L.render_settings(sc,'preview'); sc.render.use_compositing=False; sc.render.resolution_x,sc.render.resolution_y=640,900; sc.render.resolution_percentage=100; sc.eevee.taa_render_samples=7; sc.eevee.use_overscan=False
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam
def shot(n,p,tg,lens):
    cam.location=p; cam.rotation_euler=(V(tg)-V(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=lens; q=cam.rotation_euler.to_quaternion(); sc['key_dir']=tuple((q@V((-.62,.42,.66))).normalized()); sc.render.filepath='/root/w/proj/t/v_%s.png'%n; bpy.ops.render.render(write_still=True)
T.screen_space_outlines(cam,.6)
F=[('a',(0,-2.05,1.80),(0,0,1.76),58),('b',(1.35,-1.55,1.85),(0,0,1.76),58),('c',(-1.2,1.75,1.9),(0,0,1.76),58)]
for n,p,q,l in F: shot(n,p,q,l)
volt.power(h,True); H.set_expression(h,'angry'); shot('d',(.6,-2.4,1.62),(0,0,1.86),52)
from PIL import Image; I=[Image.open('/root/w/proj/t/v_%s.png'%k).convert('RGB').resize((480,675)) for k in 'abcd']; S=Image.new('RGB',(1920,675)); [S.paste(i,(480*k,0)) for k,i in enumerate(I)]; S.save('/root/w/proj/t/volt.jpg'); print('ok')
