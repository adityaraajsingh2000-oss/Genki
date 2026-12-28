import sys,re,json,numpy as np,soundfile as sf,glob,os
from kokoro_onnx import Kokoro
V='node_modules/kokoro-js/voices/'
np.savez('voices.npz',**{os.path.basename(f)[:-4]:np.fromfile(f,np.float32).reshape(-1,1,256) for f in glob.glob(V+'?m_*.bin')})
k=Kokoro('k.onnx','voices.npz')
txt=open('/home/user/Genki/windmill-short/audio/script.txt').read()
voice,speed,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]
paras=[p.strip() for p in txt.split('\n\n') if p.strip()]
def trim(a,sr,th=.012):
    i=np.where(np.abs(a)>th)[0]; return a[max(0,i[0]-int(.02*sr)):i[-1]+int(.06*sr)]
A=[];segs=[];t=0
for pi,p in enumerate(paras):
    for s in re.split(r'(?<=[.?!])\s+',p):
        a,sr=k.create(s,voice=voice,speed=speed,lang='en-us'); a=trim(a,sr)
        segs.append((t/sr,(t+len(a))/sr,s)); A.append(a); t+=len(a)
        gap=int(sr*(.16 if len(s.split())>3 else .12)); A.append(np.zeros(gap)); t+=gap
    gap=int(.12*sr); A.append(np.zeros(gap)); t+=gap
a=np.concatenate(A); sf.write(out,a,sr); json.dump(segs,open(out+'.json','w'),indent=0); print(voice,speed,len(a)/sr)
