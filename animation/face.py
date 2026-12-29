# feelings for every face
import math
# ---- feelings: eyebrows and mouths beyond the four stock faces -------------------------------------------------
MOOD=dict(calm={},smile=dict(m_smile=1.1,b_up=.25),happy=dict(grin=1.,b_up=.7),soft=dict(m_smile=.55,b_sad=.35),sad=dict(b_sad=1.,m_frown=1.2),worried=dict(b_sad=.85,m_frown=.45,m_small=.5),guilty=dict(b_sad=.8,m_frown=.6,m_small=.3),scared=dict(ex='surprised',amt=.85,b_sad=.9),shock=dict(ex='surprised',amt=1.),shy=dict(b_sad=.55,m_smile=.5,blush=.8),stern=dict(b_mad=.75,m_frown=.35),focus=dict(b_mad=.55,m_small=.6),puzzled=dict(b_one=1.,m_small=.4),proud=dict(b_up=.8,m_smile=1.),sleepy=dict(lid_half=1.,b_up=.2),flat=dict(lid_half=1.),hurt=dict(b_sad=1.,m_frown=.5,m_small=.4),mad=dict(ex='angry',amt=1.))
def _facekeys(v):
    if getattr(v,'fk',None): return
    v.fk=1
    def add(o,n,fn):
        kb=o.shape_key_add(name=n,from_mix=False); kb.value=0.
        for i,q in enumerate(o.data.vertices):
            x,y,z=q.co; X,Z=fn(x,z); r=.0905; a,b=max(1e-4,r-x*x-z*z),max(1e-4,r-X*X-Z*Z); kb.data[i].co=(X,y*math.sqrt(b/a)-.0006,Z)
    for s,sx in (('L',1),('R',-1)):
        o=v.h['face']['brow_'+s]; u=lambda x:(abs(x)-.043)/.094                          # 0 at the nose, 1 at the temple
        add(o,'b_sad',lambda x,z:(x-sx*.004*(1-u(x)),z+.026*(1-u(x))-.024*u(x))); add(o,'b_up',lambda x,z:(x,z+.017)); add(o,'b_mad',lambda x,z:(x-sx*.004,z-.024*(1-u(x))+.010*u(x))); add(o,'b_one',lambda x,z:(x,z+(.024 if sx>0 else -.012*(1-u(x))-.004)))
    o=v.h['face']['mouth']; add(o,'m_smile',lambda x,z:(x*1.22,z+10.5*x*x-.006)); add(o,'m_frown',lambda x,z:(x*1.08,z-9.*x*x+.007)); add(o,'m_small',lambda x,z:(x*.62,z))
def mood(v,name='calm',a=1.,blink=0.,look=0.,**k):
    """one feeling on the face; a = strength 0..1; extra keys can be given by name"""
    _facekeys(v); m=dict(MOOD[name]); m.update(k); g=m.pop('grin',0.); ex=m.pop('ex','neutral'); amt=m.pop('amt',1.); v.last=None; v.express(ex,amt*(a if ex!='neutral' else 1.),blink=blink,look=look,grin=g if a>.5 else 0.)
    for o in v.h['face'].values():
        if o.data.shape_keys:
            for kb in o.data.shape_keys.key_blocks:
                if kb.name[:2] in('b_','m_') or kb.name in('blush','sweat'): kb.value=a*m.get(kb.name,0.)
                elif kb.name=='lid_half': kb.value=1. if m.get('lid_half',0)*a>.5 and blink<=.35 else 0.          # half-way lids look broken: on or off
