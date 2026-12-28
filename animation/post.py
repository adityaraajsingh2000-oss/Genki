# 2D effects + grade.  python post.py <shot>            -> demo/out/<shot>.mp4 (lossless-ish)
#                      python post.py still a.png ...   -> demo/still/p_*.jpg
import sys,json,glob,os,subprocess,math,numpy as np,cv2
cv2.setNumThreads(1); W,H=1920,1080; B='/root/w/proj/demo/'
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); VG=((XX/W-.5)**2*1.1+(YY/H-.5)**2*1.3)
C=lambda h:np.array([int(h[i:i+2],16) for i in (5,3,1)],np.float32)/255   # BGR
P=lambda p:(int(max(-9e3,min(9e3,p[0]))*8),int(max(-9e3,min(9e3,p[1]))*8))
def line(m,a,b,w,v=1.): cv2.line(m,P(a),P(b),float(v),max(1,int(round(w))),cv2.LINE_AA,3)
def poly(m,pts,v=1.): cv2.fillPoly(m,[np.array([P(p) for p in pts],np.int32)],float(v),cv2.LINE_AA,3)
def L0(): return np.zeros((H,W),np.float32)
def glow(m,s):            # blur at reduced size
    k=max(1,int(s/3)); h,w=max(2,H//k),max(2,W//k); x=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(x,(0,0),s/k),(W,H),interpolation=cv2.INTER_LINEAR)
def radial(c,s): return np.exp(-((XX-c[0])**2+(YY-c[1])**2)/(2*s*s))
def scr(im,m,col): return 1-(1-im)*(1-np.clip(m,0,1)[...,None]*col)
def over(im,m,col): m=np.clip(m,0,1)[...,None]; return im*(1-m)+col*m
def jag(r,a,b,rough=.22,n=5):
    pts=[np.array(a,float),np.array(b,float)]; d=np.hypot(*(pts[1]-pts[0]))*rough
    for _ in range(n):
        q=[pts[0]]
        for u,v in zip(pts,pts[1:]): t=v-u; l=np.hypot(*t)+1e-6; q+=[(u+v)/2+np.array([-t[1],t[0]])/l*r.normal()*d*.55,v]
        pts=q; d*=.52
    return pts
def bolt(m,r,a,b,w,rough=.22,br=.35,dep=0):
    p=jag(r,a,b,rough); n=len(p)
    for i,(u,v) in enumerate(zip(p,p[1:])): line(m,u,v,w*(1-.65*i/n))
    if dep<2 and r.random()<br+.3:
        for _ in range(1+int(r.random()<br)):
            k=int(r.integers(n//5,n*3//4)); t=np.array(b,float)-np.array(a,float); an=r.normal()*.7; t=np.array([t[0]*math.cos(an)-t[1]*math.sin(an),t[0]*math.sin(an)+t[1]*math.cos(an)])*r.uniform(.25,.5); bolt(m,r,p[k],p[k]+t,w*.55,rough,br*.6,dep+1)
CY,BL,VI=C('#7df0ff'),C('#2f7dff'),C('#8a5bff')
def zap(im,m,a=1.,wide=34):
    im=scr(im,glow(m,wide)*3.2*a,BL); im=scr(im,glow(m,11)*2.0*a,CY); return over(im,m*a,np.array([1,1,.97],np.float32))
def fxs(im,fx,f,shot):
    g=f//3; r=np.random.default_rng(1000+g*7+ord(shot)); r2=np.random.default_rng(5+(f//2)*3+ord(shot)); inside=lambda c:len(c)<3 or c[2]>0
    if fx.get('vig'): a=fx['vig']; k=np.clip(1-a*(.42+2.0*VG),0.12,1)[...,None]; im=im*k*(1-a*np.array([-.10,.10,.22],np.float32)*.8)
    if 'fire' in fx: q=fx['fire']; im=scr(im,radial(q['c'],q['r']*1.5)*.75*q['a'],C('#ff7a22')); im=scr(im,radial(q['c'],q['r']*3.2)*.26*q['a'],C('#ff5a2a'))
    if 'warm' in fx: q=fx['warm']; im=scr(im,radial(q['c'],620)*q['a'],C('#ff8a3a'))
    if 'chunks' in fx:
        m=L0()
        for a,b,s in fx['chunks']:
            a,b=np.array(a[:2]),np.array(b[:2]); d=b-a; l=np.hypot(*d)
            if l<4 or l>4000: continue
            n=np.array([-d[1],d[0]])/l*s*.62; a2=a+d/l*s*.9; poly(m,[a2+n,a2-n,b+d*.8],.85)
        im=over(im,m*.80,C('#ffb04a')); im=scr(im,glow(m,16)*1.1,C('#ff6a1e'))
    if 'trail' in fx:
        t=[p for p in fx['trail'] if p[2]>0]; m=L0()
        if len(t)>2:
            Lp,Rp=[],[]
            for i,p in enumerate(t):
                q=t[min(i+1,len(t)-1)]; o=t[max(i-1,0)]; d=np.array([q[0]-o[0],q[1]-o[1]]); l=np.hypot(*d)+1e-6; w=min(60,430/p[2])*(1-i/(len(t)-1))*min(1,i/6)**.8; n=np.array([-d[1],d[0]])/l*w; Lp.append(np.array(p[:2])+n); Rp.append(np.array(p[:2])-n)
            k=1; poly(m,Lp[k:]+Rp[k:][::-1]); im=over(im,cv2.GaussianBlur(m,(0,0),3)*.42,C('#fff3ff'))
    for nm in ('ring2','ring'):
        if nm in fx and fx[nm]['a']>0 and inside(fx[nm]['c']):
            q=fx[nm]; m=L0(); rr=q['r']; fl=q['flat']
            if rr<6000:
                th=max(2,rr*.055*q['a']+2); cv2.ellipse(m,P(q['c']),(int(rr*8),int(rr*fl*8)),0,0,360,1.,int(th),cv2.LINE_AA,3); im=over(im,m*q['a']*.85,C('#ffffff')); im=scr(im,glow(m,22)*1.4*q['a'],C('#8fd8ff'))
    q=fx.get('air')
    if q and all(p[2]>0 for p in q['lo']+q['hi']):
        m=L0(); n=len(q['lo'])
        for i in range(n): j=(i+1)%n; poly(m,[q['lo'][i],q['lo'][j],q['hi'][j],q['hi'][i]],.62)
        for a,b in q['sp']:
            d=np.array([b[0]-a[0],b[1]-a[1]]); l=np.hypot(*d)+1e-6; w=np.array([-d[1],d[0]])/l*q['w']*.55; poly(m,[np.array(a[:2])+w,np.array(a[:2])-w,b],1.)
        for i in range(n): line(m,q['hi'][i],q['hi'][(i+1)%n],q['w']*.35,1.)
        im=over(im,m*q['a']*.85,C('#ffffff')); im=scr(im,glow(m,12)*.7*q['a'],C('#d8c8ff'))
    if 'flare' in fx:
        q=fx['flare']; c=q['c']; R=q['r']; im=scr(im,radial(c,R*.55)*.9*q['a'],C('#ffb066')); m=L0()
        for an,l in ((.35,2.6),(1.92,1.5)):
            u=np.array([math.cos(an),math.sin(an)]); n=np.array([-u[1],u[0]])*R*.035; p=np.array(c[:2]); poly(m,[p+u*R*l,p+n,p-u*R*l,p-n])
        im=scr(im,cv2.GaussianBlur(m,(0,0),2)*.85*q['a'],C('#fff0c8'))
    if 'embers' in fx:
        q=fx['embers']; v=np.array(q['v']); l=np.hypot(*v)+1e-6; v=v/l; m=L0(); rr=np.random.default_rng(77)
        for i in range(90):
            ph=(rr.random()+f/60*rr.uniform(1.2,2.6))%1; o=rr.normal(size=2)*150; p=np.array(q['c'][:2])+o*(1+ph)+v*(ph*1500-100); line(m,p,p+v*rr.uniform(14,60),rr.uniform(2,5)*(1-ph)+1,1-ph)
        im=scr(im,glow(m,8)*1.5,C('#ff7a2a')); im=over(im,m,C('#ffe9a0'))
    if 'lines' in fx and fx['lines']['a']>.02 and inside(fx['lines']['c']):
        q=fx['lines']; c=np.clip(np.array(q['c'][:2]),[-300,-300],[W+300,H+300]); m=L0()
        for i in range(74):
            th=r2.random()*6.283; u=np.array([math.cos(th),math.sin(th)]); R0=r2.uniform(620,1050); w=r2.uniform(.002,.011); n=np.array([-u[1],u[0]]); poly(m,[c+u*R0,c+u*2600+n*2600*w,c+u*2600-n*2600*w],r2.uniform(.4,1))
        im=over(im,cv2.GaussianBlur(m,(0,0),1.2)*.42*q['a'],C('#ffffff'))
    if fx.get('hlines'):
        m=L0(); rr=np.random.default_rng(3); T_=f/60
        for i in range(46): y=rr.random()*H; sp=rr.uniform(5200,9000); l=rr.uniform(260,900); x=(rr.random()*4000-sp*T_)%4000-1000; ed=abs(y/H-.52)*2; line(m,(x,y),(x+l,y),rr.uniform(1.5,6),.25+.75*ed)
        M=cv2.getRotationMatrix2D((W/2,H/2),7*min(1,fx['hlines']),1.15); m=cv2.warpAffine(m,M,(W,H)); im=over(im,cv2.GaussianBlur(m,(0,0),1)*.45*fx['hlines'],C('#ffffff'))
    if fx.get('vlines'):
        m=L0(); 
        for i in range(60): x=r2.random()*W; y=r2.uniform(-600,H); line(m,(x,y),(x,y+r2.uniform(300,900)),r2.uniform(1.5,6),r2.uniform(.3,1))
        im=over(im,cv2.GaussianBlur(m,(0,0),1)*.45*fx['vlines'],C('#ffffff'))
    if 'veins' in fx:
        q=fx['veins']; m=L0(); c,mm=np.array(q['c'][:2]),np.array(q['m'][:2]); base=math.atan2(*(mm-c)[::-1])
        for i in range(9): th=base+r.uniform(-1.35,1.35); bolt(m,r,c,c+np.array([math.cos(th),math.sin(th)])*q['r']*1.25*q['k']*r.uniform(.5,1),r.uniform(5,11),.24,.8)
        im=zap(im,m,q['a'],42)
    if 'bolt' in fx and inside(fx['bolt']['c']) and fx['bolt']['r']<4000:
        q=fx['bolt']; c=np.array(q['c'][:2]); R=max(6,q['r']); a=q['a']; m=L0(); fl=1+.18*math.sin(f*2.4)
        k_=min(1,(230/R)**.6); im=scr(im,radial(c,R*2.6*fl)*.42*a*k_,BL); im=scr(im,radial(c,R*.95*fl)*.50*a*k_,CY)
        for i in range(int(3+5*a)):              # rooted in the fist itself
            th=r.random()*6.283; e=np.array([math.cos(th),math.sin(th)]); bolt(m,r,c+e*R*.34,c+e*R*r.uniform(.9,1.9),max(2,R*.035*r.uniform(.7,1.3)),.3,.6)
        im=scr(im,radial(c,R*.42*fl)*.28*a,np.array([1,1,.95],np.float32))
        for i in range(int(4+9*a)):
            th=r.random()*6.283; e=np.array([math.cos(th),math.sin(th)]); bolt(m,r,c+e*R*r.uniform(.25,.7),c+e*R*r.uniform(1.3,3.1)*(.5+.5*a),max(1.6,R*.035*r.uniform(.6,1.4)),.26,.6)
        for i in range(int(2+4*a)):                      # arcs crawling around the fist
            th=r.random()*6.283; sp=r.uniform(.8,2.0); rr=R*r.uniform(.75,1.25); k=[c+np.array([math.cos(th+sp*j/9),math.sin(th+sp*j/9)*.92])*rr*(1+r.normal()*.10) for j in range(10)]
            for u,v in zip(k,k[1:]): line(m,u,v,max(1.5,R*.03))
        if q.get('conv'):
            t=f/60; rq=np.random.default_rng(9)
            for i in range(44):
                th=rq.random()*6.283; ph=(rq.random()+t*rq.uniform(1.5,2.6))%1; d0=R*(6.2*(1-ph)**1.6+.6); e=np.array([math.cos(th+.6*ph),math.sin(th+.6*ph)]); line(m,c+e*d0,c+e*(d0+R*.9*(1-ph)+4),2+2.5*(1-ph),min(1,ph*3))
            for i in range(3):
                th=r.random()*6.283; e=np.array([math.cos(th),math.sin(th)]); bolt(m,r,c+e*1500,c+e*R*.6,7,.16,.9)
        im=zap(im,m,min(1,.35+a*.7),max(14,min(46,R*.22)))
    if 'spark' in fx and fx['spark']['a']>0:
        q=fx['spark']; c=np.array(q['c'][:2]); m=L0(); R=q['r']; k=1-(1-min(1,q['k']))**3
        for i in range(11): th=-math.pi*(.02+.96*i/10); u=np.array([math.cos(th),math.sin(th)]); n=np.array([-u[1],u[0]])*R*.035*(1-k); p=c+u*R*(1.18+.45*k); poly(m,[p+n,p-n,p+u*R*.34*(1-k*.6)])
        im=over(im,m,C('#fff2b0'))
    fr=fx.get('fr',99)
    if fr<6:                                              # hit-stop impact frames
        g_=cv2.cvtColor(np.clip(im,0,1).astype(np.float32),cv2.COLOR_BGR2GRAY); g_=cv2.GaussianBlur(g_,(0,0),1.5); t=np.clip((g_-.60)*14,0,1)
        if fr<3: im=over(np.ones_like(im)*C('#0b0a1c'),t,C('#f4fdff'))
        else: im=over(np.ones_like(im)*C('#f6fbff'),t,C('#1b1236')); 
    return im
def grade(im,f,shot):
    q=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); b=np.clip(q-.78,0,1)*1.6; b=cv2.GaussianBlur(b,(0,0),7)+.7*cv2.GaussianBlur(b,(0,0),24); im=1-(1-np.clip(im,0,1))*(1-np.clip(cv2.resize(b,(W,H))*.62,0,1)*C('#ffe2c4'))
    x=np.clip(im,0,1); x=x+(x*x*(3-2*x)-x)*.32; l=x.mean(2,keepdims=True); x=l+(x-l)*1.07; return x*(1-.42*VG[...,None])
def proc(png,js,f,shot):
    im=cv2.imread(png); 
    if im.shape[1]!=W: im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
    fx=json.load(open(js)); im=grade(fxs(im.astype(np.float32)/255,fx,f,shot),f,shot)
    if fx.get('flash'): a=min(1,fx['flash']); im=im*(1-a)+C('#f2fbff')*a
    if shot=='A' and f<10: im=im*(f/10)
    if shot=='K' and f>128: im=im*max(0,1-(f-128)/14)
    n=(np.random.default_rng(f).random((H,W,1),dtype=np.float32)-.5)/255; return (np.clip(im+n,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for p in sys.argv[2:]: n=os.path.basename(p)[:-4]; s,f=n.split('_'); cv2.imwrite(B+'still/p_'+n+'.jpg',proc(p,p[:-3]+'json',int(f),s),[1,93])
    else:
        s=sys.argv[1]; os.makedirs(B+os.environ.get('RAW','raw')+'_out',exist_ok=True); F=sorted(glob.glob(B+os.environ.get('RAW','raw')+'/%s/*.png'%s)); sz=sys.argv[2] if len(sys.argv)>2 else None
        e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r',os.environ.get('FPS','60'),'-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','10','-pix_fmt','yuv444p',B+os.environ.get('RAW','raw')+'_out/%s.mp4'%s],stdin=subprocess.PIPE)
        for p in F: e.stdin.write(proc(p,p[:-3]+'json',int(os.path.basename(p)[:-4]),s).tobytes())
        e.stdin.close(); e.wait(); print('POST',s,len(F))
