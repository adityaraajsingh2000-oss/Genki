# fstill.sh "W 34 46|V 13"  -> composites + contact sheet t/f.jpg
. ~/w/v/bin/activate; cd ~/w/proj/demo; echo "$1" | tr '|' '\n' | xargs -P2 -I{} sh -c 'python fightpost.py {} 2>&1 | tail -3'
python - "$1" <<'P'
import cv2,sys,numpy as np
a=[]
for g in sys.argv[1].split('|'):
    q=g.split(); a+=[cv2.resize(cv2.imread('/root/w/proj/demo/fight/still/%s_%04d.jpg'%(q[0],int(f))),(900,506),interpolation=cv2.INTER_AREA) for f in q[1:]]
if len(a)%2: a.append(a[0]*0)
cv2.imwrite('/root/w/proj/t/f.jpg',np.vstack([np.hstack(a[i:i+2]) for i in range(0,len(a),2)]))
P
