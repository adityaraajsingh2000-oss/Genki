import re,json,difflib,numpy as np,wave,glob,sherpa_onnx as s,subprocess
from multiprocessing import Pool
V='/root/w/proj/demo/vo/'; J=json.load(open(V+'tr1.json')); w=wave.open(V+'n16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768
def tx(c):
    global R
    if 'R' not in globals(): d=glob.glob('/root/w/stt/m/*/')[0]; g=lambda p:glob.glob(d+p)[0]; R=s.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'),num_threads=1)
    z=np.concatenate([np.zeros(4800,'f4'),a[max(0,int((c[0]-.04)*16000)):int((c[1]+.1)*16000)],np.zeros(8000,'f4')]); x=R.create_stream(); x.accept_waveform(16000,z); R.decode_stream(x); return x.result.text
NU=dict(zip('zero one two three four five six seven eight nine ten eleven nineteen thirty'.split(),'0 1 2 3 4 5 6 7 8 9 10 11 19 30'.split()))
def n(t):
    t=t.lower().replace('’',"'").replace('thirty-one','31').replace('thirty one','31').replace('three hundred','300').replace('a hundred and ten','110').replace('a hundred','100').replace('4:44','444').replace('4.44','444').replace('4:43','443').replace('$','').replace('%',' percent').replace('pym','pim').replace('omar','oma')
    return [NU.get(x,x) for x in re.findall(r"[a-z0-9']+",t)]
if __name__=='__main__':
    with Pool(4) as p: T=p.map(tx,J['segs'],chunksize=4)
    A=[];B=[]
    rows=json.load(open('rows1.json')); order=['NARRATOR','VOLT','REN','VANE','PIM','BRICK','MARA','DOCTOR','CAPTAIN']
    seq=[i for o in order for i,(x,t) in enumerate(rows) if x==o]
    for i in seq: A+=[(z,i) for z in n(rows[i][1])]
    for k,t in enumerate(T): B+=[(z,k) for z in n(t)][:40]
    hit={i:[] for i in seq}
    for p,q,l in difflib.SequenceMatcher(None,[x[0] for x in A],[x[0] for x in B],False).get_matching_blocks():
        for d in range(l): hit[A[p+d][1]].append(B[q+d][1])
    out=[];last=-1
    for i in seq:
        h=hit[i]
        if not h: print('MISSING',rows[i]); out.append([i,None,None]); continue
        x,y=min(h),max(h)
        if x<=last: print('SHARED piece',x,T[x],'|',rows[i][1][:50])
        if x>last+1: print('skipped pieces',[T[z] for z in range(last+1,x)],'before',rows[i][1][:40]); 
        last=max(last,y); out.append([i,x,y])
    json.dump(dict(out=out,T=T),open(V+'cut1.json','w')); print(len(seq),'lines')
