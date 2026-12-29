import json,wave,numpy as np,difflib
from multiprocessing import Pool
import cut1
tl=[r for r in json.load(open(cut1.V+'half1.json')) if r[0]!='#']; w=wave.open(cut1.V+'h16.wav'); cut1.a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768
if __name__=='__main__':
    with Pool(4) as p: T=p.map(cut1.tx,[(r[2],r[3]) for r in tl],chunksize=3)
    bad=0
    for r,t in zip(tl,T):
        k=difflib.SequenceMatcher(None,' '.join(cut1.n(r[1])),' '.join(cut1.n(t))).ratio()
        if k<.9: bad+=1; print('%.2f'%k,r[0],r[2],r[1][:70],'=>',t[:80])
    print(len(tl),'lines,',bad,'to look at')
