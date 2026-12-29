# finish for the army shots: python armypost.py <L|M|N|O> [frames]
import cpost2 as P; from cpost2 import *
NA=dict(L=58,M=60,N=88,O=60); PLT=dict(L='A',M='B',N='N',O='N'); SC=.5
_t={}
def puff(i):            # soft lumpy smoke stamps, lit from above
    if i not in _t:
        r=np.random.default_rng(i); n=128; y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j].astype(np.float32); m=np.zeros((n,n),np.float32)
        for _ in range(9): a,d,q=r.uniform(0,6.28),r.uniform(0,.45),r.uniform(.28,.5); m=np.maximum(m,np.clip(1.15-np.hypot(x-d*np.cos(a),y-d*np.sin(a))/q,0,1))
        m=(np.clip(m*1.5,0,1)*np.clip((1-np.hypot(x,y))*3,0,1)).astype(np.float32); g=cv2.GaussianBlur(m,(0,0),7); lit=np.clip(.55-(cv2.Sobel(g,cv2.CV_32F,0,1,ksize=5)*-.055)-y*.30,0,1).astype(np.float32); _t[i]=(cv2.GaussianBlur(m,(0,0),2),lit)
    return _t[i]
def smoke(im,trs,ca,cb,amt=1.):
    h,w=int(H*SC),int(W*SC); A=np.zeros((h,w),np.float32); Lm=np.full((h,w),.5,np.float32); D=[]
    for j,tr in enumerate(trs):
        for i in range(len(tr)):
            D.append((tr[i],i+j*7))
            if i+1<len(tr):
                p,q=tr[i],tr[i+1]; g=math.hypot(p[0]-q[0],p[1]-q[1]); k=int(min(10,g/max(3.,.55*(p[2]+q[2])/2))); D+=[([a+(b-a)*z/(k+1) for a,b in zip(p,q)],i+j*7+z*3) for z in range(1,k+1)]
    D.sort(key=lambda d:-d[0][4])
    for (x,y,r,a,z),s in D:
        r=min(max(r,1.6),520)*SC*1.25; x*=SC; y*=SC
        if x+r<0 or y+r<0 or x-r>w or y-r>h: continue
        n=max(3,int(2*r)); m,l=puff(s%12); m=cv2.resize(m,(n,n),interpolation=cv2.INTER_AREA if n<128 else cv2.INTER_LINEAR); l=cv2.resize(l,(n,n)); x0,y0=int(x-r),int(y-r); xa,ya,xb,yb=max(0,x0),max(0,y0),min(w,x0+n),min(h,y0+n)
        if xb<=xa or yb<=ya: continue
        S_=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0)); R=(slice(ya,yb),slice(xa,xb)); al=m[S_]*min(1,a*1.25)*.62*amt; Lm[R]=Lm[R]*(1-al)+l[S_]*al; A[R]=1-(1-A[R])*(1-al)
    A=cv2.resize(A,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; Lm=cv2.resize(Lm,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return im*(1-A)+(C(ca)*(1-Lm)+C(cb)*Lm)*A
def clouds(im,t,c,sp,n=16,seed=3,al=.5,near=False):   # cloud banks streaming out of the flight direction
    r=np.random.default_rng(seed); D=[]
    for i in range(n):
        a,z0=r.uniform(0,6.283),r.random(); z=(z0-sp*t)%1.; d=60+(26000 if near else 5200)*(1/(z*9+.35)-.1)/9; D.append([[c[0]+math.cos(a)*d*1.3,c[1]+abs(math.sin(a))*d*(1 if r.random()<.75 else -1)*.8,(260 if near else 90)/(z*3+.35),al*min(1,(1-z)*4)*min(1,z*8+.2),z]])
    return smoke(im,D,'#5a3f86','#f0a08a',1.)
def frameA(s,f):
    t=f/FPS; p=O+FG+'/%s/%04d'%(s,f); a=cv2.imread(p+'.png',-1).astype(np.float32)/255; a=a if a.shape[1]==W else cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1); fx=json.load(open(p+'.json'))
    im=bg(PLT[s],0,fx); met=fx.get('met')
    if s in 'NO': im=clouds(im,t,met[:2],.16,22,3,.42)
    if s=='L': m=L0(); [poly(m,q) for q in fx['sh']]; im=im*(1-.62*cv2.GaussianBlur(m,(0,0),9)[...,None])
    far=fx['tr']; im=smoke(im,far,'#6a5290','#ffd2b0' if s!='M' else '#f3d9e8',.95 if s!='M' else .55)
    if met: im=scr(im,radial(met,fx['metr']*3.)*.5,C('#ff9a5a'))
    if s in 'NO': im=radblur(im,met,.05)*.6+im*.4
    al=a[...,3:]; im=im*(1-al)+a[...,:3]*al
    if s in 'NO': im=wisps(im,met,fx['metr']*1.1,t,.40)*(1-al*0) if False else im
    for x,y,z,r in fx['gl']:
        if z<.5: continue
        nr=min(fx['gl'],key=lambda q:q[2])
        if s=='O' and z>nr[2]*1.2 and math.hypot(x-nr[0],y-nr[1])<430: continue      # hidden behind the front missile
        r=min(r,700); im=scr(im,radial((x,y),max(6,r*1.25))*.32,C('#ff7a2a')); im=scr(im,radial((x,y),max(3,r*.45))*.80,C('#ffe6a8'))
    if s=='L': im=smoke(im,[[q for q in tr if q[4]<16] for tr in far],'#6a5290','#ffc9a0',.45)
    if s in 'NO': im=clouds(im,t,met[:2],.55,5,8,.16,True)
    if s=='O' and t>2.28: k=ez((t-2.28)/.2); im=im*(1-k)+C('#fff3d8')*k
    k=fx.get('shk',0); im=embers(im,t+2,26,5) if s=='L' else im
    if k>.01: im=xf(im,1+.010*min(1,k)+.004,min(15,9*k)*math.sin(f*2.3),min(15,9*k)*math.cos(f*2.9))
    return Q.grade(im,f,'Z')
if __name__=='__main__':
    s=sys.argv[1]
    if len(sys.argv)>2: os.makedirs(O+'still',exist_ok=True); [cv2.imwrite(O+'still/%s_%04d.jpg'%(s,int(f)),fin(frameA(s,int(f)),int(f)),[1,93]) for f in sys.argv[2:]]
    else:
        e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','10','-pix_fmt','yuv444p',O+s+'.mp4'],stdin=subprocess.PIPE)
        for f in range(NA[s]): e.stdin.write(fin(frameA(s,f),f).tobytes())
        e.stdin.close(); e.wait(); print('POST',s)
