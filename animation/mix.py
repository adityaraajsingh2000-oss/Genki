import json,wave,numpy as np,soundfile as sf,subprocess; from scipy import signal
SR=48000; J=json.load(open('edl.json')); n=int(J['T']/24*SR); v,_=sf.read('/root/w/proj/demo/vo/half1.wav'); v=v if v.ndim==1 else v.mean(1); vo=np.zeros(n)
def sm(x,a,r):       # envelope with separate attack/release, at 1 kHz
    y=np.zeros(len(x)); e=0
    for i,s in enumerate(x): e+=(s-e)*(a if s>e else r); y[i]=e
    return y
for t,a,b in J['VO']:
    a0=max(0,int((a-.03)*SR)); x=v[a0:int((b+.09)*SR)].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); g=int(.05*SR); x[-g:]*=np.linspace(1,0,g); o=int((t-.03)*SR); m=min(len(x),n-o); vo[o:o+m]+=x[:m]
vo=signal.sosfilt(signal.butter(2,75,'hp',fs=SR,output='sos'),vo); pr=signal.sosfilt(signal.butter(2,[2200,5200],'bp',fs=SR,output='sos'),vo); vo=vo+.22*pr
k=48; ab=np.abs(vo[:n//k*k]).reshape(-1,k).max(1); e=sm(ab,.35,.012); g=np.minimum(1,(.16/np.maximum(e,1e-4))**.45); vo[:n//k*k]*=np.repeat(g,k); act=vo[np.abs(vo)>.01]; vo*=10**(-18/20)/np.sqrt((act**2).mean())
ab=np.abs(vo[:n//k*k]).reshape(-1,k).max(1); d=sm(np.minimum(1,ab/.06),.03,.0035); ts=np.arange(n)/SR; D=np.interp(ts,np.arange(len(d))*k/SR-.04,d)
mu,_=sf.read('mus.wav'); fx,_=sf.read('sfx.wav'); mu=mu[:n]; fx=fx[:n]; q=next(t for a,b,c,t in J['ST'] if (a,b)==('ch1','F')); g_=np.interp(ts,[q+1.8,q+1.95,q+3.15,q+3.3],[1,.35,.35,1])[:,None]; fx=fx*g_; mu=mu*(.4+.6*g_)
h=SR//4; r=np.sqrt(np.convolve((mu[:n//h*h].reshape(-1,h,2)**2).mean((1,2)),np.ones(6)/6,'same')+1e-9); mg=np.minimum(1.35,10**(-21.5/20)/np.maximum(r,1e-3))**.7; mu=mu*np.interp(ts,np.arange(len(mg))*h/SR+h/SR/2,mg)[:,None]
bed=mu*.62*(1-.62*D)[:,None]+np.tanh(fx*.60)*(1-.62*D)[:,None]; bed[:,0]-=0; mid=signal.sosfilt(signal.butter(1,[900,3500],'bp',fs=SR,output='sos'),bed,axis=0); bed-=mid*(.36*D)[:,None]
x=bed+vo[:,None]; p=np.abs(x).max(1); w=int(.004*SR); from scipy.ndimage import maximum_filter1d,uniform_filter1d
q=np.minimum(1,.80/np.maximum(maximum_filter1d(p,2*w+1),1e-6)); q=uniform_filter1d(q,w); x*=q[:,None]
f=int(.25*SR); x[-f:]*=np.cos(np.linspace(0,np.pi/2,f))[:,None]
sf.write('mix.wav',x,SR,subtype='PCM_24'); sf.write('bed.wav',bed,SR,subtype='PCM_16')
