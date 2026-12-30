# objects whose script switches off its own trigger (F7, or shared box scripts 32, 33, 34) or removes itself (F5): what type is the object?
from scan import E,R
def tr(x): return (x[1]|x[2]<<8)&0xFFF
f7={ev for ev,(b,cm) in E.items() if any(c[0]==0xF7 for o,c in cm)}
ch=True
while ch:
    n=f7|{ev for ev,(b,cm) in E.items() if any(c[0] in(0xD0,0xD1) and tr(c) in f7 for o,c in cm)}; ch=n!=f7; f7=n
rew=lambda c:c[0] in(0x50,0x52,0x53) or c[0]==0xFD and c[1] in(0x50,0x51,0x52,0x54,0x57,0x4B)
import collections; cnt=collections.Counter(); bad=[]; W=(1546,1808,1823,2502,2585,3238,3247,3310)
for n in range(510):
    k=0; chest=[i for g in R.npcs(n) or [] for i in g['instances'] if g['engage']==1]
    for g in R.npcs(n) or []:
        for i in g['instances']:
            ev=i.get('event')
            if ev in W: cnt[(ev,'type %d'%g['engage'])]+=1
            if ev in f7 and g['engage']!=1: bad.append((n,k,ev,g['engage'],len(chest),'direct F7' if any(c[0]==0xF7 for o,c in E[ev][1]) else 'via call','reward' if any(rew(c) for o,c in E[ev][1]) else ''))
            k+=1
print(dict(cnt)); print('scripts that switch off a trigger:',len(f7),'| objects of another type running one:',len(bad))
for x in bad[:40]: print('  L%d %s object %d ev%d type %d, boxes in room %d, %s %s'%(x[0],R.level_name(x[0])[:30],*x[1:]))
print('T total boxes',sum(len(g['instances']) for n in range(510) for g in R.npcs(n) or [] if g['engage']==1))
