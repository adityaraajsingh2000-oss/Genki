"""Boy film: voice + effects pinned to words + a light synthesized tune. -> assets/mix.wav"""
import os; os.environ['WORDS']='src/boy/words.json'
from synth import *
def fall(d=.5,a=900,b=180): t=t_(d); return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,len(t)))/SR)*env(d,.005,3)*.5
def rise(d=.5,a=200,b=900): t=t_(d); return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,len(t)))/SR)*np.sin(np.pi*t/d)*.4
def buzz(d=.12): t=t_(d); return bp(np.sign(np.sin(2*np.pi*100*t))+.6*noise(d),400,5000)*env(d,.002,2)*.5
def tick(): return bp(noise(.02),2000,7000)*env(.02,.001,4)
def rustle(d=.2): t=t_(d); return bp(noise(d),1800,6000)*np.sin(np.pi*t/d)
def crash_(d):
    x=np.zeros(int(d*SR))
    for _ in range(7):
        c=clang(R.uniform(260,950),.35); o=int(R.uniform(0,d*.4)*SR); c=c[:len(x)-o]; x[o:o+len(c)]+=c*.4
    return x
def haha(f=230,n=6,sp=.15):
    """one villager laughing: voiced 'ha' bursts through two formants"""
    out=np.zeros(int((n*sp+.2)*SR))
    for i in range(n):
        d=.12; t=t_(d); p=f*(1.12-.05*i)*(1+.06*np.sin(np.pi*t/d)); s=np.sign(np.sin(2*np.pi*np.cumsum(p)/SR))*.5+.25*noise(d); v=(bp(s,650,950)+.6*bp(s,1100,1500))*np.sin(np.pi*t/d)**.7; o=int(i*sp*SR); out[o:o+len(v)]+=v
    return out
def laughs(s,g=.35,k=4,e=None):
    for i in range(k): put(s+.09*i+R.uniform(0,.05),haha([150,215,265,185,310][i%5],5+i%3,.14+.012*i),g*(.8+.1*i))
# 1 hook
laughs(0.05,.16,3); loop(.1,2.3,.55,lambda:creak(.4,150),.3); put(at('garbage, and'),clang(300,.5),.5); put(at('garbage, and'),whoosh(.6),.6); laughs(at('and his whole'),.42,5); laughs(at("lost his")-.1,.4,4)
# 2 setup
s=at('rain stopped,',1); put(at("It's Malawi."),whoosh(.6,150,700),.5); put(s-.25,fall(.28,1500,600),.35); put(s+.02,pop(900,.07),.7); put(s+.12,fall(.6,420,160),.4)
[put(at('the corn')+i*.055,rustle(.13),.35) for i in range(12)]; put(at('corn died,',1),fall(.5,330,120),.4)
put(at('and school'),ding(880,.9),.35); put(at('and school')+.2,ding(880,.7),.25); put(at('eighty dollars'),thud(130,.2),.7); put(at('eighty dollars')+.02,ding(1700,.4),.4); put(at("doesn't have."),rustle(.25),.5); o=at("he's out.",1); put(o,thud(70,.4),1.2); put(o+.04,clang(190,.3),.3); put(o+.05,whoosh(.35),.7); put(o+.4,thud(95,.25),.8)
put(at('But the library'),whoosh(.4,300,1500),.35); put(at('free. He'),thud(85,.3),.9); loop(at("can't read"),at('so he reads'),.36,lambda:rustle(.14),.3); put(at('so he reads'),rustle(.4),.5); put(at('the pictures.',1),ding(1320),.45); put(at('And one of'),rustle(.3),.5); put(at('is a windmill.'),rise(.5,300,900),.5); loop(at('a windmill. He',1),at('He tells'),.3,lambda:whoosh(.28,200,800),.45)
# 3 mockery
g=at('They laugh.',1); put(at('He tells'),pop(520),.4); laughs(g,.6,5); put(at('So he goes'),whoosh(.4),.5); loop(at('goes to the'),at('and they laugh'),.27,lambda:clang(R.uniform(400,900),.15),.22); laughs(at('laugh harder.'),.65,5); b=at('boy has'); put(b,crash_(.6),.7); put(b+.05,rise(.3,250,700),.4); put(at('mad. He')-.03,clang(520,.6),.6)
# 4 escalation
q=at('tractor fan.'); put(at('digs out'),crash_(.5),.4); put(q,rise(.25,200,600),.4); put(q+.03,clang(330,.6),.6); loop(q+.2,at('A shock'),.16,lambda:whoosh(.15,300,1200),.4)
q=at('shock absorber.',1); t=t_(.8); put(q,np.sin(2*np.pi*(240+90*np.sin(2*np.pi*7*t)*np.exp(-3*t))*t)*np.exp(-4*t),.45); put(at('Plastic pipe'),thud(260,.15),.6); put(at('Plastic pipe')+.09,thud(330,.12),.5); q=at('broken bicycle.'); put(q,crash_(.6),.55); put(q+.1,ding(2100,.5),.4); put(q+.25,ding(2100,.4),.3); put(q+.65,clang(700,.3),.3)
for p,k in (('down trees,',0),('trees, and',0)): put(at(p,k)-.02,thud(150,.15),1.); put(at(p,k)-.02,bp(noise(.06),900,5000)*env(.06),.8)
put(at('trees, and')+.12,creak(.5,80),.7); s,e=at('stacks them'),at('sixteen feet')+4/30; [put(s+i*(e-s)/5+.08,thud(110+22*i,.2),.85) for i in range(5)]; put(at('tall. Now')-.1,crash_(.5),.6); put(at('tall. Now')-.1,thud(60,.4),.8)
loop(at('Now everyone'),at('watch it'),.09,lambda:thud(R.uniform(110,170),.06),.22); laughs(at('it fail.',1),.4,4); loop(at('He climbs'),at('with one tiny'),.26,lambda:creak(.18,170),.55); put(at('bulb in'),ding(1900,.5),.35)
w0=at('wind comes.'); sh=at('tower starts'); fl=at('flickers.'); gl=at('glows.')+.07; wind(at('The wind'),fl,.5,200,900); wind(at('Faster.'),fl,.4,400,1500); put(w0,whoosh(1.,150,900),.7)
T0=at('blades turn.'); tt=T0; per=.42
while tt<fl-.1: put(tt,whoosh(min(.3,per),160,900),.7); put(tt,tick(),.4); per=max(.085,per*.93); tt+=per
loop(at('Faster.'),fl,.23,lambda:creak(.22,120),.35); t=t_(fl-sh); put(sh,lp(noise(fl-sh),160)*np.minimum(1,t/.6)*1.4,.9); loop(sh,fl,.13,lambda:thud(90,.08),.35)
for k in (0,.13,.21,.37,.5,.62): put(fl-.05+k,buzz(.07),.55)
put(gl,ding(660,1.8),.5); put(gl,ding(990,1.8),.4); put(gl+.06,ding(1320,1.6),.35); t=t_(1.); put(gl,(np.sin(2*np.pi*110*t)+.5*np.sin(2*np.pi*220*t))*env(1.,.05,3),.4)
# 5 payoff
s=at('You see,'); loop(s,at('He just'),.11,tick,.45); put(s+.1,ding(2300,.35),.4); put(s+.26,ding(2300,.35),.35); loop(at('your legs'),at('and the wheel'),.31,lambda:creak(.2,210),.3); put(at('the light. He',1)-.1,buzz(.1),.4); put(at('the light. He',1),ding(1500,.6),.4); q=at('swapped his')+.13; put(q,pop(300,.14),.9); put(q+.1,fall(.35,800,250),.4); put(q+.35,clang(420,.4),.6); loop(at('the wind. Soon'),at('Soon his'),.14,lambda:whoosh(.14,200,900),.6)
f=at('four lights'); [put(f-.15+i/6,pop(480+110*i,.08),.65) for i in range(4)]; r=at('two radios.'); [put(r-.1+i/6,thud(200,.1),.6) for i in range(2)]
b=at('And the village')
i=0
while r+.05+i*.15<b: put(r+.05+i*.15,bp(ding([784,988,1175,988,1319,1175][i%6],.16),700,2600),.6); i+=1
q=at('laughed? They'); loop(b,q,.2,lambda:bp(noise(.03),3800,4400)*env(.03),.22); [put(q+.08+.07*i,pop(700+60*i,.05),.4) for i in range(5)]; loop(at('They lined'),at('to charge'),.17,lambda:thud(140,.06),.3)
p=at('phones.'); [put(at('to charge')+.02+k*.09,np.sin(2*np.pi*[1568,2093,1760][k%3]*t_(.07))*env(.07,.004,3),.18) for k in range(9)]; put(p,ding(1320,.9),.5); put(p,ding(1760,.9),.4)
# ---- the tune: thumb piano, bass, shaker at 112 bpm; it follows the five beats ----
mu=np.zeros(N); B=60/112
def mp(s,x,g):
    i=int(s*SR)
    if 0<=i<N: x=x[:N-i]; mu[i:i+len(x)]+=g*x
def kal(fr,d=.7): t=t_(d); return (np.sin(2*np.pi*fr*t)+.35*np.sin(2*np.pi*fr*2.98*t)*np.exp(-14*t)+.12*np.sin(2*np.pi*fr*5.4*t)*np.exp(-30*t))*np.minimum(1,t/.003)*np.exp(-5.5*t)
hz=lambda m:440*2**((m-69)/12); CH=[(60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79)]; PAT=[0,2,1,3,2,1,3,2]
sad=(at("It's Malawi."),at('But the library')); esc=at('He digs'); 
for k in range(int(T/B*2)):
    s=k*B/2; bar=int(s/(4*B)); c=CH[bar%4]; e=k%8
    if fl-.05<s<gl: continue
    if sad[0]<=s<sad[1]:
        if e in(0,3,6): mp(s,kal(hz([57,60,64][[0,3,6].index(e)]+(0 if bar%2 else -2)),1.1),.55)
        continue
    up=s>gl; mp(s,kal(hz(c[PAT[e]]+(12 if up and e%2 else 0))),.5 if e%2 else .62)
    if e in(0,5) or (s>esc and e==3): t=t_(.42); f0=hz(c[0]-24); mp(s,np.sin(2*np.pi*f0*t)*np.minimum(1,t/.006)*np.exp(-6*t)+.25*np.sin(4*np.pi*f0*t)*np.exp(-9*t),.9)
    if s>at('He tells'): mp(s,bp(noise(.05),5000,11000)*env(.05,.004,4),.16 if e%2 else .09)
    if s>esc and e in(2,6): mp(s,thud(170,.12),.3)
for i,m in enumerate((60,64,67,72,76,79)): mp(T-.55+i*.035,kal(hz(m),.6),.45)
v,sr=sf.read('audio/boy/voice.wav'); v=resample_poly(v,SR,sr); v=np.pad(v,(0,max(0,N-len(v))))[:N]
rms=lambda x:np.sqrt(np.mean(x[np.abs(x)>.004]**2)); v*=10**(-18/20)/rms(v)
fx=np.tanh(fx*.40)*.7; duck=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); d=np.clip(duck/.06,0,1); fx*=1-.4*d; mu*=10**(-35/20)/rms(mu)*(1.35-.35*d)
m=v+fx+mu; m*=.89/max(.89,np.abs(m).max()); m[-900:]*=np.linspace(1,0,900); sf.write('assets/mix.wav',np.stack([m,m],1),SR,subtype='PCM_16')
print('len',N/SR,'voice/fx/music dB',*[round(20*np.log10(rms(x)),1) for x in (v,fx,mu)])
