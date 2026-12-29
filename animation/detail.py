# Lived-in details for the sets (things and places only; the people stay clean)
from kitchen import *
from station import tuft,rock_at,flower
def ring(g,x,y,z,R,r,c,ax='z',n=24,m=8):
    P_=[]
    for i in range(n):
        a=6.2832*i/n
        for j in range(m): b=6.2832*j/m; q=(R+r*math.cos(b)); u,v,w=q*math.cos(a),q*math.sin(a),r*math.sin(b); P_.append((x+u,y+v,z+w) if ax=='z' else (x+u,y+w,z+v) if ax=='y' else (x+w,y+u,z+v))
    F=[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n) for j in range(m)]; g.poly(P_,F if ax!='y' else [f[::-1] for f in F],c)
def disc(g,x,y,z,r,c,n=24,ry=None): ry=ry or r; g.poly([(x+r*math.cos(6.2832*i/n),y,z+ry*math.sin(6.2832*i/n)) for i in range(n)],[tuple(range(n)),tuple(range(n))[::-1]],c)
def ball(g,x,y,z,r,c,n=14,sz=1.): P_=[(x+r*math.cos(a)*math.cos(b),y+r*math.sin(a)*math.cos(b),z+sz*r*math.sin(b)) for b in (-1.5,-1.,-.5,0,.5,1.,1.5) for a in [6.2832*q/n for q in range(n)]]; g.poly(P_,[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(6) for k in range(n)],c)
def leafpot(g,x,y,z,r,seed,c='#c8574f',h=.10,l0=.16,trail=False):
    q=random.Random(seed); g.cyl(x,y,z,z+h,r*.75,c,16,r); ring(g,x,y,z+h,r,.010,c,n=16,m=6); g.cyl(x,y,z+h-.012,z+h-.008,r*.95,'#4a3430',14)
    for i in range(34):
        a=q.uniform(0,6.28); l=l0*q.uniform(.6,1.3); up=q.uniform(-1.6,-.2) if trail and i%2 else q.uniform(.5,1.2); b=(x+r*.5*math.cos(a),y+r*.5*math.sin(a),z+h); t=(b[0]+l*math.cos(a)*.8,b[1]+l*math.sin(a)*.5,b[2]+l*up); m_=((b[0]+t[0])/2,(b[1]+t[1])/2,(b[2]+t[2])/2+l*.25); s=(-.024*math.sin(a),.024*math.cos(a)); g.poly([b,(m_[0]+s[0],m_[1]+s[1],m_[2]),t,(m_[0]-s[0],m_[1]-s[1],m_[2])],[(0,1,2,3),(3,2,1,0)],q.choice(['#4f8a45','#6aa552','#3f7440','#82b85e']))
def kitchen_more(g):
    r=random.Random(21); WD='#8a5a4a'; DK='#5a3a34'
    [g.box(x,x+.13,-3.4,1.57,2.58,2.72,'#6a4038') for x in (-2.7,-1.35,1.45,2.75)]                                                     # beams
    g.box(.46,1.10,.948,.990,.12,.86,'#e9e4ea'); g.box(.53,1.03,.936,.95,.20,.60,'#3a3346'); g.box(.57,.99,.930,.94,.25,.55,'#5a3a34'); g.box(.53,1.03,.905,.925,.645,.665,'#c9d2dc'); [g.box(x-.012,x+.012,.915,.95,.64,.67,'#c9d2dc') for x in (.55,1.01)]       # oven
    for k in range(3): g.box(.58,.98,.926,.931,.30+.09*k,.306+.09*k,'#c9d2dc')
    for k in range(4): x=.58+.135*k; disc(g,x,.940,.77,.034,'#3a3346',14); g.box(x-.004,x+.004,.934,.940,.77,.80,'#fff8ea')
    g.box(.46,1.02,1.02,1.52,.93,.945,'#3a3346'); [ring(g,x,y,.952,.085,.008,'#6a6478') for x,y in ((.60,1.16),(.87,1.16),(.60,1.40),(.87,1.40))]
    g.cyl(.60,1.38,.955,1.10,.095,'#4a6aa8',24); g.cyl(.60,1.38,1.10,1.115,.10,'#3a5490',24); ball(g,.60,1.38,1.13,.020,'#ffc93a',8); [g.box(.60+s*.095-.02,.60+s*.095+.02,1.365,1.395,1.05,1.07,'#3a3346') for s in (-1,1)]              # pot
    for x,c in ((.74,'#e2574c'),(.80,'#fff8ea')): g.box(x-.036,x+.036,.895,.904,.40,.655,c); [g.box(x-.036,x+.036,.893,.896,z,z+.018,'#4a6aa8' if c!='#e2574c' else '#fff8ea') for z in (.43,.47)]                                       # tea towels
    g.box(-1.02,.34,1.575,1.59,1.075,1.085,'#c9d2dc')
    for i in range(7):                                                              # plates in the rack beside the sink
        x=-1.08+i*.030; P_=[(x+.004*s,1.28+.105*math.cos(a),1.045+.105*math.sin(a)) for s in (-1,1) for a in [6.2832*q/22 for q in range(22)]]; g.poly(P_,[tuple(range(22)),tuple(range(22,44))[::-1]]+[(q,22+q,22+(q+1)%22,(q+1)%22) for q in range(22)]+[((q+1)%22,22+(q+1)%22,22+q,q) for q in range(22)],('#ffffff','#a8cfe8','#ffe0a0')[i%3])
    g.box(-1.12,-.86,1.16,1.40,.93,.945,'#c9d2dc')
    g.box(1.24,1.42,1.32,1.42,.93,1.25,'#ffc93a') if 0 else None
    bx=.16; g.box(bx,bx+.17,1.14,1.21,.93,1.20,'#e2574c'); g.box(bx+.02,bx+.15,1.135,1.141,1.09,1.17,'#fff8ea'); ball(g,bx+.085,1.142,1.01,.045,'#ffc93a',12); g.box(bx+.01,bx+.16,1.134,1.141,.945,.955,'#fff8ea')                       # cereal
    g.cyl(.02+.38,1.12,.93,1.10,.036,'#f4f8ff',16); g.cyl(.40,1.12,1.10,1.15,.036,'#f4f8ff',16,.018); g.cyl(.40,1.12,1.15,1.17,.021,'#4a6aa8',12)                                                                                     # milk
    g.cyl(-1.72,1.24,.93,.95,.05,WD,16,.06); g.cyl(-1.72,1.24,.95,1.01,.06,WD,20,.14); [ball(g,-1.72+x,1.24+y,1.03+z,.048,c,12) for x,y,z,c in ((-.05,0,0,'#e2574c'),(.05,.02,0,'#ffa53a'),(0,-.05,.0,'#8fd06a'),(.01,.03,.055,'#e2574c'))]          # fruit
    g.box(1.24,1.70,1.56,1.585,1.30,1.315,'#c9d2dc') if 0 else None
    for i,(l,c) in enumerate(((.20,'#c9d2dc'),(.24,WD),(.18,'#c9d2dc'),(.22,WD),(.19,'#3a3346'))): x=.52+i*.085; g.cyl(x,1.565,1.60-l+.10,1.70,.007,c,6); (disc(g,x,1.555,1.60-l+.09,.030,c,14,.038) if i%2==0 else g.box(x-.028,x+.028,1.556,1.572,1.60-l+.03,1.60-l+.11,c))
    g.cyl(.47,1.57,1.69,1.70,.006,'#c9d2dc',6); g.box(.46,.92,1.560,1.572,1.695,1.707,'#c9d2dc')                                                       # utensils on a rail
    g.box(1.555,1.72,1.578,1.592,1.27,1.56,'#fff8ea'); g.box(1.555,1.72,1.574,1.592,1.50,1.56,'#e2574c'); [g.box(1.565+.025*(k%6),1.583+.025*(k%6),1.573,1.579,1.465-.032*(k//6),1.485-.032*(k//6),'#e2574c' if k<9 else '#c8c0d4') for k in range(30)]       # calendar: every day so far is red
    for i in range(15):                                                             # bunting under the beam
        x=-2.9+i*.42; z=2.48-.05*math.sin(3.14*((i%5)/4)); g.poly([(x,1.40,z),(x+.17,1.40,z-.005),(x+.085,1.395,z-.17)],[(0,1,2),(2,1,0)],('#e2574c','#ffc93a','#5fae9f','#4a6aa8')[i%4]); g.box(x-.02,x+.42,1.402,1.406,z-.004,z+.004,'#fff8ea')
    leafpot(g,-.86,1.42,1.13,.055,3,'#ffc93a',.09,.13); leafpot(g,.10,1.42,1.13,.050,5,'#5f8fc0',.08,.12); leafpot(g,2.10,1.25,2.02,.085,8,'#5fae9f',.13,.22,True); leafpot(g,-2.05,1.42,2.50,.07,11,'#e2574c',.10,.20,True)
    g.box(2.42,2.72,1.0,1.4,2.02,2.16,'#d9a066'); g.box(2.42,2.72,.995,1.40,2.08,2.10,'#ffe9c0')
    for i in range(11): z=.31+.09*i                                                 # (spacing)
    for y,z,h,w,c in ((-.35,1.55,.42,.52,'#a8cfe8'),(.45,1.70,.34,.30,'#ffe0a0'),(.45,1.28,.30,.30,'#b8dca8'),(-1.25,1.62,.50,.40,'#f3b0a0')): g.box(3.16,3.20,y-w/2,y+w/2,z-h/2,z+h/2,WD); g.box(3.150,3.17,y-w/2+.03,y+w/2-.03,z-h/2+.03,z+h/2-.03,'#fff8ea'); g.box(3.145,3.16,y-w/2+.07,y+w/2-.07,z-h/2+.07,z+h/2-.07,c); g.box(3.140,3.150,y-w*.16,y+w*.06,z-h/2+.07,z+h*.10,'#5a4a6c'); g.box(3.140,3.150,y+w*.08,y+w*.22,z-h/2+.07,z-.02,'#e2574c')      # pictures
    g.box(2.72,3.20,-.10,.70,.70,.74,WD); [g.box(x,x+.05,y,y+.05,0,.70,DK) for x in (2.76,3.12) for y in (-.06,.62)]; g.box(2.84,3.08,.10,.40,.74,.76,'#4a6aa8'); g.box(2.86,3.10,.12,.38,.76,.785,'#ffc93a'); g.cyl(2.95,.56,.74,.83,.036,'#fff8ea',14)       # side table, books, mug
    P_=[(1.55+.62*math.cos(a)*(1+.02*math.sin(40*a)),-.55+.40*math.sin(a),.008) for a in [6.2832*q/80 for q in range(80)]]; g.poly(P_,[tuple(range(80))],'#e2574c'); g.poly([(1.55+.52*math.cos(a),-.55+.32*math.sin(a),.011) for a in [6.2832*q/60 for q in range(60)]],[tuple(range(60))],'#ffe0a0'); g.poly([(1.55+.40*math.cos(a),-.55+.23*math.sin(a),.014) for a in [6.2832*q/60 for q in range(60)]],[tuple(range(60))],'#5fae9f')      # rag rug
    for x,y,rz in ((1.70,.60,.0),): [g.cyl(x+dx,y+dy,0,.60,.018,WD,8) for dx in (-.13,.13) for dy in (-.13,.13)]; g.cyl(x,y,.60,.64,.19,'#ffc93a',24); g.cyl(x,y,.60,.62,.20,WD,24); ring(g,x,y,.25,.165,.010,WD,n=20,m=6)                                    # stool
def cave_more(g,cx):
    r=random.Random(9); glow=[]
    for x,y,s in ((-2.55,.62,1.),(-2.25,.50,.7),(3.85,.45,.9),(4.05,.15,.6),(.62,.62,.55),(-3.9,-.8,.8)):          # crystal clusters
        for k in range(7):
            a=r.uniform(0,6.28); t=r.uniform(.05,.42); h=s*r.uniform(.28,.62); w=s*r.uniform(.035,.07); bx,by=x+.13*s*math.cos(a),y+.10*s*math.sin(a); tx,ty=bx+h*t*math.cos(a),by+h*t*math.sin(a)-.05; c=r.choice(['#6fe3ff','#8fb4ff','#b99aff']); n=6
            P_=[(bx+w*math.cos(6.2832*q/n),by+w*math.sin(6.2832*q/n),.0) for q in range(n)]+[(lp(bx,tx,.8)+w*1.1*math.cos(6.2832*q/n),lp(by,ty,.8)+w*1.1*math.sin(6.2832*q/n),h*.8) for q in range(n)]+[(tx,ty,h)]
            for q in range(n): sh=.55+.45*((q*2)%3)/2; cc=tuple(sh*v for v in T.lin(c)[:3]); g.poly([P_[q],P_[(q+1)%n],P_[n+(q+1)%n],P_[n+q]],[(0,1,2,3)],cc,.55); g.poly([P_[n+q],P_[n+(q+1)%n],P_[2*n]],[(0,1,2)],cc,.55)
    for x,y,n in ((-.55,.30,6),(3.0,.35,5),(-2.9,-.2,5),(.9,-.6,3)):                                                # mushrooms
        for k in range(n): a=r.uniform(0,6.28); d=r.uniform(.02,.20); h=r.uniform(.06,.17); u,v=x+d*math.cos(a),y+d*math.sin(a); R=h*r.uniform(.35,.55); g.cyl(u,v,0,h+.05,R*.24,'#f3e2d0',8,R*.18); P_=[(u+R*q*math.cos(b),v+R*q*math.sin(b),h+.05+R*z) for q,z in ((1.,-.1),(.95,.18),(.6,.48),(.02,.60)) for b in [6.2832*i/14 for i in range(14)]]; g.poly(P_,[(j*14+i,j*14+(i+1)%14,(j+1)*14+(i+1)%14,(j+1)*14+i) for j in range(3) for i in range(14)]+[tuple(range(14))[::-1]],r.choice(['#e2574c','#ffa53a','#7fd8c8']),.12)
    for k in range(34): x=r.uniform(-4.5,4.6); y=r.uniform(-1.8,.8); l=r.uniform(.05,.20) if k%4 else r.uniform(.25,.5); (g.cyl(x,y,-.05,l,.05+l*.13,'#8a7a96',8,.008) if abs(x+1.15)>.65 and abs(x-cx)>.8 else None)      # stalagmites
    for k in range(60): x=r.uniform(-4.6,4.8); y=r.uniform(-2.2,.8); s=r.uniform(.015,.05); rock_at(g,x,y,.03,s,k+300,r.choice(['#8a7a96','#6f6480','#a294ac']))
    for k in range(26): x=r.uniform(-3.4,4.); tuft(g,x,r.uniform(.1,.75),.02,.09,r)                                   # moss tufts
    for k in range(15):                                                             # roots through the roof
        x=r.uniform(-3.4,4.); y=r.uniform(-.8,.7); z=2.9; p=[]; 
        for i in range(9): p.append((x,y,z)); x+=r.uniform(-.05,.05); z-=r.uniform(.04,.13)
        for i in range(8): w=.013*(1-i/8)+.003; a,b=p[i],p[i+1]; g.poly([(a[0]-w,a[1],a[2]),(a[0]+w,a[1],a[2]),(b[0]+w*.8,b[1],b[2]),(b[0]-w*.8,b[1],b[2])],[(0,1,2,3),(3,2,1,0)],'#7a5648')
    sx,sy=.05,-.62; [g.box(sx+a-.022,sx+a+.022,sy-.02,sy+.02,0,.95 if a==0 else .95,'#8a5a4a') for a in (0,)]; g.box(sx-.33,sx+.33,sy-.045,sy-.018,.52,.95,'#d9a066'); g.box(sx-.31,sx+.31,sy-.049,sy-.044,.54,.93,'#ffe9c0')          # his sign: a bolt, crossed out
    g.poly([(sx+.045,sy-.054,.90),(sx-.085,sy-.054,.72),(sx-.005,sy-.054,.72),(sx-.055,sy-.054,.575),(sx+.095,sy-.054,.775),(sx+.012,sy-.054,.775)],[(0,1,2,3,4,5),(5,4,3,2,1,0)],'#ffb01f'); ring(g,sx,sy-.056,.735,.172,.017,'#e2574c','y',36,6); a=.785; L_=.172; g.poly([(sx-L_*.72,sy-.062,.735+L_*.72-.024),(sx-L_*.72+.024,sy-.062,.735+L_*.72),(sx+L_*.72,sy-.062,.735-L_*.72+.024),(sx+L_*.72-.024,sy-.062,.735-L_*.72)],[(0,1,2,3),(3,2,1,0)],'#e2574c')
    lx,ly=-.42,-.78; g.cyl(lx,ly,.02,.06,.075,'#3a3346',16); g.cyl(lx,ly,.06,.23,.052,'#ffd98a',16,.052,.9); g.cyl(lx,ly,.23,.27,.07,'#3a3346',16,.03); [g.cyl(lx+.062*math.cos(a),ly+.062*math.sin(a),.06,.23,.006,'#3a3346',6) for a in (0.4,1.97,3.54,5.11)]; ring(g,lx,ly,.31,.05,.006,'#3a3346','y',16,5)          # lantern
    bx,by=-2.05,-.55; P_=[(bx+u*.44,by+v*.30,.05+.035*math.sin(u*7+v*3)*(1-abs(v)*.4)) for v in (-1,-.5,0,.5,1) for u in [q/6-1 for q in range(13)]]; g.poly(P_,[(j*13+i,j*13+i+1,(j+1)*13+i+1,(j+1)*13+i) for j in range(4) for i in range(12)],'#c8574f'); g.box(bx-.05,bx+.18,by-.02,by+.18,.09,.20,'#4a6aa8'); g.cyl(bx-.24,by-.05,.08,.20,.045,'#ffc93a',14); g.cyl(bx-.24,by-.05,.10,.17,.046,'#fff8ea',14)          # blanket, book, tin
def course_more(g,H_):
    r=random.Random(31); X,Y=-13.,34.; z=H_(X,Y)-.6; g.box(X-6,X+6,Y,Y+5,z,z+3.4,'#fff0dc'); g.box(X-6.1,X+6.1,Y-.1,Y+5.1,z,z+.7,'#c98a7a'); g.poly([(X-6.6,Y-.7,z+3.3),(X+6.6,Y-.7,z+3.3),(X+5.2,Y+2.5,z+5.9),(X-5.2,Y+2.5,z+5.9),(X-6.6,Y+5.7,z+3.3),(X+6.6,Y+5.7,z+3.3)],[(0,1,2,3),(3,2,5,4),(0,3,4),(1,5,2)],'#c8574f'); g.box(X-1.2,X+1.2,Y-.12,Y,z,z+2.5,'#5fae9f')          # clubhouse
    for k in (-4.6,-2.9,2.0,3.7): g.box(X+k,X+k+1.1,Y-.14,Y,z+1.1,z+2.6,'#fff8ea'); g.box(X+k+.12,X+k+.98,Y-.18,Y-.1,z+1.22,z+2.48,'#7fb8e0')
    g.box(X+3.,X+3.8,Y+2,Y+2.8,z+4,z+7,'#c98a7a'); g.cyl(X-7.5,Y,z,z+8,.07,'#fff8ea',8); g.poly([(X-7.5,Y,z+7.9),(X-5.4,Y,z+7.3),(X-7.5,Y,z+6.7)],[(0,1,2),(2,1,0)],'#ffc93a')
    kx,ky=5.4,7.6; z=H_(kx,ky)+.05; c='#fff8ea'; [ring(g,kx+a,ky+b,z+.24,.19,.075,'#3a3346','y',20,8) for a in (-.75,.75) for b in (-.55,.55)]; g.box(kx-1.15,kx+1.15,ky-.55,ky+.55,z+.28,z+.52,c); g.box(kx-1.2,kx-.45,ky-.55,ky+.55,z+.5,z+.92,'#e2574c'); g.box(kx-.2,kx+.45,ky-.5,ky+.5,z+.52,z+.80,'#4a5fa8'); g.box(kx+.42,kx+.56,ky-.5,ky+.5,z+.75,z+1.25,'#4a5fa8'); [g.cyl(kx+a,ky+b,z+.5,z+1.95,.026,'#c9d2dc',8) for a in (-.75,.95) for b in (-.5,.5)]; g.box(kx-1.0,kx+1.15,ky-.62,ky+.62,z+1.93,z+2.02,'#5fae9f'); ring(g,kx-.42,ky-.2,z+1.12,.15,.014,'#3a3346','x',18,6)          # cart
    n=60; path=[(lp(-9,13,q/n),4.4+1.1*math.sin(q*.13)+q*.02) for q in range(n+1)]; g.poly([(x,y+d,H_(x,y+d)+.022) for x,y in path for d in (-.34,.34)],[(2*q,2*q+2,2*q+3,2*q+1) for q in range(n)],'#ead9b4')
    for k in range(46): x=r.uniform(-9,12); y=4.4+1.1*math.sin((x+9)/22*n*.13)+(x+9)/22*n*.02+r.choice((-.42,.42)); rock_at(g,x,y,H_(x,y)+.02,r.uniform(.04,.09),k+500,r.choice(['#c9c0c8','#a8a0a6','#e0d8d0']))
    for k in range(40):                                                             # flowering bushes behind the green
        x=r.uniform(-9,13); y=r.uniform(10.5,13.5); s=r.uniform(.22,.5); z=H_(x,y); c=r.choice(['#4f8f45','#5fa04c','#468440'])
        for _ in range(6): ball(g,x+r.uniform(-1,1)*s*.8,y+r.uniform(-.5,.5)*s,z+s*r.uniform(.3,.8),s*r.uniform(.45,.7),c,9)
        for _ in range(12): a=r.uniform(0,6.28); ball(g,x+s*1.15*math.cos(a),y-.55*s-.12,z+s*r.uniform(.2,1.15),.045,('#ff8fb0','#ffffff','#ffd35a')[k%3],6)
    for k in range(260): x=r.uniform(-7,9); y=r.uniform(-3.4,3.2); (g.poly([(x-.02,y,H_(x,y)+.03),(x+.02,y,H_(x,y)+.03),(x+.02,y+.03,H_(x,y)+.034),(x-.02,y+.03,H_(x,y)+.034)],[(0,1,2,3)],r.choice(['#ffffff','#ffe27a'])) if abs(x-.6)>1.4 else None)          # daisies
    g.cyl(-5.2,8.0,H_(-5.2,8.)+.05,H_(-5.2,8.)+.07,.02,'#8a5a4a',6); g.poly([(.66,-.56,.005),(.70,-.56,.005),(.68,-.55,-.03)],[(0,1,2)],'#e2574c')
def cabin_more(g,ROWS,SX_,Y0,Y1):
    r=random.Random(12)
    for k in range(38): y=Y0+k*.30; [g.poly([(x-.05,y,.009),(x,y-.05,.009),(x+.05,y,.009),(x,y+.05,.009)],[(0,1,2,3)],'#ffc93a' if (k+i)%2 else '#8fa4dc') for i,x in enumerate((-.15,.0,.15))]                          # carpet
    for sx in (-1,1):
        for k in range(9): y=Y0+.3+k*1.25; g.box(min(sx*1.10,sx*1.12) if 0 else min(sx*1.06,sx*1.085),max(sx*1.06,sx*1.085),y+.10,y+.28,1.742,1.765,'#ffe9a0',.8); [g.cyl(sx*(1.30+.10*q),y+.62,1.69,1.71,.022,'#c9d2dc',10) for q in range(3)]; g.box(min(sx*1.22,sx*1.62),max(sx*1.22,sx*1.62),y+.52,y+.72,1.700,1.712,'#b8b0cc')
        for k in range(12): y=Y0+.45+k*.92; g.box(min(sx*1.90,sx*1.925),max(sx*1.90,sx*1.925),y-.15,y+.15,1.36,1.44,'#fff4e4')                                    # window blinds
        g.box(min(sx*1.955,sx*1.90),max(sx*1.955,sx*1.90),Y0,Y1,.86,.90,'#e2574c'); g.box(min(sx*1.955,sx*1.90),max(sx*1.955,sx*1.90),Y0,Y1,.82,.845,'#ffc93a')
    for y in ROWS:
        for x in SX_: g.box(x-.19,x+.19,y+.335,y+.352,.62,.86,'#2c3a6a'); g.box(x-.15,x+.02,y+.345,y+.362,.70,.95,r.choice(['#e2574c','#ffc93a','#5fae9f','#fff8ea'])); g.box(x-.235,x+.235,y+.165,y+.175,.62,.64,'#fff0b0'); g.box(x-.235,x+.235,y+.165,y+.175,.80,.82,'#fff0b0'); g.box(x-.26,x+.26,y-.302,y-.296,.40,.43,'#fff0b0')
    y=Y1-.6; g.box(-.22,.22,Y1-.13,Y1-.09,2.10,2.24,'#4fd08a',.8); [g.box(-.16+.09*k,-.10+.09*k,Y1-.14,Y1-.12,2.13,2.21,'#ffffff',.6) for k in range(4)]; g.cyl(0,Y1-.12,1.42,1.44,.001,'#ffffff',4); disc(g,0,Y1-.115,1.55,.12,'#8fd0ff',20)
    for sx in (-1,1):                                                               # curtains by the galley
        xs=[sx*(.46+.42*q/26) for q in range(27)]; P_=[(x,Y1-.75+.035*math.sin(q*1.15),z) for z in (.05,2.05) for q,x in enumerate(xs)]; F=[(q,q+1,28+q,27+q) for q in range(26)]; g.poly(P_,F+[f[::-1] for f in F],'#e2574c')
    ty=4.9; g.box(-.21,.21,ty,ty+.62,.10,1.0,'#c9d2dc'); g.box(-.19,.19,ty-.012,ty,.16,.52,'#aab4c4'); g.box(-.19,.19,ty-.012,ty,.56,.94,'#aab4c4'); g.box(-.23,.23,ty-.02,ty+.64,1.0,1.03,'#8f9cab'); [g.cyl(x,ty+.10+.12*q,1.03,1.15+.05*(q%2),.032,c,12) for q,(x,c) in enumerate(((-.13,'#e2574c'),(.02,'#5fae9f'),(.14,'#ffc93a'),(-.06,'#fff8ea')))]          # trolley
def plane_more(g):
    for x in (-10.6,9.6):                                                          # doors
        for s in (1,-1): g.box(x-.42,x+.42,*sorted((s*1.70,s*1.775)),-.62,1.02,'#c9d2dc'); g.box(x-.37,x+.37,*sorted((s*1.71,s*1.792)),-.57,.97,'#ffffff'); g.box(x+.18,x+.30,*sorted((s*1.78,s*1.81)),.12,.17,'#8f9cab'); disc(g,x,s*1.80,.52,.13,'#8fd0ff',14,.17)
    for x in (-7.2,-4.,-.8,2.4,5.6): n=48; g.poly([(x+d,1.757*math.cos(6.2832*q/n)*1.0,1.808*math.sin(6.2832*q/n)) for d in (-.018,.018) for q in range(n)],[(q,(q+1)%n,n+(q+1)%n,n+q) for q in range(n)]+[(n+q,n+(q+1)%n,(q+1)%n,q) for q in range(n)],'#d3d8e2')          # panel joints
    for s in (1,-1):
        for k in range(12):                                                         # fan blades
            a=6.2832*k/12; c_,s_=math.cos(a),math.sin(a); g.poly([(4.47,s*5.2+.08*c_,-1.25+.08*s_),(4.47,s*5.2+.46*math.cos(a+.18),-1.25+.46*math.sin(a+.18)),(4.44,s*5.2+.46*math.cos(a+.42),-1.25+.46*math.sin(a+.42))],[(0,1,2),(2,1,0)],'#aab4c4')
        ball(g,4.50,s*5.2,-1.25,.12,'#ffc93a',12); ring(g,4.40,s*5.2,-1.25,.60,.07,'#dfe4ea','x',30,8)
        for u in (.25,.5,.75): y=1.4+13.6*u; x0,x1=lp(-2.8,-3.6,u),lp(3.6,-1.6,u); z=lp(-.8,.75,u)+.14; g.poly([(x0+.05,s*y,z),(x1-.5,s*y,z),(x1-.5,s*(y+.05),z),(x0+.05,s*(y+.05),z)],[(0,1,2,3),(3,2,1,0)],'#aab4c4')
        P_=[(lp(-2.8,-3.6,u)+.9,s*(1.4+13.6*u),lp(-.8,.75,u)+.145) for u in (0.03,.97)]; g.poly([P_[0],P_[1],(P_[1][0]+.06,P_[1][1],P_[1][2]),(P_[0][0]+.06,P_[0][1],P_[0][2])],[(0,1,2,3),(3,2,1,0)],'#aab4c4'); ball(g,-2.6,s*15.05,.72,.12,'#ff4a4a' if s>0 else '#4aff7a',8)
    for x in (13.05,13.42): [g.box(x,x+.05,s*.0-.02 if 0 else min(s*.55,s*1.12),max(s*.55,s*1.12),.18,.86,'#f8f6f2') for s in (1,-1)] if 0 else None
    g.box(3.0,3.5,-.03,.03,1.78,2.18,'#dfe4ea'); g.box(-3.0,-2.6,-.03,.03,1.78,2.10,'#dfe4ea')
