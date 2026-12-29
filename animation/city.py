# the night city in the real-light look: brick, asphalt and concrete photographs, meteor light as the key, violet dusk as the fill
from cast import *
import street,photo,depth,world as W
from street import MDIR,bowl
TAGC={'#4b4c54':1,'#8f8a8e':2,'#b3adae':2}
street.WALLS=['#9a5a48','#8a6a5a','#7d7a86','#a87a5c','#70525a','#6f7a88','#94604f']
RC={'#565a86':'#4b4c54','#9a92bd':'#8f8a8e','#c3bcdc':'#b3adae','#6e6898':'#5f5a5e','#474a75':'#3c3d44','#3c3f68':'#33343a','#50547e':'#45464d'}
class CG(street.G):
    def __init__(s): super().__init__(); s.t=[]
    def poly(s,P,F,col,glow=0.):
        if isinstance(col,str): col=RC.get(col,col); k=0 if glow else 3+street.WALLS.index(col)%2 if col in street.WALLS else TAGC.get(col,0)
        else: k=0 if glow else 2
        s.t+=[k]*len(F); super().poly(P,F,col,glow)
    def make(s,name,mat,ink,ol=.02):
        o=super().make(name,mat,ink,0); me=o.data
        for n in ('NRoad','NConc','NBrickA','NBrickB'): me.materials.append(bpy.data.materials.get(n) or nmat(n))
        t=np.array(s.t,np.int32); me.polygons.foreach_set('material_index',np.where(t>0,t+1,0).astype(np.int32)); me.update(); return o
PH=dict(NRoad=('asphalt',2.6,1.,.02,1.),NConc=('conc',2.6,1.,.02,.9),NBrickA=('brick',2.2,1.,.03,1.),NBrickB=('brick2',2.4,1.,.03,1.))
def nmat(name='Night'):
    m,nt=newmat(name); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='Col'; k=dict(NRoad=(.55,0,0,.15,0,[((40,40,40),3,.3,.004)],.10)).get(name,(.6,0,0,.05,0,[((14,14,14),3,.2,.004)],.08))
    p=depth.surface(nt,T,at.outputs[0],k,'World',ao=.45,aod=.8,ph=PH.get(name)); 
    if name in('NRoad','NConc'):                         # it has rained: puddles mirror the shops and the sky
        gp=nt.nodes.new('ShaderNodeNewGeometry').outputs['Position']; w1=T.noise(nt,.42 if name=='NRoad' else .7,gp,5); wet=T._maprange(nt,w1.outputs[0],.43,.56,0,1); nt.links.new(T._maprange(nt,wet,0,1,.52,.05),p.inputs['Roughness']); nt.links.new(T._maprange(nt,wet,0,1,.5,1.),p.inputs['Specular IOR Level']); bl=p.inputs['Base Color'].links[0].from_socket; dk_=T.mix_rgba(nt); nt.links.new(wet,dk_.inputs[0]); nt.links.new(bl,dk_.inputs[6]); nt.links.new(photo.vm(nt,'SCALE',bl,.45),dk_.inputs[7]); nt.links.new(dk_.outputs[2],p.inputs['Base Color'])
        nl=p.inputs['Normal'].links[0].from_socket; nn=nt.nodes.new('ShaderNodeMix'); nn.data_type='VECTOR'; nt.links.new(wet,nn.inputs[0]); nt.links.new(nl,nn.inputs[4]); nt.links.new(nt.nodes.new('ShaderNodeNewGeometry').outputs['Normal'],nn.inputs[5]); nt.links.new(nn.outputs[1],p.inputs['Normal'])
    g=nt.nodes.new('ShaderNodeEmission'); g.inputs[1].default_value=1.7; nt.links.new(at.outputs[0],g.inputs[0]); x=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(at.outputs[1],x.inputs[0]); nt.links.new(p.outputs[0],x.inputs[1]); nt.links.new(g.outputs[0],x.inputs[2])
    cd=nt.nodes.new('ShaderNodeCameraData'); hz=nt.nodes.new('ShaderNodeEmission'); hz.inputs[0].default_value=T.lin('#7a527e'); y=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(T._maprange(nt,cd.outputs['View Distance'],18,330,0,.55),y.inputs[0]); nt.links.new(x.outputs[0],y.inputs[1]); nt.links.new(hz.outputs[0],y.inputs[2]); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(y.outputs[0],o.inputs[0]); m['fill']='#808080'; return m
import inspect
exec(inspect.getsource(street.sky_night).replace('lo,lo+.02,0,.85','lo-.10,lo+.22,0,.80').replace('sc,o.outputs[0],4.','sc,o.outputs[0],8.'),street.__dict__)
street.G=CG; street.nmat=nmat
def night(sc,d=MDIR):
    lights(sc,d); depth.light(sc,T,sky=.55,angle=1.6,scol='#ffdcb8',wcol='#4a4fae',hcol='#c06a8a',gcol='#3a2c4a')
def hot_rock():
    """meteor: photographed rock, glowing from the cracks"""
    m,nt=newmat('RockR'); r=nt.nodes.new('ShaderNodeRGB'); r.outputs[0].default_value=T.lin('#8a6a60'); tc=nt.nodes.new('ShaderNodeTexCoord'); vt=nt.nodes.new('ShaderNodeTexVoronoi'); vt.feature='DISTANCE_TO_EDGE'; vt.inputs['Scale'].default_value=1.7; ns=T.noise(nt,2.2,tc.outputs['Object'],7); nt.links.new(photo.vm(nt,'ADD',tc.outputs['Object'],photo.vm(nt,'SCALE',ns.outputs['Color'],.55)),vt.inputs['Vector'])
    p=depth.surface(nt,T,r.outputs[0],(.9,0,0,0,0,[((2.5,2.5,2.5),8,1.,.5),((9,9,9),6,1.,.12)],.25),'Object',ao=0,ph=('rface',1.1,1.,.25,1.)); d=vt.outputs['Distance']; cr=nt.nodes.new('ShaderNodeValue'); cr.outputs[0].default_value=.05
    k=T._maprange(nt,d,0,T._m(nt,'MULTIPLY',cr.outputs[0],1.),1,0); e=nt.nodes.new('ShaderNodeEmission'); c=T.mix_rgba(nt); nt.links.new(k,c.inputs[0]); c.inputs[6].default_value=T.lin('#ff4a10'); c.inputs[7].default_value=T.lin('#ffe08a'); nt.links.new(c.outputs[2],e.inputs[0]); nt.links.new(T._m(nt,'MULTIPLY',k,5.),e.inputs[1]); a=nt.nodes.new('ShaderNodeAddShader'); nt.links.new(p.outputs[0],a.inputs[0]); nt.links.new(e.outputs[0],a.inputs[1]); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(a.outputs[0],o.inputs[0]); return m,cr
def fire(i):
    """soft flame layer: glows in the middle of the tongue, dissolves at its rim, torn by moving noise"""
    m,nt=newmat('Fire%d'%i); g=nt.nodes.new('ShaderNodeNewGeometry'); f=T._m(nt,'ABSOLUTE',T._vm(nt,'DOT_PRODUCT',g.outputs['Normal'],g.outputs['Incoming']).outputs['Value']); tc=nt.nodes.new('ShaderNodeTexCoord'); mv=nt.nodes.new('ShaderNodeCombineXYZ'); mv.name='flow'; n=T.noise(nt,.30,photo.vm(nt,'MULTIPLY',photo.vm(nt,'ADD',tc.outputs['Object'],mv.outputs[0]),(1.3,1.3,.45)),6); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sp.inputs[0]); fade=T._maprange(nt,sp.outputs[2],0,[52,40,29,18][i],1,0)
    a=T._m(nt,'MULTIPLY',T._m(nt,'POWER',f,[1.6,1.4,1.2,1.][i]),T._maprange(nt,n.outputs[0],.36,.62,.05,1.)); a=T._m(nt,'MULTIPLY',T._m(nt,'MULTIPLY',a,fade),[.80,.85,.80,.65][i]); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=T.lin(['#ff3a08','#ff6a12','#ffa52e','#ffe39a'][i]); e.inputs[1].default_value=[2.2,2.8,3.2,3.4][i]; tr=nt.nodes.new('ShaderNodeBsdfTransparent'); x=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(a,x.inputs[0]); nt.links.new(tr.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(x.outputs[0],o.inputs[0]); m.surface_render_method='BLENDED'; m.use_backface_culling=True; return m,mv
class Meteor2(W.Meteor):
    def __init__(s,R=7.):
        super().__init__(R); m,s.crack=hot_rock(); s.rock.modifiers.clear(); s.rock.data.materials.clear(); s.rock.data.materials.append(m); s.rock.data.polygons.foreach_set('material_index',[0]*len(s.rock.data.polygons)); s.rock.data.polygons.foreach_set('use_smooth',[True]*len(s.rock.data.polygons)); s.fl=[]
        for o,_,_,_,_,i in s.shell: m,mv=fire(i); o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); s.fl.append(mv); o.visible_shadow=False
    def set(s,pos,tail,t,spin=None,**k):
        super().set(pos,tail,t,spin,**k)
        for i,mv in enumerate(s.fl): mv.inputs[2].default_value=-t*(16+5*i); mv.inputs[0].default_value=i*7.3
