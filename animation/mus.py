# the continuous score: one instrument family, one key centre (D), each scene hands over to the next
import sys,json,numpy as np,soundfile as sf; sys.path.insert(0,'/root/w/proj/audio'); import sfxlib as L; from sfxlib import SR; from scipy import signal
J=json.load(open('edl.json')); DUR=J['T']/24; ST={(a,b):t for a,b,c,t in J['ST']}; N=lambda s:ST[('ch2',s)]; O=lambda s:ST[('cold2',s)]; rng=np.random.default_rng(3); B=L.Bus(1)
_s=open('/root/w/proj/demo/audio.py').read(); exec(_s[_s.index('M=L.Bus(DUR)'):_s.index('ost(0,1.28')]); mp=M.put
def bell(m,d=1.6): t=L.tt(d); f=hz(m); return (np.sin(2*np.pi*f*t+1.2*np.exp(-t*9)*np.sin(2*np.pi*f*3.01*t))*np.exp(-t*3.2)+.18*np.sin(2*np.pi*f*2*t)*np.exp(-t*6))*L.env(len(t),.004,.2)*.42
def key(m,d=1.5): t=L.tt(d); f=hz(m); y=sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.7+.9*k))/k**1.3 for k in range(1,8)); return (y+.12*L.bp(L.noise(d),400,2500)*np.exp(-t*70))*L.env(len(t),.004,.25)*.34      # felt piano
def bass(m,d=.5): t=L.tt(d); f=hz(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*3)*L.env(len(t),.006,.08)*.6
def shk(d=.06): return L.norm(L.hp(L.noise(d),5500)*L.edecay(d,60))
def chords(t0,t1,bar,seq,g,cut=1300,oc=0):
    t=t0; i=0
    while t<t1-.05: d=min(bar,t1-t); mp(pad([m+oc for m in seq[i%len(seq)]],d+.9,cut,.5,.9),t,g,rev=.35); t+=bar; i+=1
def seq(t0,t1,st,notes,ins,g,pan=0.,rev=.3,d=None,swing=0.,skip=()):
    n=0; t=t0
    while t<t1-.04:
        m=notes[n%len(notes)]
        if m is not None and not any(a<=t<b for a,b in skip): mp(ins(m,d) if d else ins(m),t+(swing*st if n%2 else 0),g*rng.uniform(.88,1.06),pan,rev=rev)
        t+=st; n+=1
def sneaky(t0,t1,skip=(),g=1.,bpm=126,root=0):       # Volt's own tune, the one from the cold open
    st=60/bpm/2; a=[62,None,65,None,69,68,69,None,62,None,65,None,61,None,57,None,62,None,65,None,69,68,69,74,72,None,69,None,65,None,None,None]
    seq(t0,t1,st,[x and x+root for x in a],pl,.62*g,.2,.25,.18,skip=skip); seq(t0,t1,st*4,[x+root for x in (38,33,38,33,34,41,33,45)],pl,.78*g,-.1,.2,.25,skip=skip); seq(t0+st*2,t1,st*4,[50+root],pl,.30*g,-.3,.2,.12,skip=skip)
_=None
# 1 the army
a=O('L'); e=O('B'); drums(a,e,.30); ost(a,e,38,.13); ost(a+3.67-0,e,50,.08); mp(brass([26,38,45,50],3.,1700),a,.42,rev=.4); mp(brass([34,46,53,58],2.6,2000),O('M'),.40,rev=.4); mp(brass([36,48,55,60],3.4,2300),O('N'),.38,rev=.4); mp(brass([38,50,57,62],2.6,2800),O('O'),.42,rev=.4); mp(pad([50,57,62,65],2.5,2600,1.8,.05),O('O'),.40,rev=.3)
# 2 home and the hug: his family's tune, small and warm
a,b,c,d,e=[N(s) for s in 'ABCDE']; bar=2.6; FAM=[(50,57,62,66),(47,54,59,62),(43,50,59,62),(45,52,57,61)]; chords(a+.1,e-.1,bar,FAM,.30,1100); seq(a+.35,b,bar/4,[66,_,69,_,71,_,69,66],key,.30,.1,.4); seq(b,e-.8,bar/4,[66,69,74,73,_,71,69,_,71,69,66,_,64,_,_,_],key,.40,.1,.45); seq(a+.1,e-.5,bar,[38,35,31,33],bass,.30,0,.1,1.6); [mp(bell(m,2.2),d+z,.20,.2,rev=.5) for z,m in ((.95,74),(1.5,78),(2.05,81))]
# 3 every day at 4:44
hE,hF,hG,hH=N('E')+2.375,N('F')+1.95,N('G')+3.92,N('HB')+.55; sk=((hE-.12,hE+.9),(hF-.35,hF+.8),(hG-.5,hG+1.2),(N('H')+6.2,hH+1.)); ia=N('IA')
sneaky(e+.05,N('G'),sk); seq(N('G')+.05,N('GB')+4.,.30,[74,_,78,81,_,78,76,74,71,_,74,_,69,_,_,_],pl,.24,.2,.3,.2,skip=sk); seq(N('G')+.05,N('H'),.60,[50,57,55,57],pl,.28,-.1,.2,.3,skip=sk); sneaky(N('H')+.1,N('HB')+5.1,sk,.9); chords(N('H')+.1,N('H')+6.2,3.05,[(50,57,62,65),(46,53,58,62)],.18,1000)
mp(brass([38,50,57,62],2.2,2600),N('HB')+5.15,.38,rev=.5); chords(N('HB')+1.7,N('HB')+5.1,1.7,[(50,57,62,65),(52,57,61,67)],.30,1900)
# 4 tea with Oma: the mountain tune
da=N('DA'); OMA=[(50,57,62,64),(48,55,60,64),(46,53,58,62),(45,52,57,62)]; chords(ia-.1,da-.1,3.1,OMA,.30,1000); seq(ia+.5,da-.5,.52,[69,_,74,_,76,74,_,72,_,69,_,_,67,69,_,_,65,_,69,_,74,_,72,_,69,_,_,_,_,_,_,_],key,.36,.05,.45); seq(ia,da-.3,3.1,[38,36,34,33],bass,.28,0,.1,1.8); [mp(bell(m,2.4),N('IE')+z,.15,.3,rev=.6) for z,m in ((2.0,74),(2.35,76),(2.7,81))]
# 5 the doctor, until the monitor becomes a radio
rad=N('DC')+.80; pa=N('PA'); sneaky(da+.05,rad-.75,((N('DB')+.7,N('DB')+3.1),),.85,112)
R=L.Bus(12.6); t=0; i=0; Mb=M; mp0=mp
bs=60/132; ch=[(57,60,64,67,45),(50,60,65,69,50),(55,59,65,69,43),(48,59,64,67,48)]; vo=[72,_,71,72,76,_,_,74,_,72,_,69,_,_,_,_,71,_,69,71,74,_,_,72,_,71,_,67,_,_,_,_]
while t<12.4:                     # the love song itself: a small bossa, all mine
    c_=ch[(i//8)%4]; k=i%8
    if k in (0,3,6): [R.put(pl(m,.30),t,.22,0,rev=.2) for m in c_[:4]]
    if k in (0,4): R.put(bass(c_[4],.45),t,.8,0,rev=0)
    R.put(shk(),t,.10 if k%2 else .05,0,rev=0)
    m=vo[i%32]
    if m: tt=L.tt(bs*.95); f=hz(m-12)*(1+.012*np.sin(2*np.pi*5.4*tt)); y=signal.sawtooth(2*np.pi*np.cumsum(f)/SR); y=1.3*L.bp(y,450,850)+.8*L.bp(y,1000,1500)+.25*L.bp(y,2300,2900); R.put(L.norm(y)*L.env(len(tt),.05,.12),t,.50,0,rev=.25)
    t+=bs/2; i+=1
r=R.render(1.,.3,.02,None).mean(1); r=np.tanh(L.bp(r,330,3300)*3.2); r=L.norm(r); r+=.03*L.bp(L.noise(12.6),1500,3500)[:len(r)]; n=int((pa+.35-rad)*SR); r=r[:n]; g_=np.interp(np.arange(n)/SR,[0,.04,N('DE')+2.0-rad,N('DE')+3.-rad,pa-rad,pa+.35-rad],[0,1,.9,.8,.45,0]); mp(r*g_,rad,.27,.22,rev=.12)
# 6 the cake
la=N('LA'); chords(pa,la,3.0,[(50,57,62,65),(46,53,58,62),(43,50,58,62),(45,52,57,61)],.30,950); seq(pa+.5,N('PB')+2.6,.75,[69,_,65,_,_,62,64,_,65,_,_,_],key,.36,.05,.5); mp(pad([45,52,58,61],1.6,1600,.05,1.2),N('PB')+2.62,.40,rev=.4); mp(key(45,3.),N('PB')+2.64,.5,rev=.5); seq(N('PC')+.2,la-.3,.75,[66-1,_,69,74,_,72,_,69,_,70,69,_,65,_,_,_],key,.44,.05,.5); seq(pa,la-.4,3.0,[38,34,31,33],bass,.26,0,.1,1.8)
# 7 eight years: light bulbs, winters, letters
lh=N('LH'); lj=N('LJ'); TR=[(50,57,62,64),(46,53,58,62),(53,60,65,69),(48,55,60,64)]; st=60/104/2; pat=[62,69,74,69,65,69,74,69]
for k,(t,c_) in enumerate([(la+i*st*8,TR[i%4]) for i in range(60)]):
    if t>=lh: break
    for q in range(8):
        x=t+q*st
        if x>=lh-.05 or N('LC')+.9<x<N('LC')+2.1: continue
        m=(list(c_[1:])+[c_[2]+12])[[0,1,2,3,2,1,2,1][q]]+12; mp(bell(m,.9) if k%2 else pl(m,.2),x,.15+.006*k,.25*(-1)**q,rev=.35); q in(0,3,6) and mp(bass(c_[0]-12,.4),x,.36,0,rev=.05); q%2 and mp(shk(),x,.028,.3,rev=.1); q==4 and k>2 and mp(tk(.5,95,.4),x,.14,rev=.2)
chords(la,lh,st*8,TR,.24,1300); chords(lh,lj,2.72,FAM,.32,1200); seq(lh+.2,lj-.2,.68,[66,69,74,73,_,71,69,_,71,69,66,_,64,_,66,_],key,.42,.05,.45); seq(lh,lj-.3,2.72,[38,35,31,33],bass,.28,0,.1,1.7); mp(pad([45,52,57,61],3.4,900,.6,.8),N('LI'),.18,rev=.4)
# 8 the photo: the question nobody answers
lm,lo,lp_=N('LM'),N('LO'),N('LP'); chords(lj,N('LL')+2.0,4.2,[(38,45,50,57),(34,46,50,57),(31,43,50,58),(33,45,52,57)],.34,700); seq(lj+.6,N('LL')+1.9,1.05,[74,_,72,69,_,_,70,69,_,65,_,_],bell,.20,.2,.6); mp(pad([38,44,50],7.,650,1.4,1.2),N('LL')+2.3,.36,rev=.4); mp(pad([38,45,51,57],N('LN')+4.4-lm,800,1.5,.1),lm,.36,rev=.4); [mp(bell(m,2.5),lm+z,.16,-.2,rev=.7) for z,m in ((.8,69),(1.7,70),(2.6,69),(4.4,74),(5.4,75),(6.6,74))]
mp(brass([26,38,44,50],3.,900),N('LN')+4.36,.42,rev=.5); mp(pad([38,44,51],2.6,900,.02,2.),N('LN')+4.36,.42,rev=.4); chords(lo,lp_,2.19,[(38,45,53),(34,46,53)],.24,800); seq(lo+.3,lp_-.3,.55,[62,_,65,_,_,61,_,_],pl,.16,.2,.35,.2)
# 9 "Then you'll have been close to somebody."
sa=N('SA'); chords(lp_,sa-.1,3.24,[(50,57,62,66),(43,55,59,62),(45,57,61,64),(47,54,59,62)],.36,1200); seq(lp_+.4,sa-.4,.81,[66,_,69,74,_,73,_,71,69,_,66,64,_,62,_,_],key,.44,.05,.5); seq(lp_,sa-.5,3.24,[38,31,33,35],bass,.30,0,.1,2.); [mp(bell(m,2.6),N('LQ')+z,.18,.25,rev=.6) for z,m in ((1.1,78),(1.9,81),(2.7,86))]
# 10 a normal day: the shop shuffle
ra=N('RA'); sj,sl=N('SJ'),N('SL'); st=60/112/2; tn=[74,_,78,79,81,_,78,_,76,_,74,76,78,_,_,_,71,_,74,76,79,_,78,_,76,73,69,_,74,_,_,_]; bl=[38,45,43,45,35,42,33,45]; sk=((N('SI')+1.5,N('SI')+2.4),(sl+2.0,sl+4.9))
seq(sa+.02,sj,st,tn,pl,.26,.2,.3,.2,.16,sk); seq(sa+.02,sj,st*4,bl,bass,.55,0,.05,.4,skip=sk); seq(sa+.02+st*2,sj,st*4,[62,62,59,59,54,54,57,57],pl,.13,-.3,.2,.12,skip=sk); seq(sa+.02+st,sj,st*2,[1],lambda m,d=0:shk(),.045,.35,.1,skip=sk)
seq(sj,sl+2.,st,[x and x+(0 if i%3 else 0) for i,x in enumerate(tn)],bell,.13,.2,.45,.8,.16); seq(sj,sl+2.,st*4,bl,bass,.42,0,.05,.4); chords(sj+2.2,sl+2.1,st*16,[(50,57,62,66),(47,54,59,62),(43,55,59,64),(45,55,61,64)],.32,1500); mp(pad([50,57,62,66,69],2.8,2600,.6,.9),sl+2.2,.52,rev=.5); [mp(bell(m,1.8),sl+2.35+i*.17,.17,-.4+.1*i,rev=.5) for i,m in enumerate((74,78,81,85,86,90))]; seq(N('SM')+.1,ra,st,[62,_,65,_,61,_,57,_],pl,.24,.2,.25,.18); seq(N('SM')+.1,ra,st*4,[38,33],bass,.45,0,.05,.4)
# 11 the roof
rh=N('RB')+.62; ma=N('MA'); seq(ra+.1,rh-.35,st,[62,_,65,_,69,68,69,_,62,_,65,_],pl,.20,.2,.3,.18); chords(rh+1.2,N('RG')+.2,3.6,[(50,57,62,64),(47,54,62,66),(43,50,59,66),(45,52,59,64)],.36,1000); seq(rh+1.7,N('RG'),.9,[69,_,74,_,73,_,_,66,69,_,_,64,66,_,_,_],key,.40,.05,.55); seq(rh+1.2,N('RG'),3.6,[38,35,31,33],bass,.28,0,.1,2.2); mp(bell(74,2.5),N('RF')+1.05,.18,.3,rev=.6); mp(bell(81,2.5),N('RF')+1.35,.16,.5,rev=.6); mp(pad([45,51,57],2.3,1100,.8,.1),N('RG'),.34,rev=.3); seq(N('RG')+.75,ma-.1,.3,[57,58],pl,.20,0,.2,.15)
# 12 the gym
st=60/104/2; me,mh=N('ME'),N('MH'); gb=[38,_,38,41,_,43,_,44,45,_,43,_,41,_,36,_]; seq(ma+.02,me+.3,st,gb,bass,.62,0,.05,.3); seq(ma+.02,me+.3,st*4,[1],lambda m,d=0:tk(.8,64,.4),.30,0,.1); seq(ma+.02+st*2,me+.3,st*4,[1],lambda m,d=0:L.norm(L.bp(L.noise(.16),900,6000)*L.edecay(.16,28)),.13,.1,.2); seq(ma+.02,me+.3,st,[1],lambda m,d=0:shk(),.03,.35,.1); seq(ma+.02+st*8,me+.3,st,[62,_,_,65,_,62,_,_,60,_,57,_,_,_,_,_],lambda m,d=.3:brass([m,m+7],d,2600),.20,.2,.3,.3)
mp(pad([45,52,57,61],1.45,2200,1.2,.03),me+.35,.42,rev=.3); mf=N('MF'); seq(mf+.05,N('MG')+1.3,st,[62,_,61,_,60,_,59,_,58,_,57,_,_,_,_,_],pl,.24,.1,.3,.2); seq(mf+.05,N('MG')+1.3,st*4,[38,33],bass,.40,0,.05,.4); mp(pad([38,44,50,53],4.9,800,1.,.8),N('MG')+1.3,.30,rev=.4); mp(bell(69,2.4),mh+.1,.2,rev=.6); mp(bell(68,2.4),mh+.75,.18,rev=.6); seq(N('MI')+.1,N('VA'),.62,[65,_,69,_,_],key,.26,.05,.4)
# 13 three hundred light bulbs
va,vc,ve,vf=N('VA'),N('VC'),N('VE'),N('VF'); mp(pad([38,45,50,53],2.9,900,.3,.6),va,.28,rev=.3); mp(pad([38,44,50,56],2.6,1500,.8,.08),N('VB')+.4,.46,rev=.3); mp(brass([26,38,44,51],2.6,2000),vc+.70,.55,rev=.5); ost(vc+.75,ve+.2,38,.15); drums(vc+.75,ve,.26); mp(pad([50,57,62,65],2.4,1100,.2,1.6),ve-.2,.34,rev=.5); chords(ve+1.6,vf+.1,2.1,[(46,53,62,65),(50,57,62,66)],.34,1200); [mp(bell(m,2.6),ve+z,.26,p,rev=.6) for z,m,p in ((.72,69,0),(1.6,74,-.2),(2.25,78,.2),(3.6,81,0))]; mp(bass(38,2.),ve+1.6,.3); mp(bass(34,2.),ve+3.7,.3)
seq(vf+.15,DUR-.75,.30,[74,_,78,_,81,_,78,76,74,_,71,_,69,_,_,_],pl,.22,.2,.3,.2); seq(vf+.15,DUR-.75,1.2,[38,43,33,38],bass,.36,0,.05,.6); mp(pl(74,.3),DUR-.62,.34,.1,rev=.5); mp(brass([38,50,57,62],.6,2400),DUR-.62,.30,rev=.5)
out=M.render(1.7,.5,.02,None)
for n in ('cold','ch1'):
    x,_=sf.read('st_%s_m.wav'%n); x=x*(1. if n=='cold' else 2.5)
    if n=='cold': i=int(5.75*SR); f=int(.06*SR); p=x[:i+f].copy(); p[-f:]*=np.linspace(1,0,f)[:,None]; out[:len(p)]+=p; r=x[i:].copy(); r[:f//4]*=np.linspace(0,1,f//4)[:,None]; o=int(round(O('B')*SR)); r*=np.interp(np.arange(len(r))/SR,[0,106/24-.1,106/24+.1,O('G')-O('B')+.9,O('G')-O('B')+1.3],[1,1,2.6,2.6,1])[:,None]
    else: r=x.copy(); o=int(round(ST[('ch1','A')]*SR)); h=ST[('ch1','G')]+.38; ts=np.arange(len(r))/SR+o/SR; r*=np.interp(ts,[h-.16,h-.004,h+1.2,h+2.],[1,.1,.1,1])[:,None]
    m=min(len(r),len(out)-o); out[o:o+m]+=r[:m]
sf.write('mus.wav',out.astype('f4'),SR,subtype='FLOAT')
e=np.sqrt((out[:len(out)//SR*SR].reshape(-1,SR,2)**2).mean((1,2))); print('mus',abs(out).max()); print(' '.join('%d'%round(20*np.log10(x+1e-6)) for x in e))
