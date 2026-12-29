# Days three to thirty-one: F cave, G golf (strike), GB golf (best round), H plane cabin, HB plane outside.   python day.py <shot> f0 f1 step pct samples outdir
from kit2 import *; from detail import *
SH=sys.argv[1]; N=dict(F=89,G=132,GB=93,H=164,HB=172)[SH]; rn=random.Random(3)
if SH=='F':                              # he hides round the corner; the lightning comes in and turns it
    start((.2,.8,.5),sun=2.2,sky=1.25,scol='#fff0d0',wcol='#6f86c8',hcol='#8f86b0',gcol='#4a4058'); day_sky()
    def nz(x,y,z,a=.42): p=V((x*.75+3,y*.75,z*.75)); return a*(mnoise.noise(p)+.5*mnoise.noise(p*2.3)+.25*mnoise.noise(p*5.1))
    g=G(); g.rock=True; cx,cz,RR=1.75,1.05,1.12
    def sheet(nu,nv,fn,col,keep=lambda p:True,flip=False):
        P_=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; F=[]
        for j in range(nv):
            for i in range(nu): a=j*(nu+1)+i; q=(a,a+1,a+nu+2,a+nu+1); c=sum((V(P_[k]) for k in q),V())/4; F+=([q[::-1] if flip else q] if keep(c) else [])
        for q in F: sh=rn.uniform(.86,1.10); g.poly([P_[k] for k in q],[(0,1,2),(0,2,3)],tuple(k*sh for k in T.lin(col)[:3]))
    sheet(64,30,lambda u,v:(-5+10.5*u,1.0+nz(-5+10.5*u,1,-.3+4.*v),-.3+4.*v),'#8f7f9a',lambda c:math.hypot(c.x-cx,c.z-cz)>RR*.93)
    sheet(64,44,lambda u,v:(-5+10.5*u,-5.5+15.5*v,-.02+.30*nz(-5+10.5*u,-5.5+15.5*v,7)),'#7a6a80')
    sheet(60,36,lambda u,v:(-5+10.5*u,-5.5+6.8*v,2.75+1.5*nz(-5+10.5*u,-5.5+6.8*v,3)-.9*abs(2*u-1)**3),'#6a5a78',flip=True)
    sheet(34,44,lambda u,v:(lambda a,y:(cx+(RR+nz(math.cos(a),y,math.sin(a)+5,.30))*math.cos(a),y,cz+(RR+nz(math.cos(a),y,math.sin(a)+5,.30))*math.sin(a)))(6.2832*u,.85+8.5*v),'#9a8aa0',flip=True)
    for sx,x in ((-1,-4.9),(1,5.0)): sheet(30,18,lambda u,v:(x+sx*-.2+nz(x,-5.5+7*u,4*v),-5.5+7*u,-.3+4*v),'#7f6f8c')
    for x,y,s in ((-.15,.35,.52),(.20,.72,.40),(-.42,.70,.44),(3.35,.2,.55),(3.1,-.9,.30),(-3.6,.2,.62),(-3.0,-.7,.28),(.45,-.1,.20)): rock_at(g,x,y,s*.35,s,int(x*31+y*17)+90,'#8a7a96')
    g.rock=False; g.make('Cave',dmat('DSet'),dink(),0); GB=[]; g=G(); cave_more(g,cx); g.make('CaveBits',dmat('DSet'),dink(),0); plamp('Lan',(-.42,-.95,.35),16,'#ffb45a',.08); plamp('Cry',(-2.4,.1,.6),14,'#6fc8ff',.2); plamp('Cry2',(3.8,-.1,.6),12,'#a08cff',.2)
    g=G(); r=random.Random(2)
    for i in range(16): x=rn.uniform(-4,4); y=rn.uniform(-2.5,.6); l=rn.uniform(.15,.5); g.cyl(x,y,2.70-l,2.95,.012,'#8a7a96',7,.07)      # stalactites
    g.make('Stal',dmat('DSet'),dink(),0)
    he,h2=volt19(False,False),volt19(True,False); BO=boots(0); TZ=1.95; ST=Strike([(cx+.2,8.8,2.4),(cx-.1,.15,1.55),(-1.15,-.55,1.42)],.034,(-.4,-1.3,1.9),500,seed=12); plamp('In',(cx,6.8,1.7),420,'#cfe6ff',.5); plamp('Fill',(-1.6,-3.6,2.2),120,'#ffd2a0',.6)
    pot=obj(lambda g:(g.poly([((.165*math.cos(b)+0)*math.cos(a),.165*math.cos(b)*math.sin(a),.13*math.sin(b)) for b in (0,.35,.7,1.05,1.35) for a in [6.2832*q/28 for q in range(28)]],[(j*28+k,j*28+(k+1)%28,(j+1)*28+(k+1)%28,(j+1)*28+k) for j in range(4) for k in range(28)]+[tuple(range(112,140))],'#e2574c'),g.box(.15,.42,-.018,.018,.0,.03,'#3a3346')),'Pot')
    def frame(f):
        t=f/FPS; u=t-TZ; hit=u>=0; j=damp(u,26,5); v=h2 if hit else he; show(he,not hit); show(h2,hit); pk=ez((t-.55)/.3)*(1-ez((t-1.25)/.25)); br=.8*math.sin(t*7)
        sq=dict(thL=D(.95,.35,-.16),shL=D(.0,.0,-1),thR=D(.95,-.35,-.16),shR=D(.0,.0,-1),ftL=0,ftR=0)
        hug=P(head=(10-8*pk,0,24+34*pk),neck=(6,0,10*pk),spine=(20+br-6*pk,0,10*pk),chest=(10,0,0),uaL=D(.75,.25,-.65),faL=D(.55,-.65,.10),uaR=D(.75,-.25,-.65),faR=D(.55,.65,.0),**sq); zp=P(head=(-12+8*j,5*j,0),spine=(-4,3*j,0),uaL=D(.10,.95,.35+.15*j),faL=D(.2,.7,.75),uaR=D(.10,-.95,.35-.15*j),faR=D(.2,-.7,.75),fiL=0,fiR=0,**sq); aft=P(head=(16,0,14),neck=(6,0,0),spine=(14,0,0),chest=(6,0,0),uaL=D(.25,.35,-1),faL=D(.55,.0,-.6),uaR=D(.25,-.35,-1),faR=D(.55,0,-.6),spL=-4,spR=-4,**sq)
        p=hug if not hit else mixp(zp,aft,ez((u-.42)/.4)); v.set(p,(-1.15,-.42,0),14 if not hit else 8); mood(v,'worried' if t<1.3 else 'smile' if t<1.62 else 'shock' if (not hit or u<.6) else 'flat',blink=1. if .2<t<.3 or 1.02<u<1.12 or 1.4<u<1.5 else 0.)
        wear(BO,v,14); hq=v.h['head'].matrix_world if 0 else None; bpy.context.view_layer.update(); hm=v.h['head'].matrix_world; pot.matrix_world=hm@Matrix.Translation((0,.015,.165))@Matrix.Rotation(math.radians(150),4,'Z')@Matrix.Diagonal((2.05,2.05,2.5,1)) if not hit else Matrix.Translation((-1.15-1.0*min(u,.75),-.42-.5*min(u,.75),max(.10,1.45+1.9*u-5.2*u*u)))@Matrix.Rotation(min(u,.75)/.75*9.42,4,'X')@Matrix.Diagonal((1.6,1.6,1.7,1))
        ST.upd(u,.25); k=ez(f/N); sk=.02*math.exp(-u*7) if hit else 0; c_=V((lp(.10,.02,k)+sk*math.sin(f*2.9),lp(-4.55,-4.2,k),1.22+sk*math.sin(f*4.1))); return c_,look(c_,(lp(.34,.22,k),0,1.12),sk*60*math.sin(f*3.3)),27,4.0,4.
    go(SH,N,frame,[he,h2])
if SH in('G','GB'):
    start((-.55,-.62,.62),sun=4.6,sky=.80,angle=1.,scol='#fff0cf',wcol='#8fc0f8',hcol='#dfe8f0',gcol='#6f8a50'); day_sky(); hz_=lambda X,Y:-.02-.0009*np.maximum(0,Y-4)**1.35+.55*np.sin(X*.11+1.)*np.clip((Y-6)/12,0,1)+1.3*np.sin(Y*.07)*np.clip((Y-14)/20,0,1)
    def gc(c,n): s=np.clip(.5+.5*np.sin(c[:,0]*2.6),0,1)[:,None]; s=np.round(s); f=(np.hypot(c[:,0]-3.2,(c[:,1]-6.5)*.8)<2.6)[:,None]; return np.where(f,hx('#8fd06a'),hx('#5fae4a')*(1-s*.14))
    xs=np.concatenate([np.linspace(-60,-9,40),np.linspace(-8.8,12,150),np.linspace(12.4,70,40)]); ys=np.concatenate([np.linspace(-7,14,150),np.linspace(14.4,90,70)]); gridmesh('Lawn',xs,ys,hz_,gc,dmat('DGround',paint=.05)); g=G(); r=random.Random(6)
    H_=lambda x,y:float(hz_(np.array(x*1.),np.array(y*1.)))
    for _ in range(620): x,y=r.uniform(-7,9),r.uniform(-3.4,11); (tuft(g,x,y,H_(x,y),.07,r) if math.hypot(x-3.2,(y-6.5)*.8)>2.7 and abs(x-.6)+abs(y)>1.2 else None)
    for _ in range(26): x,y=r.uniform(-7,-1.8),r.uniform(1,7); flower(g,x,y,H_(x,y),.13,r)
    lf=dmat('DLeaf'); 
    for i in range(24): x=r.uniform(-34,40); y=r.uniform(17,46); s=r.uniform(2.0,3.6); g.cyl(x,y,H_(x,y)-.3,H_(x,y)+s*1.3,.14*s*.6,'#6a4a40',9); o=rich.leafy('Lf%d'%i,i,lf,3200); o=o if hasattr(o,'location') else link(bpy.data.objects.new('Lf',o)); o.location=(x,y,H_(x,y)+s*1.55); o.scale=(s,)*3
    HX,HY=3.2,6.0; g.cyl(HX,HY,H_(HX,HY),H_(HX,HY)+2.1,.018,'#fff8ea',8); g.cyl(HX,HY,H_(HX,HY)+.004,H_(HX,HY)+.008,.13,'#1d2a1d',20); g.poly([(HX,HY,H_(HX,HY)+2.08),(HX+.62,HY-.05,H_(HX,HY)+1.86),(HX,HY,H_(HX,HY)+1.62)],[(0,1,2),(2,1,0)],'#e2574c')
    g.poly([(-6.0+2.2*math.cos(a)*(1+.18*math.sin(3*a)),8.5+1.2*math.sin(a),H_(-6+2.2*math.cos(a),8.5+1.2*math.sin(a))+.03) for a in [6.2832*q/40 for q in range(40)]],[tuple(range(40))],'#f6e2a8'); course_more(g,H_); g.make('Course',dmat('DSet'),dink(),0)
    gb=G(); gb.cyl(0,0,.25,1.05,.15,'#4a6aa8',20,.17); gb.cyl(0,0,.22,.30,.16,'#ffc93a',20); gb.cyl(0,0,1.0,1.07,.18,'#ffc93a',20)
    for a,c in ((0,'#c9d2dc'),(1.5,'#8f9cab'),(3.,'#e2574c'),(4.4,'#c9d2dc')): x,y=.07*math.cos(a),.07*math.sin(a); gb.cyl(x,y,1.0,1.30+.05*math.sin(a),.010,'#8f9cab',6); gb.cyl(x+.02,y,1.28+.05*math.sin(a),1.36+.05*math.sin(a),.038,c,10)
    bag=gb.make('GBag',dmat('DSet'),dink(),.012); bag.location=(2.05,.75,-.24); bag.rotation_euler=(0,.12,0)
    gm=base('#f0c8a8','#cfc9d8','#cfc9d8','#f7efe0','#e2574c','#5a9478','#ffc93a','#fff8ea','#8a5a4a',vane_hair,None,'Gf',('hood','strings')); unstick(gm); slim(gm,tor=.92,arm=.72,leg=.86,sh=.03); gm.kk=1.26
    hd=gm.h['head']; ct=tn('Gf_CapT','#e2574c','#e2574c')
    for nm,fn in (('Gf_CapHairT',lambda b:bmesh.ops.create_uvsphere(b,u_segments=36,v_segments=20,radius=1.,matrix=Matrix.Translation((0,.02,.185))@Matrix.Diagonal((.300,.305,.140,1)))),('Gf_CapVHairT',lambda b:bmesh.ops.create_uvsphere(b,u_segments=30,v_segments=12,radius=1.,matrix=Matrix.Translation((0,-.270,.175))@Matrix.Rotation(.22,4,'X')@Matrix.Diagonal((.185,.150,.020,1)))),('Gf_CapBHairT',lambda b:bmesh.ops.create_uvsphere(b,u_segments=14,v_segments=10,radius=.026,matrix=Matrix.Translation((0,.02,.330))))): b=bmesh.new(); fn(b); q=H._mesh_obj(nm,b,gm.h['collection']); T.finish(q,nm,ct,(0,0,0),(0,0,0),.007,True,0,hd)
    club=obj(lambda g:(g.cyl(0,0,-.12,.22,.017,'#3a3346',10),g.cyl(0,0,.22,1.10,.008,'#c9d2dc',8),g.box(-.035,.045,-.10,.03,1.06,1.13,'#8f9cab')),'Club'); ball=obj(lambda g:g.poly([(.05*math.cos(a)*math.cos(b),.05*math.sin(a)*math.cos(b),.05*math.sin(b)) for b in (-1.5,-1,-.5,0,.5,1,1.5) for a in [6.2832*q/16 for q in range(16)]],[(j*16+k,j*16+(k+1)%16,(j+1)*16+(k+1)%16,(j+1)*16+k) for j in range(6) for k in range(16)],'#ffffff'),'Ball')
    GX=1.02; he,h2=volt19(False,False),volt19(True,False); BO=boots(0); TZ=3.92; ST=Strike([(-.2,-.2,9.),(-.45,0,1.86)],.055,(-.2,-1.1,2.6),1100,seed=5)
    legs=dict(thL=D(.10,.24,-1),shL=D(-.16,.08,-1),thR=D(.10,-.24,-1),shR=D(-.16,-.08,-1))
    TOP=P(head=(6,0,30),neck=(4,0,10),spine=(10,0,-16),chest=(6,0,-26),uaR=D(.10,-.80,.35),faR=D(.10,.45,.90),uaL=D(.80,-.55,-.10),faL=D(-.10,-.62,.78),fiL=.95,fiR=.95,**legs); ADD=P(head=(26,0,0),neck=(10,0,0),spine=(22,0,0),chest=(8,0,0),uaR=D(.55,-.10,-.9),faR=D(.45,.35,-.9),uaL=D(.55,.10,-.9),faL=D(.45,-.35,-.9),fiL=.95,fiR=.95,**legs); FIN=P(head=(-4,0,-14),neck=(0,0,-6),spine=(-6,0,6),chest=(-4,0,8),uaL=D(.10,.80,.35),faL=D(.10,-.45,.90),uaR=D(.62,.45,.42),faR=D(.05,.45,.95),fiL=.95,fiR=.95,**legs); JOY=P(head=(-14,0,0),spine=(-8,0,0),chest=(-6,0,0),uaL=D(.05,.55,.85),faL=D(.05,.15,1),uaR=D(.05,-.55,.85),faR=D(.05,-.15,1),fiL=.95,fiR=.95,**legs)
    def frame(f):
        t=f/FPS+(TZ+1.55 if SH=='GB' else 0); u=t-TZ; hit=u>=0; j=damp(u,26,5); v=h2 if hit else he; show(he,not hit); show(h2,hit); br=.7*math.sin(t*3)
        t2=f/FPS
        if SH=='G': up=ez((t-1.5)/1.1); p=mixp(ADD,TOP,up); p=mixp(p,TOP,1 if hit else 0); mood(gm,'focus' if u<=.02 else 'shock' if u<1.6 else 'puzzled',blink=1. if 1.1<t<1.2 or 3.0<t<3.1 else 0.)
        else: w=ez((t2-.25)/.22); p=mixp(mixp(TOP,ADD,min(1,w*2)),FIN,max(0,w*2-1)); p=mixp(p,JOY,ez((t2-1.75)/.3)); mood(gm,'focus' if t2<.9 else 'happy' if t2>1.2 else 'puzzled',blink=1. if 1.2<t2<1.3 else 0.)
        hop=.10*abs(math.sin((t2-2.05)*7.5)) if SH=='GB' and t2>2.05 else 0.; pset(gm,p,(GX,.28,hop),20)
        a=rpt(gm,'hand.R',.6); b=rpt(gm,'hand.L',.6)
        if SH=='GB' and t2>1.75: tip=a+V((.25,0,1.)); hold=a
        else:
            ch=gm.q@V((0,0,1)); s_=p['chest'][2]; w_=(math.radians(20)); hold=(a+b)/2; e=TZ if SH=='G' else 0
            sh_=(rpt(gm,'upper_arm.R',0)+rpt(gm,'upper_arm.L',0))/2; dr=(hold-sh_).normalized(); q=ez((t-1.5)/1.1) if SH=='G' else 1-min(1,w*2); q2=0 if SH=='G' else max(0,w*2-1); tip=hold+dr.lerp(V((-.35,.25,.9)),q).lerp(V((.45,.3,.85)),q2).normalized()
        stick(club,hold,tip)
        w_b=0 if SH=='G' else max(0,(t2-.40)/1.25); B0=V((GX-.28,-.52,.05)); H2=V((HX,HY,H_(HX,HY)+.05)); k_=min(1,w_b); ball.location=B0.lerp(H2,k_)+V((0,0,3.4*4*k_*(1-k_)*(1 if k_<1 else 0))); ball.hide_render=k_>=1
        g_=ez((t-2.2)/.4); cal=P(head=(-10*g_,0,-30*g_+8*math.sin(t*1.8)*(1-g_)),neck=(-3*g_,0,-8*g_),spine=(-2+br,0,0),chest=(-2,0,0),uaL=D(.10,.30,-1),faL=D(.35,-.20,-1),uaR=D(.10,-.30,-1),faR=D(.35,.20,-1),spL=8*g_,spR=8*g_,fiL=.5,fiR=.5,**SQ)
        zp=P(head=(-14+8*j,6*j,0),spine=(-6+5*j,3*j,0),uaL=D(.10,.95,.25+.15*j),faL=D(.25,.75,.65),uaR=D(.10,-.95,.25-.15*j),faR=D(.25,-.75,.65),fiL=0,fiR=0,**SQ); aft=P(head=(14,0,-20*(1 if SH=='GB' else 0)),neck=(4,0,0),spine=(8,0,0),chest=(4,0,0),uaL=D(.10,.32,-1),faL=D(.25,.10,-1),uaR=D(.10,-.32,-1),faR=D(.25,-.10,-1),spL=-5,spR=-5,fiL=.5,fiR=.5,**SQ)
        v.set(cal if not hit else mixp(zp,aft,ez((u-.42)/.45)),(-.45,0,.10*max(0,1-u/.22)*(u>0)),0); mood(v,'worried' if t<2.6 else 'proud' if not hit else 'shock' if u<.6 else 'flat',blink=1. if .7<t<.8 or 2.7<t<2.8 or 1.0<u<1.1 or 2.6<u<2.72 or 3.9<u<4.0 else 0.); wear(BO,v,0); ST.upd(u)
        k=ez(f/N); sk=.03*math.exp(-u*7) if hit else 0
        if SH=='G': c_=V((lp(.10,.18,k)+sk*math.sin(f*2.9),lp(-5.1,-4.5,k),lp(.80,.95,k)+sk*math.sin(f*4.1))); return c_,look(c_,(.42,0,lp(1.42,1.45,k)),sk*50*math.sin(f*3.3)),29,4.8,4.
        c_=V((lp(-1.5,-1.75,k),lp(-3.1,-3.4,k),1.50)); return c_,look(c_,(lp(.75,.80,k),2.0,lp(1.40,1.30,k))),29,3.6,5.
    go(SH,N,frame,[he,h2,gm])

def paxs():
    from cast3 import vane_hair,mara_hair
    M_=mum(); A_=dad(); B_=brick(); C_=base('#8a5a40','#241c2c','#241c2c','#5a9478','#3a6a58','#ffe0a0','#3a3f58','#5a3f34','#f7efe0',mara_hair,None,'Pa',('hood','strings')); D_=base('#f0c8a8','#d8d4e4','#d8d4e4','#8a5a9c','#5a3a6c','#f7efe0','#4a4a5c','#5a3f34','#f7efe0',vane_hair,None,'Pb',('hood','strings')); E_=base('#d8a078','#8a4a2a','#8a4a2a','#3f7fb8','#2c5a8a','#f7efe0','#4a4a5c','#5a3f34','#f7efe0',pim_hair,None,'Pc',('hood','strings'))
    for v in (C_,D_,E_): slim(v,tor=.84,arm=.66,leg=.80,sh=.045)
    return [M_,A_,B_,C_,D_,E_]
if SH=='H':                              # 4:43 pm, thirty thousand feet: he stands up and says sorry to everybody
    start((-.75,-.50,.42),sun=1.6,sky=.62,scol='#fff0d8',wcol='#a8c4f0',hcol='#e6dfe8',gcol='#8a7a80'); g=G(); Y0,Y1=-4.2,7.0; prof=[(-1.75,.0),(-1.95,.55),(-1.98,1.15),(-1.86,1.70),(-1.45,2.18),(-.72,2.40),(0,2.42)]; prof+=[(-x,z) for x,z in prof[-2::-1]]; n=22
    P_=[(x,Y0+(Y1-Y0)*k/n,z) for k in range(n+1) for x,z in prof]; m=len(prof); g.poly(P_,[(k*m+i,(k+1)*m+i,(k+1)*m+i+1,k*m+i+1) for k in range(n) for i in range(m-1)],'#f4eee8'); g.box(-1.9,1.9,Y0,Y1,-.06,0,'#4a5a8a'); g.box(-.29,.29,Y0,Y1,0,.006,'#6a7ab0'); [g.box(sx*.30-.012,sx*.30+.012,Y0,Y1,.004,.012,'#fff0b0',.8) for sx in (-1,1)]
    g.box(-1.9,1.9,Y1-.05,Y1,0,2.5,'#cfd8ea'); g.box(-.42,.42,Y1-.09,Y1-.04,0,2.02,'#8a9ac0'); g.box(-.03,.03,Y1-.11,Y1-.06,.05,1.98,'#6a7aa0')
    for sx in (-1,1):
        g.poly([(sx*x,y,z) for y in (Y0,Y1) for x,z in ((1.86,1.70),(1.10,1.72),(1.02,1.86),(1.10,2.14),(1.45,2.18))],[(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(5,6,1,0),(6,7,2,1),(7,8,3,2),(8,9,4,3)],'#e2dcea')
        for k in range(9): y=Y0+.3+k*1.25; g.box(min(sx*1.012,sx*1.03),max(sx*1.012,sx*1.03),y+1.21,y+1.225,1.76,2.12,'#a8a0bc'); g.box(min(sx*1.00,sx*1.03),max(sx*1.00,sx*1.03),y+.5,y+.72,1.80,1.835,'#8f9cab')
        for k in range(12):                                                    # windows full of blue sky
            y=Y0+.45+k*.92; c=[(1.955+.012*0,y+.16*math.cos(a),1.22+.22*math.sin(a)) for a in [6.2832*q/22 for q in range(22)]]; g.poly([(sx*(1.93-.05*abs(p[2]-1.2)),p[1]*1.0+(p[1]-y)*.35,1.22+(p[2]-1.22)*1.28) for p in c],[tuple(range(22)),tuple(range(22))[::-1]],'#ffffff'); g.poly([(sx*(1.915-.05*abs(p[2]-1.2)),p[1],p[2]) for p in c],[tuple(range(22)),tuple(range(22))[::-1]],'#8fd0ff',.9)
    ROWS=[1.25,2.25,3.25,4.25,5.25]; SX_=[-1.42,-.84,.84,1.42]
    for y in ROWS:
        for x in SX_:
            for a,b,c,d,e,f_,cc in ((-.25,.25,-.30,.20,.30,.47,'#4a5fa8'),(-.24,.24,.17,.33,.36,1.10,'#4a5fa8'),(-.17,.17,.13,.31,1.08,1.34,'#5f78c4'),(-.15,.15,.118,.135,1.10,1.32,'#fff8ea')): g.box(x+a,x+b,y+c,y+d,e,f_,cc)
            for q in (-.29,.29): g.box(x+q-.03,x+q+.03,y-.24,y+.20,.62,.67,'#3a3f58')
            g.box(x-.2,x+.2,y-.15,y+.2,.05,.30,'#8f9cab')
    cabin_more(g,ROWS,SX_,Y0,Y1); g.make('Cabin',dmat('DSet'),dink(),0); [plamp('Cei%d'%i,(0,y,2.28),34,'#fff2e0',.5) for i,y in enumerate((-2.2,.6,3.0,5.6))]; plamp('Key',(-1.2,-2.6,1.9),34,'#fff0dc',.5)
    clk=wall_clock(0,2.19,6.93,.14) if 0 else None; PX=paxs(); SEAT=[(-.84,1.25,8),(.84,1.25,-8),(1.42,2.25,-14),(-1.42,1.25,12),(.84,2.25,-6),(-.84,2.25,8)]
    he=volt19(False,False); BO=boots(0); wt=obj(lambda g:(g.cyl(0,0,-.10,.10,.036,'#ffc93a',12)),'X'); wt.hide_render=True
    def frame(f):
        t=f/FPS; br=.6*math.sin(t*3.2); a=ez((t-.15)/.45); b=ez((t-2.1)/.35); c=ez((t-4.3)/.35); e=ez((t-5.7)/.3)
        sit=P(head=(20,0,0),spine=(16,0,0),uaL=D(.2,.3,-1),faL=D(.7,-.2,-.3),uaR=D(.2,-.3,-1),faR=D(.7,.2,-.3),thL=D(.7,.16,-.5),shL=D(-.3,.05,-1),thR=D(.7,-.16,-.5),shR=D(-.3,-.05,-1)); hands_=P(head=(6,0,14*math.sin(t*1.3)),neck=(3,0,0),spine=(3+br,0,0),chest=(2,0,0),uaL=D(.30,.28,-1),faL=D(.62,-.62,.42),uaR=D(.30,-.28,-1),faR=D(.62,.62,.42),spL=5,spR=5,fiL=.30,fiR=.30,**SQ); opn=P(head=(-2,8*math.sin(t*2.2),18*math.sin(t*1.3)),spine=(1+br,0,0),chest=(0,0,0),uaL=D(.22,.62,-.85),faL=D(.62,.50,.10),uaR=D(.22,-.62,-.85),faR=D(.62,-.50,.10),spL=10,spR=10,fiL=.1,fiR=.1,**SQ); bow=P(head=(18,0,0),neck=(8,0,0),spine=(30,0,0),chest=(8,0,0),uaL=D(.25,.22,-1),faL=D(.20,-.10,-1),uaR=D(.25,-.22,-1),faR=D(.20,.10,-1),**SQ); wat=P(head=(24,0,16),neck=(6,0,8),spine=(4,0,0),uaL=D(.42,.34,-.8),faL=D(.62,-.70,.34),uaR=D(.05,-.32,-1),faR=D(.15,-.10,-1),**SQ)
        p=mixp(sit,hands_,a); p=mixp(p,opn,b); p=mixp(p,bow,c); p=mixp(p,wat,e); he.set(p,(0,.10,0),0); mood(he,'worried' if t<2.3 else 'shy' if t<4.2 else 'guilty',blink=1. if .9<t<1. or 2.9<t<3.0 or 4.45<t<5.4 else 0.); wear(BO,he,0)
        for i,(v,(x,y,ry)) in enumerate(zip(PX,SEAT)):
            tn_=ez((t-.45-.12*i)/.25); ls=ez((t-2.3-.1*i)/.3); lk=math.degrees(math.atan2(x,y-.1))*.6
            q=P(head=(lp(14,-2,tn_)+(6 if i==2 else 0)*ls,(10 if i%2 else -8)*ls,-lk*tn_-ry),neck=(3,0,0),spine=(-3+.6*math.sin(t*2+i),0,0),thL=D(1,.16,-.06),shL=D(.05,.02,-1),thR=D(1,-.16,-.06),shR=D(.05,-.02,-1),uaL=D(.30,.36,-1),faL=D(1,.05,-.12),uaR=D(.30,-.36,-1),faR=D(1,-.05,-.12)); kk=v.kk; pset(v,q,(x,y-.05,.60-.93*kk),ry,ground=False) if v.kk!=1 else rset(v,q,(x,y-.05,.60-.93),ry,ground=False); mood(v,('shock' if i in (0,2,5) else 'worried') if t>2.4+.1*i else ('puzzled' if t>.5+.12*i else 'calm'),blink=1. if (t*1.0+i*.37)%2.3<.09 else 0.)
        k=ez(f/N); tr=.006*math.sin(f*1.7); c_=V((lp(.42,.20,k),lp(-3.3,-2.35,k),lp(1.45,1.55,k)+tr)); return c_,look(c_,(0,.6,lp(1.20,1.36,k)+tr*.5),1.2*math.sin(t*.8)),lp(27,29,k),lp(3.4,2.5,k),4.
    go(SH,N,frame,[he]+PX)
if SH=='HB':                             # from outside: 4:44, and an airliner that is suddenly fully charged
    KEY=start((-.45,-.75,.48),sun=4.2,sky=.85,angle=1.,scol='#fff0cf',wcol='#8fc0f8',hcol='#dfe8f0',gcol='#b8c8e0'); day_sky(); g=G(); m=40
    pr=[(-15.5,.25,.30,1.15),(-13.,.75,.85,.75),(-9.,1.45,1.55,.25),(-5,1.75,1.80,0),(8,1.75,1.80,0),(11,1.62,1.62,-.08),(13,1.25,1.20,-.25),(14.4,.70,.65,-.45),(15,.10,.10,-.55)]; X=[]
    for (a,ra,za,ca),(b,rb,zb,cb) in zip(pr,pr[1:]):
        for q in range(8): k=q/8; X.append((lp(a,b,k),lp(ra,rb,ez(k)),lp(za,zb,ez(k)),lp(ca,cb,ez(k))))
    X.append(pr[-1]); P_=[(x,ry*math.cos(6.2832*q/m),zc+rz*math.sin(6.2832*q/m)) for x,ry,rz,zc in X for q in range(m)]
    for i in range(len(X)-1):
        for q in range(m): a=6.2832*(q+.5)/m; s=math.sin(a); c='#e2574c' if -.22<s<-.02 else '#ffc93a' if -.32<s<=-.22 else '#c9d2dc' if s<-.55 else '#f8f6f2'; c='#2c3a5a' if 13.2<X[i][0]<13.9 and .25<s<.85 else c; ids=[i*m+q,i*m+(q+1)%m,(i+1)*m+(q+1)%m,(i+1)*m+q]; g.poly([P_[k] for k in ids],[(0,3,2,1)],c)
    def slab(g,pts,th,c): n=len(pts); g.poly([(x,y,z+d) for d in (-th,th) for x,y,z in pts],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],c)
    for s in (1,-1):
        w=[(3.6,s*1.4,-.9),(-1.6,s*15,.7),(-3.6,s*15,.75),(-2.8,s*1.4,-.8)]; slab(g,w if s<0 else w[::-1],.13,'#dfe4ea'); w=[(-1.7,s*14.9,.7),(-3.3,s*15.3,2.5),(-4.2,s*15.3,2.5),(-3.6,s*14.9,.75)]; slab(g,w if s<0 else w[::-1],.06,'#e2574c'); w=[(-12.2,s*.5,.95),(-14.8,s*5.6,1.5),(-15.9,s*5.6,1.5),(-15.,s*.4,1.0)]; slab(g,w if s<0 else w[::-1],.08,'#dfe4ea')
        for y in (5.2,): E=[(-.6+2.2,.62),(-.4+2.2,.80),(1.2+2.2,.84),(2.2+2.2,.66),(2.25+2.2,.52)]; Q=[(x,s*y+r_*math.cos(6.2832*q/20),-1.25+r_*math.sin(6.2832*q/20)) for x,r_ in E for q in range(20)]; g.poly(Q,[(j*20+q,(j+1)*20+q,(j+1)*20+(q+1)%20,j*20+(q+1)%20) for j in range(4) for q in range(20)],'#4a6aa8'); g.poly(Q[80:],[tuple(range(20))],'#2a2350'); g.box(1.6,4.2,s*y-.1,s*y+.1,-.7,.0,'#c9d2dc')
    f_=[(-11.2,0,1.3),(-14.6,0,6.0),(-16.4,0,6.0),(-15.6,0,1.2)]; g.poly([(x,d,z) for d in (-.12,.12) for x,y,z in f_],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)],'#e2574c'); g.poly([(x,-.14,z) for x,z in ((-13.9,5.4),(-14.9,3.8),(-14.2,3.75),(-15.2,2.0),(-13.0,4.1),(-13.7,4.15),(-13.2,5.4))],[tuple(range(7)),tuple(range(7))[::-1]],'#ffc93a')
    plane_more(g); pln=g.make('Plane',dmat('DSet'),dink(),.05); W_=[]
    for i in range(26):
        x=-9.6+i*.80; mm,e=glowmat('Win%d'%i,'#8ff0ff',1.); h=G(); [h.poly([(x+.15*math.cos(a),s*1.795,.42+.22*math.sin(a)) for a in [6.2832*q/14 for q in range(14)]],[tuple(range(14)),tuple(range(14))[::-1]],'#ffffff') for s in (-1,1)]; me=bpy.data.meshes.new('Win'); me.from_pydata(h.v,[],h.f); me.materials.append(mm); o=link(bpy.data.objects.new('Win',me)); o.parent=pln; W_.append(e)
    ST=Strike([(6,-3,46),(2,0,2.2)],.32,(2,-9,7),60000,seed=9); arcs=[bolt3(60+i,(-12+i*5.6,-1.9,-.6+.5*(i%2)),(-7.5+i*5.6,-1.9,.9-.6*(i%2)),.045,2) for i in range(5)]; [setattr(o,'parent',pln) for o in arcs]
    cl=bpy.data.images.load(photo.TX+'pk/clouds.png') if 0 else None; g=G(); r=random.Random(4); pf=[]
    mp=bpy.data.materials.new('Puff'); mp.use_nodes=True; b_=mp.node_tree.nodes['Principled BSDF']; b_.inputs['Base Color'].default_value=(.80,.86,.96,1); b_.inputs['Roughness'].default_value=1; b_.inputs['Emission Color'].default_value=T.lin('#cfe2ff'); b_.inputs['Emission Strength'].default_value=.06
    for i in range(26):                                                        # cloud banks sliding past below
        bm=bmesh.new(); big=r.uniform(9,20)
        for _ in range(13): a=r.uniform(0,6.28); d=r.uniform(0,1)**.6; rr=big*r.uniform(.22,.48)*(1.1-.5*d); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=rr,matrix=Matrix.Translation((big*d*math.cos(a)*1.7,big*d*math.sin(a),rr*.55*(1-d*.5)))@Matrix.Diagonal((1.15,1,.80,1)))
        me=bpy.data.meshes.new('Puff'); bm.to_mesh(me); me.materials.append(mp); o=link(bpy.data.objects.new('Puff',me)); q=o.modifiers.new('R','REMESH'); q.mode='VOXEL'; q.voxel_size=big*.050; q.use_smooth_shade=True; q=o.modifiers.new('S','SMOOTH'); q.iterations=5; q.factor=.6
        for sz,st in ((.34,.20),(.13,.085)): tx=bpy.data.textures.new('ct','CLOUDS'); tx.noise_scale=big*sz; tx.noise_depth=2; q=o.modifiers.new('D','DISPLACE'); q.texture=tx; q.texture_coords='LOCAL'; q.strength=big*st; q.mid_level=.45
        o['x']=r.uniform(-170,170); o['y']=r.uniform(18,170); o['z']=-17-r.uniform(0,10)-.10*o['y']; pf.append(o)
    TS=.55; TG=5.15
    def frame(f):
        t=f/FPS; u=t-TS; k=f/N; zz=t-TG; sq=ez((zz+.45)/.45)*(1 if zz<0 else 0); dx=0 if zz<0 else 26*zz+330*zz*zz; bob=.35*math.sin(t*1.1); j=damp(u,20,4)
        pln.location=(-1.6*sq+dx,0,bob+.8*j); pln.rotation_euler=(math.radians(2*math.sin(t*.9)+7*j),math.radians(-2-5*(1 if zz>0 else 0)*ez(zz/.2)),0); pln.scale=(1-.05*sq+(.35*ez(zz/.15) if zz>0 else 0),1+.03*sq,1+.03*sq); lit=max(0,(u-.55)/2.4)*26
        for i,e in enumerate(W_): e.inputs[1].default_value=(.25 if u<0 else (6 if (u<.2) else .15) if i>lit else 2.2+.8*math.sin(f*1.3+i)+(9 if i>lit-1.2 and lit<27 else 0)); e.inputs[0].default_value=T.lin('#8fb8d8') if u<0 else T.lin('#2fc4ff')
        for i,o in enumerate(arcs): o.hide_render=not(u>.12 and (f//2*7+i*3)%5<(2 if zz<-.6 else 3))
        ST.upd(u,.29); [setattr(o,'location',V((((o['x']-t*(34 if zz<0 else 34)-(max(0,zz)*120)+170)%340)-170,o['y'],o['z']))) for o in pf]
        sk=.5*math.exp(-u*6)*(u>0)+.25*math.exp(-max(0,zz)*4)*(zz>0); c_=V((lp(9,4,ez(k))+sk*math.sin(f*2.9),-31,lp(2.5,3.4,k)+sk*math.sin(f*4.1))); tx=min(dx*.10,14) if zz>0 else 0; return c_,look(c_,(lp(1.0,0,ez(k))+tx,0,1.5+bob*.3),sk*3*math.sin(f*3.3)),31,30,16.
    go(SH,N,frame,[])
