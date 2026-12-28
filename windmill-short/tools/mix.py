"""Voice + synthesized SFX, every effect pinned to a word (same words.json as the picture). -> assets/mix.wav"""
from synth import *
b=at("blades left."); wind(0,b+1.4,.25); loop(.1,b,.9,sw,.35); put(b,clang(180),.7); put(b,thud(55,.7),.8); put(b+.25,whoosh(1.0,150,1200),1.1)
g=at("power grid.",1); loop(at("You see,"),g-.4,.27,lambda:pop(170,.05),.25); put(g+.06,thud(110,.25),.6); put(g+.08,zap(),.6)
s,e=at("engineer built"),at("a mountain in",1); [put(s+i*(e-s-.27)/6,thud(120+18*i,.22),.55) for i in range(6)]; put(e-.05,clang(260,.7),.5); put(e+.05,whoosh(.4),.5)
put(at("called, and"),creak(.4,190),.4); put(at("is real,",1),pop(420),.5); put(at("Grandpa's Knob."),whoosh(.25),.6); put(at("Knob."),ding(980),.5)
for p,k in (("Two blades.",0),("blades. Eight",0)): put(at(p,k)+.1,thud(48,.7),1.1); put(at(p,k)+.1,clang(150,.9),.45)
put(at("Eight tons"),ding(700),.45); put(at("tons each."),creak(.4,220),.35)
wind(at("And on day"),at("The valley"),.2); put(at("it worked.",1)+.1,cheer(),.5); [put(at("light made")-.5+i/6,pop(480+60*i,.06),.35) for i in range(9)]
k=at("Keep bending"); put(at("Bend a paper"),creak(.45,240),.5); put(at("nothing happens."),pop(200,.12),.4); loop(k,at("snap.")-.15,.17,lambda:creak(.17,300),.4); put(at("snap."),clang(900,.4),.8); put(at("snap."),thud(180,.12),.7)
loop(at("Every turn,"),at("And near the"),.9,sw,.7); put(at("bends the"),creak(.9,90),.6)
[put(at("crack is")+i*.12,bp(noise(.05),700,5000)*env(.05,.001,5),.9-.05*i) for i in range(8)]
put(at("weak spot.",1),pop(300,.12),.4)
s,e=at("But there's"),at("So they patch"); d=e-s; t=t_(d); put(s,(lp(np.sign(np.sin(2*np.pi*42*t)),260)*.6+lp(noise(d),300)*.8)*np.sin(np.pi*np.clip(t/d*.85+.12,0,1)),.55); loop(s+.4,e,.11,lambda:bp(noise(.03),1500,4000)*env(.03),.25)
put(at("patch it,"),thud(140,.2),.8); put(at("patch it,")+.02,bp(noise(.08),900,5000)*env(.08),.7); loop(at("keep spinning."),at("Then, at"),.55,sw,.6)
s,e=at("Then, at three"),at("tower jumps.",1); loop(s,e,.5,lambda:pop(1500,.02),.35); put(e,thud(38,1.1),1.4); put(e,clang(120,1.4),.7); put(e+.15,whoosh(.5),.5); put(e+.55,clang(1500,.25),.3); put(at("floor. Outside,")-.05,thud(75,.4),1.1); loop(e+.4,at("Outside, eight"),.4,lambda:creak(.4,110),.35)
s,e=at("Outside, eight"),at("and lands"); wind(s,e+.1,.45,250,1100); loop(s,e,.42,lambda:whoosh(.45,140,700),.7); h=at("lands seven")+.13; put(h,thud(36,1.3),1.6); put(h,clang(95,1.6),.6); put(h+.05,lp(noise(.9),900)*env(.9,.01,5),.6); put(at("seven hundred"),pop(330,.1),.5)
s=at("The other blade"); wind(s,at("He crawls"),.35); loop(s,at("He crawls"),.45,sw,.9); loop(s,at("shuts it"),.62,lambda:creak(.5,85),.45); loop(at("He crawls"),at("and shuts"),.3,lambda:thud(150,.08),.3); put(at("shuts it"),clang(420,.4),.7); put(at("it down.",1),thud(60,.6),.8); t=t_(1.0); put(at("it down.",1),np.sin(2*np.pi*(140*t-60*t*t))*np.exp(-2.5*t),.35)
s,e=at("Nobody built"),at("Today, one"); loop(s,e,.25,lambda:pop(1300,.02),.3); wind(e,at("And the man"),.2); loop(e,at("And the man"),.6,sw,.3)
wind(at("And the man"),T,.25); loop(at("There isn't"),T-.1,.33,lambda:creak(.2,260),.2)
v,sr=sf.read('audio/voice.wav'); v=resample_poly(v,SR,sr); v=np.pad(v,(0,max(0,N-len(v))))[:N]
rms=lambda x:np.sqrt(np.mean(x[np.abs(x)>.01]**2)); v*=10**(-19/20)/rms(v)
fx=np.tanh(fx*.30)*.62; duck=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); fx*=1-.35*np.clip(duck/.06,0,1)
m=v+fx; m*=.94/max(.94,np.abs(m).max()); m[-600:]*=np.linspace(1,0,600); sf.write('assets/mix.wav',np.stack([m,m],1),SR,subtype='PCM_16'); print('len',len(m)/SR,'peak',np.abs(m).max(),'voice rms',rms(v),'fx rms',np.sqrt(np.mean(fx**2)))
