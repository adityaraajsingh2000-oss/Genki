# Ren's room inside the weather station.   +Y: back wall with door (left) and window (right)
from kit2 import *; from detail import *
def hut(g,photo=True):
    WD='#8a5a4a'; DK='#5a3a34'; r=random.Random(14)
    g.box(-3.,3.,-3.6,1.7,-.12,0,'#7a4a3c')
    for i in range(24): x=-3+i*.25; g.box(x-.004,x+.004,-3.6,1.7,0,.002,'#3a2430')
    for a,b,c,d in ((-3,-2.12,0,2.7),(-1.10,.35,0,2.7),(1.75,3.,0,2.7),(-2.12,-1.10,2.02,2.7),(.35,1.75,0,.98),(.35,1.75,2.0,2.7)): g.box(a,b,1.7,1.86,c,d,'#a8705a')
    for k in range(13): z=.21*k; [g.box(a,b,1.684,1.70,z,z+.012,'#5a3a34') for a,b in ((-3,-2.2),(-1.02,.27),(1.83,3.)) if z<2.7]                  # plank joints
    for a,b in ((-2.20,-2.10),(-1.12,-1.02)): g.box(a,b,1.62,1.88,0,2.12,'#e2574c')
    g.box(-2.20,-1.02,1.62,1.88,2.02,2.14,'#e2574c')
    for a,b,c,d in ((.27,.37,.90,2.08),(1.73,1.83,.90,2.08),(.27,1.83,1.98,2.08),(.22,1.88,.90,.98)): g.box(a,b,1.60,1.88,c,d,'#e2574c')
    g.box(1.03,1.07,1.74,1.79,.98,1.98,'#f7efe0'); g.box(.35,1.75,1.74,1.79,1.48,1.51,'#f7efe0')
    for sx,x0 in ((-1,.33),(1,1.77)):
        n=26; P_=[(x0-sx*(.40*p)*q/n,1.56+.025*math.sin(q*1.0),z) for z,p in ((2.10,1.),(1.55,.9),(1.02,.42)) for q in range(n+1)]; F=[(a*(n+1)+q,a*(n+1)+q+1,(a+1)*(n+1)+q+1,(a+1)*(n+1)+q) for a in range(2) for q in range(n)]; g.poly(P_,F+[f[::-1] for f in F],'#ffc93a')
    g.box(-3.02,-3.,-3.6,1.7,0,2.7,'#a8705a'); g.box(3.,3.02,-3.6,1.7,0,2.7,'#a8705a')
    g.box(1.95,2.85,.95,1.6,.08,.86,'#3f4a5c'); g.box(1.90,2.90,.90,1.65,.86,.90,'#2c3444'); g.box(2.10,2.70,.93,.955,.25,.65,'#2c3444'); g.box(2.16,2.64,.920,.935,.31,.59,'#ff9a3a',.9); [g.box(2.16+.12*k,2.175+.12*k,.912,.925,.31,.59,'#2c3444') for k in range(5)]; g.cyl(2.40,1.40,.90,2.75,.075,'#3a4354',16); [ring(g,2.40,1.40,z,.082,.012,'#2c3444',n=16,m=6) for z in (1.3,2.0)]; [g.cyl(x,y,0,.08,.03,'#2c3444',8) for x in (2.02,2.78) for y in (1.02,1.52)]      # iron stove
    g.cyl(2.14,1.16,.90,1.06,.105,'#4a90a8',22,.085); g.cyl(2.14,1.16,1.06,1.08,.055,'#2c3444',14); ball(g,2.14,1.16,1.10,.018,'#2c3444',8); ring(g,2.14,1.16,1.12,.085,.008,'#2c3444','y',18,6)              # kettle
    for i in range(9): z=.055+.085*(i%4); y=1.15+.12*(i//4); g.poly([(x,y+.045*math.cos(a),z+.045*math.sin(a)) for x in (1.38,1.80) for a in [6.2832*q/10 for q in range(10)]],[tuple(range(10))[::-1],tuple(range(10,20))]+[(q,(q+1)%10,10+(q+1)%10,10+q) for q in range(10)],('#a8705a','#c98a5a')[i%2])                 # firewood
    for z in (1.42,1.86): g.box(-.92,.20,1.42,1.70,z,z+.035,DK); [g.box(x,x+.03,1.46,1.70,z-.12,z,DK) for x in (-.80,.05)]
    cs=['#e2574c','#4a6aa8','#5fae9f','#ffc93a','#f7efe0','#8a5a9c']; x=-.90
    while x<-.28: w=r.uniform(.028,.055); h=r.uniform(.20,.32); g.box(x,x+w,1.46,1.66,1.455,1.455+h,r.choice(cs)); g.box(x+.004,x+w-.004,1.456,1.462,1.455+h*.75,1.455+h*.82,'#ffe9c0'); x+=w+.004
    for k,(x,c) in enumerate(((-.18,'#5fae9f'),(-.03,'#e2574c'),(.11,'#ffe0a0'))): g.cyl(x,1.56,1.455,1.60,.052,c,16); g.cyl(x,1.56,1.60,1.625,.056,DK,16)
    for i in range(6): x=-.84+i*.19; g.box(x-.07,x+.07,1.48,1.62,1.895,2.02,'#d9a066'); g.box(x-.05,x+.05,1.474,1.482,1.92,1.98,'#fff8ea'); ball(g,x,1.472,1.955,.014,'#ffc93a',8)                                               # boxes of bulbs
    for x,z,R,c in ((-.62,1.05,.15,'#fff8ea'),(-.20,1.08,.115,'#ffe0a0')):         # weather dials
        disc(g,x,1.66,z,R,'#c98a3a',30); disc(g,x,1.650,z,R*.86,c,30); a=r.uniform(.5,2.4); g.poly([(x-.008*math.sin(a),1.644,z+.008*math.cos(a)),(x+.008*math.sin(a),1.644,z-.008*math.cos(a)),(x+R*.7*math.cos(a),1.644,z+R*.7*math.sin(a))],[(0,1,2),(2,1,0)],'#e2574c'); [g.poly([(x+R*q*math.cos(b+d),1.645,z+R*q*math.sin(b+d)) for q,d in ((.68,-.03),(.80,-.03),(.80,.03),(.68,.03))],[(0,1,2,3),(3,2,1,0)],'#3a3346') for b in [.52*k for k in range(12)]]
    g.box(-2.95,-2.35,.6,1.6,.42,.46,WD); g.box(-2.95,-2.35,.6,1.6,.0,.10,DK); [g.cyl(-2.65,y,.10,.42,.02,DK,8) for y in (.7,1.5)]; g.box(-2.98,-2.94,-1.2,.2,1.25,2.05,'#d9a066')                                           # bench, pinboard with weather maps
    for y,z,w,h,c in ((-.95,1.72,.36,.40,'#a8cfe8'),(-.45,1.80,.30,.28,'#fff8ea'),(-.05,1.62,.26,.42,'#ffe0a0'),(-.55,1.42,.34,.22,'#b8dca8')): g.box(-2.94,-2.93,y-w/2,y+w/2,z-h/2,z+h/2,c); [ring(g,-2.925,y,z,w*q,.006,'#4a6aa8','x',20,5) for q in (.14,.27)]
    for i,(x,z) in enumerate(((-2.62,1.55),(-2.42,1.55))): g.cyl(x,1.64,z,z+.02,.02,'#ffd27a',8)
    P_=[(-2.62+.11*math.cos(a)*k,1.60+.05*math.sin(a),1.56-h) for h,k in ((0,.3),(.10,.9),(.5,1.1),(.72,1.25)) for a in [6.2832*q/20 for q in range(20)]]; g.poly(P_,[(j*20+q,j*20+(q+1)%20,(j+1)*20+(q+1)%20,(j+1)*20+q) for j in range(3) for q in range(20)],'#ffc93a')      # her raincoat
    for x in (-2.72,-2.52): g.cyl(x,1.42,0,.02,.07,'#c07a2c',12); g.cyl(x,1.45,.02,.34,.058,'#ffc93a',14,.066); ball(g,x,1.36,.05,.06,'#ffc93a',10,.8)
    g.box(-3.02,3.02,1.60,1.86,2.60,2.74,DK); [g.box(min(x,x-s*.14),max(x,x-s*.14),-3.6,1.7,2.60,2.74,DK) for x,s in ((3.02,1),(-3.02,-1))]
    for y,z,w,h,c in ((-.30,1.52,.52,.40,'#a8cfe8'),(.32,1.70,.30,.36,'#ffe0a0'),(.34,1.28,.26,.24,'#b8dca8'),(-.92,1.62,.34,.44,'#f3b0a0')):      # the photo wall
        if not photo and y==-.30: continue
        g.box(2.955,3.0,y-w/2,y+w/2,z-h/2,z+h/2,DK); g.box(2.945,2.96,y-w/2+.03,y+w/2-.03,z-h/2+.03,z+h/2-.03,'#fff8ea'); g.box(2.938,2.95,y-w/2+.05,y+w/2-.05,z-h/2+.05,z+h/2-.05,c); g.box(2.934,2.945,y-w/2+.05,y+w/2-.05,z-h/2+.05,z-h*.18,'#6aa552')
    for y,c,h in ((-.44,'#ffc93a',.16),(-.32,'#5a4a6c',.19),(-.18,'#e2574c',.18)) if photo else (): g.box(2.930,2.936,y-.032,y+.032,1.36,1.36+h*.65,c); g.box(2.928,2.936,y-.022,y+.022,1.36+h*.65,1.36+h,'#f3c9a0')
    g.box(2.80,3.0,-1.3,.6,1.02,1.055,WD); [g.cyl(2.90,y,1.055,1.055+h,q,c,14) for y,h,q,c in ((-1.1,.16,.05,'#5fae9f'),(-.95,.10,.06,'#ffc93a'),(.10,.13,.045,'#4a6aa8'),(.45,.17,.05,'#e2574c'))]; leafpot(g,2.90,-.35,1.055,.05,19,'#f7efe0',.08,.16,True)
    for y in (-2.0,-1.75): g.cyl(2.92,y,0,1.7,.014,WD,8); ring(g,2.90,-1.88,1.75,.16,.012,DK,'x',20,6); [g.box(2.895,2.905,-1.88-.15+.05*q,-1.88-.147+.05*q,1.62,1.88,'#e6e0ee') for q in range(1,6)]; g.box(2.78,2.99,-2.2,-1.55,.0,.42,'#d9a066')
    n=70; g.poly([(1.45*math.cos(6.2832*q/n),-.05+1.15*math.sin(6.2832*q/n),.006) for q in range(n)],[tuple(range(n))],'#4a6aa8'); g.poly([(1.28*math.cos(6.2832*q/n),-.05+1.0*math.sin(6.2832*q/n),.009) for q in range(n)],[tuple(range(n))],'#ffe0a0'); g.poly([(1.12*math.cos(6.2832*q/n),-.05+.86*math.sin(6.2832*q/n),.012) for q in range(n)],[tuple(range(n))],'#e2574c')      # round rug
    [g.box(-3,3,y,y+.14,2.56,2.72,DK) for y in (-2.6,-1.2,.2,1.3)]
    leafpot(g,.52,1.76-.12,.98,.045,2,'#5f8fc0',.08,.11); leafpot(g,1.58,1.64,.98,.045,7,'#e2574c',.08,.11)
def table(g):
    n=60; P_=[]                                                                    # round table under a checked cloth that falls in folds
    for z,R,f in ((.765,.0,0),(.765,.56,0),(.760,.60,0),(.70,.615,.012),(.45,.635,.030),(.20,.655,.045)): P_+=[((R+f*math.sin(9*6.2832*q/n))*math.cos(6.2832*q/n),(R+f*math.sin(9*6.2832*q/n))*math.sin(6.2832*q/n),z) for q in range(n)]
    for j in range(5):
        for q in range(n): c='#fff8ea' if ((q//3)%2 if j else (q//3)%2) ^ (j%2) else '#e2574c'; g.poly([P_[k] for k in (j*n+q,j*n+(q+1)%n,(j+1)*n+(q+1)%n,(j+1)*n+q)],[(0,3,2,1) if j else (0,3,2,1)],'#fff8ea' if j==0 else c)
    g.cyl(0,0,0,.72,.05,'#5a3a34',10)
def chair(g,x,y,s):                      # s: +1 back at +x side
    WD='#8a5a4a'; [g.cyl(x+a,y+b,0,.47,.020,WD,8) for a in (-.17,.17) for b in (-.17,.17)]; g.box(x-.21,x+.21,y-.21,y+.21,.45,.49,WD); g.box(x-.19,x+.19,y-.19,y+.19,.49,.525,'#5fae9f'); [g.box(x+s*.19-.018,x+s*.19+.018,y+b-.018,y+b+.018,.47,1.02,WD) for b in (-.17,.17)]; [g.box(x+s*.19-.012,x+s*.19+.012,y-.17,y+.17,z,z+.07,WD) for z in (.66,.80,.94)]
def cup(name,c): return obj(lambda g:(g.cyl(0,0,.0,.012,.026,c,20),g.cyl(0,0,.012,.075,.030,c,20,.044),g.cyl(0,0,.064,.067,.041,'#a8602c',20),ring(g,.052,0,.040,.020,.006,c,'y',14,6)),name)
def bulb1():
    """the single practice bulb; returns (object, emission socket, light)"""
    m,nt=newmat('Glass1'); p=nt.nodes.new('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=T.lin('#e8eef8'); p.inputs['Roughness'].default_value=.06; p.inputs['Metallic'].default_value=.3; p.inputs['Emission Color'].default_value=T.lin('#ffd27a'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(p.outputs[0],o.inputs[0]); n=24; pr=[(.020,.0),(.026,-.025),(.044,-.055),(.054,-.088),(.046,-.125),(.024,-.148),(.003,-.154)]; P_=[(r_*math.cos(6.2832*k/n),r_*math.sin(6.2832*k/n),-z) for r_,z in pr for k in range(n)]; me=bpy.data.meshes.new('B1'); me.from_pydata(P_,[],[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(len(pr)-1) for k in range(n)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); b=link(bpy.data.objects.new('B1',me)); b.visible_shadow=False; c=obj(lambda g:(g.cyl(0,0,-.055,.004,.021,'#c9a46a',16),[ring(g,0,0,z,.022,.004,'#a8803a',n=16,m=5) for z in (-.045,-.030,-.015)],g.cyl(0,0,-.066,-.055,.012,'#3a3346',12)),'B1c'); c.parent=b; l=plamp('B1L',(0,0,.09),0,'#ffd28a',.06,shadow=False); bpy.data.objects['B1L'].parent=b; return b,p.inputs['Emission Strength'],l
def ceiling(n=64,seed=5,keep=.34):
    r=random.Random(seed); pts=[]
    while len(pts)<n:
        x,y=r.uniform(-2.7,2.7),r.uniform(-2.1,1.45); z=r.uniform(1.95,2.42)
        if math.hypot(x,y+.1)<1.15: z=r.uniform(2.12,2.45)
        if all((x-a)**2+(y-b)**2>keep**2*.6 for a,b,_ in pts): pts.append((x,y,z))
    return pts
