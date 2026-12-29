import re
L=[l.strip() for l in open('volt_voiceover_full.txt') if l.strip()]; N='NARRATOR'
R,V,P,A,M,B='REN','VOLT','PIM','VANE','MARA','BRICK'
D={
'"You\'re late," she says. And she signs for the parcel.':[(R,"You're late."),(N,"And she signs for the parcel.")],
'The captain comes on the speaker.':[(N,"The captain comes on the speaker."),('CAPTAIN',"Ladies and gentlemen, we appear to be fully charged.")],
'Her name is Ren.':[(N,"Her name is Ren."),(R,"Call me Oma."),(N,"You think it's a nickname.")],
'"Lightning takes the easiest':[(R,"Lightning takes the easiest path to the ground. That's you.")],
'"How do I stop it?"':[(V,"How do I stop it?")],
'"You don\'t. You learn':[(R,"You don't. You learn to hold it.")],
'"Spinach."':[('DOCTOR',"Spinach.")],
'She gives you a light bulb.':[(N,"She gives you a light bulb."),(R,"Light it."),(N,"You touch it. It explodes.")],
'She has three hundred more.':[(N,"She has three hundred more."),(R,"Smaller.")],
'"Two people came':[(V,"Two people came to this mountain. A man and a woman. They looked like me.")],
"She's quiet for a long time.":[(N,"She's quiet for a long time."),(R,"Lots of people come up. Drink your tea.")],
'In year eight, she packs':[(N,"In year eight, she packs your bag."),(R,"You can hold it now. Go and be around people.")],
'"What if I hurt':[(V,"What if I hurt somebody?")],
'"Then you\'ll have been':[(R,"Then you'll have been close to somebody. Bus leaves at six.")],
'The kid next door':[(N,"The kid next door is called Pim. Pim is nine, and Pim is onto you."),(P,"You don't own a screwdriver.")],
'"Page two," says Pim':[(P,"I'm writing this down. Page two.")],
'You once told Ren':[(N,"You once told Ren she'd given you her last cup of tea."),(R,"What you give away isn't gone. It's just with somebody.")],
'"There you are," he says.':[(A,"There you are.")],
'"I know it was you," says Pim':[(P,"I know it was you. I brought gloves.")],
'"It isn\'t broken," you say.':[(V,"It isn't broken.")],
'"I know," says Mr Vane.':[(A,"I know.")],
'"You have your mother\'s':[(A,"You have your mother's hands.")],
'"I\'ve got a tower':[(A,"I've got a tower, and a very good lift. Come and see me. Before Tuesday.")],
'"There\'s a new star,"':[(P,"There's a new star. It wasn't there last week.")],
"You say it's a plane.":[(V,"It's a plane.")],
'"It\'s a slow plane,"':[(P,"It's a slow plane.")],
'"I didn\'t brace it,"':[(B,"I didn't brace it. The lift. I was crying. I just wanted you to know that.")],
"Pim won't get on the bus.":[(N,"Pim won't get on the bus."),(P,"Page forty. It hits him every day. So where does it all go?")],
'"It\'s a shield," says Vane.':[(A,"It's a shield. It covers this building. Four thousand people. It needs one thing, and you're wearing it.")],
'"And everybody else?"':[(V,"And everybody else?")],
'"You haven\'t got enough':[(A,"You haven't got enough to stop the rock. You've got enough to save four thousand. I can save some, or you can save none.")],
'"Your parents made that face,"':[(A,"Your parents made that face."),(N,"And he takes off the glove.")],
'"They did that," he says.':[(A,"They did that. Your parents. I tried to take it for myself. They came back in for me. That's what killed them.")],
'"You\'re late," you say.':[(V,"You're late.")],
'"You think that day':[(R,"You think that day at my door was your first one. It was your second.")],
'"That\'s why it can\'t':[(R,"That's why it can't kill you. It's the reason you're here.")],
'"So they made me':[(V,"So they made me for this.")],
'"No. They made you because':[(R,"No. They made you because they wanted you. Then they spent fourteen years looking for another way.")],
'"And you?"':[(V,"And you?")],
'"I was supposed to':[(R,"I was supposed to send for you. I kept hoping it would miss.")],
'"I told myself':[(R,"I told myself, if he leaves it at the bottom of the hill like everybody else, I'll let him go home.")],
'"They could make you able':[(R,"They could make you able to. Nobody could make you turn up.")],
'You look at her. "Oma':[(N,"You look at her."),(V,"Oma isn't a nickname, is it?")],
'"No," says your grandmother.':[(R,"No."),(N,"She's your grandmother.")],
'"It stopped," you say.':[(V,"It stopped. Today. It stopped.")],
'"It finished," she says.':[(R,"It finished.")],
'"Is it enough?"':[(V,"Is it enough?"),(N,"She doesn't know. Nobody's ever got this far.")],
'"Hold my noodles."':[(V,"Hold my noodles.")],
'Then Mara holds up':[(N,"Then Mara holds up a toaster."),(M,"It's stopped working."),(N,"This time it really has.")],
'"After," you say.':[(V,"After. There's somebody I'm late for.")],
}
used=set(); S=[]
for l in L:
    if l.startswith('====='): S.append(('#',l.strip('= '))); continue
    k=[k for k in D if l.startswith(k)]; assert len(k)<=1,(l,k)
    if k: used.add(k[0]); S+=D[k[0]]
    else: assert '"' not in l,l; S.append((N,l))
assert used==set(D),set(D)-used
# half way through the narrator's words, at the start of a story beat
tot=sum(len(t.split()) for w,t in S if w!='#'); cut=next(i for i,(w,t) in enumerate(S) if t.startswith('In January, the whole district')); a=sum(len(t.split()) for w,t in S[:cut] if w!='#'); print('words',tot,'first half',a)
def narr(rows):
    out=[];last=N
    for w,t in rows:
        if w=='#': last='#'; continue
        if w==N:
            if last!=N and out: out.append('')
            out.append(t)
        last=w
    return re.sub(r'\n{3,}','\n\n','\n'.join(out)).strip()+'\n'
open('voices/1_NARRATOR_half_1.txt','w').write(narr(S[:cut])); open('voices/2_NARRATOR_half_2.txt','w').write(narr(S[cut:]))
for i,w in enumerate((V,R,A,P,B,M,'DOCTOR','CAPTAIN')): r=[t for x,t in S if x==w]; open('voices/%d_%s.txt'%(i+3,w),'w').write('\n\n'.join(r)+'\n'); print(w,len(r),'lines',sum(len(t) for t in r),'chars')
full=[]
for i,(w,t) in enumerate(S):
    if i==cut: full.append('\n########## SECOND HALF ##########')
    full.append('\n===== '+t+' =====' if w=='#' else '%s: %s'%(w,t))
open('voices/0_WHO_SAYS_WHAT_do_not_paste.txt','w').write('########## FIRST HALF ##########\n'+'\n'.join(full)+'\n')
import json; json.dump([list(x) for x in S[:cut]],open('rows1.json','w')); json.dump([list(x) for x in S[cut:]],open('rows2.json','w'))
names=[(N,'NARRATOR'),(V,'VOLT (the hero)'),(R,'REN (his grandmother)'),(A,'MR VANE (the villain)'),(P,'PIM (9, the kid next door)'),(B,'BRICK (gym owner)'),(M,'MARA (nurse)'),('DOCTOR','DOCTOR'),('CAPTAIN','PLANE CAPTAIN')]
for h,rows in (('FIRST',S[:cut]),('SECOND',S[cut:])):
    o=[]
    for w,n in names:
        r=[t for x,t in rows if x==w]
        if r: o.append('=== %s ===\n\n'%n+(narr(rows) if w==N else '\n\n'.join(r)+'\n'))
    if h=='SECOND': o=[x.replace('=== PIM (9, the kid next door) ===\n\n',"=== PIM (9, the kid next door) ===\n\nI'm writing this down. Page two.\n\n") for x in o]+['=== DOCTOR (left over from the first half) ===\n\nSpinach.\n']
    open('voices/%s_HALF_by_character.txt'%h,'w').write('\n\n'.join(o))
