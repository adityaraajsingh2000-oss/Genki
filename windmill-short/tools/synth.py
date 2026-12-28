"""Word cues + synthesized effects shared by the two mixes (WORDS = path of the word timings)."""
import json,os,re,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; R=np.random.default_rng(7)
W=json.load(open(os.environ.get('WORDS','src/words.json'))); n=lambda s:re.sub(r"[^a-z']","",s.lower()); L=[n(w['w']) for w in W]
def at(p,k=0):
    q=[n(x) for x in p.split()]
    for i in range(len(L)):
        if L[i:i+len(q)]==q: return W[i+k]['s']
    raise KeyError(p)
T=W[-1]['e']+.4; N=int(T*SR); fx=np.zeros(N)
t_=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,fs=SR,output='sos'),x)
def noise(d): return R.standard_normal(int(d*SR))
def put(s,x,g=1.):
    i=int(max(0,s)*SR); x=x[:max(0,N-i)]; fx[i:i+len(x)]+=g*x
def env(d,a=.005,k=6): t=t_(d); return np.minimum(1,t/a)*np.exp(-k*t/d)
def whoosh(d=.5,a=250,b=1600): t=t_(d); return bp(noise(d),a,b)*np.sin(np.pi*t/d)**2*1.6
def thud(f=70,d=.45): t=t_(d); return np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-18*t))/18*3))*env(d)+.5*lp(noise(d),500)*env(d,.002,16)
def clang(f=310,d=1.1): t=t_(d); return sum(np.sin(2*np.pi*f*m*t+m)*np.exp(-t*(3+m))/(1+i*.5) for i,m in enumerate([1,1.58,2.24,2.92,4.1]))*.45
def pop(f=500,d=.09): t=t_(d); return np.sin(2*np.pi*(f*t+f*3*t*t))*env(d,.003,5)
def ding(f=1250,d=.6): t=t_(d); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*env(d,.002,6)*.5
def creak(d=.6,f=130): t=t_(d); p=np.cumsum(f*(1+.35*np.sin(2*np.pi*2.2*t)))/SR; return bp(np.sign(np.sin(2*np.pi*p))*.6,300,2200)*np.sin(np.pi*t/d)*.7
def zap(d=.45): t=t_(d); return bp(noise(d)*(np.sin(2*np.pi*60*t)>0),1200,7000)*env(d,.002,4)
def cheer(d=1.6): t=t_(d); return sum(bp(noise(d),f,f*1.25) for f in (500,800,1200,1700))*np.minimum(1,t/.15)*np.exp(-1.3*t)*.8
def loop(s,e,every,fn,g):
    while s<e: put(s,fn(),g); s+=every
def wind(s,e,g,a=200,b=700):
    d=e-s; t=t_(d); x=bp(noise(d),a,b)*(.7+.3*np.sin(2*np.pi*.4*t)); f=np.minimum(1,np.minimum(t/.15,(d-t)/.15)); put(s,x*f,g)
sw=lambda:whoosh(.5,120,500)
