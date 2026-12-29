# Volt's little sister and the hallway at home (chapters 2, 4 and 9)
from station import *
import ink
def sis_hair(age):
    def f(col,M):
        A=bmesh.new(); r=random.Random(7); lay=vhair.lay
        vhair.cap(A,1.075,lambda a:.58 if a<.6 else (.58-.72*ss(.6,1.25,a) if a<1.3 else -.14-.50*ss(1.4,2.1,a)))
        for i in range(7): az=-.62+1.24*i/6; lay(A,az*.7,1.15,az*1.05,.40+.03*(i%2),.066,.026,rise=.10,flick=.03,curl=.05*(1 if az>0 else -1))      # straight-cut fringe
        for sx in (1,-1): lay(A,sx*1.0,1.0,sx*1.10,-.16,.060,.026,rise=.07,flick=.03,curl=-sx*.06); lay(A,sx*1.35,.9,sx*1.45,-.20,.068,.028,rise=.05,flick=.02)
        L_=[]
        if age<10:
            for i in range(9): az=1.7+(2*math.pi-3.4)*i/8; lay(A,az,1.0,az+(math.pi-az)*.1,-.36,.082,.028,rise=.05,flick=.0)
            for sx in (1,-1):                                                      # two bunches that bounce
                for k,(dx,dy,dz,w) in enumerate(((.20,.05,-.24,.075),(.26,.0,-.16,.070),(.13,.10,-.27,.066))): p=V((sx*.285,.05,.09)); vhair.ribbon(A,[p,p+V((sx*dx*.55,dy*.4,.055)),p+V((sx*dx,dy,dz*.45)),p+V((sx*dx*.95,dy,dz))],w,w*.62)
        else:
            for i in range(11): az=1.35+(2*math.pi-2.7)*i/10; p=vhair.S(az,.35,1.05); q=vhair.S(az,-.35,1.10); vhair.ribbon(A,[p,q,q+V((q.x*.06,.02,-.16)),q+V((q.x*.02,.035,-.30-.03*(i%3)))],.080,.034)
        L_.append(vhair.mass(A,'S_Hair',M['hair'],col,.0115,.0062,4))
        tie=tn('S_Tie','#ffc93a','#c07a2c')
        if age<10:
            for sx in (1,-1):
                b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=16,v_segments=10,radius=.045,matrix=Matrix.Translation((sx*.300,.05,.105))); q=H._mesh_obj('S_Tie',b,col); T.finish(q,'S_Tie',tie,(0,0,0),(0,0,0),.007,True,0,None); L_.append(q)
        else:
            b=bmesh.new(); H.tube(b,[vhair.S(sx*1.42,e_,1.27) for sx,e_ in [(1,.05+k*.19) for k in range(8)]+[(-1,.05+k*.19) for k in range(7,-1,-1)]],.021,10); q=H._mesh_obj('S_Tie',b,col); T.finish(q,'S_Tie',tie,(0,0,0),(0,0,0),.006,True,0,None); L_.append(q)
        return L_
    return f
def sister(age=6):
    kid=age<10; J=('#ffc93a','#d0823a') if kid else ('#8fd0c0','#4a8a9a')
    def fix(m):
        m['skin']=tn('S_Skin',depth.SKIN,'#b98aa6'); m['skin_line']=T.flat('S_SkinLine','#b07a72'); m['hair']=tn('S_HairM','#2c3a86','#1a2158'); m['streak']=m['hair']
        m['jacket']=tn('S_Jacket',*J); m['band']=tn('S_Band','#ef6a3a' if kid else '#4a8a9a','#8f2f4a' if kid else '#2a5a78'); m['jink']=T.flat('S_JInk','#8a4a26' if kid else '#1f4a5c'); m['tee']=m['jacket']; m['lining']=m['jacket']; m['pants']=tn('S_Tights','#f3efff' if kid else '#3d4a80','#a39bd0' if kid else '#24305e'); m['wrap']=m['skin']
        m['shoe']=tn('S_Shoe','#e2574c','#8a2c50'); m['shoe2']=m['shoe']; m['sole']=tn('S_Sole','#fff0d8','#b79ac0')
    v=patched(fix,sis_hair(age),lambda z:-1.); C=v.h['clothes']; hide(v,'stripe','stripe_e','bolt','bbolt','wrap','wrap_e','hood','strings','jf','pf'); kill(named(v,'V_Palm')+named(v,'V_Screw'))
    for k in ('jacket','band'):                          # everything the skirt hides goes: the old jacket hem is tied to the wrists and tears
        o=C[k]; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[q for q in b.verts if abs(q.co.x)<.262-.10*max(0,q.co.z-1.) and q.co.z<(1.075 if k=='jacket' else 1.14)],context='VERTS'); b.to_mesh(o.data); b.free()
    slim(v,tor=.80 if kid else .72,arm=.62 if kid else .52,leg=.80 if kid else .70,sh=.060)
    b=bmesh.new(); z1=.62 if kid else .50; H.loft(b,[(0,0,1.13),(0,.005,.85),(0,.01,z1)],[(0,.150,.118),(.22,.205,.175),(1.10-z1,.265,.240)],n=30,segs=96)     # skirt
    for q in b.verts: a=math.atan2(q.co.y,q.co.x); k=ss(1.05,z1,q.co.z); q.co.x*=1+.045*k*math.sin(a*13); q.co.y*=1+.045*k*math.sin(a*13)
    rigid(v,'S_Skirt',b,tn('S_SkirtM','#e2574c' if kid else '#3d4a80','#8a2c50' if kid else '#24305e'),'hips',.006)
    hd=v.h['head']; hd.scale=tuple(x*(1.34 if kid else 1.10) for x in volt.HS); hd.location.z+=.035 if kid else -.01
    v.kk=.665 if kid else .93; return v
HALL_SHOES=[]
def hallway(g,num=0):
    """the front hall: +X runs along the corridor, camera looks toward +Y; front door on the right"""
    WP,WT,FL='#e9dcc6','#f7efe0','#8a5a4a'
    g.box(-4.2,3.0,-3.4,1.5,-.10,0,FL)
    for i in range(12): g.box(-4.2,3.0,-3.4+i*.41,-3.392+i*.41,.0,.0012,'#4a2f30')                     # board joints
    g.box(-4.2,3.0,1.5,1.62,1.02,2.7,'#f0c98a'); g.box(-4.2,3.0,1.46,1.62,0,1.0,WT); g.box(-4.2,3.0,1.42,1.62,.98,1.05,WT); g.box(-4.2,3.0,1.43,1.62,0,.13,WT); g.box(-4.2,3.0,1.44,1.62,2.62,2.70,WT)
    for i in range(14): x=-4.0+i*.52; g.box(x,x+.42,1.447,1.462,.22,.90,WP)
    for i in range(26):                                                            # small wallpaper sprigs
        for k in range(4): x=-4.1+i*.28+(k%2)*.14; z=1.25+k*.36; g.box(x,x+.035,1.494,1.501,z,z+.09,'#e0ac68'); g.box(x-.028,x+.063,1.494,1.501,z+.03,z+.055,'#e0ac68')
    g.box(3.0,3.14,-3.4,-.62,0,2.7,'#f0c98a'); g.box(3.0,3.14,.62,1.5,0,2.7,'#f0c98a'); g.box(3.0,3.14,-.62,.62,2.12,2.7,'#f0c98a')
    for a,b in ((-.70,-.56),(.56,.70)): g.box(2.95,3.16,a,b,0,2.16,WT)
    g.box(2.95,3.16,-.70,.70,2.08,2.22,WT)
    g.box(3.03,3.10,-.56,.56,.02,2.08,'#3f7fb8'); [g.box(3.005,3.04,y,y+.44,z,z+h,'#5a94c8') for y in (-.49,.05) for z,h in ((.18,.62),(.92,.40))]; g.box(3.0,3.04,-.40,.40,1.48,1.90,'#fff0c0',.9); [g.box(2.99,3.045,-.42,.42,1.47+q*.215,1.49+q*.215,WT) for q in range(3)]; g.box(2.99,3.045,-.012,.012,1.48,1.90,WT); g.cyl(2.955,-.46,.98,1.06,.035,'#ffd27a')
    g.box(1.55,2.75,-.55,.55,0,.018,'#c8574f'); g.box(1.62,2.68,-.48,.48,.018,.022,'#e08a5a')              # doormat
    g.box(-1.7,-.1,1.36,1.47,1.66,1.78,'#8a5a4a')                                          # coat rail
    for i,c in enumerate(('#ef6a3a','#4a6aa8','#ffc93a','#5a9478')):
        x=-1.52+i*.40; w=(.15,.17,.11,.16)[i]; h=(.80,.98,.50,.88)[i]; n=48; g.box(x-.012,x+.012,1.24,1.38,1.69,1.72,'#ffd27a'); g.cyl(x,1.25,1.69,1.72,.022,'#ffd27a',10)
        rows=[(0,.10),(.03,.42),(.08,.72),(.16,.86),(.35,.90),(.65,1.02),(1.,1.16)]; P_=[(x+w*k*math.cos(a)*(1+.14*t*math.sin(7*a+i*2)),1.33+(.10*k)*math.sin(a)*(1+.40*t*math.sin(7*a+i*2)),1.70-h*t-.010*t*math.sin(7*a)) for t,k in rows for a in [6.2832*q/n for q in range(n)]]
        g.poly(P_,[(r*n+k,r*n+(k+1)%n,(r+1)*n+(k+1)%n,(r+1)*n+k) for r in range(len(rows)-1) for k in range(n)]+[tuple(range(n))],c); dk=tuple(q*.62 for q in T.lin(c)[:3])
        for s in (-1,1):                                               # sleeves hanging at the sides, collar, buttons
            m=16; S_=[(x+s*(w*.78+.05*t)+.046*math.cos(a)*(1-.15*t),1.27+.040*math.sin(a),1.70-h*.12-h*.62*t) for t in (0,.15,.5,.8,1.) for a in [6.2832*q/m for q in range(m)]]; g.poly(S_,[(r*m+k,r*m+(k+1)%m,(r+1)*m+(k+1)%m,(r+1)*m+k) for r in range(4) for k in range(m)]+[tuple(range(m)),tuple(range(4*m,5*m))],c); g.cyl(x+s*(w*.78+.05),1.27,1.70-h*.76,1.70-h*.72,.044,dk,14)
            g.poly([(x,1.222,1.60),(x+s*.075,1.228,1.645),(x+s*.055,1.224,1.53)],[(0,1,2),(2,1,0)],dk)
        for k in range(4): g.cyl(x+.012,1.215-.012*k*h,1.70-h*(.30+.17*k),1.70-h*(.30+.17*k)+.022,.011,'#fff0d8',8)
    g.box(-1.75,-.25,1.12,1.44,.0,.42,'#8a5a4a'); g.box(-1.68,-1.03,1.10,1.13,.06,.36,'#5a3a34'); g.box(-.97,-.32,1.10,1.13,.06,.36,'#5a3a34')                    # shoe bench
    HALL_SHOES[:]=[(-1.46,1.02,'#e2574c',.75),(-1.24,1.05,'#e2574c',.75),(-.78,1.03,'#6a4a40',1.),(-.50,1.06,'#6a4a40',1.)]
    for x,z,w,h,c in ((.18,1.62,.24,.30,'#a8cfe8'),(1.14,1.78,.28,.34,'#f3b0a0'),(1.14,1.40,.28,.26,'#b8dca8'),(1.58,1.60,.38,.48,'#ffe0a0')):     # family photos
        g.box(x,x+w,1.455,1.502,z-h/2,z+h/2,'#8a5a4a'); g.box(x+.035,x+w-.035,1.445,1.46,z-h/2+.035,z+h/2-.035,'#fff8ea'); g.box(x+.06,x+w-.06,1.440,1.45,z-h/2+.06,z+h/2-.06,c)
        for j,(px,pc,ph) in enumerate(((.36,'#5a4a6c',.52),(.62,'#e2574c',.46),(.50,'#ffc93a',.28))): 
            a0=x+w*px; z0=z-h/2+.06; g.box(a0-.032*w/.3,a0+.032*w/.3,1.436,1.444,z0,z0+h*ph*.62,pc); g.box(a0-.022*w/.3,a0+.022*w/.3,1.434,1.444,z0+h*ph*.62,z0+h*ph*.62+.05*w/.3,'#f3c9a0')
    for i in range(7): g.box(-4.2+0*i,-2.55-.24*i,.42,1.46,.0+.19*i,.19*(i+1),WT); g.box(-4.2,-2.53-.24*i,.40,1.46,.19*(i+1)-.03,.19*(i+1),'#8a5a4a')             # stairs going up to the left
    for i in range(7): x=-2.66-.24*i; g.cyl(x,.46,.19*(i+1),.19*(i+1)+.82,.018,WT,8)
    P_=[(-2.50+dx,y,1.0+dz) for dx,dz in ((0,.0),(0,.07),(-1.75,.07+1.386),(-1.75,1.386)) for y in (.42,.50)]; g.poly(P_,[(0,1,3,2),(2,3,5,4),(4,5,7,6),(6,7,1,0),(0,2,4,6),(1,3,5,7)],'#8a5a4a'); g.box(-2.60,-2.46,.39,.53,0,1.12,'#8a5a4a')
    r=random.Random(4); n=20                                       # umbrella pot: glazed, with two umbrellas
    prof=[(0,.10),(.05,.125),(.25,.155),(.42,.150),(.50,.125),(.56,.140)]; P_=[(2.35+k*math.cos(a),1.22+k*math.sin(a),z) for z,k in prof for a in [6.2832*q/28 for q in range(28)]]; g.poly(P_,[(q*28+k,q*28+(k+1)%28,(q+1)*28+(k+1)%28,(q+1)*28+k) for q in range(5) for k in range(28)],'#4f8f86'); g.cyl(2.35,1.22,.30,.315,.152,'#ffe0a0',28)
    for dx,c in ((-.05,'#c8574f'),(.06,'#4a6aa8')):
        A=V((2.35+dx,1.22,.1)); B=V((2.35+dx*3.4,1.30,.98)); 
        P_=[(A.lerp(B,k/6).x+(.022+.022*math.sin(3.14*k/6))*(1+.25*math.sin(3*a))*math.cos(a),A.lerp(B,k/6).y+(.022+.022*math.sin(3.14*k/6))*math.sin(a),A.lerp(B,k/6).z) for k in range(7) for a in [6.2832*q/14 for q in range(14)]]; g.poly(P_,[(q*14+k,q*14+(k+1)%14,(q+1)*14+(k+1)%14,(q+1)*14+k) for q in range(6) for k in range(14)],c)
        g.cyl(B.x,B.y,B.z,B.z+.10,.012,'#7a4a3c',8)
    g.box(.62,1.50,1.14,1.46,.74,.78,'#8a5a4a'); [g.box(x,x+.045,y,y+.045,0,.74,'#8a5a4a') for x in (.65,1.43) for y in (1.17,1.40)]; g.box(.66,1.46,1.17,1.19,.62,.74,'#7a4a3c'); g.cyl(1.06,1.165,.67,.695,.016,'#ffd27a',8)      # side table
    g.cyl(.80,1.30,.78,.80,.07,'#7a4a3c',14); g.cyl(.80,1.30,.80,1.02,.020,'#ffd27a',10); g.cyl(.80,1.30,1.00,1.20,.125,'#ffdca0',20,.075,.85)       # little lamp
    g.cyl(1.30,1.30,.78,.92,.055,'#c8574f',14,.075)
    for i in range(46): a=r.uniform(0,6.28); l=r.uniform(.08,.24); x,y=1.30+.03*math.cos(a),1.30+.03*math.sin(a); tx,ty,tz=x+l*.7*math.cos(a),y+l*.45*math.sin(a),.92+l*r.uniform(.5,1.); sx_,sy_=-.018*math.sin(a),.018*math.cos(a); m_=((x+tx)/2,(y+ty)/2,(.92+tz)/2+.03); g.poly([(x,y,.90),(m_[0]+sx_,m_[1]+sy_,m_[2]),(tx,ty,tz),(m_[0]-sx_,m_[1]-sy_,m_[2])],[(0,1,2,3),(3,2,1,0)],r.choice(['#4f8a45','#6aa552','#3f7440']))
    for i,c in enumerate(('#c8574f','#e8d0a0','#4a6aa8')): g.box(.96+.012*i,1.18-.010*i,1.20,1.36,.78+.028*i,.805+.028*i,c)
    g.box(-2.3,1.45,-.62,.62,0,.010,'#7a3f4c'); g.box(-2.22,1.37,-.54,.54,.010,.014,'#c8605a'); g.box(-2.14,1.29,-.46,.46,.014,.017,'#8a4050')                      # runner
    for i in range(12): 
        x=-1.95+i*.28; g.poly([(x-.09,0,.0185),(x,-.16,.0185),(x+.09,0,.0185),(x,.16,.0185)],[(0,1,2,3)],'#f0c98a')
    g.box(-4.2,3.0,1.36,1.50,2.40,2.56,'#7a4a3c'); [g.box(x,x+.14,-1.0,1.46,2.56,2.70,'#6a4038') for x in (-2.6,-1.0,.6,2.2)]
def hall_extra():
    for i,(x,y,c,k) in enumerate(HALL_SHOES): b=boot('HS%d'%i,1 if i%2 else -1,tn('P_Bt%d'%i,c,'#5a2a40'),tn('P_So%d'%i,'#fff0d8','#b79ac0')); b.location=(x,y,0); b.scale=(k*.95,)*3
def window_gobo(d,at,w=.95,h=1.25,off=3.2):
    """a wall with one tall window between the sun and the room, so that the light lands as a window-shaped patch"""
    q=V(d).to_track_quat('Z','Y'); g=G(); R=9.
    g.poly([(x,y,0) for x,y in ((-R,-R),(-w,-R),(-w,R),(-R,R),(w,-R),(R,-R),(R,R),(w,R),(-w,-R),(w,-R),(w,-h),(-w,-h),(-w,h),(w,h),(w,R),(-w,R))],[(0,1,2,3),(4,5,6,7),(8,9,10,11),(12,13,14,15)],'#000000')
    for a in (-w/3,w/3): g.poly([(a-.05,-h,0),(a+.05,-h,0),(a+.05,h,0),(a-.05,h,0)],[(0,1,2,3)],'#000000')
    for b in (-h*.33,h*.33): g.poly([(-w,b-.05,0),(w,b-.05,0),(w,b+.05,0),(-w,b+.05,0)],[(0,1,2,3)],'#000000')
    o=g.make('Gobo',dmat('DSetG'),dink(),0); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q; o.location=V(at)+V(d).normalized()*off; o.visible_camera=False; return o
def photo_print(path='/root/w/proj/demo/ch2/family.png',x=.75,z=1.62,w=.46,h=.345):
    m,nt=newmat('PhotoPrint'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); p=nt.nodes.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value=.35; nt.links.new(t.outputs[0],p.inputs['Base Color']); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(p.outputs[0],o.inputs[0])
    me=bpy.data.meshes.new('PhotoPrint'); me.from_pydata([(x-w/2,1.434,z-h/2),(x+w/2,1.434,z-h/2),(x+w/2,1.434,z+h/2),(x-w/2,1.434,z+h/2)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(m); link(bpy.data.objects.new('PhotoPrint',me)); g=G(); g.box(x-w/2-.055,x+w/2+.055,1.455,1.502,z-h/2-.055,z+h/2+.055,'#8a5a4a'); g.box(x-w/2-.028,x+w/2+.028,1.440,1.46,z-h/2-.028,z+h/2+.028,'#fff8ea'); g.make('PhotoFrame',dmat('DSet'),dink(),0)
def bulb():
    """bare pendant bulb; returns (object, emission node, point light)"""
    g=G(); g.cyl(0,0,.13,1.2,.008,'#3a2f4a',6); g.cyl(0,0,.05,.14,.036,'#ffd27a',14,.024); o=g.make('BulbTop',dmat('DSetB'),dink(),0); m,nt=newmat('BulbG'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=T.lin('#ffdf9a'); q=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],q.inputs[0])
    b=bmesh.new(); H.loft(b,[(0,0,.06),(0,0,.02),(0,0,-.05),(0,0,-.10)],[(0,.026,.026),(.04,.040,.040),(.10,.062,.062),(.16,.030,.030)],n=20,segs=24,round_end=.03); u=H._mesh_obj('Bulb',b,bpy.context.scene.collection); u.data.materials.append(m); u.parent=o; u.visible_shadow=False
    l=bpy.data.lights.new('BulbL','POINT'); l.color=T.lin('#ffce86')[:3]; l.shadow_soft_size=.08; lo=link(bpy.data.objects.new('BulbL',l)); lo.parent=o; lo.location=(0,0,-.05); return o,e,l
