# the old scenes keep the sounds that were already made for them: save them as two stems (effects, music)
import sys,re
for n,out in (('caudio','cold'),('ch1audio','ch1')):
    s=open('/root/w/proj/demo/%s.py'%n).read(); s=s[:s.index('mix=sfx*')]
    g={'__name__':'x'}; exec(s,g); g['sf'].write('st_%s_s.wav'%out,g['sfx'],48000); g['sf'].write('st_%s_m.wav'%out,g['mus'],48000); print(out,len(g['sfx'])/48000,abs(g['sfx']).max(),abs(g['mus']).max(),g.get('HIT'),g.get('h'))
