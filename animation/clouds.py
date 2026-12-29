# paints the film's day sky clouds: big anime cumulus around the whole horizon.  RGBA, x = compass direction, y = height above the horizon (0..60 deg)
import numpy as np, cv2, sys
W,H_=6144,1024; PX=W/360.
def paint(out,sun_az,seed=4):
    r=np.random.default_rng(seed); C=np.ones((H_,W,3),np.float32)*np.array([.93,.96,1.],np.float32); A=np.zeros((H_,W),np.float32); yy,xx=np.mgrid[0:H_,0:W].astype(np.float32)
    lit=np.array([1.,.985,.95]); mid=np.array([.80,.87,.96]); dark=np.array([.56,.67,.86])
    def cloud(az,el,w,h,haze):
        cx,by=az*PX,H_-el*PX; w*=PX; h*=PX; P=[]; T_=[(r.uniform(-.55,.55),r.uniform(.55,1.)) for _ in range(3)]
        for _ in range(int(150)):
            u=r.uniform(-1,1); top=max(.16*(1-u*u)**.5,max(k*np.exp(-((u-c)/.24)**2) for c,k in T_))*(1-abs(u)**5); v=r.random()**.8*top; rad=h*r.uniform(.10,.21)*(1.12-.45*abs(u))*(1-.25*v); P.append((v+r.uniform(-.12,.12),cx+u*w/2,by-v*h-rad*.45,rad))
        P.sort(key=lambda p:-p[0]); sd=np.sin(np.radians(sun_az-az)); L=np.array([sd*.55,-.72,.42]); L/=np.linalg.norm(L)
        for v,x,y,q in P:                                                          # back (high) to front (low)
            x0,x1,y0,y1=int(x-q-2),int(x+q+3),max(0,int(y-q-2)),min(H_,int(y+q+3)); 
            if y1<=y0: continue
            X=np.arange(x0,x1); Y=np.arange(y0,y1)[:,None]; dx=(X-x)/q; dy=(Y-y)/q; d2=dx*dx+dy*dy; a=np.clip((1-np.sqrt(d2))*q/2.2,0,1)*(Y<by+q*.10*np.sin(X*.05)); nz=np.sqrt(np.clip(1-d2,0,1)); s=dx*L[0]+dy*L[1]+nz*L[2]; hgt=np.clip((by-Y)/h,0,1); s=np.clip(s*.74+.17+hgt*.40,0,1)[...,None]
            c=np.where(s>.55,mid+(lit-mid)*np.clip((s-.55)/.20,0,1),dark+(mid-dark)*np.clip((s-.15)/.40,0,1)); ix=X%W; a=a[...,None]; C[y0:y1,ix]=C[y0:y1,ix]*(1-a)+c*a; A[y0:y1,ix]=np.maximum(A[y0:y1,ix],a[...,0]*(1-haze))
    for az in np.arange(0,360,30): cloud(az+r.uniform(-9,9),r.uniform(1.5,4),r.uniform(24,42),r.uniform(9,17),.12)          # towers on the horizon
    for az in np.arange(0,360,40): cloud(az+r.uniform(-14,14),r.uniform(20,30),r.uniform(15,28),r.uniform(5,8.5),.0)
    for az in np.arange(0,360,24): cloud(az+r.uniform(-10,10),r.uniform(10,18),r.uniform(6,12),r.uniform(2,3.5),.10)
    dx=np.zeros((H_,W),np.float32); dy=dx.copy()                                   # ragged, billowing edges
    for s,k in ((64,9.),(24,6.),(9,3.),(4,1.4)):
        for D in (dx,dy): n=r.normal(size=(H_//s+3,W//s)).astype(np.float32); n[:,-2:]=n[:,:2]; D+=cv2.resize(n,(W,H_),interpolation=cv2.INTER_CUBIC)*k
    dx[:,-160:]=dx[:,-160:]*np.linspace(1,0,160)+dx[:,:1]*np.linspace(0,1,160); dy[:,-160:]=dy[:,-160:]*np.linspace(1,0,160)+dy[:,:1]*np.linspace(0,1,160); g=200
    f=lambda i:cv2.remap(np.concatenate([i[:,-g:],i,i[:,:g]],1),xx+dx+g,yy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    A=f(A); C=f(C*1.); A=cv2.GaussianBlur(A,(0,0),1.3); C=cv2.GaussianBlur(C,(0,0),1.8)
    cv2.imwrite(out,(np.clip(np.dstack([C[...,::-1],A]),0,1)*255).astype(np.uint8))
if __name__=='__main__': paint(sys.argv[1],float(sys.argv[2]))
