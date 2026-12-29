# "real light" look: every cel material becomes a physically lit one (sun, sky light, soft shadows, occlusion, surface detail)
import bpy,math,photo
def N_(nt,t,**k):
    n=nt.nodes.new(t); [setattr(n,a,b) for a,b in k.items()]; return n
#            rough metal sheen coat  sss   bump: (scale xyz, detail, strength, distance)              colour variation
KIND=dict(
 skin =(.52,0.,.18,.06,.0,[((55,55,55),2,.10,.002)],.03),
 hair =(.42,0.,.15,.10,.0,[((70,70,9),3,.55,.006)],.16),
 cloth=(.88,0.,.45,.0,.0,[((9,9,14),3,.55,.012),((260,260,260),1,.35,.0012)],.07),
 knit =(.95,0.,.6,.0,.0,[((60,60,130),2,.9,.006),((8,8,10),2,.4,.012)],.10),
 wool =(.95,0.,.5,.0,.0,[((26,26,18),4,.9,.016)],.10),
 leather=(.48,0.,.0,.12,.0,[((90,90,90),4,.45,.002)],.14),
 rubber=(.28,0.,.0,.55,.0,[((14,14,14),2,.10,.004)],.03),
 metal=(.30,.85,.0,.0,.0,[((40,40,40),3,.12,.002)],.10),
 card =(.85,0.,.0,.0,.0,[((130,130,16),3,.25,.001)],.08),
 plain=(.62,0.,.0,.05,.0,[((30,30,30),3,.18,.002)],.06))
MAP=(('Skin','skin'),('Hair','hair'),('Streak','hair'),('Shoe','leather'),('Sole','rubber'),('Leather','leather'),('Flap','leather'),('Boot','rubber'),('Bt','rubber'),('Gold','metal'),('Copper','metal'),('Buckle','metal'),('Watch','metal'),('Knit','knit'),('Shawl','knit'),('Fringe','knit'),('Band','cloth'),('Sock','knit'),('Wool','wool'),('Horn','card'),('G_Dark','card'),('G_Pink','skin'),('Jacket','cloth'),('Pants','cloth'),('Tee','cloth'),('Lining','cloth'),('Skirt','cloth'),('Hem','cloth'),('Wrap','cloth'),('P_','card'),('Ppl_Toon','cloth'))
#          photo    tile bump  dist  colour
PHOTO=dict(Skin=('skin',.30,.30,.0016,.35),Shoe=('leather',.45,.6,.003,.6),Leather=('leather',.42,.9,.004,.9),Flap=('leather',.42,.9,.004,.9),Knit=('knit',.34,1.,.010,1.),Shawl=('knit',.42,1.,.014,1.),Fringe=('knit',.3,1.,.006,1.),Sock=('knit',.26,.9,.006,.9),Wool=('teddy',.42,1.,.015,.7),Horn=('bark',.35,.8,.005,.5),Jacket=('canvas',.24,1.,.005,1.),Lining=('jersey',.24,.8,.003,1.),Pants=('denim2',.42,1.,.004,1.),Tee=('jersey',.26,.8,.003,1.),Skirt=('linen',.30,1.,.004,1.),Hem=('linen',.3,1.,.004,1.),Ppl_Toon=('linen',.3,.8,.004,.8),G_Dark=('bark',.4,.6,.004,.6))
def photo_of(n):
    for k,v in PHOTO.items():
        if k in n: return v
def kind(n):
    for k,v in MAP:
        if k in n: return v
    return 'plain'
SKIN='#f6cdb2'
def glossy_eyes(T,v):
    """wet, dark eyes that catch the light, and warm cheeks"""
    m=bpy.data.materials.new('EyeWet'); nt=T._nodes(m); out=N_(nt,'ShaderNodeOutputMaterial'); p=N_(nt,'ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=T.lin('#191430'); p.inputs['Roughness'].default_value=.10; p.inputs['Coat Weight'].default_value=1.; p.inputs['Coat Roughness'].default_value=.03; nt.links.new(p.outputs[0],out.inputs[0])
    for k in ('eye_L','eye_R'): v.h['face'][k].data.materials[0]=m
def math_(nt,op,a,b): 
    m=N_(nt,'ShaderNodeMath',operation=op)
    for i,v in enumerate((a,b)):
        if isinstance(v,(int,float)): m.inputs[i].default_value=v
        else: nt.links.new(v,m.inputs[i])
    return m.outputs[0]
def person(n):
    """characters and what they wear stay clean and smooth; texture belongs to props, sets and landscape"""
    return kind(n) in ('skin','hair','cloth','knit','wool') or any(k in n for k in ('Shoe','Sole','Boot','Bt','G_','Horn'))
def smooth(nt,T,col,k,ao=.35,aod=.18,kd=''):
    import os
    if os.environ.get('CEL','1')=='1':      # two flat anime tones with a hard edge, tinted shadow
        df=N_(nt,'ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(1,1,1,1); sr=N_(nt,'ShaderNodeShaderToRGB'); nt.links.new(df.outputs[0],sr.inputs[0]); bw=N_(nt,'ShaderNodeRGBToBW'); nt.links.new(sr.outputs[0],bw.inputs[0])
        lo=float(os.environ.get('CELT','.85')); f=T._maprange(nt,bw.outputs[0],lo,lo+.05,0,1); sh_=photo.vm(nt,'MULTIPLY',col,dict(skin=(.84,.62,.55),wool=(.70,.64,.74),hair=(.52,.50,.66)).get(kd,(.62,.52,.66))); q=T.mix_rgba(nt); nt.links.new(f,q.inputs[0]); nt.links.new(sh_,q.inputs[6]); nt.links.new(col,q.inputs[7]); out_=q.outputs[2]
        if kd=='hair':                       # one crisp highlight shape
            gl=N_(nt,'ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.42; s2=N_(nt,'ShaderNodeShaderToRGB'); nt.links.new(gl.outputs[0],s2.inputs[0]); b2=N_(nt,'ShaderNodeRGBToBW'); nt.links.new(s2.outputs[0],b2.inputs[0]); hv=float(os.environ.get('CELH','1.6')); f2=T._maprange(nt,b2.outputs[0],hv,hv+.1,0,.55); q2=T.mix_rgba(nt); nt.links.new(f2,q2.inputs[0]); nt.links.new(out_,q2.inputs[6]); q2.inputs[7].default_value=T.lin('#a9c4ff'); out_=q2.outputs[2]
        e=N_(nt,'ShaderNodeEmission'); nt.links.new(out_,e.inputs[0]); e.inputs[1].default_value=float(os.environ.get('CELE','1.15')); return e
    ro,me,shn,coat,sss,_,_=k; c=col; a=N_(nt,'ShaderNodeAmbientOcclusion',samples=2); a.inputs['Distance'].default_value=aod; f=T._maprange(nt,a.outputs['AO'],.2,.95,1-ao*1.6,1.); q=T.mix_rgba(nt,'MULTIPLY',1); nt.links.new(c,q.inputs[6]); nt.links.new(f,q.inputs[7]); c=q.outputs[2]
    p=N_(nt,'ShaderNodeBsdfPrincipled'); I=p.inputs; nt.links.new(c,I['Base Color']); I['Roughness'].default_value=ro; I['Metallic'].default_value=me; I['Sheen Weight'].default_value=shn; I['Sheen Roughness'].default_value=.4; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.15; I['Specular IOR Level'].default_value=.35
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(1.,.45,.35); I['Subsurface Scale'].default_value=.035
    return p
def surface(nt,T,col,k,space='Object',ao=.35,aod=.18,ph=None,hs=()):
    """principled shader with layered bump, slight colour variation and contact darkening"""
    ro,me,shn,coat,sss,bumps,var=k; tc=N_(nt,'ShaderNodeTexCoord'); pos=tc.outputs['Object'] if space=='Object' else N_(nt,'ShaderNodeNewGeometry').outputs['Position']; nor=None; first=None
    for sc,det,st,di in bumps:
        mp=N_(nt,'ShaderNodeVectorMath',operation='MULTIPLY'); nt.links.new(pos,mp.inputs[0]); mp.inputs[1].default_value=sc; ns=T.noise(nt,1.,mp.outputs[0],det); first=first or ns; b=N_(nt,'ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=di; nt.links.new(ns.outputs[0],b.inputs['Height'])
        if nor: nt.links.new(nor,b.inputs['Normal'])
        nor=b.outputs[0]
    if ph: ra,he=photo.tex(nt,ph[0],ph[1],'rest' if space=='Object' else space); nor=photo.bump(nt,he,ph[2],ph[3],nor); col=photo.apply(nt,col,ra,ph[4])
    for h_,st_,di_ in hs: nor=photo.bump(nt,h_,st_,di_,nor)
    v=T._maprange(nt,first.outputs[0],.25,.75,1-var,1+var); mu=T.mix_rgba(nt,'MULTIPLY',1); nt.links.new(col,mu.inputs[6]); nt.links.new(v,mu.inputs[7]); c=mu.outputs[2]
    if ao:
        a=N_(nt,'ShaderNodeAmbientOcclusion',samples=2); a.inputs['Distance'].default_value=aod; f=T._maprange(nt,a.outputs['AO'],.2,.95,1-ao*1.6,1.); q=T.mix_rgba(nt,'MULTIPLY',1); nt.links.new(c,q.inputs[6]); nt.links.new(f,q.inputs[7]); c=q.outputs[2]
    p=N_(nt,'ShaderNodeBsdfPrincipled'); I=p.inputs; nt.links.new(c,I['Base Color']); I['Roughness'].default_value=ro; I['Metallic'].default_value=me; I['Sheen Weight'].default_value=shn; I['Sheen Roughness'].default_value=.4; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.15; I['Specular IOR Level'].default_value=.35
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(1.,.45,.35); I['Subsurface Scale'].default_value=.035; nt.links.new(c,I['Base Color'])
    nt.links.new(nor,I['Normal']); return p
def install(T):
    def toon(name,color='#ffffff',base=None,**kw):
        m=bpy.data.materials.new(name); nt=T._nodes(m); out=N_(nt,'ShaderNodeOutputMaterial')
        if base is None: r=N_(nt,'ShaderNodeRGB'); r.outputs[0].default_value=T.lin(color); c=r.outputs[0]
        else: c=base(nt)
        if any(k in name for k in('Tee','Sock','Wool','Shoe')): c=photo.vm(nt,'MULTIPLY',c,(.74,.74,.76))
        p=smooth(nt,T,c,KIND[kind(name)],kd='wool' if 'G_' in name else kind(name)) if person(name) else surface(nt,T,c,KIND[kind(name)],ph=photo_of(name)); nt.links.new(p.outputs[0],out.inputs[0]); m.diffuse_color=T.lin(color); m['fill']=color; m['deep']=1; return m
    T.toon=toon
SUN,SKY=3.7,.80
def light(sc,T,sun=None,sky=None,angle=2.2,scol='#ffe9c4',wcol='#8fb8f0',hcol='#e2e6ee',gcol='#6f7a58'):
    """warm sun + blue sky light instead of the cel key"""
    o=bpy.data.objects['Light_Sun']; o.data.energy=SUN if sun is None else sun; o.data.color=T.lin(scol)[:3]; o.data.angle=math.radians(angle); o.data.use_shadow=True
    for x in bpy.data.objects:
        if x.type=='LIGHT' and x!=o: x.hide_render=True
    w=sc.world or bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); g=N_(nt,'ShaderNodeTexCoord'); s=N_(nt,'ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Generated'],s.inputs[0]); r=N_(nt,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=T.lin(gcol); e[1].position=1.; e[1].color=T.lin(wcol); x=e.new(.5); x.color=T.lin(hcol); mr=N_(nt,'ShaderNodeMapRange'); mr.inputs[1].default_value=-1; nt.links.new(s.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],r.inputs[0]); b=N_(nt,'ShaderNodeBackground'); b.inputs[1].default_value=SKY if sky is None else sky; nt.links.new(r.outputs[0],b.inputs[0]); ou=N_(nt,'ShaderNodeOutputWorld'); nt.links.new(b.outputs[0],ou.inputs[0])
def fill_rim(sc,T,cam,key,rim=1.1):
    """a weak cool light from behind so that people separate from the background"""
    d=bpy.data.lights.new('Rim','SUN'); d.energy=rim; d.color=T.lin('#bfe0ff')[:3]; d.use_shadow=False; o=bpy.data.objects.new('Rim',d); sc.collection.objects.link(o); return o
def _sunfac(nt,T,lo,hi):
    """how much direct sun a white surface gets here (0..1); the shadow lamp is pure red so that sky light can be taken out"""
    d=N_(nt,'ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(1,1,1,1); s=N_(nt,'ShaderNodeShaderToRGB'); nt.links.new(d.outputs[0],s.inputs[0]); c=N_(nt,'ShaderNodeSeparateColor'); nt.links.new(s.outputs[0],c.inputs[0]); r=math_(nt,'SUBTRACT',c.outputs[0],c.outputs[1])
    g=N_(nt,'ShaderNodeNewGeometry'); v=N_(nt,'ShaderNodeVectorMath',operation='DOT_PRODUCT'); nt.links.new(g.outputs['Normal'],v.inputs[0]); v.inputs[1].default_value=_sd(); ns=v.outputs['Value']; return T._maprange(nt,math_(nt,'DIVIDE',r,math_(nt,'MULTIPLY',math_(nt,'MAXIMUM',ns,.08),3.7/math.pi)),lo,hi),T._maprange(nt,ns,.06,.2)
def _sd():
    o=bpy.data.objects['Light_Sun']; q=o.matrix_world.to_3x3().col[2].normalized(); return tuple(q)
def cast_shadows(sc,T,sets):
    """actors throw real sun shadows on the held-out set: sun A lights the actors, a red twin lights only the set and only actors block it"""
    bpy.context.view_layer.update(); sets=set(sets); A=bpy.data.collections.new('Actors'); S=bpy.data.collections.new('SetC')
    for o in bpy.data.objects:
        if o.type=='MESH': (S if o in sets else A).objects.link(o)
    a=bpy.data.objects['Light_Sun']; b=a.copy(); b.data=a.data.copy(); b.name='Light_SunShadow'; sc.collection.objects.link(b); b.data.color=(1,0,0); a.light_linking.receiver_collection=A; b.light_linking.receiver_collection=S; b.light_linking.blocker_collection=A
    m=bpy.data.materials['Hold']; nt=m.node_tree; nt.nodes.clear(); f,tr=_sunfac(nt,T,.0,.75); al=math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',1.,f),tr),.60); h=N_(nt,'ShaderNodeHoldout'); e=N_(nt,'ShaderNodeEmission'); e.inputs[0].default_value=T.lin('#0a1024'); x=N_(nt,'ShaderNodeMixShader'); nt.links.new(al,x.inputs[0]); nt.links.new(h.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); o=N_(nt,'ShaderNodeOutputMaterial'); nt.links.new(x.outputs[0],o.inputs[0])
def sun_mask(sc,T):
    """turn the whole set into a white = sunlit / black = already shaded picture"""
    a=bpy.data.objects['Light_Sun']; a.data.color=(1,0,0); m=bpy.data.materials.new('SunMask'); nt=T._nodes(m); bpy.context.view_layer.update(); f,tr=_sunfac(nt,T,.15,.7); e=N_(nt,'ShaderNodeEmission'); nt.links.new(math_(nt,'MULTIPLY',f,tr),e.inputs[0]); o=N_(nt,'ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],o.inputs[0])
    for ob in bpy.data.objects:
        if ob.type=='MESH':
            for i in range(len(ob.data.materials)): ob.data.materials[i]=m
