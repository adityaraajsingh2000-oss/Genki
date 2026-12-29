# composite of the fight.  FG=t3 python fightpost.py <shot> <frames..>  -> fight/still ; no frames -> fight/<shot>.mp4
import sys; _a=sys.argv; sys.argv=[_a[0],'A']; import ch1post as P; sys.argv=_a
from ch1post import *; import ch1post as P; O=P.O=B+'fight/'; FG=os.environ.get('FG','fg'); P.PD='p'; NP=dict(W=54,V=20,X=36,Y=92); GO=40; LAST=37
def streaks(im,c,f,n,r0,a,col='#ffe2c4',seed=0,ln=520,w=5.,sp=2.4):
    """wisps rushing outward from the vanishing point: soft, tapered, never the same twice"""
    m=L0(); r=np.random.default_rng(seed)
    for i in range(n):
        th=r.uniform(0,2*math.pi); ph=(r.random()+f/24*sp*r.uniform(.7,1.3))%1.; q=r0+(1500-r0)*ph**1.6; l=ln*(.15+ph)*r.uniform(.5,1.4); d=np.array([math.cos(th),math.sin(th)]); p,e=np.array(c)+d*q,np.array(c)+d*(q+l); k=np.array([-d[1],d[0]])*w*(.3+ph*1.6)*r.uniform(.4,1.4); cv2.fillConvexPoly(m,np.array([p,(p+e)/2+k,e,(p+e)/2-k]).round().astype(np.int32),float(r.uniform(.3,1.)*min(1,ph*5)),cv2.LINE_AA)
    return scr(im,cv2.GaussianBlur(m,(0,0),1.6)*a,C(col))
def dirlines(im,d,f,n,a,col,seed,sp):
    """streaks all along one direction (side views)"""
    m=L0(); r=np.random.default_rng(seed); d=np.array(d)/np.hypot(*d); nrm=np.array([-d[1],d[0]])
    for i in range(n):
        off=r.uniform(-1150,1150); z=r.uniform(.4,1.6); ph=(r.random()+f/24*sp*z)%1.; p=np.array([960,540])+nrm*off-d*(1500-3000*ph); l=d*r.uniform(140,520)*z; k=nrm*z*2.2; cv2.fillConvexPoly(m,np.array([p,p+l/2+k,p+l,p+l/2-k]).round().astype(np.int32),float(r.uniform(.2,.8)),cv2.LINE_AA)
    return scr(im,cv2.GaussianBlur(m,(0,0),1.4)*a,C(col))
def trail(im,a,b,w,f,k=1.):
    """the bolt he leaves behind"""
    m=L0(); r=np.random.default_rng(200+f//2); bolt(m,r,a,b,w,.05,1.); bolt(m,r,a,b,w*.45,.10,.8); return zap(im,m,k,max(6,w*3.))
def impact(im,c,f,inv,A):
    """hand-inked black and white frame"""
    g=cv2.GaussianBlur(im@np.array([.2,.5,.3],np.float32),(0,0),2.2); e=np.hypot(cv2.Sobel(g,-1,1,0),cv2.Sobel(g,-1,0,1)); r=np.random.default_rng(f); y,x=np.mgrid[0:H,0:W].astype(np.float32); th=np.arctan2(y-c[1],x-c[0]); d=np.hypot(x-c[0],y-c[1]); t=np.zeros(4096,np.float32)
    for _ in range(230): i=r.integers(0,4096); t[i:i+r.integers(2,16)]=r.uniform(.4,1)
    ray=(t[((th+math.pi)/(2*math.pi)*4095).astype(int)]*900>1250-d).astype(np.float32); md=np.median(g[A>.5]); hat=((x+y*.9)%14<4.5)&(g<md); v=(g>md*.72).astype(np.float32); v[hat]=0; v[e>.30]=0; m=(cv2.GaussianBlur(A,(0,0),2)>.5).astype(np.float32); rim=cv2.dilate(m,np.ones((13,13)))-m; v=v*m+(ray if inv else 1-ray)*(1-m); v=np.where(rim>0,0. if not inv else 0.,v); v=cv2.GaussianBlur(v.astype(np.float32),(0,0),.8); return v[...,None]*(C('#ffffff')-C('#07060f'))+C('#07060f')
def frame(s,f):
    ff=min(f,LAST) if s=='Y' else f; t=f/FPS; p=O+FG+'/%s/%04d'%(s,ff); a=cv2.imread(p+'.png',-1).astype(np.float32)/255; a=a if a.shape[1]==W else cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1); fx=json.load(open(p+'.json')); im=P.bg(s,fx['cam']); en=fx['en']
    if s in 'WV':
        c3,al=a[...,:3],a[...,3]; sh=((c3.max(2)<.17)&(al<.63)).astype(np.float32); a[...,3]=al*(1-sh*(1-P.bg(s,fx['cam'],1)[...,0])); ft,pm=fx['foot'],math.hypot(fx['foot1'][0]-fx['foot'][0],fx['foot1'][1]-fx['foot'][1])
    if s=='W':
        g=f-GO; im=scr(im,cv2.resize(radial((ft[0],ft[1]),pm*1.5),(W,H))*.40*en*(.8+.2*math.sin(f*2.)),C('#3f9cff'))
        if g>=0:       # shock ring on the asphalt
            u=(g+1)/9.; m=L0(); 
            if u<1: cv2.ellipse(m,(int(ft[0]),int(ft[1])),(int(pm*3.6*eo_(u)),int(pm*.55*eo_(u))),0,0,360,1.,max(2,int(26*(1-u))),cv2.LINE_AA); im=scr(im,cv2.GaussianBlur(m,(0,0),7)*(1-u)*1.2,C('#ffe6cf'))
            im=dust(im,(ft[0],ft[1]),(g+.6)/FPS,pm*1.5,5,'#a88f90'); im=dust(im,(ft[0],ft[1]),(g-1)/FPS,pm*2.6,8,'#8d7684')
            if g<7: im=trail(im,(ft[0],ft[1]+4),(ft[0]+30,-80),26*(1-g/7.),f,1.)
    if s=='X':
        h,mt=fx['head'],fx['met']; d=np.array([h[0]-fx['van'][0],h[1]-fx['van'][1]]); d=d/max(1e-3,np.hypot(*d)); im=dirlines(im,-d,f,26,.20,'#ffd0b0',4,.55); r_=abs(fx['edge'][1]-mt[1]); im=scr(im,radial((mt[0],mt[1]),r_*3.0)*.62,C('#ff7a30'))
    if s=='Y': c=fx['fist'][:2]; im=streaks(im,(960,470),f if f<30 else 30+(f-30)*.05,46,330,.30+.45*fx['h'],'#ffd9c0',3)
    im=im*(1-a[...,3:])+a[...,:3]*a[...,3:]
    if s=='W':
        if 20<f<GO: im=arcs(im,(fx['head'][0],fx['head'][1]-60),230,f,int(1+4*en),.9*en); im=arcs(im,(ft[0],ft[1]),pm*(.5+.6*en),f+50,int(1+5*en),.9*en); im=scr(im,radial((fx['head'][0],fx['head'][1]-40),330)*.28*en,C('#49a6ff'))
        q=max(0,1-abs(f-GO)/2.5); im=scr(im,L0()+.55*(f==GO)+.2*(f==GO+1),C('#d8ecff')); im=xf(im,1+.012*en+.03*q,(1.2*en+22*(f>=GO)*math.exp(-(f-GO)/4.))*math.sin(f*2.7),(1.2*en+26*(f>=GO)*math.exp(-(f-GO)/4.))*math.cos(f*3.4))
    if s=='V':
        if f>=3: v=fx['van']; im=dust(im,(ft[0],ft[1]),(f-3)/FPS,90+16*f,5,'#9c8488') if f<30 else im; im=streaks(im,(ft[0],ft[1]),f,40,120,.55*min(1,(f-3)/5),'#cfe6ff',9,sp=5.); im=trail(im,(ft[0],ft[1]),(v[0],v[1]),6+22*(f/20)**2,f,.9) if f<14 else im
        else: im=arcs(im,(ft[0],ft[1]),130,f,5,1.)
        if f>=15: im=scr(im,L0()+[.35,.6,.8,.95,1.][min(4,f-15)],C('#e6f3ff'))
        im=xf(im,1.03,8*math.sin(f*2.3),8*math.cos(f*3.1))
    if s=='X':
        e=np.array(fx['van'][:2]); im=trail(im,tuple(e-d*1500),tuple(e),9,f,1.); im=scr(im,radial(tuple(h[:2]),120)*.85,C('#8fd4ff')); im=scr(im,radial(tuple(h[:2]),26),C('#ffffff')); im=dirlines(im,-d,f,9,.45,'#fff0e0',14,1.3)
        if f<5: im=scr(im,L0()+(1-f/5.)*.9,C('#e6f3ff'))
        im=xf(im,1.02,3*math.sin(f*2.3),3*math.cos(f*3.1))
    if s=='Y':
        R_=max(90,math.hypot(fx['fist1'][0]-c[0],fx['fist1'][1]-c[1])*1.5); k=1. if f<30 else .8
        if f<30 or 1: im=arcs(im,(c[0],c[1]),R_*1.25,min(f,30)+(max(0,f-30)//5)*2,4+int(3*fx['h']),k); im=scr(im,radial((c[0],c[1]),R_*2.2)*(.22+.25*fx['h']),C('#4fb2ff'))
        if f>=22: im=xf(im,1.03,16*math.sin(f*2.7)*math.exp(-max(0,f-26)/3.),16*math.cos(f*3.4)*math.exp(-max(0,f-26)/3.))
    im=Q.grade(im,f,'Z')
    if s=='Y':
        if f in (25,26): im=impact(im,c,f,True,a[...,3])
        elif f in (27,28): im=impact(im,c,f,False,a[...,3])
        elif f==29: im=im*0+C('#ffffff')
        elif f>=30:
            u=f-30; z=ez(u/14); im=xf(im,1+.0009*u,0,0); g=im.mean(2,keepdims=True); im=im*(1-.45*z)+g*.45*z; im=im*(1-.25*z); im=scr(im,L0()+max(0,1-u/4.),C('#ffffff'))
            for a0,a1,cp in ((38,63,"Let's go back to the first time"),(64,88,'the sky tried to kill him.')):
                if a0<=f<a1: v=min(1,(f-a0)/3.4); im=paste(im,tx(cp,66),W/2,H-112+14*(1-ez(v)),ez(v)*(1-ez((f-a1+2)/2.)))
            if f>=87: im=im*(1-(f-86)/6.)
    return im
eo_=lambda k:1-(1-max(0,min(1,k)))**3
if __name__=='__main__':
    s=sys.argv[1]; os.makedirs(O+'still',exist_ok=True)
    if len(sys.argv)>2: [cv2.imwrite(O+'still/%s_%04d.jpg'%(s,int(f)),fin(frame(s,int(f)),int(f)),[1,93]) for f in sys.argv[2:]]
    else:
        e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','10','-pix_fmt','yuv444p',O+s+'.mp4'],stdin=subprocess.PIPE)
        for f in range(NP[s]): e.stdin.write(fin(frame(s,f),f).tobytes())
        e.stdin.close(); e.wait(); print('POST',s)
