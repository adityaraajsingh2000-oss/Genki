# cold open composite: python cpost.py <shot> [frame ...]   (frames -> demo/cold/still, none -> demo/cold/<shot>.mp4)
import sys,json,glob,os,subprocess,math,numpy as np,cv2; sys.path.insert(0,'/root/w/proj/demo'); import post as Q
from post import *; from PIL import Image,ImageDraw,ImageFont
O=B+'cold2/'; FPS=24; N=dict(A=138,B=106,C=84,D=108,E=174,F=96,G=100,H=96); WV=.85; FG=os.environ.get('FG','fg'); F_='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
ez=lambda t:(lambda t:t*t*(3-2*t))(max(0,min(1,t))); back=lambda t,s=2.2:(lambda u:1+(s+1)*u**3+s*u*u)(max(0,min(1,t))-1)
CAP=dict(A=[(.3,2.35,'In four minutes, that rock'),(2.35,5.6,'lands on eleven million people.')],B=[(.2,2.25,'The army threw everything at it.'),(2.65,4.3,"It didn't even slow down.")],C=[(.5,3.42,'And this guy')],D=[(.1,4.0,'is worried about his noodles.')],E=[],
 F=[(.3,1.6,"They're all wrong."),(1.75,3.8,'But to be fair, so is he.')],G=[(.7,2.1,"Let's go back to the first time"),(2.1,3.6,'the sky tried to kill him.')],H=[])
CARD=[(.45,2.45,'THE GYM GUY SAYS','WEAK','#ff5d6c',-7),(2.55,4.45,'THE LANDLORD SAYS','LATE','#ffc93a',5),(4.6,7.3,'THE DOCTOR SAYS','LOW ON IRON','#48d6c8',-5)]
def text(s,sz,col=(255,255,255),ink=(20,16,44),st=None,track=0,font=F_):
    f=ImageFont.truetype(font,sz); st=int(sz*.13) if st is None else st; w=int(sum(f.getlength(c)+track for c in s) if track else f.getlength(s))+2*st+20; h=int(sz*1.5)+2*st; im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    if track:
        for ps in (1,0):
            x=st+8
            for c in s: d.text((x,st),c,font=f,fill=col+(255,) if not ps else ink+(255,),stroke_width=st if ps else 0,stroke_fill=ink+(255,)); x+=f.getlength(c)+track
    else: d.text((st+8,st),s,font=f,fill=col+(255,),stroke_width=st,stroke_fill=ink+(255,))
    a=np.asarray(im).astype(np.float32)/255; return a[...,[2,1,0,3]]
_c={}
def tx(*a,**k):
    q=(a,tuple(sorted(k.items()))); 
    if q not in _c: _c[q]=text(*a,**k)
    return _c[q]
def paste(im,s,cx,cy,a=1.,sc=1.,rot=0.):
    h,w=s.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc); M[:,2]+=(cx-w/2,cy-h/2); p=s.copy(); p[...,:3]*=p[...,3:]; L=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR); return im*(1-L[...,3:]*a)+L[...,:3]*a
def card(c1,c2,col):
    if ('c',c2) in _c: return _c['c',c2]
    a=tx(c1,34,ink=(33,27,66),st=0,track=3); b=tx(c2,92 if len(c2)<6 else 70,col=(33,27,66),ink=(33,27,66),st=0); w=max(a.shape[1],b.shape[1])+70; s=np.zeros((250,w+16,4),np.float32); ink=np.array([.26,.106,.13,1],np.float32); rgb=np.append(C(col),1).astype(np.float32)
    s[16:,16:]=np.array([.12,.05,.06,.45]); s[:234,:w]=ink; s[8:226,8:w-8]=rgb; s[8:74,8:w-8]=ink
    def put(t,y): x=(w-t.shape[1])//2; r=s[y:y+t.shape[0],x:x+t.shape[1]]; k=t[:r.shape[0],:,3:]; r[...,:3]=r[...,:3]*(1-k)+t[:r.shape[0],:,:3]*k
    put(a,20); put(b,92 if len(c2)<6 else 104); _c['c',c2]=s; return s
def boomb(im,c,t,R,seed):          # toon explosion puff: white -> yellow -> orange -> smoke
    if t<0 or t>1.5: return im
    r=np.random.default_rng(seed); g=R*(.35+.65*Q.np.clip(1-(1-t/.28)**3 if t<.28 else 1+.10*(t-.28),0,1.4)); lob=[(r.uniform(0,6.283),r.uniform(.25,.62),r.uniform(.42,.66)) for _ in range(9)]
    def blob(k,col,a=1.,dy=0):
        nonlocal im; m=L0(); 
        for an,d,q in lob: cv2.circle(m,Q.P((c[0]+math.cos(an)*d*g*k,c[1]+math.sin(an)*d*g*k*.92-dy)),int(max(1,q*g*k)*8),1.,-1,cv2.LINE_AA,3)
        im=over(im,m*a,C(col)); return m
    fa=max(0,min(1,(1.5-t)/.6)); up=t*22
    m=blob(1.09,'#2a1840',fa,up); blob(1.0,'#6a4a86' if t>.25 else '#ff7a2a',fa,up); 
    if t<.62: blob(.80*(1-max(0,t-.25)*1.2),'#ff8a2b',1,up); blob(.58*(1-max(0,t-.18)*1.7),'#ffd84d',1,up); 
    if t<.25: blob(.40,'#fffbe6',1,up)
    if t<.5: im=scr(im,radial((c[0],c[1]),R*1.7)*.8*(1-t/.5),C('#ffb066'))
    return im
rr=np.random.default_rng(21); MISS=[]
for i in range(17): sd=(-1)**i; MISS.append((.05+i*.098+rr.uniform(0,.05),(960+sd*rr.uniform(120,1000),1130+rr.uniform(0,120)),(rr.uniform(-.75,.75),rr.uniform(-.65,.75)),rr.uniform(-260,260),rr.uniform(95,170)))
FLY=.62
def missiles(im,fx,t):
    mx,my=fx['met'][:2]; R=fx['metr']; K=R/300; body=[]; m=L0()
    for i,(t0,a,o,cv,sz) in enumerate(MISS):
        b=np.array([mx+o[0]*R,my+o[1]*R]); a=np.array(a); u=t-t0; mid=(a+b)/2+np.array([cv,-60]); q=lambda k:(1-k)**2*a+2*k*(1-k)*mid+k*k*b
        if u<=0: continue
        fd=max(0,1-max(0,u-FLY)/.9); h=min(1,u/FLY)
        if fd>0:
            P_=[q(h*k/22) for k in range(23)]
            for k in range(22): line(m,P_[k],P_[k+1],2.5+9*(1-k/22)*(1+.5*max(0,u-FLY))*(1-.5*h),.85*fd*(.25+.75*k/22))
        if u<FLY: d=q(h)-q(max(0,h-.02)); body.append((q(h),d/(np.hypot(*d)+1e-6)))
    im=over(im,cv2.GaussianBlur(m,(0,0),1.6)*.9,C('#e9dcff'))
    if 'mis' not in _c: q=cv2.imread(O+'missile.png',-1).astype(np.float32)/255; al=q[...,3:]; q[...,:3]=np.clip(q[...,:3]/np.maximum(al,1e-3)*1.5+.05,0,1); _c['mis']=q
    for p,d in body:             # the real 3D missile, turned along its path; it shrinks as it flies away
        dist=min(1,math.hypot(p[0]-mx,p[1]-my)/900); sc=.13+.30*dist; g=-math.degrees(math.atan2(d[1],d[0])); L_=560*sc
        im=scr(im,radial(p-d*L_*.62,34*sc+16)*.8,C('#ff8a2b')); im=scr(im,radial(p-d*L_*.55,16*sc+7),C('#fff0b0')); im=paste(im,_c['mis'],p[0],p[1],1.,sc,g)
    for i,(t0,a,o,cv,sz) in enumerate(MISS): im=boomb(im,(mx+o[0]*R,my+o[1]*R),t-t0-FLY,sz*(.55+1.35*K),i+50)
    return im
def embers(im,t,n=46,seed=4,v=(-60,150)):
    r=np.random.default_rng(seed); m=L0()
    for i in range(n):
        z=r.uniform(.4,1.5); x=(r.random()*W+v[0]*z*t+40*math.sin(t*2*z+i))%W; y=(r.random()*H+v[1]*z*t)%H; a=.5+.5*math.sin(t*(5+3*z)+i*2); cv2.circle(m,Q.P((x,y)),int(8*(1.2+2.6*z)),float(a),-1,cv2.LINE_AA,3)
    return over(scr(im,glow(m,9)*1.3,C('#ff7a2a')),m*.95,C('#ffdf9a'))
def xf(im,s,dx=0,dy=0,c=(W/2,H/2)):
    return im if s==1 and dx==0==dy else cv2.warpAffine(im,np.float32([[s,0,c[0]*(1-s)+dx],[0,s,c[1]*(1-s)+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
_p={}
def pp(s,e): q=O+os.environ.get('PD','p')+'_'+s+e; return q if os.path.exists(q) else O+'p_'+s+e
def bg(s,f,fx,sun=0):          # exact re-aim of the big background: pan / tilt / roll / zoom are true camera rotations; travel is a small scale or slide
    if s not in _p: _p[s]=(cv2.imread(pp(s,'.png'),1)[...,:3].astype(np.float32)/255,json.load(open(pp(s,'.json'))))
    im,q=_p[s]
    if sun:
        if s+'_s' not in _p: _p[s+'_s']=cv2.resize(cv2.imread(pp(s,'_sun.png'),1)[...,:3].astype(np.float32)/255,(q['w'],q['h']))
        im=_p[s+'_s']
    S=np.diag([1.,-1.,-1.]); Kp=np.array([[q['f'],0,q['w']/2],[0,q['f'],q['h']/2],[0,0,1.]]); ff=fx['cam']['f']; Kf=np.array([[ff,0,W/2],[0,ff,H/2],[0,0,1.]])
    M=Kf@S@np.array(fx['cam']['R']).T@np.array(q['R'])@S@np.linalg.inv(Kp); t=f/FPS
    if s in 'EFG': z=15/(15+(f-dict(E=87,F=48,G=48)[s])/FPS*WV); M=np.array([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)],[0,0,1.]])@M
    if s=='C':           # side tracking: every row slides at the speed of its own distance (road fast, shop fronts slow)
        o=cv2.warpPerspective(im,np.array([[1,0,390.],[0,1,0],[0,0,1.]])@M,(W+780,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); Z=np.minimum(11.05,ff*.30/np.maximum(YY-H/2,1)); dx=(f-42)/FPS*WV*ff/Z
        return cv2.remap(o,(XX+390+dx).astype(np.float32),YY,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).clip(0,1)
    return cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,1)
def wisps(im,c,R,t,a):   # thin clouds drifting in front of the meteor
    m=L0()
    for i,(dx,dy,l,h) in enumerate(((-1.6,.55,3.2,.16),(.9,-.25,2.6,.11),(1.8,.95,3.6,.17),(-2.6,-.75,2.4,.10),(.2,1.5,4.2,.20))):
        x=c[0]+(dx+(.16+.05*i)*t)*R*1.3; y=c[1]+dy*R
        for k in range(7): cv2.ellipse(m,Q.P((x+(k-3)*l*R*.17,y+math.sin(k*1.9+i)*h*R*.35)),(int(l*R*.24*8),int(h*R*(1-.25*abs(k-3)/3)*8)),0,0,360,1.,-1,cv2.LINE_AA,3)
    return over(im,cv2.GaussianBlur(m,(0,0),max(1,R*.03))*a,C('#f7b48c'))
def eyefx(im,fx,t):      # the meteor mirrored in his pupil
    cx,cy,rx,ry=fx['eye']; a=min(1,max(0,(rx-34)/70))
    if a<=0: return im
    e=np.clip((1-np.sqrt(((XX-cx)/rx)**2+((YY-cy)/ry)**2))*rx/3,0,1); g=np.clip(((YY-cy)/ry+.15)*1.1,0,1)*e; im=scr(im,g*.55*a,C('#a8407a')); r=.24*min(rx,1500); c=np.array([cx+.02*rx,cy+.12*ry]); u=np.array([.55,-.83]); n=np.array([-u[1],u[0]])
    for k,col in ((1.42,'#e8412e'),(1.24,'#ff8a2b'),(1.09,'#ffd84d'),(.9,'#5a2a3a')):
        m=L0(); cv2.circle(m,Q.P(c),int(r*k*8),1.,-1,cv2.LINE_AA,3)
        if k>1: w=r*k; fl=1+.07*math.sin(t*31+k*9); poly(m,[c+n*w*.98,c+u*w*2.5*fl+n*w*.10,c-n*w*.98])
        im=over(im,m*e*a,C(col))
    z=np.random.default_rng(3); m=L0(); [bolt(m,z,c+r*.8*np.array([math.cos(q),math.sin(q)]),c+r*.8*np.array([math.cos(q+2.3),math.sin(q+2.3)]),max(1,r*.05),.25,.5) for q in (0,1.3,2.9,4.4)]; im=over(im,m*e*a,C('#ffd27a')); return scr(im,radial(c,r*2.2)*e*.45*a,C('#ff8a3a'))
def hud(im,t,left):
    s='IMPACT IN  %d:%02d'%(left//60,left%60); im=paste(im,tx(s,44,track=3),1600,92,min(1,t/.2)); m=L0(); cv2.circle(m,(1375,80),11,1.,-1,cv2.LINE_AA); return over(im,m*(1 if (t%1)<.55 else .15),C('#ff4a4a'))
def frame(s,f):
    t=f/FPS
    if s=='H': return title(t)
    p=O+FG+'/%s/%04d'%(s,f); a=cv2.imread(p+'.png',-1).astype(np.float32)/255; a=a if a.shape[1]==W else cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1); fx=json.load(open(p+'.json')); ez_=ez
    if s=='D':
        im=a[...,:3]; im=im+(im-cv2.GaussianBlur(im,(0,0),1.6))*.55; im=np.clip(im,0,1)
    else:
        im=bg(s,f,fx)
        if fx['sh']:
            m=L0(); [poly(m,q) for q in fx['sh']]; im=im*(1-.55*cv2.GaussianBlur(m,(0,0),2.2 if s=='A' else 5)[...,None]*np.array([.62,.85,.9],np.float32))
        c3,al=a[...,:3],a[...,3]; sh=((c3.max(2)<.17)&(al<.63)).astype(np.float32); a[...,3]=al*(1-sh*(1-bg(s,f,fx,1)[...,0]))
        if s in 'AB': im=scr(im,radial(fx['met'],fx['metr']*3.2)*.55,C('#ff9a5a'))
        im=im*(1-a[...,3:])+a[...,:3]*a[...,3:]
    if s=='A': im=wisps(im,fx['met'],fx['metr']*1.25,t,.62*(1-ez(max(0,t-.9)/.7))) if t<1.7 else im; im=embers(im,t+3,34); im=xf(im,1.004,1.2*math.sin(t*31),1.2*math.sin(t*37+1))
    if s=='B':
        im=scr(im,radial(fx['met'],fx['metr']*2.)*.30,C('#ff8a3a')); im=missiles(im,fx,t); im=wisps(im,fx['met'],fx['metr'],t,.55); q=sum(max(0,1-abs(t-m[0]-FLY)/.12) for m in MISS); im=embers(im,t+8,40,9,(120,-90)); z=max(0,1-abs(t-2.45)/.2)
        if z>0: im=radblur(im,fx['met'],.10*z)
        im=xf(im,1.012,min(6,4*q)*math.sin(f*2.1)+z*6*math.sin(f*2.9),min(6,4*q)*math.cos(f*2.7))
    if s in 'CD': im=embers(im,t+5,22,12)
    if s=='E': im=embers(im,t+5,22,12)
    if s=='F':
        tip=np.array(fx['tip'][:2]); k=ez((t-.6)/1.0); m=L0(); h=ez((t-1.9)/.5)
        for j in range(3):
            pr=None
            for i in range(46):
                u=i/45; y=u*430*k; q=tip+np.array([math.sin(u*7-t*3.4+j*2.1)*(10+72*u)+j*16-16+120*u*u,-y]); 
                if pr is not None: line(m,pr,q,5+34*u,.55*(1-u)**1.1*k*min(1,u*8))
                pr=q
        im=over(im,cv2.GaussianBlur(m,(0,0),7)*.85,C('#efe6ff')); im=scr(im,radial(tip,34+8*math.sin(t*17))*k*1.0,C('#ff8a2b'))
        if h>0 and (f//2)%5 in (0,1,3):
            z=np.random.default_rng(f//2); m=L0(); [bolt(m,z,tip,tip+np.array([math.cos(b),math.sin(b)])*z.uniform(70,190)*h,z.uniform(3,6),.25,.5) for b in z.uniform(0,6.28,4)]; im=zap(im,m,h,26)
    if s=='G':
        h=ez((t-1.2)/.9); im=scr(im,np.clip(1-XX/W*1.25,0,1)*(.06+.22*h),C('#ff8a4a')); im=eyefx(im,fx,t); im=embers(im,t+11,26,14) if t<2.9 else im
        z=ez((t-2.8)/.4)*(1-ez((t-3.7)/.2)); im=radblur(im,(W/2,H/2),.05*z) if z>.02 else im
    im=Q.grade(im,f,'Z')
    if s=='A': im=hud(im,t,240-int(t))
    if s=='E':
        for a0,a1,c1,c2,col,rot in CARD:
            if a0<=t<a1: u=(t-a0)/.24; o=ez((t-a1+.18)/.18); im=paste(im,card(c1,c2,col),430-700*o,330,1,max(.02,back(u))*(1.+.25*max(0,1-u)),rot+1.2*math.sin((t-a0)*2.2))
    for a0,a1,c in CAP[s]:
        if a0<=t<a1: u=min(1,(t-a0)/.14); im=paste(im,tx(c,66),W/2,H-112+14*(1-ez(u)),ez(u)*(1-ez((t-a1+.08)/.08)))
    if s=='A' and t<.35: im=im*ez(t/.35)
    if s=='G' and t>3.98: k=ez((t-3.98)/.15); im=im*(1-k)+C('#f2fbff')*k
    return im
def radblur(im,c,a):
    o=im.copy(); n=9
    for i in range(1,n): z=1+a*i/n; o+=cv2.warpAffine(im,np.float32([[z,0,c[0]*(1-z)],[0,z,c[1]*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return o/n
def title(t):
    im=np.ones((H,W,3),np.float32)*C('#0d0f2e'); im=scr(im,np.exp(-((YY-H*.45)/420)**2)*.55,C('#2b2f86')); fl=max(0,1-t/.35)+.9*max(0,1-abs(t-.62)/.10)+.45*max(0,1-abs(t-.80)/.07); im=scr(im,L0()+min(1,fl)*.65,C('#8fa8ff'))
    if .55<t<1.0: m=L0(); r=np.random.default_rng(40+int((t-.55)*FPS)//3); bolt(m,r,(1000,-40),(960,1120),15*(1-(t-.55)/.5),.20,.9); im=zap(im,m,1-(t-.55)/.5*.6,44)
    if t>.66:
        u=(t-.66)/.22; sc=1+.55*(1-ez(u)); j=max(0,1-(t-.66)/.4)*8; o=(j*math.sin(t*90),j*math.cos(t*77)); s2=1+.012*(t-.66)
        im=paste(im,tx('WHAT IF YOU WERE',62,col=(200,206,255),track=10),W/2+o[0],300+o[1],ez(u),sc*s2); im=paste(im,tx('STRUCK BY LIGHTNING',138,col=(255,214,74)),W/2+o[0],445+o[1],ez(u),sc*s2); im=paste(im,tx('EVERY DAY FOR 10 YEARS?',104),W/2+o[0],605+o[1],ez(u),sc*s2)
    if t>1.7: im=paste(im,tx('STRIKES  0000',50,col=(125,240,255),track=8),W/2,800,ez((t-1.7)/.2)*(1 if t>2.0 or int(t*24)%4<2 else .35))
    im=im*(1-.4*VG[...,None]); w=max(0,1-t/.18); im=im*(1-w)+C('#f2fbff')*w
    if t>3.6: im=im*(1-ez((t-3.6)/.36))
    return im
def fin(im,f): n=(np.random.default_rng(f).random((H,W,1),dtype=np.float32)-.5)/255; return (np.clip(im+n,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    s=sys.argv[1]
    if len(sys.argv)>2:
        os.makedirs(O+'still',exist_ok=True); [cv2.imwrite(O+'still/%s_%04d.jpg'%(s,int(f)),fin(frame(s,int(f)),int(f)),[1,93]) for f in sys.argv[2:]]
    else:
        e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','10','-pix_fmt','yuv444p',O+s+'.mp4'],stdin=subprocess.PIPE)
        for f in range(N[s]): e.stdin.write(fin(frame(s,f),f).tobytes())
        e.stdin.close(); e.wait(); print('POST',s)
