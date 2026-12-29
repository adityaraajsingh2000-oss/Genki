import sherpa_onnx as s,glob,wave,numpy as np,sys,json
from multiprocessing import Pool
V='/root/w/proj/demo/vo/'; w=wave.open(V+'n16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768; T=len(a)/16000
st=[];en=[]
for l in open(V+'sil.txt'): (st if 'start' in l else en).append(float(l.split()[1]))
segs=[];p=0.
for i,b in enumerate(st):
    if b-p>.08: segs.append((p,b))
    p=en[i] if i<len(en) else T
if T-p>.1: segs.append((p,T))
ch=[];c=None
for x,y in segs:      # windows of up to 14 s cut at pauses
    if c and y-c[0]<14: c[1]=y
    else: c=[x,y]; ch.append(c)
def go(c):
    global R
    if 'R' not in globals():
        d=glob.glob('/root/w/stt/m/*/')[0]; g=lambda p:glob.glob(d+p)[0]; R=s.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'),num_threads=1)
    q=np.concatenate([np.zeros(3200,'f4'),a[max(0,int((c[0]-.05)*16000)):int((c[1]+.12)*16000)],np.zeros(6400,'f4')]); x=R.create_stream(); x.accept_waveform(16000,q); R.decode_stream(x); return x.result.text.strip()
with Pool(4) as p: t=p.map(go,ch,chunksize=2)
json.dump(dict(segs=segs,ch=ch,text=t),open(V+'tr1.json','w'))
for c,x in zip(ch,t): print('%.1f-%.1f %s'%(c[0],c[1],x))
