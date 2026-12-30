"""guide_pics.py : one picture per step (Mario at rest after each hold) for one route"""
from v import *
def shot_state(e,name): s=e.save(); png(e,name); e.load(s)
room,route,d,door=int(sys.argv[1],16),sys.argv[2],sys.argv[3],(sys.argv[4].split(':') if len(sys.argv)>4 else None)
e=new(); f,src=base_save(room); enter(e,f,room); tag='%03X'%room; shot_state(e,'g_%s_0'%tag); n=1
if door:
    for c in door[0]:
        if not hold(e,room,c) and e.room()!=room: break
    print(tag,'back',back(e,room,door[0][-1])); shot_state(e,'g_%s_1'%tag); n=2
for ch in route:
    if ch.islower(): e.step(ch.upper(),12); e.step('',5)
    else: hold(e,room,ch)
    shot_state(e,'g_%s_%d'%(tag,n)); print(tag,n,ch,[v/16 for v in raw(e)]); n+=1
# jump: press at the moment where the box is lowest
S=e.save(); best=None
for w in range(0,64,2):
    e.load(S); e.step('',w); e.step(d,3); e.step(d+'B',4)
    for i in range(75):
        e.step(d,1)
        if mode(e)!=0xC0: break
    r=raw(e)
    if mode(e)!=0xC0 and (best is None or r[2]<best[0]): best=(r[2],w)
print(tag,'lowest hit when pressing at',best[1]); e.load(S); e.step('',best[1]); shot_state(e,'g_%s_%d'%(tag,n))
e.step(d,3); e.step(d+'B',4); e.step(d,28); shot_state(e,'g_%s_%d'%(tag,n+1))
