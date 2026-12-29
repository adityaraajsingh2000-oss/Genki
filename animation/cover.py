import json,glob,numpy as np
W,H=1920,1080; S=np.diag([1.,-1.,-1.])
for s in 'ABCDEFHIJKLM':
    try: q=json.load(open(f'ch1/p_{s}.json'))
    except Exception as e: print(s,'no plate'); continue
    Kp=np.array([[q['f'],0,q['w']/2],[0,q['f'],q['h']/2],[0,0,1.]]); w=[0,0,0,0]; bad=[]
    fs=sorted(glob.glob(f'ch1/fg2/{s}/*.json'))
    for p in fs:
        cm=json.load(open(p))['cam']; f=cm['f']; Kf=np.array([[f,0,W/2],[0,f,H/2],[0,0,1.]])
        M=np.linalg.inv(Kf@S@np.array(cm['R']).T@np.array(q['R'])@S@np.linalg.inv(Kp))
        c=M@np.array([[0,W,W,0],[0,0,H,H],[1,1,1,1.]]); c=c[:2]/c[2]
        e=[c[0].min(),c[1].min(),q['w']-c[0].max(),q['h']-c[1].max()]
        w=[min(a,b) for a,b in zip(w,e)]
        if min(e)<-1: bad.append(int(p[-9:-5]))
    print(s,len(fs),'overrun L,T,R,B px',[round(x) for x in w],'bad frames',(bad[0],bad[-1],len(bad)) if bad else '-')
