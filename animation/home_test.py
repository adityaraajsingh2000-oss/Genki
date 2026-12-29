import sys; sys.path.insert(0,'/root/w/proj/demo'); from home import *
what,out,pct,smp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
T.reset_scene(); sc=bpy.context.scene; R_=sc.render; KEY=V((-.55,-.70,.46)).normalized(); lights(sc,KEY); L.render_settings(sc,'preview'); depth.light(sc,T,sun=5.2,sky=.42,angle=.8,scol='#ffd9a0',wcol='#8f9fd8',hcol='#c9b4cc',gcol='#8a6a70'); R_.use_compositing=False; sc.eevee.use_overscan=False; sc['key_dir']=tuple(KEY)
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.clip_start=.05
g=G(); hallway(g); g.make('Hall',dmat('DSet'),dink(),0); bu,be,bl=bulb(); bu.location=(.35,.25,2.25); be.inputs[1].default_value=5.; bl.energy=9; hall_extra(); window_gobo(KEY,(.25,1.0,1.35)); q_=bpy.data.lights.new('Lamp','POINT'); q_.energy=7; q_.color=T.lin('#ffbe70')[:3]; q_.shadow_soft_size=.1; qo=link(bpy.data.objects.new('Lamp',q_)); qo.location=(.80,1.12,1.12)
sis=sister(6)
if what=='hug':
    he=courier(); [setattr(o,'hide_render',True) for n in ('C_Bag','C_Flap','C_Buckle','C_Strap') for o in named(he,n)]; slim(he)
    he.express('neutral',blink=0.); w=P(head=(30,0,0),neck=(12,0,0),spine=(9,0,0),chest=(6,0,0),thL=D(.05,.10,-1),shL=D(-.03,.03,-1),thR=D(-.02,-.10,-1),shR=D(-.06,-.03,-1),uaR=D(.30,-.30,-1),faR=D(.62,.50,-.62),uaL=D(.30,.30,-1),faL=D(.62,-.50,-.62),fiL=.22,fiR=.22); he.set(w,(.30,0,0),-90)
    sis.express('neutral',blink=1.,grin=1.); s=P(head=(-16,0,34),neck=(-4,0,0),spine=(7,0,0),uaL=D(.85,.62,.06),faL=D(.95,-.34,.05),uaR=D(.85,-.62,.06),faR=D(.95,.34,.05),thL=D(-.10,.08,-1),shL=D(-.16,.02,-1),thR=D(-.10,-.08,-1),shR=D(-.16,-.02,-1),fiL=.2,fiR=.2); rset(sis,s,(.075,-.02,0),90)
    cam.location=(-.95,-2.55,1.22); tg=V((.18,.05,1.06)); cd.lens=40; cast_=[he,sis]
else:
    sis.express('neutral',grin=1.); rset(sis,P(uaL=D(.05,.55,-1),uaR=D(.05,-.55,-1)),(-.35,0,0),0); s2=sister(17); s2.express('neutral'); rset(s2,P(),(.45,0,0),0); cam.location=(.05,-3.3,1.0); tg=V((.05,0,.90)); cd.lens=31; cast_=[sis,s2]
cam.rotation_euler=(tg-V(cam.location)).to_track_quat('-Z','Y').to_euler(); cd.dof.use_dof=True; cd.dof.focus_distance=3.05; cd.dof.aperture_fstop=1.3
photo.rest([o for o in bpy.data.objects if o.type=='MESH']); bpy.context.view_layer.update(); c=set()
for v in cast_: c|=set(v.h['collection'].all_objects)
ink.ink(T,cam,c,[(v.h['collection'],v.h['head']) for v in cast_])
sc.eevee.taa_render_samples=smp; R_.resolution_x,R_.resolution_y,R_.resolution_percentage=1920,1080,pct; R_.image_settings.color_mode='RGB'; R_.filepath=out; bpy.ops.render.render(write_still=True); print('OK',what)
