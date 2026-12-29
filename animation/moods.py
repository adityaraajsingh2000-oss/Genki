from kit2 import *; from cast3 import *
start((-.45,-.7,.5),sun=4,sky=.6); who=sys.argv[8]; v=dict(volt=volt19,sis=lambda:sister(6),ren=ren,pim=pim,mara=mara)[who](); v.kk=getattr(v,'kk',1.) or 1.; g=G(); g.box(-3,3,2,2.1,-1,4,'#bfe0d4'); g.make('W',dmat('DSet'),dink(),0); L_=list(MOOD)
def frame(f): rset(v,P(),(0,0,0),12); mood(v,L_[f]); z=rpt(v,'head',.5).z; c=V((0,-1.5,z)); return c,look(c,(0,0,z)),60,1.4,8
go('X',len(L_),frame,[v])
