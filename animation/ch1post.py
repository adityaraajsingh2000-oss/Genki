# Chapter 1 composite: python ch1post.py <shot> [frame ...]   (frames -> ch1/still, none -> ch1/<shot>.mp4);  FG=t uses the test frames
import sys,json,os,subprocess,math,numpy as np,cv2; sys.path.insert(0,'/root/w/proj/demo'); import cpost as K, post as Q
from cpost import *; O=B+'ch1/'; FG=os.environ.get('FG','fg'); PD=os.environ.get('PD','p'); FPS=24
N=dict(A=120,B=108,C=92,D=104,E=96,F=84,G=30,H=126,I=168,J=124,K=138,L=96,M=132)
CAP=dict(A=[(1.25,2.4,"You're nineteen."),(2.5,4.9,'You deliver parcels.')],B=[(.2,2.3,'You have never missed a day.'),(2.5,4.4,'Not once.')],C=[(1.95,3.75,'Nobody has ever noticed.')],D=[(.15,2.1,'Last stop: a weather station'),(2.1,4.25,'on a mountain with no road.')],
 E=[(.3,1.9,'You knock.'),(2.75,3.95,'4:44 in the afternoon.')],F=[(.3,1.5,'Blue sky.'),(1.55,3.1,'Not one cloud.')],G=[],H=[],I=[(.3,1.85,'Three hundred million volts.'),(1.95,3.4,"You check if you're dead."),(3.5,4.5,"You're not."),(4.65,6.9,'You check again.')],
 J=[(.45,1.95,'An old woman opens the door.'),(2.0,3.3,'She looks at the crater.'),(3.4,5.1,'She looks at you.')],K=[(1.4,3.05,'"You\'re late," she says.'),(3.3,5.65,'And she signs for the parcel.')],L=[(.15,2.0,'Inside: one pair of rubber boots.'),(2.1,3.9,'Your size.')],M=[(.2,1.70,'"How did you..."')])
_p={}
def plate(s):
    if s not in _p: _p[s]=(lambda i,j:(cv2.resize(i,(j['w'],j['h']),interpolation=cv2.INTER_CUBIC) if i.shape[1]!=j['w'] else i,j))(cv2.imread(O+PD+'_%s.png'%s,1)[...,:3].astype(np.float32)/255,json.load(open(O+PD+'_%s.json'%s)))
    return _p[s]
def drift(s,cm):
    """F and J: the camera also slides, so re-project the plate through the station's front wall (y=3)"""
    if s not in 'FJ' or 'n' not in cm: return np.eye(3)
    e=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x))); a,b,f0,y=dict(F=(.95,.55,42,-1.42),J=(.95,1.05,60,-2.25))[s]
    d=np.array([(b-a)*(e(cm['n']/N[s])-e(f0/N[s])),0,0]); yw=dict(F=2.7,J=3.0)[s]        # F splits the difference with the clock in front of the wall
    return np.linalg.inv(np.eye(3)+np.outer(d,[0,1,0])/(yw-y))
def bg(s,cm,sun=0):
    im,q=plate(s)
    if sun:
        if s+'_s' not in _p: _p[s+'_s']=cv2.resize(cv2.imread(O+PD+'_%s_sun.png'%s,1)[...,:3].astype(np.float32)/255,(q['w'],q['h']))
        im=_p[s+'_s']
    S=np.diag([1.,-1.,-1.]); Kp=np.array([[q['f'],0,q['w']/2],[0,q['f'],q['h']/2],[0,0,1.]]); ff=cm['f']; Kf=np.array([[ff,0,W/2],[0,ff,H/2],[0,0,1.]]); M=Kf@S@np.array(cm['R']).T@drift(s,cm)@np.array(q['R'])@S@np.linalg.inv(Kp); return cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,1)
_SP=[]
def sprites():
    """six wisps of real-looking smoke: density + baked side light"""
    if _SP: return _SP
    n=256; y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j].astype(np.float32)
    for k in range(6):
        r=np.random.default_rng(90+k); z=np.zeros((n,n),np.float32); a=1.
        for s_ in (4,8,16,32,64): z+=a*cv2.resize(r.random((s_,s_)).astype(np.float32)-.5,(n,n),interpolation=cv2.INTER_CUBIC); a*=.62
        d=np.clip(1.05-np.hypot(x,y)*1.15+z*.95,0,1)*np.clip((1-np.hypot(x,y))*4,0,1); d=d*d*(3-2*d); g=cv2.GaussianBlur(d,(0,0),7); gx,gy=np.gradient(g)[1],np.gradient(g)[0]; l=np.clip(.55+13*(-gx*.75+gy*.75)*1.,0,1)*.8+.2*np.clip(.5+z,0,1); _SP.append((d,l.astype(np.float32)))
    return _SP
def puffs(im,c,R,t,rate=5,life=2.2,seed=1,col='#4c444c',light='#d9cdc6',a=1.,wind=.35,up=2.6,t0=0.):
    """billowing smoke: many soft lit wisps born at c, rising, growing, thinning"""
    r=np.random.default_rng(seed); rate=rate*3.2; D_=np.zeros((H,W),np.float32); L_=np.zeros((H,W),np.float32); S_=sprites()
    for i in range(int((t+life)*rate)+1):
        b=i/rate-life+r.uniform(0,1/rate); u=(t-b)/life; q=r.uniform(-1,1,5)
        if u<=0 or u>=1 or b<t0: continue
        x=c[0]+q[0]*R*.55+(wind*u+.25*math.sin(u*5+q[1]*3)*u)*R*2; y=c[1]-up*R*u**.8; z=R*(.42+1.05*u)*(1+.25*q[2]); al=min(1,u*7)*(1-u)**1.2*.62*a; d,l=S_[i%6]; M=cv2.getRotationMatrix2D((128,128),q[3]*180+q[4]*50*u,z/128); M[:,2]+=(x-128,y-128)
        x0,x1,y0,y1=[int(v) for v in (max(0,x-1.45*z),min(W,x+1.45*z),max(0,y-1.45*z),min(H,y+1.45*z))]
        if x1-x0<2 or y1-y0<2: continue
        M[:,2]-=(x0,y0); d_=cv2.warpAffine(d,M,(x1-x0,y1-y0))*al; l_=cv2.warpAffine(S_[(i+2)%6][1] if 0 else l,M,(x1-x0,y1-y0)); A=D_[y0:y1,x0:x1]; L_[y0:y1,x0:x1]=L_[y0:y1,x0:x1]*(1-d_)+l_*d_; D_[y0:y1,x0:x1]=A+d_*(1-A)
    k=np.clip(L_/np.maximum(D_,1e-3),0,1)[...,None]; cl=C(col)*(1-k)+C(light)*k; D_=D_[...,None]; return im*(1-D_)+cl*D_
def steam(im,c,t,s,a=1.,n=3):          # thin wisps curling off his hair
    m=L0()
    for j in range(n):
        pr=None
        for i in range(34):
            u=i/33; q=(c[0]+(math.sin(u*6-t*3+j*2.1)*(.05+.22*u)+(j-1)*.16+.22*u*u)*s,c[1]-u*1.1*s)
            if pr is not None: line(m,pr,q,s*(.02+.10*u),.6*(1-u)**1.1*min(1,u*7))
            pr=q
    return over(im,cv2.GaussianBlur(m,(0,0),max(1,s*.02))*a,C('#f4f0ff'))
def arcs(im,c,R,f,n=4,a=1.,hold=2):
    z=np.random.default_rng(f//hold); m=L0()
    for b in z.uniform(0,6.28,n): p=np.array(c)+np.array([math.cos(b),math.sin(b)])*R*z.uniform(.35,.7); d=b+z.uniform(-1.2,1.2); bolt(m,z,p,p+np.array([math.cos(d),math.sin(d)])*R*z.uniform(.4,.9),z.uniform(3,6),.25,.4)
    return zap(im,m,a,24)
def dust(im,c,t,R,seed,col='#cbb79a'):  # puff of dust when something lands
    if t<0 or t>1.1: return im
    r=np.random.default_rng(seed); u=t/1.1; S_=sprites()
    for i in range(16):
        b=math.pi*(1+i/15); d=R*(.35+1.2*(1-(1-u)**3))*r.uniform(.6,1.2); z=R*(.28+.45*u)*r.uniform(.6,1.25); x,y=c[0]+math.cos(b)*d,c[1]+math.sin(b)*d*.30-R*.25*u; k,l=S_[i%6]; M=cv2.getRotationMatrix2D((128,128),i*47+30*u,z/128); M[:,2]+=(x-128,y-128); m=cv2.warpAffine(k,M,(W,H))*(1-u)**1.3*.55; im=over(im,m,C(col))
    return im
def tag(im,s,num,t,t0):
    u=(t-t0)/.22
    if u<=0: return im
    return paste(im,tx(s+'  '+num,46,track=3),1560,92,min(1,u),max(.05,back(u)))
SUM=None
def cam0():                            # the wide view of shot A at its end (also used for the strike)
    return json.load(open(O+FG+'/A/0119.json')) if os.path.exists(O+FG+'/A/0119.json') else json.load(open(O+FG+'/A/0110.json'))
def frame(s,f):
    t=f/FPS; fx={}
    if s=='G':
        q=cam0(); im=bg('A',q['cam']); c=np.array(q['cr'][:2]); z=max(0,1-abs(t-.40)/.05)
        im=im*(1-.45*ez((t-.12)/.2)); 
        if t>.38:
            k=int((t-.38)*24)//3; m=L0(); r=np.random.default_rng(60+k); w=max(3,24*(1-(t-.38)/1.0)); bolt(m,r,(c[0]+130,-60),(c[0],c[1]+4),w,.16,1.); bolt(m,r,(c[0]+130,-60),(c[0],c[1]+4),w*.5,.22,.8); im=scr(im,radial(c,520)*.8,C('#a9c8ff')); im=zap(im,m,1.,52); im=scr(im,L0()+[.55,.15,.38,.10,.3][min(k,4)],C('#dfeaff')); im=xf(im,1.03,14*math.sin(f*2.3),12*math.cos(f*3.1)); im=scr(im,radial(c,60+900*ez((t-.5)/.6)),C('#ffffff'))
        im=Q.grade(im,f,'Z'); w=ez((t-.85)/.25); return im*(1-w)+C('#fbfdff')*w
    p=O+FG+'/%s/%04d'%(s,f); a=cv2.imread(p+'.png',-1).astype(np.float32)/255; a=a if a.shape[1]==W else cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1); fx=json.load(open(p+'.json')); pm=abs(fx['cr'][1]-fx['cr1'][1])
    if s=='D': im=a[...,:3]; im=np.clip(im+(im-cv2.GaussianBlur(im,(0,0),1.6))*.5,0,1)
    else:
        fx['cam']['n']=f; im=bg(s,fx['cam'])
        if fx['sh']: m=L0(); [poly(m,q) for q in fx['sh']]; im=im*(1-.30*cv2.GaussianBlur(np.clip(m,0,1),(0,0),2 if s=='A' else 4)[...,None]*np.array([.42,.72,.82],np.float32))
        c3,al=a[...,:3],a[...,3]; sh=((c3.max(2)<.17)&(al<.63)).astype(np.float32); a[...,3]=al*(1-sh*(1-bg(s,fx['cam'],1)[...,0]))      # no double shadow where the set is already shaded
        if s=='H': im=puffs(im,fx['cr'],pm*.95,t+2.2,6,2.6,3)
        if s=='J': im=puffs(im,(fx['cr'][0]-300,fx['cr'][1]),pm*.35,t+2,2.4,2.4,5,a=.7)
        im=im*(1-a[...,3:])+a[...,:3]*a[...,3:]
    if s=='E' and t>3.05: u=t-3.05; im=scr(im,radial(fx['clk'][:2],300)*.35*max(0,1-u/.35),C('#fff3c0'))
    if s=='F':
        h=ez((t-1.9)/.7); 
        if fx['pop']>0: im=arcs(im,(fx['hair'][0],fx['hair'][1]+30),165,f,5,1.); im=scr(im,radial(fx['hair'][:2],330)*.35,C('#5aa8ff'))
        elif h>0 and (f//2)%4 in (0,1): im=arcs(im,fx['hair'][:2],150,f,2,.8*h)
        im=xf(im,1+.0*h,2.5*h*math.sin(f*2.2)*(t>2.6),2*h*math.cos(f*2.9)*(t>2.6))
    if s=='H':
        im=puffs(im,(fx['cr'][0]-pm*.3,fx['cr'][1]+pm*.15),pm*.42,t+3,3.2,2.2,9)
        for i in range(2): im=dust(im,fx['lp'][i][:2],fx['land'][i],150,i+4); q=max(0,1-abs(fx['land'][i]-.05)/.12)*(fx['land'][i]>0); im=xf(im,1.0+.012*q,0,9*q*math.sin(f*3.)) if q>0 else im
    if s=='I': sz=abs(fx['hair'][1]-fx['hz'][1])*1.7+90; im=steam(im,(fx['hair'][0],max(60,fx['hair'][1]-40)),t,sz*1.3,.85); im=puffs(im,(330,1130),130,t+3,1.6,2.8,12,a=.75); im=puffs(im,(1640,1140),120,t+3,1.4,2.8,15,a=.7); im=arcs(im,(fx['hair'][0],fx['hair'][1]-90),190,f,2) if (f//2)%23 in (0,1,5) or 5.78<t<5.95 else im
    if s in 'JM': im=steam(im,(fx['hair'][0],max(40,fx['hair'][1]-50)),t,300,.8); im=arcs(im,(fx['hair'][0],fx['hair'][1]-60),150,f,2) if (f//2)%27 in (3,4,9) else im
    if s=='M' and fx['slam']>0: u=fx['slam']; im=dust(im,(fx['dr'][0],fx['dr'][1]+260),u,120,3,'#fff4e0'); q=max(0,1-u/.25); im=xf(im,1+.02*q,12*q*math.sin(f*2.7),9*q*math.cos(f*3.3))
    im=Q.grade(im,f,'Z')
    if s=='A': im=paste(im,tx('10 YEARS EARLIER',92,col=(255,214,74),track=10),W/2,250,ez((t-.12)/.25)*(1-ez((t-2.3)/.3)))
    if s=='B': im=tag(im,'DAYS MISSED','0',t,.5)
    if s=='C': im=tag(im,'THANK-YOUS','0',t,2.35)
    if s=='M':
        k=ez((t-3.35)/.3); im=im*(1-.45*k); 
        if t>3.4:
            n=0 if t<3.95 else 1; u=(t-3.95)/.2; im=paste(im,tx('STRIKES',58,col=(125,240,255),track=10),W/2,800,k); z=1+.5*max(0,1-u) if n else 1.; im=paste(im,tx('%04d'%n,150,col=(255,214,74),track=10),W/2,935,k,z); im=scr(im,radial((W/2,935),420)*.5*max(0,1-max(0,u)*.7)*n,C('#5aa8ff'))
    for a0,a1,c in CAP[s]:
        if a0<=t<a1: u=min(1,(t-a0)/.14); im=paste(im,tx(c,66),W/2,H-112+14*(1-ez(u)),ez(u)*(1-ez((t-a1+.08)/.08)))
    if s=='A' and t<.4: im=im*ez(t/.4)
    if s=='H' and t<.9: k=1-ez((t-.15)/.75); im=im*(1-k)+C('#fbfdff')*k
    if s=='M' and t>5.1: im=im*(1-ez((t-5.1)/.36))
    return im
if __name__=='__main__':
    s=sys.argv[1]; os.makedirs(O+'still',exist_ok=True)
    if len(sys.argv)>2: [cv2.imwrite(O+'still/%s_%04d.jpg'%(s,int(f)),fin(frame(s,int(f)),int(f)),[1,93]) for f in sys.argv[2:]]
    else:
        e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','10','-pix_fmt','yuv444p',O+s+'.mp4'],stdin=subprocess.PIPE)
        for f in range(N[s]): e.stdin.write(fin(frame(s,f),f).tobytes())
        e.stdin.close(); e.wait(); print('POST',s)
