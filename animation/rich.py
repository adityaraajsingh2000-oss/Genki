# richer backgrounds: real clouds, valley mist, lit shop interiors, leafy trees, wet road
from world import *
import photo
def cloud_sky(nt,n,sp,col,SDIR,mist='#e6f1fb'):
    """painted cumulus (clouds.py) wrapped around the horizon, thinning into haze.  n = view direction, sp = its xyz"""
    m=lambda op,a,b: T._m(nt,op,a,b); z=sp.outputs[2]; u=m('DIVIDE',m('ARCTAN2',sp.outputs[0],sp.outputs[1]),2*math.pi); v=m('DIVIDE',m('ARCSINE',z,0.),math.radians(60.)); c=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(m('ADD',u,1.),c.inputs[0]); nt.links.new(m('MINIMUM',m('MAXIMUM',v,.001),.999),c.inputs[1])
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(photo.TX+'pk/clouds.png',check_existing=True); t.image.alpha_mode='CHANNEL_PACKED'; t.interpolation='Cubic'; nt.links.new(c.outputs[0],t.inputs[0]); q=T.mix_rgba(nt); nt.links.new(t.outputs[1],q.inputs[0]); nt.links.new(col,q.inputs[6]); nt.links.new(t.outputs[0],q.inputs[7])
    h=T.mix_rgba(nt); nt.links.new(m('MULTIPLY',T._maprange(nt,z,.15,-.02,0,1),.72),h.inputs[0]); nt.links.new(q.outputs[2],h.inputs[6]); h.inputs[7].default_value=T.lin(mist); return h.outputs[2]
def cloud_shadow(nt,pos,sc=.0016,lo=.62):
    """big soft cloud shadows sliding over the land"""
    n=T.noise(nt,1.,photo.vm(nt,'SCALE',pos,sc),3); return T._maprange(nt,n.outputs[0],.44,.55,lo,1.08)
def leafy(name,seed,mat,n=5200):
    """tree crown made of real leaves on clumps"""
    r=np.random.default_rng(seed+100); K=r.normal(size=(22,3)); K/=np.linalg.norm(K,axis=1)[:,None]; K*=r.uniform(.35,.78,(22,1)); K[:,2]*=.85; R=r.uniform(.30,.48,22); i=r.integers(0,22,n); d=r.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; c=K[i]+d*(R[i]*r.uniform(.72,1.08,n))[:,None]
    u=np.cross(d,r.normal(size=(n,3))); u/=np.linalg.norm(u,axis=1)[:,None]; w=np.cross(d,u); u=u+d*r.uniform(-.5,.5,(n,1)); s=r.uniform(.045,.085,(n,1)); P=np.stack([c-u*s,c-w*s*.5+d*.01,c+u*s*1.2,c+w*s*.5+d*.01],1).reshape(-1,3); F=np.arange(4*n).reshape(-1,4)
    me=bpy.data.meshes.new(name); me.from_pydata(P.tolist(),[],F.tolist()); a=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); t=np.clip((c[:,2]+.9)/1.9,0,1)*.75+r.uniform(0,.25,n); q=np.ones((n,4)); q[:,:3]=np.array(T.lin('#1c4a3e')[:3])*(1-t[:,None])+np.array(T.lin('#86b85c')[:3])*t[:,None]; q[:,3]=0; a.data.foreach_set('color',np.repeat(q,4,0).astype(np.float32).ravel()); me.materials.append(mat); o=link(bpy.data.objects.new(name,me)); return o
def dress_hut(g,Y0):
    """lived-in details on the front wall: gaps between boards, ivy, firewood, barrel, lantern, tools"""
    r=random.Random(77)
    for k in range(1,13):
        x=-3.1+6.2*k/13
        if abs(x)>.70 and not any(abs(x-c)<.64 for c in (-2.,2.)): g.box(x-.007,x+.007,Y0-.003,Y0+.01,.42,2.72,'#4a3a3c')
        elif abs(x)>.70: g.box(x-.007,x+.007,Y0-.003,Y0+.01,2.1,2.72,'#4a3a3c'); g.box(x-.007,x+.007,Y0-.003,Y0+.01,.42,.78,'#4a3a3c')
    for a,b in ((-3.12,-.66),(.66,3.12)): g.box(a,b,Y0-.05,Y0,2.50,2.60,'#7a4a3c')
    for x in (-3.08,3.0): g.box(x-.02,x+.10,Y0-.05,Y0+.02,.40,2.75,'#7a4a3c')
    P=[]
    for (x0,z0,dx,n) in ((-3.0,.3,.16,520),(3.02,.3,-.13,420),(.98,.4,.05,150)):          # ivy climbing the corners
        for i in range(n):
            t=r.random()**.75; z=z0+2.4*t; x=x0+dx*r.uniform(0,3.4)*(1-.55*t)+.10*math.sin(z*5); s_=r.uniform(.032,.065); a=r.uniform(0,6.28); y=Y0-.02-r.uniform(.0,.07); c,s2=math.cos(a)*s_,math.sin(a)*s_; tl=r.uniform(-.03,.03)
            q=[(x-c,y+tl,z-s2),(x+s2*.6,y-.012,z-c*.6),(x+c*1.2,y-tl,z+s2*1.2),(x-s2*.6,y-.012,z+c*.6)]; g.poly(q,[(0,1,2,3),(3,2,1,0)],r.choice(['#4f8a45','#3f7440','#6aa552','#5a9548','#86b85c']))
    for j in range(4):                                                              # firewood under the right window
        for i in range(8-j%2):
            x=1.40+i*.155+(j%2)*.078; z=-.02+j*.135+.07; q=[(x+.072*math.cos(a),y,z+.068*math.sin(a)) for y in (Y0-.46,Y0-.12) for a in [6.2832*k/9 for k in range(9)]]; g.poly(q,[(k,(k+1)%9,9+(k+1)%9,9+k) for k in range(9)],'#8a5a4a'); g.poly(q[:9],[tuple(range(9))],r.choice(['#e8c898','#dcb482','#f0d6a8'])); g.poly([(x+.03*math.cos(a),Y0-.462,z+.03*math.sin(a)) for a in [6.2832*k/8 for k in range(8)]],[tuple(range(8))],'#b98a5c')
    x,y=2.86,Y0-.34; g.cyl(x,y,-.05,.30,.17,'#8a5a4a',14,.205); g.cyl(x,y,.30,.66,.205,'#8a5a4a',14,.17); [g.cyl(x,y,z,z+.035,q,'#5a5f6a',14) for z,q in ((.06,.198),(.30,.212),(.54,.196))]; g.cyl(x,y,.64,.655,.15,'#6aa8d8',14)
    x=.92; g.box(x-.012,x+.012,Y0-.20,Y0,2.02,2.045,'#3a3440'); g.cyl(x,Y0-.17,1.72,1.94,.055,'#ffd98a',8,.055,.9); g.cyl(x,Y0-.17,1.94,2.02,.075,'#3a3440',8,.02); g.cyl(x,Y0-.17,1.69,1.72,.07,'#3a3440',8)
