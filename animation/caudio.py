import re; _s=open('/root/w/proj/demo/audio.py').read()
import sys; sys.path.insert(0,'/root/w/proj/audio')
D=dict(A=138/24,B=106/24,C=84/24,X=108/24,D=174/24,E=96/24,F=100/24,G=96/24)
hd=_s[_s.index('import numpy'):_s.index('w=np.stack(')]; hd=re.sub(r'D=dict\([^)]*\); ','',hd); exec(hd)
mu=_s[_s.index('M=L.Bus(DUR)'):_s.index('ost(0,1.28')]; 
a,b,c,d,e,f,g=[T[k] for k in 'ABCDEFG']; END=DUR; x_=T['X']
w=np.stack([L.norm(L.bp(L.pink(DUR),160,900)) for _ in range(2)],1); B.bed(w,0,g,.05,.4,.05)
rumble(g,.34,0,2.,.05)
def crowd(t0,t1,gn,n):       # running feet passing by, left and right
    for _ in range(n):
        s=rng.uniform(t0-.5,t1-.4); p=rng.uniform(-.9,.9); per=rng.uniform(.26,.31); q0=rng.uniform(.5,1)
        for k in range(rng.integers(5,10)):
            t=s+k*per
            if t0<=t<t1-.1: put(step(gn*q0*np.sin(np.pi*(k+1)/11),k),t,1,p,rev=.15)
def scream(t0,d_,gn): y=L.babble(d_,n_voices=30,dist_lp=2300); y=np.asarray(y); y=y.mean(1) if y.ndim>1 else y; y=L.norm(y); put(y*L.env(len(y),.25,.3),t0,gn,0,rev=.3,width=1)
def siren(t0,d_,gn,pan): t=L.tt(d_); fr=720+230*signal.sawtooth(2*np.pi*.42*t,.5); y=L.bp(signal.square(2*np.pi*np.cumsum(fr)/SR),500,2100); put(L.norm(y)*L.env(len(y),.5,.5),t0,gn,pan,rev=.6,width=1)
crowd(a,b,.30,34); crowd(c,x_,.42,26); crowd(x_,d,.28,28); crowd(d,d+2.6,.13,10); scream(a,b-a,.16); scream(c,d-c+1.2,.12); siren(a+.2,5.2,.045,-.5); siren(c,5.5,.04,.5); siren(d+1,5.5,.02,-.3)
for k in range(5): put(L.beep(1240,.07,False),a+.15+k,.045,.6)
r2=np.random.default_rng(21)
for i in range(17):
    t0=.05+i*.098+r2.uniform(0,.05); [r2.uniform() for _ in range(6)]; pn=.7*(-1)**i
    put(L.whoosh(.62,500,4200,.75),b+t0,.26,np.linspace(pn,pn*.2,6)); put(L.impact(1.1,58+4*(i%4),.7,.8),b+t0+.62,.40+.02*i,pn*.3,rev=.35)
put(L.debris(1.6,60,200,2600),b+1.2,.3,rev=.3,width=1); put(L.whoosh(1.7,70,600,.5,2),b+2.45,.6,width=1); put(L.whoosh(.34,400,6000,.85),b+2.22,.75); put(L.impact(1.6,40,.5,.9),b+2.52,.55,rev=.4); put(L.whoosh(1.9,120,1500,.5,1.8),a+.8,.55,width=1); put(L.whoosh(1.6,150,1500,.4),x_-.05,.40,width=1); put(L.whoosh(1.15,140,5200,.92,1.6),f+2.78,.75,width=1)
# Volt's calm steps (two per 1 s cycle)
cy=1.02/.85
for q0,q1,gn in ((c,x_,.62),(x_,d,.40),(d,e,.26),(e,f,.20),(f,f+2.6,.20)):
    for k in range(20):
        t=q0+(-.1+k/2)*cy+.02
        if q0<=t<q1-.05: put(step(gn,k),t,1,.06*(-1)**k)
for q,z in ((.45,0),(2.55,1),(4.6,2)): put(L.swish(.16,2600),d+q-.03,.35,-.4); put(L.thump(.35,95,14,.9),d+q+.10,.70,-.35); put(L.latch(.6),d+q+.11,.16,-.35)
y=L.norm(L.hp(L.noise(3.4),2600)*(.5+.5*rng.random(int(SR*3.4/300)+1).repeat(300)[:int(SR*3.4)])); put(y*L.env(len(y),1.2,.3),e+.7,.10,.25,rev=.1); zap(1.9,.30,e+2.0,45,.3); zap(3.0,.12,f+.2,30)
put(L.swish(.25,1800),f+1.22,.20); put(L.riser(2.6,140,6500),f+1.55,.42,width=1); put(L.reverse(L.norm(L.bp(L.noise(1.2),400,7000)*L.edecay(1.2,4))),g-1.2,.30,width=1)
put(L.impact(2.6,36,1.,1.),g,.9,rev=.45); zap(.5,.8,g+.52,160); put(L.norm(L.bp(L.noise(.12),500,9000)*L.edecay(.12,35)),g+.56,1.0); put(L.impact(3.0,30,1.,1.2),g+.60,1.35,rev=.5); put(L.norm(L.lp(L.brown(2.8),380)*L.edecay(2.8,1.4)),g+.62,.8,rev=.4,width=1)
for k in range(4): put(L.ratchet(.09) if 0 else L.beep(900+k*0,.03,False),g+1.70+k*.075,.12)
sfx=B.render(1.5,.42,.02,(.23,.08)); exec(mu)
# music: tense strings, a sneaky pizzicato tune for Volt, cut dead before the title
M.put(pad([38,45,50,53],b-a+.3,1300,1.,.3),a,.40,rev=.3); drums(a+.6,b,.20); ost(a+.6,b,38,.11); M.put(brass([38,45,50,57],2.2,1800),b,.38,rev=.4); drums(b,b+2.6,.34); ost(b,b+2.6,50,.13); M.put(pad([34,41,46,49],2.0,900,.2,.4),b+2.65,.45,rev=.3)
tune=[62,None,65,None,69,68,69,None,62,None,65,None,61,None,57,None]; bt=60/126/2; n=0; t=c+.15
while t<f-.15:
    q=tune[n%16]; k=(n//16)%2
    if q and not (e+1.65<t<e+2.05): M.put(pl(q-(0 if k==0 else 0),.18),t,.30,.2,rev=.25)
    if n%4==0: M.put(pl(38 if (n//8)%2==0 else 33,.25),t,.38,-.1,rev=.2)
    if n%4==2: M.put(pl(50,.12),t,.13,-.3,rev=.2)
    t+=bt; n+=1
M.put(pad([38,45,50,52],2.6,1500,1.4,.05),f+1.1,.50,rev=.3)
M.put(brass([26,38,45,50],3.2,1500),g+.60,.60,rev=.5); M.put(brass([50,57,62,65],2.6,3200),g+.62,.42,rev=.5); M.put(pad([50,57,62,65],3.2,2200,.2,1.4),g+.65,.40,rev=.4); M.put(tk(1,50,1.6),g+.60,.6,rev=.4)
mus=M.render(1.8,.5,.02,None); N_=min(len(mus),len(sfx)); mus,sfx=mus[:N_],sfx[:N_]; t=np.arange(N_)/SR
mix=sfx*.62+mus*.85; mix*=(1-.93*((t>g+.30)&(t<g+.515)))[:,None]; k=np.ones(N_); m=int(.5*SR); i1=min(N_,int(END*SR)); k[i1-m:i1]=np.cos(np.linspace(0,np.pi/2,m)); k[i1:]=0; mix=(mix*k[:,None])[:i1]
mix=np.tanh(mix*1.15); mix*=.89/np.abs(mix).max(); sf.write('/root/w/proj/demo/cold/mix.wav',mix,SR,subtype='PCM_24')
print(round(DUR,2),{k:round(20*np.log10(np.sqrt((mix[int(T[k]*SR):int((T[k]+D[k])*SR)]**2).mean())),1) for k in D})
