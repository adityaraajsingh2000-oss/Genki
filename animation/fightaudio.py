# sound for the fight (8.4 s): city hush, charge, crack, wind, dead silence, the hit, the ring-out
import re; _s=open('/root/w/proj/demo/audio.py').read(); hd=_s[:_s.index('w=np.stack(')]; F=1/24
hd=re.sub(r'D=dict\([^)]*\)','D=dict(W=54/24,V=20/24,X=36/24,Y=92/24)',hd); exec(hd)
w,v,x,y=[T[k] for k in 'WVXY']; go=w+40*F; hit=y+25*F
b=np.stack([L.norm(L.bp(L.pink(DUR),160,900)) for _ in range(2)],1); B.bed(b,0,go,.05,.05,.1)
# wind-up: cloth, a boot grinding, power climbing
put(L.swish(.30,1500),w+.25,.22); put(step(.30,1),w+.62); put(L.debris(.5,20,900,3000),w+.66,.10); zap(.95,.34,w+.85,70); rumble(1.0,.55,w+.75,.5,.05); put(L.riser(.80,120,5200),w+.86,.55,width=1); put(L.reverse(L.norm(L.bp(L.noise(.45),400,7000)*L.edecay(.45,5))),go-.45,.35,width=1)
launch(go,1.); zap(.35,.8,go,170); put(L.clank(900,.35),go+.36,.20,-.45); put(L.latch(.6),go+.46,.10,-.45)
# from above: falls away then roars at the lens
put(L.impact(1.2,42,.8,.9),v+3*F,.75,rev=.4); put(L.whoosh(.62,250,7000,.92),v+3*F,1.0,width=1); zap(.6,.42,v+3*F,90); put(L.impact(1.,60,.9,.5),v+16*F,.65,rev=.3)
# tiny man, huge rock: weight in the low end, a thin bright streak on top
rumble(1.5,1.1,x,.05,.1); put(L.norm(L.bp(L.brown(1.5),60,700))*L.env(int(1.5*SR),.1,.1),x,.55,width=1); zap(1.45,.24,x+.03,40,-.4); put(L.whoosh(1.5,150,3800,.93),x,.55,np.linspace(-.6,.2,8),width=1)
# the pull back: wind and one heartbeat, then nothing at all
put(L.norm(L.bp(L.pink(.80),300,1800))*L.env(int(.80*SR),.1,.1),y,.16,width=1); zap(.80,.22,y+.05,45,-.4)
for q in (.18,.46): put(L.thump(.30,58,9,.15),y+q,.55); put(L.thump(.25,50,9,.1),y+q+.13,.35)
put(L.whoosh(.20,500,7500,.9),hit-.17,.95,width=1)
put(L.impact(2.8,34,1.,1.2),hit,1.5,rev=.5); put(L.impact(1.6,70,1.,.6),hit+2*F,.9,rev=.4); zap(.35,.8,hit,190); put(L.norm(L.lp(L.brown(2.4),300)*L.edecay(2.4,1.6)),hit+.05,.7,rev=.4,width=1); t=L.tt(2.5); put(np.sin(2*np.pi*3150*t)*np.exp(-t*1.3)*L.env(len(t),.25,.4),hit+.22,.045,width=1); zap(1.8,.06,hit+.7,16)
mix=B.render(1.5,.42,.02,(.23,.08))[:int(DUR*SR)]; t=np.arange(len(mix))/SR; g=np.ones(len(mix)); g[(t>go-.05)&(t<go)]=.05; g[(t>hit-.075)&(t<hit-.004)]=0.; m=int(.25*SR); g[-m:]*=np.linspace(1,0,m)
from scipy.ndimage import uniform_filter1d; mix=np.tanh(mix*uniform_filter1d(g,int(.004*SR))[:,None]*.9); mix*=.89/np.abs(mix).max(); sf.write('/root/w/proj/demo/fight/mix.wav',mix,SR,subtype='PCM_24')
rms=lambda a,b_:round(20*np.log10(1e-9+np.sqrt((mix[int(a*SR):int(b_*SR)]**2).mean())),1); print(round(DUR,2),dict(windup=rms(w,go-.05),launch=rms(go,go+.4),V=rms(v,x),X=rms(x,y),pull=rms(y,hit-.2),hush=rms(hit-.06,hit-.01),hit=rms(hit,hit+.4),tail=rms(hit+1.5,DUR)))
