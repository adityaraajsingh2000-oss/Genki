# the first half as one list: pictures, voice pieces and captions, all in film seconds
import json,re,wave,numpy as np
V='/root/w/proj/demo/vo/'; w=wave.open(V+'half1.wav'); SR=w.getframerate(); ch=w.getnchannels(); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,ch).mean(1)/32768; print(SR,ch,len(a)/SR)
h=int(.01*SR); env=np.sqrt(np.convolve(a[:len(a)//h*h].reshape(-1,h).std(1)**2,np.ones(3)/3,'same')); P=[]
def add(d,src,**k): P.extend([(src,s,n) for s,n in k.items()])
OLD=[('cold2','A',0,138),('cold2','L',0,58),('cold2','M',0,60),('cold2','N',0,88),('cold2','O',0,60),('cold2','B',0,106)]+[('cold2',s,0,n) for s,n in dict(C=84,D=108,E=174,F=96,G=100,H=96).items()]+[('ch1',s,0,n) for s,n in dict(A=120,B=108,C=92,D=104,E=96,F=84,G=30,H=126,I=168,J=124,K=138,L=96,M=132).items()]
JOBS=eval(re.search(r'(?m)^JOBS = (.*)$',open('/home/user/Genki/animation/go2.py').read()).group(1)); J={k:n for f,k,n in JOBS}; ordr='A B C D E F G GB H HB IA IB IC ID IE DA DB DC DD DE PA PB PC PD PE LA LB LC LD LE LF LG LH LI LJ LK LL LM LN LO LP LQ SA SB SC SD SE SF SG SI SJ SK SL SM RA RB RC RD RE RF RG MA MB MC MD ME MF MG MH MI VA VB VC VD VE VF VG'.split(); assert sorted(ordr)==sorted(J)
E=[];t=0; ST={}
for g,s,i,o in OLD+[('ch2',s,0,J[s]) for s in ordr]: ST.setdefault((g,s,i),t/24); E.append((g,s,i,o,t)); t+=o-i
print([x[:4] for x in E[:8]]);print('frames',t,'%.2f s'%(t/24)); OFF=ST[('ch2','E',0)]-80.667
def S(g,s,i=0): return ST[(g,s,i)]
L=[x for x in json.load(open(V+'half1.json')) if x[0]!='#']
def split(text,t0,t1,parts):          # find the pause between two phrases near where the letters say it should be
    n=[len(p) for p in parts]; out=[t0]; 
    for k in range(1,len(parts)):
        g=t0+(t1-t0)*sum(n[:k])/sum(n); best=None
        for c in np.arange(max(out[-1]+.5,g-.5),min(t1-.2,g+.5),.02):
            i=int(c*SR/h); e=env[max(0,i-6):i+7].mean(); sc=np.log10(e+1e-5)+1.0*abs(c-g); best=min(best or (9,0),(sc,c))
        out.append(best[1] if best else g)
    return out+[t1]
def phrases(s):
    r=[]
    for z in re.findall(r'[^.!?]+[.!?]+"?|[^.!?]+$',s.replace('4:44','4;44')):
        z=z.strip().replace('4;44','4:44')
        while len(z)>44:
            c=[m.end() for m in re.finditer(r'[,:] | (?=(?:and|but|that|to|with|so|for|on|at|in|when|like|where|because|she|he|you|they|every|been|from|of|is|than) )',z) if 9<m.end()<len(z)-8]
            c=c or [m.end() for m in re.finditer(' ',z)]
            k=min(c,key=lambda q:abs(q-len(z)/2)-(9 if z[q-2] in ',:' else 0)); r.append(z[:k].strip()); z=z[k:].strip()
        r.append(z)
    return r
VO=[]; CAP=[]
def put(t,a0,a1): VO.append((round(float(t),3),round(float(a0),3),round(float(a1),3)))
find=lambda s:next(x for x in L if s in x[1])
def line(s,parts,times,cap=None):     # one recorded line, its phrases laid on given film times
    x=find(s); q=split(x[1],x[2],x[3],parts); last=0
    for p,a0,a1,tt in zip(parts,q,q[1:],times):
        if tt is None: tt=last
        tt=max(tt,last); put(tt,a0,a1); last=tt+a1-a0
c='cold2'
line('In four minutes',['x'],[S(c,'A')+.45]); line('The army threw',['x'],[S(c,'L')+.3]); line("didn't even",['x'],[S(c,'B')+2.75]); line('noodles',['And this guy is','worried about his noodles.'],[S(c,'C')+1.6,S(c,'D')+.2]) 
line("The gym guy",["The gym guy says he's weak.","The landlord says he's late.","His doctor says he's low on iron."],[S(c,'E')+.35,S(c,'E')+2.5,S(c,'E')+4.55]); line("all wrong",["They're all wrong.","But to be fair, so is he."],[S(c,'F')+.3,S(c,'F')+1.75]); line("Let's go back",['x'],[S(c,'G')+.65]); c='ch1'
line("You're nineteen",["You're nineteen.","You deliver parcels.","You have never missed a day.","Not once.","Nobody has ever noticed."],[S(c,'A')+1.25,S(c,'A')+2.6,S(c,'B')+.25,S(c,'B')+2.55,S(c,'C')+1.95])
line('Last stop',['x'],[S(c,'D')+.2]); line('You knock',["You knock.","4:44 in the afternoon.","Blue sky.","Not one cloud."],[S(c,'E')+.4,S(c,'E')+2.4,S(c,'F')+.3,S(c,'F')+1.6]); line('Three hundred million',["Three hundred million volts.","You check if you're dead.","You're not.","You check again."],[S(c,'I')+.2,S(c,'I')+1.95,S(c,'I')+3.5,S(c,'I')+4.7])
line('An old woman',["An old woman opens the door.","She looks at the crater.","She looks at you."],[S(c,'J')+.35,S(c,'J')+2.0,S(c,'J')+3.5]); line("You're late",['x'],[S(c,'K')+1.45]); line('And she signs',['x'],[S(c,'K')+3.5]); line('rubber boots',["Inside is one pair of rubber boots.","Your size."],[S(c,'L')+.1,S(c,'L')+2.75])
new=[(find('You go home'),S('ch2','A')+.5),(find("just you two"),S('ch2','B')+.3),(find('She hugs you'),S('ch2','C')+.2),(find('Remember that'),S('ch2','D')+.9)]+[(x,x[2]+OFF) for x in L if x[2]>80.5]
for x,tt in new:
    put(tt,x[2],x[3]); ph=phrases('Page two.' if 'Page two' in x[1] else x[1]); q=split(x[1],x[2],x[3],ph)
    for p,a0,a1 in zip(ph,q,q[1:]): CAP.append([round(tt+a0-x[2]-.04,2),round(tt+a1-x[2]+.02,2),p])
for i in range(len(CAP)-1):
    if CAP[i+1][0]-CAP[i][1]<.35: CAP[i][1]=CAP[i+1][0]-.02
    else: CAP[i][1]+=.25
VO.sort()
for p,q in zip(VO,VO[1:]):
    if p[0]+p[2]-p[1]>q[0]+.02: print('overlap',p,q)
json.dump(dict(E=E,VO=VO,CAP=CAP,T=t,ST=[[*k,v] for k,v in ST.items()],OFF=OFF),open('edl.json','w'))
print([x for x in CAP if x[1]-x[0]<.6]); print([v for v in VO if v[0]<110])
