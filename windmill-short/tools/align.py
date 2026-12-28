import json,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from pocketsphinx import Decoder,get_model_path
a,sr=sf.read('am_fenrir.wav'); segs=json.load(open('am_fenrir.wav.json'))
d=Decoder(samprate=16000,lm=None,loglevel='FATAL')
out=[]
for s,e,t in segs:
    x=a[int(s*sr):int(e*sr)]; x=resample_poly(x,2,3); x=np.concatenate([np.zeros(1600),x,np.zeros(1600)]); b=(np.clip(x,-1,1)*32767).astype(np.int16).tobytes()
    raw=t.split(); norm=[re.sub(r"[^a-z']","",w.lower()) for w in raw]
    miss=[w for w in norm if d.lookup_word(w) is None]
    if miss: print('oov',miss)
    d.set_align_text(' '.join(norm)); d.start_utt(); d.process_raw(b,full_utt=True); d.end_utt()
    r=[(re.sub(r'\(\d+\)','',z.word),z.start_frame/100-.1,z.end_frame/100-.1) for z in d.seg() if not z.word.startswith('<') and not z.word.startswith('[')]
    if [q[0] for q in r]!=norm: print('BAD',t,r)
    out+=[dict(w=w,s=round(s+max(0,q[1]),3),e=round(s+q[2],3)) for w,q in zip(raw,r)]
json.dump(out,open('/home/user/Genki/windmill-short/src/words.json','w'),indent=0)
print(len(out),out[-1]); print(' '.join(f"{o['w']}@{o['s']:.1f}" for o in out))
