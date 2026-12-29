import re,sys; _s=open('/root/w/proj/demo/audio.py').read(); sys.path.insert(0,'/root/w/proj/audio')
D={k:v/24 for k,v in dict(A=120,B=108,C=92,D=104,E=96,F=84,G=30,H=126,I=168,J=124,K=138,L=96,M=132).items()}
hd=_s[_s.index('import numpy'):_s.index('w=np.stack(')]; hd=re.sub(r'D=dict\([^)]*\); ','',hd); exec(hd); mu=_s[_s.index('M=L.Bus(DUR)'):_s.index('ost(0,1.28')]
TT=dict(T); a,b,c,d,e,f,g,h,i,j,k_,l,m_=[TT[x] for x in 'ABCDEFGHIJKLM']; END=DUR; HIT=g+.38
# --- mountain air: wind, dead silent for a moment after the strike
def wind(t0,t1,gn,lo=160,hi=800):
    n=t1-t0; y=np.stack([L.norm(L.bp(L.pink(n),lo,hi)) for _ in range(2)],1); t=np.arange(len(y))/SR; y*=(.65+.35*np.sin(2*np.pi*.17*t+1)*np.sin(2*np.pi*.071*t))[:,None]; B.bed(y,t0,t1,gn,.3,.25)
wind(0,HIT,.12); wind(h+1.2,END,.075)
for q in (.8,2.9,6.4,14.9,17.6): put(L.bird(.35),q,.07,rng.uniform(-.8,.8),rev=.5)
def grit(g_,n): return L.norm(L.thump(.15,105+8*(n%2),28,.5)+.9*L.bp(L.noise(.15),1400,6500)*L.edecay(.15,38),.9)*g_
cy=1.02/.92/2; n=0; t=.1
while t<e-.1:
    gn=.16 if t<2 else .10 if t<b else .42 if t<c else .30 if t<d else .30*(1-.55*(t-d)/(e-d)); put(grit(gn,n),t,1,.07*(-1)**n,rev=.08); t+=cy; n+=1
put(L.whoosh(3.2,120,1400,.45),a+.7,.32,width=1); put(L.whoosh(1.1,300,3000,.5),d+.1,.18); put(L.whoosh(3.4,130,1600,.5),d+.3,.30,width=1)
def bleat(d_,f0,gn,at,pan=0.):
    t=L.tt(d_); fr=f0*(1+.05*np.sin(2*np.pi*8.5*t))*(1-.12*t/d_); y=signal.sawtooth(2*np.pi*np.cumsum(fr)/SR); y=L.bp(y,500,1100)+.8*L.bp(y,1500,2600)+.2*L.bp(L.noise(d_),900,3000); y*=(.6+.4*np.sin(2*np.pi*8.5*t)); put(L.norm(y)*L.env(len(y),.05,.15),at,gn,pan,rev=.3)
bleat(.55,330,.16,c+2.9,.3)
for q in range(4): put(L.norm(L.bp(L.noise(.05),500,2600)*L.edecay(.05,60)),c+.1+q*.35,.10,.3)
put(L.swish(.25,1900),c+1.6,.22,-.3)
for q in (.62,.88,1.14): put(L.norm(L.thump(.22,190,24,.9)+.4*L.thump(.22,410,40,.5)),e+q,.62,.1,rev=.22)
put(L.whoosh(.45,300,5200,.85),e+2.12,.45); 
for q in np.arange(e+.05,g+.2,.5): put(L.norm(L.bp(L.noise(.02),2200,7000)*L.edecay(.02,220)),q,.05 if q<e+2.4 else .16 if q<f else .09,.1)
put(L.latch(.5),e+3.05,.42); put(L.metal(660,1.6,1.,.8),e+3.08,.20,rev=.5)
put(L.creak(.3,300,1800),e+1.9,.06)
zap(.9,.10,f+1.95,26); zap(.85,.30,f+2.62,70); put(L.swish(.2,3200),f+2.60,.40); put(L.riser(1.5,160,7000),HIT-1.5,.34,width=1); put(L.whoosh(.3,300,2000,.5),f+.35,.12)
# --- the strike
put(L.norm(L.bp(L.noise(.16),700,11000)*L.edecay(.16,30)),HIT,1.35); put(L.impact(3.6,30,1.,1.2),HIT+.01,1.6,rev=.5); zap(.6,.9,HIT,180); put(L.norm(L.lp(L.brown(2.6),420)*L.edecay(2.6,1.6)),HIT+.03,1.1,rev=.4,width=1); put(L.debris(1.2,90,250,3200),HIT+.10,.5,rev=.3,width=1)
tt=L.tt(3.6); put(np.sin(2*np.pi*4300*tt)*L.env(len(tt),.4,2.4)*.6,h+.05,.045)     # ringing ears
wind(h+.3,j,.03,400,2600)
for q,z,p in ((1.55,.95,-.15),(3.95,.85,-.3)): put(L.whoosh(.55,2600,500,.92),h+q-.55,.26,p); put(L.norm(L.thump(.35,88,14,.9)+.5*L.bp(L.noise(.35),500,2600)*L.edecay(.35,30)),h+q,z,p,rev=.25); put(L.thump(.2,130,24,.5),h+q+.41,.30,p); put(L.thump(.15,150,28,.4),h+q+.585,.13,p)
bleat(.45,300,.13,h+4.6,.45); [put(L.norm(L.bp(L.noise(.05),500,2600)*L.edecay(.05,60)),h+q,.09,.45) for q in (.9,1.25,2.7,3.05,3.4)]
s_=L.norm(L.hp(L.noise(7),3200)); put(s_*L.env(len(s_),.5,.5),i,.035,width=1)
zap(.5,.12,i+.15,35)
for q in (1.95,2.19,2.43,2.67,2.91,3.15): put(L.norm(L.thump(.14,170,34,.3)+.35*L.bp(L.noise(.14),500,2200)*L.edecay(.14,45)),i+q,.42,.2*(-1)**int(q*8))
put(L.swish(.22,1500),i+3.42,.22); [put(L.norm(L.bp(L.noise(.08),900,3800)*L.edecay(.08,45)),i+q,.26) for q in (4.85,5.05,5.3,5.55)]; zap(.35,.38,i+5.76,90); zap(.3,.18,i+6.4,50)
put(L.latch(.5),j+.36,.42,.1); put(L.creak(.75,240,1500),j+.42,.36,.1,rev=.3); zap(.3,.08,j+2.6,30)
put(L.swish(.2,1500),k_+2.75,.22); put(L.norm(L.thump(.2,140,24,.5)),k_+3.15,.22); y=L.pencil(1.25,7); put(y,k_+3.5,.42,.05); put(L.norm(L.thump(.1,320,40,.6)),k_+4.85,.34); put(L.sparkle(.6,2600,3),k_+4.86,.08,rev=.4)
put(L.norm(L.bp(L.noise(.35),400,2600)*L.edecay(.35,9)),l+.02,.30); put(L.sparkle(1.1,1900,6),l+.25,.24,rev=.5); [put(L.norm(L.bp(L.noise(.07),700,2200)*L.edecay(.07,40)),l+2.1+q*.35,.10,.15*(-1)**q) for q in range(4)]
put(L.creak(.2,300,1500),m_+1.55,.2,.2); put(L.norm(L.thump(.6,70,9,1.)+.7*L.bp(L.noise(.6),200,2400)*L.edecay(.6,22)),m_+1.85,1.05,.2,rev=.4); put(L.latch(.4),m_+1.93,.3,.2); put(L.metal(520,.8,.6,1.),m_+1.9,.07,rev=.4); zap(.25,.15,m_+2.6,40)
for q in range(5): put(L.ratchet(.06,40,60) if 0 else L.norm(L.thump(.03,900,90,.4)),m_+3.7+q*.05,.10)
put(L.impact(1.6,48,.8,.8),m_+3.95,.75,rev=.45); zap(.45,.35,m_+3.95,90)
sfx=B.render(1.5,.42,.02,(.23,.08)); exec(mu)
# --- music: a light walking tune in D major, a held breath before the strike, then the sneaky tune after it
bt=60/108/2; n=0; t=.55; tune=[74,None,78,None,81,None,78,76,74,None,69,None,71,None,None,None,76,None,79,None,83,None,79,78,76,None,71,None,69,None,None,None]; bass=[50,57,55,57,52,59,45,52]
while t<e-.1:
    q=tune[n%32]
    if q: M.put(pl(q-12,.26),t,.30,.2,rev=.3); M.put(pl(q,.12),t,.07,-.3,rev=.4)
    if n%4==0: M.put(pl(bass[(n//4)%8],.35),t,.36,-.1,rev=.2)
    if n%4==2: r_=bass[(n//4)%8]; [M.put(pl(r_+o,.12),t,.10,p,rev=.2) for o,p in ((12,-.3),(16 if r_ in (50,55,45) else 15,.3))]
    t+=bt; n+=1
M.put(pad([50,57,62,66],4.4,1200,1.2,1.2),a+.6,.30,rev=.4); M.put(pad([55,59,62,67],4.6,1400,1.,1.2),d+.2,.42,rev=.4); M.put(brass([50,57,62,66],2.6,1500),d+1.9,.16,rev=.5)
M.put(pad([61,62,68],3.4,2400,2.2,.05),f+.3,.26,rev=.3)
t=i+.35; n=0; bt=60/126/2; tn_=[62,None,65,None,69,68,69,None,62,None,65,None,61,None,57,None]
while t<m_+1.7:
    if not (j-.1<t<j+.6 or k_+1.3<t<k_+2.4):
        q=tn_[n%16]
        if q: M.put(pl(q,.18),t,.24,.2,rev=.25)
        if n%4==0: M.put(pl(38 if (n//8)%2==0 else 33,.25),t,.32,-.1,rev=.2)
        if n%4==2: M.put(pl(50,.12),t,.11,-.3,rev=.2)
    t+=bt; n+=1
M.put(pad([50,57,62,66],3.8,1800,.5,.8),l+.15,.26,rev=.4); M.put(brass([38,50,57,62],2.2,2000),m_+3.95,.36,rev=.5); M.put(pad([50,57,62,65],1.6,1800,.1,.8),m_+3.95,.30,rev=.4)
mus=M.render(1.8,.5,.02,None); N_=min(len(mus),len(sfx)); mus,sfx=mus[:N_],sfx[:N_]; t=np.arange(N_)/SR
mix=sfx*.62+mus*.62; mix*=(1-.90*((t>HIT-.16)&(t<HIT-.004)))[:,None]; o_=np.interp(t,[HIT+.75,h+.15,h+1.0,h+1.5],[1,.06,.10,1]); mix*=o_[:,None]          # white: the sound is cut away
k=np.ones(N_); q=int(.4*SR); i1=min(N_,int(END*SR)); k[i1-q:i1]=np.cos(np.linspace(0,np.pi/2,q)); k[i1:]=0; mix=(mix*k[:,None])[:i1]
ga=np.interp(t[:len(mix)],[HIT-.02,HIT,h+.3,h+1.2],[4.4,1.,1.,4.4]); mix=np.tanh(mix*ga[:,None]*1.15); mix*=.89/np.abs(mix).max(); sf.write('/root/w/proj/demo/ch1/mix.wav',mix,SR,subtype='PCM_24')
print(round(DUR,2),{x:round(20*np.log10(1e-9+np.sqrt((mix[int(TT[x]*SR):int((TT[x]+D[x])*SR)]**2).mean())),1) for x in D})
