# the film's look: people get near-black ink lines, props and sets do not
import bpy
from mathutils.bvhtree import BVHTree
def ink(T,cam,cast,heads=(),k=1.15):
    """cast = objects that get lines; heads = [(collection, head object)] whose hairline must stay clean"""
    cast=set(cast)
    for o in bpy.data.objects:
        m=o.modifiers.get('Outline') if o.type=='MESH' else None
        if not m: continue
        if o not in cast: o.modifiers.remove(m); continue
        o['outline_base']=float(o.get('outline_base',m.thickness))*k
    for m in bpy.data.materials:
        if 'ink' in m:
            for n in m.node_tree.nodes:
                if n.type=='EMISSION': n.inputs[0].default_value=T.lin('#0b0912')
    for col,hd in heads:
        bt=BVHTree.FromPolygons([hd.matrix_world@v.co for v in hd.data.vertices],[tuple(p.vertices) for p in hd.data.polygons])
        for o in col.all_objects:
            if o.type!='MESH' or 'Hair' not in o.name or not o.modifiers.get('Outline'): continue
            g=o.vertex_groups.new(name='ink'); M=o.matrix_world
            for v in o.data.vertices:
                q=bt.find_nearest(M@v.co); g.add([v.index],0. if q[0] is None else max(0.,min(1.,((M@v.co-q[0]).dot(q[1])-.012)/.022)),'REPLACE')
            o.modifiers['Outline'].vertex_group='ink'
    T.screen_space_outlines(cam,.80)
