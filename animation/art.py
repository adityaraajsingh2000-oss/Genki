# paints the textures (sky, windows, roof) with numpy -> demo/tex
import numpy as np, cv2, os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex'); os.makedirs(D,exist_ok=True)
rng=np.random.default_rng(5)
def hx(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)/255
def fbm(w,h,cx,cy,oct=6,seed=0,p=.5):
    r=np.random.default_rng(seed); out=np.zeros((h,w),np.float32); a=1;s=0
    for o in range(oct):
        nx,ny=int(cx*2**o),int(cy*2**o)+2
        g=r.random((ny,nx)).astype(np.float32); g=np.concatenate([g[:,-2:],g,g[:,:3]],1)
        X=(np.arange(w)/w*nx+2).astype(np.float32); Y=(np.arange(h)/h*(ny-2)+.5).astype(np.float32)
        out+=a*cv2.remap(g,np.tile(X,(h,1)),np.tile(Y[:,None],(1,w)),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); s+=a;a*=p
    return out/s
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def sky():
    W,H=8192,2400; el=np.linspace(90,-15,H,dtype=np.float32)
    st=[(-15,'#d9718a'),(-1,'#ffb277'),(3,'#ffa270'),(9,'#f57c70'),(18,'#c75c86'),(30,'#83489a'),(46,'#46378c'),(66,'#262a6b'),(90,'#171c4c')]
    img=np.stack([np.interp(el,[s[0] for s in st],[hx(s[1])[c] for s in st]) for c in range(3)],1)[:,None,:].repeat(W,1).astype(np.float32)
    az=np.linspace(-180,180,W,endpoint=False,dtype=np.float32)      # azimuth: 0=+Y, +90=+X
    A,E=np.meshgrid(az,el); sa,se=-34,4
    dist=np.sqrt(((A-sa)*.8)**2+(E-se)**2)
    # stars
    for _ in range(900):
        x,y=rng.integers(0,W),rng.integers(0,1150); b=rng.random()**2*(1-y/1250)
        cv2.circle(img,(int(x),int(y)),int(rng.integers(1,4)),tuple(float(v) for v in np.minimum(1,img[y,x]+b)),-1,cv2.LINE_AA)
    img+=(np.exp(-(dist/26)**2)*.35)[...,None]*hx('#ffd79a'); img+=(np.exp(-(dist/9)**2)*.55)[...,None]*hx('#fff0c0')
    # painted clouds: three toon tones, lit from the sun side
    def layer(cx,cy,seed,thr,elo,ehi,shade,mid,lit,soft=.018):
        n=fbm(W,H,cx,cy,7,seed,.52); band=ss(elo-6,elo+3,E)*(1-ss(ehi-8,ehi+4,E))
        d=n+(band-1)*.35
        m=ss(thr,thr+soft,d)
        sh=np.roll(cv2.GaussianBlur(d,(0,0),10),(-26,0),(0,1)); l=cv2.GaussianBlur(d,(0,0),3)-sh+ .012*np.sign(sa-A)*0
        l2=ss(.004,.012,l); l1=ss(-.022,-.012,l)
        c=hx(shade)+(hx(mid)-hx(shade))*l1[...,None]; c=c+(hx(lit)-c)*l2[...,None]
        k=np.exp(-(dist/45)**2)[...,None]; c=c+(hx('#ffe3b0')-c)*k*.55
        a=(m*.96)[...,None]; img[:]=img*(1-a)+c*a
    layer(26,15,3,.60,20,58,'#4b3b8c','#8a549f','#d77fa6')
    layer(20,24,11,.565,5,24,'#8a4c93','#d9708c','#ffb68c')
    # far hills
    for k,(b,a,c) in enumerate([(2.6,2.6,'#c8688a'),(1.2,2.2,'#a2568a')]):
        r=b+a*(fbm(W,2,14+9*k,1,5,30+k)[0]-.45)*2; m=ss(-.04,.04,r[None,:]-E)[...,None]; img[:]=img*(1-m)+hx(c)*m
    sd=ss(2.6,2.3,dist*1.0)[...,None]; img[:]=img*(1-sd)+hx('#fff6d8')*sd
    cv2.imwrite(D+'/sky.png',(np.clip(img,0,1)[...,::-1]*255).astype(np.uint8))
def windows():
    # R lit window, G glass, B wall detail
    for i,(fw,fh,cols) in enumerate([(.62,.55,16),(.8,.42,16),(.34,.78,16),(.9,.8,16)]):
        S=1024; c=S//cols; im=np.zeros((S,S,3),np.float32); im[...,2]=.5; r=np.random.default_rng(40+i)
        for y in range(cols):
            fl=r.random()<.18
            for x in range(cols):
                x0,x1=int((x+.5-fw/2)*c),int((x+.5+fw/2)*c); y0,y1=int((y+.5-fh/2)*c),int((y+.5+fh/2)*c)
                lit=r.random()<(.62 if fl else .27); v=r.choice([.55,.8,1.]) if lit else 0
                im[y0-3:y1+3,x0-3:x1+3,2]=.18
                im[y0:y1,x0:x1,1]=.75+.25*r.random(); im[y0:y1,x0:x1,0]=v
                if not lit: cv2.line(im,(x0+3,y1-6),(x1-6,y0+3),(.0,1.,.9),3)
                if i==0: im[y0:y1,(x0+x1)//2-1:(x0+x1)//2+2]=(0,0,.2)
            im[y*c:y*c+3,:,2]=.3; im[y*c+3:y*c+7,:,2]=np.maximum(im[y*c+3:y*c+7,:,2],.62)
        cv2.imwrite(D+'/win%d.png'%i,(im[...,::-1]*255).astype(np.uint8))
def roof():
    # 32 x 20 m at 128 px/m; x right, y up.  helipad centred at (-6,0)
    P=128;W,H=32*P,20*P; n=fbm(W,H,20,13,6,8); im=np.ones((H,W,3),np.float32)*hx('#8d83ab'); im*=(.94+.14*(n>.52)[...,None]*ss(.52,.53,n)[...,None])
    for k in range(0,W,2*P): cv2.line(im,(k,0),(k,H),tuple(map(float,hx('#6c6390'))),5)
    for k in range(0,H,2*P): cv2.line(im,(0,k),(W,k),tuple(map(float,hx('#6c6390'))),5)
    c=(10*P,10*P); q=lambda h:tuple(map(float,hx(h)))
    cv2.circle(im,c,int(4.6*P),q('#5d5788'),-1,cv2.LINE_AA); cv2.circle(im,c,int(4.45*P),q('#ffd25e'),int(.22*P),cv2.LINE_AA)
    cv2.circle(im,c,int(3.7*P),q('#efe9f5'),int(.12*P),cv2.LINE_AA)
    for a,b in [((-1.3,-1.9),(-.7,1.9)),((.7,-1.9),(1.3,1.9)),((-.8,-.3),(.8,.3))]:
        cv2.rectangle(im,(int(c[0]+a[0]*P),int(c[1]+a[1]*P)),(int(c[0]+b[0]*P),int(c[1]+b[1]*P)),q('#efe9f5'),-1)
    x0=int(30.6*P)                                     # hazard stripes on the jump-off edge
    st=((np.arange(H)[:,None]+np.arange(W-x0)[None,:])//int(.5*P))%2
    im[:,x0:]=np.where(st[...,None]==1,hx('#ffc845'),hx('#3a3560'))
    w=ss(.56,.57,fbm(W,H,60,40,5,9)); im*=1-.10*w[...,None]
    r=np.random.default_rng(3)
    for _ in range(26):
        p=r.random(2)*[W,H]; a=r.random()*6.3
        for s in range(12):
            a+=r.normal()*.6; p2=p+np.array([np.cos(a),np.sin(a)])*22; cv2.line(im,tuple(p.astype(int).tolist()),tuple(p2.astype(int).tolist()),q('#5f5784'),3,cv2.LINE_AA); p=p2
    cv2.imwrite(D+'/roof.png',(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8))
sky();windows();roof()
import subprocess
cv2.imwrite(D+'/prev.jpg',cv2.resize(cv2.imread(D+'/sky.png'),(1600,470),interpolation=cv2.INTER_AREA))
