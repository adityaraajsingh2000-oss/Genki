import cv2,glob,sys,numpy as np
L=[]
for p in sorted(glob.glob('/root/w/proj/demo/ch1/still/*.jpg')):
    if len(sys.argv)>1 and p.split('/')[-1][:6] not in sys.argv[1:]: continue
    i=cv2.resize(cv2.imread(p),(660,371),interpolation=cv2.INTER_AREA); cv2.putText(i,p.split('/')[-1][:-4],(6,18),0,.55,(0,0,255),2); L.append(i)
while len(L)%3: L.append(L[0]*0)
n=len(L)//3; r=[np.hstack(L[3*k:3*k+3]) for k in range(n)]; h=(n+1)//2; cv2.imwrite('/root/w/proj/t/c1.jpg',np.vstack(r[:h])); cv2.imwrite('/root/w/proj/t/c2.jpg',np.vstack(r[h:])) if n>1 else 0
