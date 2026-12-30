import sys,json,os,shutil,zipfile; sys.path.insert(0,'/root/w/proj/demo'); os.chdir('/root/w/proj/demo'); sys.argv=['x']; from cpost2 import tx; import cv2,numpy as np
F='/root/w/film/'; J=json.load(open(F+'edl.json')); shutil.rmtree(F+'pk',ignore_errors=True); os.makedirs(F+'pk/c'); ST={(a,b):t for a,b,c,t in J['ST']}; N=lambda s:ST[('ch2',s)]; O=[]; W=1920
def add(im,t0,t1,cx,cy,mode='cap'):          # premultiplied-free PNG and where it sits
    n='c/%03d.png'%len(O); h,w=im.shape[:2]; cv2.imwrite(F+'pk/'+n,(im*255).round().clip(0,255).astype(np.uint8)); O.append([n,round(float(t0),3),round(float(t1),3),int(cx-w/2),int(cy-h/2),mode]); assert w<1900,(w,)
q=ST[('cold2','L')]; add(tx('The army threw everything at it.',66),q+.25,q+2.35,W/2,968)
for a,b,c in J['CAP']: add(tx(c,66),a,b,W/2,968)
def hud(s,t0,t1): im=tx(s,40,track=4); add(im,t0,t1,W-60-im.shape[1]/2,78,'hud')
hud('STRIKES  0002',N('E')+1.25,N('E')+4.67); hud('STRIKES  0003',N('F')+2.1,N('F')+3.71); hud('STRIKES  0004',N('G')+4.05,N('GB')+3.88); hud('STRIKES  0031',N('HB')+.7,N('HB')+7.17); hud('STRIKES  2922',N('RB')+.8,N('RB')+2.79)
q=N('SA'); add(tx('EIGHT YEARS LATER',92,col=(255,214,74),track=10),q+.04,q+1.44,W/2,215,'hud'); add(tx('STRIKES',58,col=(125,240,255),track=10),q+.04,q+1.44,W/2,560,'hud')
r=[1,47,212,498,803,1164,1530,1888,2204,2467,2660,2790,2866,2902,2915,2921]
for i,n in enumerate(r): a=q+.04+i*.05; add(tx('%04d'%n,150,col=(255,214,74),track=10),a,a+.05 if i<len(r)-1 else q+1.44,W/2,695,'cut')
json.dump(dict(E=J['E'],O=O,T=J['T']),open(F+'pk/list.json','w'))
