# $4A (formation pick, jump index at C2:90E2, 3 entries) = $70A7 of the script thread when command 49 runs.
# 1) object kind of every NPC whose event reaches a command 49.  2) can $70A7 be changed by the same thread before it?
import sys; sys.path.insert(0,'../scripts')
from wm import D,rom,call
T49={i for i,ops in D.items() if any(bytes.fromhex(o['raw'])[0]==0x49 for o in ops)}
R=set(T49); ch=True
while ch:
    ch=False
    for t in list(R):
        for c in call.get(t,()):
            if c not in R: R.add(c); ch=True
print('events that reach 49:',sorted(R))
for lv in range(510):
    for g in rom.npcs(lv):
        for it in g['instances']:
            if it.get('event') in R: print(lv,it.get('event'),{k:v for k,v in g.items() if k in('engage','trigger','kind','npc_id')},{k:v for k,v in it.items() if k!='event'})
