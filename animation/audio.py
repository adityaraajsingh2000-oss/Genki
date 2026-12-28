import sys; sys.path.insert(0,'/root/w/proj/audio')
import numpy as np, soundfile as sf, sfxlib as L
from sfxlib import SR; from scipy import signal
D=dict(A=2.6,B=1.8,C=1.7,D=2.5,E=1.3,F=2.25,G=1.35,H=1.0,I=.95,J=2.05,K=2.4); T={}; x=0
for k,v in D.items(): T[k]=x; x+=v
DUR=x; B=L.Bus(DUR); rng=np.random.default_rng(4); put=B.put
def steps(v,t0,t1,off):
    ph=0;o=[];t=0;dt=1/480
    while t<t1-t0:
        q=ph+v(t)*dt/(1.5+.13*v(t))
        if int((q+off)*2)>int((ph+off)*2): o.append(t0+t)
        ph=q;t+=dt
    return o
def step(g,k): return L.norm(L.thump(.16,95+9*(k%2),26,.8)+.5*L.bp(L.noise(.16),900,5200)*L.edecay(.16,55),.9)*g
def launch(at,g=1.):
    put(L.impact(1.5,44,.7,.9),at,.95*g,rev=.35); put(L.whoosh(1.0,300,6500,.12,1.5),at,.75*g,rev=.3,width=1); put(L.lp(L.brown(.9),700)*L.edecay(.9,4),at,.18*g); put(L.debris(1.1,45,300,3200),at+.10,.30*g,rev=.25,width=1)
def zap(d,g,at,dens=60,pan=0.):
    n=int(SR*d); t=L.tt(d); y=np.zeros(n)
    for _ in range(int(dens*d)):
        i=rng.integers(0,max(1,n-2400)); m=int(rng.uniform(200,2200)); y[i:i+m]+=rng.standard_normal(m)*np.exp(-np.arange(m)/m*6)*rng.uniform(.3,1)
    hum=signal.sawtooth(2*np.pi*(98+3*np.sin(t*31))*t)*(.5+.5*rng.random(n//480+2).repeat(480)[:n]); y=L.hp(y,1100)+.35*L.bp(hum,180,2600); put(L.norm(y)*L.env(n,.04,.08),at,g,pan,rev=.22,width=1)
def rumble(d,g,at,a=.4,r=.3): y=L.norm(L.lp(L.brown(d),260)+.35*L.bp(L.pink(d),200,1800)*.6); put(y*L.env(len(y),a,r,1.5),at,g,rev=.1,width=1)
w=np.stack([L.norm(L.bp(L.pink(DUR),180,900)) for _ in range(2)],1); B.bed(w,0,DUR,.045,.3,.8)
# --- A run-up, tuck, launch
for k,t in enumerate(steps(lambda t:9.5+4*min(1,t/.6),0,1.0,.30)): put(step(.30+.05*k,k),t+.02,1,.25-.05*k)
AL=1.30; put(step(.8,0),1.03); put(L.whoosh(.26,200,1200,.8),AL-.26,.35); launch(AL,1.); put(L.whoosh(1.2,250,2600,.2),AL+.1,.5,np.linspace(.1,-.3,8))
# --- B landing
b=T['B']; put(L.whoosh(.32,300,5000,.92),b-.06,.7); put(L.impact(1.9,38,.9,1.),b+.26,1.05,rev=.4); put(L.debris(1.3,70,250,3000),b+.30,.5,rev=.25,width=1); put(L.whoosh(.7,200,1500,.15),b+.28,.4); put(L.swish(.3,1500),b+1.0,.25)
# --- C foot taps, then the meteor appears
c=T['C']
for k in range(3): put(step(.22,k),c+.07+k/3.2,1,-.2)
put(L.glint(1.0,2600),c+.78,.5,.35,rev=.5); put(L.whoosh(.9,120,1400,.6),c+.6,.45,.3); rumble(T['F']-c-.6,.30,c+.6,2.2,.2)
# --- D face
d=T['D']; put(L.swish(.2,3000),d+.55,.32); put(L.drip(1300,.14),d+.82,.5,-.25,rev=.4); put(L.pitch(L.drip(900,.16),1.25),d+1.0,.28); put(L.sparkle(.9,2400,7),d+1.38,.42,rev=.45); put(L.swish(.22,2600),d+1.40,.45); [put(L.thump(.12,150,30,.3),d+x,.16) for x in (1.82,2.14)]
# --- E meteor
e=T['E']; rumble(1.5,.95,e-.05,.12,.2); put(L.whoosh(1.45,120,3200,.6,2.2),e-.05,.85,np.linspace(-.7,.4,8),rev=.25); put(L.norm(L.bp(L.noise(1.35),700,5000)*(.4+.6*rng.random(int(SR*1.35/240)+1).repeat(240)[:int(SR*1.35)])),e,.17,-.3)
# --- F sprint and leap
f=T['F']; put(L.creak(.2,200,900),f+.02,.12); put(step(.7,1),f+.26); put(L.whoosh(.4,250,2500,.3),f+.24,.45)
for k,t in enumerate(steps(lambda t:21*(1-np.exp(-t/.34)),f+.26,f+1.60,.02)): put(step(min(.75,.42+.05*k),k),t,1,-.3+.06*k)
put(L.whoosh(1.5,250,2300,.8,1.8),f+.3,.42,width=1); put(step(.9,0),f+1.61); put(L.whoosh(.24,200,1200,.8),f+1.62,.35); launch(f+1.86,1.1)
# --- G / H lightning charge
g=T['G']; h=T['H']; put(L.whoosh(1.4,300,1800,.5,2),g-.1,.45,width=1); zap(1.05,.42,g+.3,45,-.2); zap(1.0,.75,h,110); put(L.riser(2.1,180,7000),g+.25,.50,width=1); tt_=L.tt(1.9); put(np.sin(2*np.pi*np.cumsum(70*2**(tt_*1.7))/SR)*L.env(len(tt_),1.2,.03),g+.45,.26)
# --- I the punch
i=T['I']; HIT=i+.36; put(L.whoosh(.40,300,7000,.95),i-.02,.85,np.linspace(-.6,0,6)); put(L.whoosh(.40,90,900,.95,2),i-.02,.6,.4)
put(L.impact(2.2,34,1.,1.),HIT,1.35,rev=.35); put(L.norm(L.bp(L.noise(.09),500,9000)*L.edecay(.09,40)),HIT,1.0); put(L.tension_hit(1.2,48),HIT,.5); zap(.60,.70,HIT+.04,150); put(L.debris(.6,160,200,2600),HIT+.05,.6,.2); put(L.reverse(L.impact(.5,60,.6,.8)),i+.95-.5,.5)
# --- J explosion
j=T['J']; put(L.impact(3.2,27,1.,1.2),j,1.5,rev=.5); put(L.norm(L.lp(L.brown(3.0),420)*L.edecay(3.0,1.35)),j,1.0,rev=.3,width=1); put(L.norm(L.bp(L.pink(2.4),150,4200)*L.edecay(2.4,2.3)),j+.01,.8,rev=.35,width=1); put(L.glass_shatter(1.6,110),j+.08,.22,.2,rev=.4); put(L.debris(2.0,70,180,2200),j+.25,.55,rev=.4,width=1); put(L.whoosh(1.3,100,1900,.18,2),j+.05,.7,width=1)
# --- K landing, hero beat
k=T['K']; put(L.whoosh(.34,300,4200,.92),k-.02,.55); put(L.impact(1.5,44,.7,.9),k+.30,.8,rev=.35); put(L.debris(1.0,45,300,3200),k+.33,.35,rev=.25,width=1); put(L.swish(.25,2800),k+.72,.45); zap(1.05,.22,k+.74,35,-.15); put(L.sparkle(1.0,2600,8),k+.86,.38,rev=.5)
for q in range(5): put(L.whoosh(.9,300,1500,.5),k+.3+q*.33,.10,(-.7+.35*q))
sfx=B.render(1.5,.42,.02,(.23,.08))
# ------------------------------------------------------------------ music (original, D minor -> D major)
M=L.Bus(DUR); hz=lambda m:440*2**((m-69)/12)
def pad(ns,d,cut=1500,att=.4,rel=.6):
    t=L.tt(d); y=np.zeros((len(t),2))
    for m in ns:
        for v in range(4): y[:,v%2]+=signal.sawtooth(2*np.pi*hz(m)*(1+(v-1.5)*.004)*t+rng.uniform(0,6))
    return L.lp(y,cut,2)*L.env(len(t),att,rel,1.5)[:,None]/(len(ns)*3)
def brass(ns,d,cut=2600): t=L.tt(d); e=np.minimum(1,t/.05)*np.exp(-t*.6); y=sum(signal.sawtooth(2*np.pi*hz(m)*(1+c)*t+rng.uniform(0,6)) for m in ns for c in (-.003,0,.003)); return L.lp(y,cut,2)*e*L.env(len(t),.01,.25)/(len(ns)*2.4)
def pl(m,d=.22): t=L.tt(d); return L.lp(signal.sawtooth(2*np.pi*hz(m)*t)+.6*signal.square(2*np.pi*hz(m)*1.003*t),2400)*np.exp(-t*11)*L.env(len(t),.003,.04)*.5
def tk(g=1.,f0=68,d=1.1): t=L.tt(d); f=f0*(1+.7*np.exp(-t*26)); return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5.5)+.5*L.bp(L.noise(d),150,1100)*np.exp(-t*20))*g
def ost(t0,t1,root,g,cut=1): 
    st=60/150/4; pat=[0,12,7,12,3,12,7,10]; n=0; t=t0
    while t<t1-.02: M.put(pl(root+pat[n%8]),t,g*(1.25 if n%4==0 else .8),.25 if n%2 else -.25,rev=.2); t+=st; n+=1
def drums(t0,t1,g):
    st=60/150/2; n=0; t=t0
    while t<t1-.02:
        if n%8 in (0,3,6): M.put(tk(1,62),t,g,rev=.25)
        elif n%8 in (2,5,7): M.put(tk(.6,105,.5),t,g*.8,.2,rev=.25)
        t+=st; n+=1
ost(0,1.28,50,.16); drums(0,1.0,.20); M.put(brass([50,57,62,65],1.5),1.30,.30,rev=.4); ost(1.3,2.55,50,.14); M.put(pad([46,53,58,62],1.5,1500,.1,.3),1.3,.35,rev=.3)
M.put(brass([38,50,57,62],2.0,1800),b+.26,.36,rev=.4); M.put(tk(1,50,1.6),b+.26,.5,rev=.4); M.put(pad([50,57,62,65],3.4,900,.5,1.),b+.5,.30,rev=.3)
for q in range(3): M.put(pl(62+[0,3,7][q]),c+.05+q*.32,.12,rev=.4)
M.put(pad([46,53,58,61],2.6,1300,.8,.5),c+.7,.42,rev=.3); M.put(brass([53,58,65],1.0,3200),d+1.38,.24,rev=.4); ost(d+1.38,e,53,.13)
M.put(brass([34,46,53,58],1.5,1500),e,.48,rev=.4); drums(e,f,.32)
ost(f+.2,f+1.60,50,.22); drums(f+.2,f+1.60,.36); M.put(pad([50,57,62,65],1.5,2200,.6,.1),f+.2,.35,rev=.2)
M.put(brass([50,57,62,69],1.5,3000),f+1.86,.40,rev=.4); ost(f+1.86,h+.55,53,.17); drums(f+1.86,h+.3,.30)
M.put(pad([57,61,64,67],1.5,3000,1.2,.04),h-.6,.42,rev=.2)
M.put(brass([26,38,50],2.6,1300),j,.60,rev=.5); M.put(pad([50,57,62,66,69],3.0,2400,.7,.8),j+.45,.45,rev=.4)
M.put(brass([50,57,62,66,69],1.9,3600),k+.74,.46,rev=.5); M.put(tk(1,55,1.4),k+.74,.55,rev=.4); M.put(tk(.6,80),k+.54,.3)
mus=M.render(1.8,.5,.02,None); N=len(mus); g_=np.ones(N); t=np.arange(N)/SR           # duck around the hits, near-silence before the punch
for at,dep,rel in ((AL,.5,.5),(b+.26,.5,.5),(f+1.86,.45,.5),(HIT,.75,.6),(j,.6,.8)): g_*=1-dep*np.where(t>=at,np.exp(-(t-at)/rel),np.exp(-(at-t)/.02))
g_*=1-.92*np.clip((t-(i+.02))/.08,0,1)*(t<j); sfx*=(1-.55*((t>i+.27)&(t<HIT-.003)))[:,None]
mix=sfx*.62+mus*g_[:,None]*.95; e=np.ones(N); m=int(.45*SR); e[-m:]=np.cos(np.linspace(0,np.pi/2,m)); mix=mix*e[:,None]
mix=np.tanh(mix*1.15)/np.tanh(1.15*max(1,1)); mix*=.89/np.abs(mix).max(); sf.write('/root/w/proj/demo/mix.wav',mix,SR,subtype='PCM_24')
r=[float(np.sqrt((mix[int(a*SR):int(a*SR)+SR//2]**2).mean())) for a in np.arange(0,DUR-.5,.5)]; print(round(DUR,2),[round(20*np.log10(v+1e-9)) for v in r])
