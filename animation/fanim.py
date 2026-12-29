# composite sheet from fight/$FG : fanim.py out.jpg cols "W 0 6 12" "V .." 
import sys; out,cols=sys.argv[1],int(sys.argv[2]); gs=sys.argv[3:]; sys.argv=['x','W']; import fightpost as FP, cv2, numpy as np
r=[]
for g in gs:
    q=g.split()
    for f in map(int,q[1:]): i=cv2.resize((np.clip(FP.frame(q[0],f),0,1)*255).astype(np.uint8),(480,270),interpolation=cv2.INTER_AREA); cv2.putText(i,'%s%d'%(q[0],f),(6,20),0,.6,(255,255,255),2); r.append(i)
while len(r)%cols: r.append(r[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(r[i:i+cols]) for i in range(0,len(r),cols)]))
