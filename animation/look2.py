import sys,time; sys.path.insert(0,'/root/w/proj/demo'); from cast import *
T.reset_scene(); sc=bpy.context.scene; R_=sc.render
m,nt=newmat('bg'); rg=nt.nodes.new('ShaderNodeRGB'); rg.outputs[0].default_value=T.lin('#8fc4f0'); emit(nt,rg.outputs[0]); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=300); me=bpy.data.meshes.new('d'); bm.to_mesh(me); me.materials.append(m); link(bpy.data.objects.new('d',me))
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_start=.05
a=courier(); b=courier(True); r=ren(); g=Goat(); p=parcel(); q=parcel(True,True); bt=tn('BtY','#ffc93a','#c07a2c'); bs=tn('BtS','#e08a2e','#8f4a30'); B1,B2=boot('b1',1,bt,bs),boot('b2',-1,bt,bs)
S_=P(thL=D(.05,.10,-1),shL=D(-.03,.05,-1),thR=D(-.02,-.10,-1),shR=D(-.06,-.05,-1),uaR=D(.05,-.26,-1),faR=D(.18,-.05,-1),fiR=.4,uaL=D(.05,.26,-1),faL=D(.18,.05,-1))
a.express(); a.set(S_,(-1.5,0,0),0); b.express('surprised'); b.set(S_,(-.5,0,0),0); r.express(); rset(r,S_,(.45,0,0),0); g.set((1.6,.1,0),-35,yaw=-20,k=.95); p.location=(-.95,-.5,.1); q.location=(.0,-.75,.1); B1.location=(.10,-.69,.01); B2.location=(.10,-.81,.01); B1.rotation_euler=B2.rotation_euler=(0,0,-math.pi/2)
lights(sc,V((-.5,-.6,.62)).normalized()); L.render_settings(sc,'preview'); R_.use_compositing=False; sc.eevee.taa_render_samples=8; sc.eevee.use_shadows=False; T.screen_space_outlines(cam,.55); sc['key_dir']=tuple(V((-.5,-.6,.62)).normalized())
def shot(n,p_,t_,l,w=1500,h=900): cam.location=p_; cam.rotation_euler=(V(t_)-V(p_)).to_track_quat('-Z','Y').to_euler(); cd.lens=l; R_.resolution_x,R_.resolution_y=w,h; R_.resolution_percentage=100; R_.filepath='/root/w/proj/t/%s.png'%n; bpy.ops.render.render(write_still=True)
shot('k2',(-.3,-3.4,1.4),(-.45,0,1.25),50); shot('k3',(.3,-1.9,1.6),(0,-.7,.08),40)
