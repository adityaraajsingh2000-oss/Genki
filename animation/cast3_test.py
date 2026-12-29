import sys; sys.path.insert(0,'/root/w/proj/demo'); from cast3 import *; import cast3
who=sys.argv[1].split(','); out=sys.argv[2]; T.reset_scene(); sc=bpy.context.scene; R_=sc.render; KEY=V((-.45,-.75,.55)).normalized(); lights(sc,KEY); L.render_settings(sc,'preview'); depth.light(sc,T,sun=3.,sky=.75,scol='#fff0d6',wcol='#c9d2f0',hcol='#efe4e6',gcol='#a88a80'); R_.use_compositing=False; sc.eevee.use_overscan=False; sc['key_dir']=tuple(KEY)
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_start=.05; g=G(); g.box(-6,6,-3,4,-.1,0,'#8a7f96'); g.box(-6,6,1.6,1.8,0,4,'#b9c4dc'); g.make('Bg',dmat('DSet'),dink(),0); vs=[]
for i,n in enumerate(who): v=getattr(cast3,n)(); v.express('neutral'); pset(v,P(uaL=D(.05,.42,-1),uaR=D(.05,-.42,-1)),((i-(len(who)-1)/2)*1.05,0,0),0); vs.append(v)
cam.location=(0,-4.6,1.25); cam.rotation_euler=(V((0,0,.98))-V(cam.location)).to_track_quat('-Z','Y').to_euler(); cd.lens=34 if len(who)>1 else 60
photo.rest([o for o in bpy.data.objects if o.type=='MESH']); bpy.context.view_layer.update(); c=set()
for v in vs: c|=set(v.h['collection'].all_objects)
ink.ink(T,cam,c,[(v.h['collection'],v.h['head']) for v in vs]); sc.eevee.taa_render_samples=6; R_.resolution_x,R_.resolution_y,R_.resolution_percentage=1000,1080,80; R_.image_settings.color_mode='RGB'; R_.filepath=out; bpy.ops.render.render(write_still=True); print('OK',who)
