# photographed CC0 surfaces (Poly Haven) -> "detail" pictures: colour divided by its own average, plus height.  Multiplied onto the film's own palette.
import bpy,os,glob,numpy as np
TX='/root/w/tex/'
def prep():
    import cv2; os.makedirs(TX+'pk',exist_ok=True)
    for p in glob.glob(TX+'*_d.jpg'):
        k=os.path.basename(p)[:-6]; o=TX+'pk/'+k
        if os.path.exists(o+'_h.png'): continue
        i=cv2.imread(p); z=2048 if i.shape[0]>1500 else 1024; i=(cv2.resize(i,(z,z)).astype(np.float32)/255)**2.2; m=i.mean((0,1),keepdims=True); L_=i.mean(2,keepdims=True)/i.mean(); r=i/m; r=.35*r+.65*L_ if k in('cliff','rock','boulder','path','wool','plank') else .25*r+.75*L_ if k in('far','rface') else .75*r+.25*L_
        n=i.shape[0]; b=cv2.resize(cv2.blur(np.tile(L_[...,0],(3,3)),(n//2,n//2))[n:2*n,n:2*n],(n,n))[...,None]; r=r/(.35+.65*b); r=r/r.mean()      # flatten big light/dark areas so that repeats do not show
        cv2.imwrite(o+'_c.png',(np.sqrt(np.clip(r/4,0,1))*255).astype(np.uint8)); hp=TX+k+'_h.jpg'; h=cv2.imread(hp,-1) if os.path.exists(hp) else None; h=(h if h.ndim==2 else h[...,0]).astype(np.float32) if h is not None else L_[...,0]*100; lo,hi=np.percentile(h,(1,99)); h=np.clip((h-lo)/max(hi-lo,1e-3),0,1); cv2.imwrite(o+'_h.png',cv2.resize((h*255).astype(np.uint8),(n,n)))
def img(k,c):
    n='px_%s_%s'%(k,c); i=bpy.data.images.get(n)
    if not i: i=bpy.data.images.load(TX+'pk/%s_%s.png'%(k,c)); i.name=n; i.colorspace_settings.name='Non-Color'
    return i
def vm(nt,op,a,b=None):
    m=nt.nodes.new('ShaderNodeVectorMath'); m.operation=op
    for i,v in enumerate((a,b)):
        if v is None: continue
        if op=='SCALE' and i==1: m.inputs[3].default_value=v; continue
        if isinstance(v,(tuple,list)): m.inputs[i].default_value=v
        else: nt.links.new(v,m.inputs[i])
    return m.outputs[0]
def tex(nt,k,tile,space='rest'):
    """-> (colour ratio, height) of photo k with a repeat of `tile` metres.  space 'rest': glued to a deforming body;  'World': the set"""
    if space!='rest':
        p=vm(nt,'SCALE',nt.nodes.new('ShaderNodeNewGeometry').outputs['Position'],1/tile); r=[]
        for c in 'ch': t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(k,c); t.projection='BOX'; t.projection_blend=.25; nt.links.new(p,t.inputs[0]); r.append(t.outputs[0])
    else:
        a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='rest'; b=nt.nodes.new('ShaderNodeAttribute'); b.attribute_name='restn'; p=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(vm(nt,'SCALE',a.outputs['Vector'],1/tile),p.inputs[0])
        w=vm(nt,'ABSOLUTE',b.outputs['Vector']); w=vm(nt,'MULTIPLY',w,w); w=vm(nt,'MULTIPLY',w,w); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(w,s.inputs[0]); q=nt.nodes.new('ShaderNodeVectorMath'); q.operation='DOT_PRODUCT'; nt.links.new(w,q.inputs[0]); q.inputs[1].default_value=(1,1,1); r=[]; uv=[]
        for i,j in ((1,2),(0,2),(0,1)): c=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(p.outputs[i],c.inputs[0]); nt.links.new(p.outputs[j],c.inputs[1]); uv.append(c.outputs[0])
        for c in 'ch':
            tot=None
            for i in range(3):
                t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(k,c); nt.links.new(uv[i],t.inputs[0]); d=nt.nodes.new('ShaderNodeMath'); d.operation='DIVIDE'; nt.links.new(s.outputs[i],d.inputs[0]); nt.links.new(q.outputs['Value'],d.inputs[1]); g=nt.nodes.new('ShaderNodeVectorMath'); g.operation='SCALE'; nt.links.new(t.outputs[0],g.inputs[0]); nt.links.new(d.outputs[0],g.inputs[3]); tot=g.outputs[0] if tot is None else vm(nt,'ADD',tot,g.outputs[0])
            r.append(tot)
    return vm(nt,'SCALE',vm(nt,'MULTIPLY',r[0],r[0]),4.),r[1]
def apply(nt,col,ratio,amt=1.):
    """col * (1+(ratio-1)*amt)"""
    x=vm(nt,'SUBTRACT',ratio,(1,1,1)); g=nt.nodes.new('ShaderNodeVectorMath'); g.operation='SCALE'; nt.links.new(x,g.inputs[0])
    if isinstance(amt,(int,float)): g.inputs[3].default_value=amt
    else: nt.links.new(amt,g.inputs[3])
    return vm(nt,'MULTIPLY',col,vm(nt,'MAXIMUM',vm(nt,'ADD',g.outputs[0],(1,1,1)),(.03,.03,.03)))
def mix(nt,f,a,b):
    m=nt.nodes.new('ShaderNodeMix'); m.data_type='VECTOR'; nt.links.new(f,m.inputs[0]); nt.links.new(a,m.inputs[4]); nt.links.new(b,m.inputs[5]); return m.outputs[1]
def bump(nt,h,st,di,nor=None):
    b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=di; nt.links.new(h,b.inputs['Height'])
    if nor: nt.links.new(nor,b.inputs['Normal'])
    return b.outputs[0]
def rest(obs):
    """remember every vertex's position in the undeformed model"""
    for me in {o.data for o in obs if o.type=='MESH'}:
        if 'rest' in me.attributes: continue
        n=len(me.vertices); c=np.empty(n*3,np.float32); me.vertices.foreach_get('co',c); q=np.empty(n*3,np.float32); me.vertices.foreach_get('normal',q)
        for k,v in (('rest',c),('restn',q)): a=me.attributes.new(k,'FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',v)
if __name__=='__main__': prep(); print(len(glob.glob(TX+'pk/*')))
