import urllib.request,json,sys,os
from concurrent.futures import ThreadPoolExecutor as P
N=dict(teddy='curly_teddy_natural',paint='painted_plaster_wall',pplank='distressed_painted_planks',denim2='denim_fabric_03',grock='gray_rocks',lrock='lichen_rock',rface='rock_face',oak='oak_veneer_01')
def g(u,o):
    if os.path.exists(o): return
    d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'texture-fetch'}),timeout=60).read(); open(o,'wb').write(d)
def one(a):
    k,n=a
    try:
        f=json.loads(urllib.request.urlopen(urllib.request.Request('https://api.polyhaven.com/files/'+n,headers={'User-Agent':'texture-fetch'}),timeout=30).read())
        for q,m in (('d','Diffuse'),('h','Displacement'),('r','Rough')):
            res='2k' if k in('grass','meadow','rock','cliff','path','burnt','far') and q!='r' else '1k'
            if m in f: g(f[m][res]['jpg']['url'],'%s_%s.jpg'%(k,q))
        return k,n,[m for m in f][:12]
    except Exception as e: return k,n,'ERR',repr(e)
for r in P(6).map(one,N.items()): print(r[0],r[1],r[2] if r[2]=='ERR' else 'ok',r[3] if len(r)>3 else '')
