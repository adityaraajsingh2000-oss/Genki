import json,numpy as np,wave,subprocess
V='/root/w/proj/demo/vo/'; SR=48000
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',V+'narr1.mp3','-ac','1','-ar',str(SR),V+'n48.wav'],check=True)
w=wave.open(V+'n48.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768
C=json.load(open(V+'cut1.json')); J=json.load(open(V+'tr1.json'))['segs']; rows=json.load(open('rows1.json')); L=C['out']; T={}
# start/end of each line; loose pieces after a line belong to that line
for n,(i,x,y) in enumerate(L):
    if x is None: continue
    nx=next((q[1] for q in L[n+1:] if q[1] is not None),len(J)); T[i]=[J[x][0],J[max(y,nx-1)][1]]
ig=next(n for n,q in enumerate(L) if rows[q[0]][1].startswith("He's got a machine")); k=L[ig][1]-1; T[L[ig][0]][0]=J[k][0]; T[L[ig-1][0]][1]=J[k-1][1]      # this piece opens the machine line
s,e=J[97]; m=int((s+.3)*SR); n=int((e-.6)*SR); h=960; E=np.array([np.sqrt((a[k:k+h]**2).mean()) for k in range(m,n,h//2)]); E=np.convolve(E,np.ones(5)/5,'same')
txt="She has three hundred more. By the first winter, they stop exploding."; g=s+(e-s)*27/len(txt); r=np.array([(m+k*h//2)/SR for k in range(len(E))]); c=r[np.argmin(E+.02*abs(r-g))]; print('split at %.2f in %.2f-%.2f, guess %.2f'%(c,s,e,g))
ia=next(i for i,(x,t) in enumerate(rows) if t.startswith('She has three hundred')); ib=next(i for i,(x,t) in enumerate(rows) if t.startswith('By the first winter')); T[ia][1]=c-.02; T[ib][0]=c+.02
rms=lambda x:(lambda q:np.sqrt((q[abs(q)>.01]**2).mean()))(x)
ref=rms(np.concatenate([a[int(p*SR):int(q*SR)] for i,(p,q) in T.items() if rows[i][0]=='NARRATOR'])); gain={}
for who in {x for x,_ in rows}-{'NARRATOR','#'}:
    z=[a[int(p*SR):int(q*SR)] for i,(p,q) in T.items() if rows[i][0]==who]
    if z: gain[who]=float(np.clip(ref/rms(np.concatenate(z)),.5,2.5))
print({k:round(v,2) for k,v in gain.items()})
out=[];tl=[];t=0.;prev=None
for i,(who,txt) in enumerate(rows):
    if who=='#':
        if out: out.append(np.zeros(int(.9*SR),'f4')); t+=.9
        tl.append(['#',txt,round(t,2),round(t,2)]); prev=None; continue
    if i not in T: continue
    p,q=T[i]; p=max(0,p-.05); q=q+.10
    if prev is not None:
        pw,pi=prev; gap=.32 if who!=pw else .30
        if who==pw and T[i][0]>T[pi][1]: gap=float(np.clip(T[i][0]-T[pi][1]-.15,.12,.8))
        out.append(np.zeros(int(gap*SR),'f4')); t+=int(gap*SR)/SR
    x=a[int(p*SR):int(q*SR)].copy()*gain.get(who,1.); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f*2:]*=np.linspace(1,0,f*2); out.append(x); tl.append([who,txt,round(t,2),round(t+len(x)/SR,2)]); t+=len(x)/SR; prev=(who,i)
y=np.concatenate(out); y=np.tanh(y*1.05)
w=wave.open(V+'half1.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); w.close(); json.dump(tl,open(V+'half1.json','w'),indent=0)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',V+'half1.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','-b:a','192k','volt_first_half_voices.mp3'],check=True)
print('length %d:%02d'%divmod(int(t),60)); [print('%7.2f %s'%(r[2],r[1])) for r in tl if r[0]=='#']
