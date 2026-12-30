"""from the loaded blank-slot file: do the usual swap (buttons), close, walk out, look at the world map"""
from nav import *
import json
tag=sys.argv[1]; L=json.load(open('../../smrpg-hunt-early3/scripts/names.json'))['LevelNames']; R=rom(tag); e=emu(tag); e.load(pickle.load(open(os.path.join(OUT,'ff_%s_008.st'%tag),'rb'))); e.step('',60); s0=e.save()
b0=bytes(e.wram[0x1F800:0x1F8B5]); e.step('X',2); e.step('',110)
for _ in range(12):
    if e.wram[0x91C+e.wram[0x928]]==7: break
    e.step('D',2); e.step('',14)
e.step('A',2); e.step('',110); e.step('D',2); e.step('',10); e.step('A',2); e.step('',20); e.step('R',2); e.step('',12); r0=e.wram[0x92A]
while e.wram[0x92A]<173: e.step('D',2); e.step('',6)
e.step('A',2); e.step('',60)
for _ in range(3): e.step('B',2); e.step('',90)
e.step('',120); b1=bytes(e.wram[0x1F800:0x1F8B5]); print(tag,'swap: Right row',r0,'party now',list(e.iram[0x32:0x38]),'free',controllable(e),'items/gear changed',sum(x!=y for x,y in zip(b0,b1)),['%X:%02X'%(i,y) for i,(x,y) in enumerate(zip(b0,b1)) if x!=y][:30])
# world map from the untouched file
e.load(s0); xs=[(23,37)]
q=go(e,R,xs,(),8); 
for d in ('DL','D','L','DR','R'):
    if e.wram[0xB]==0xC3 or e.iram[0x115]: break
    s=e.save()
    for k in range(60):
        e.step(d)
        if e.wram[0xB]==0xC3 or e.iram[0x115]: break
    else: e.load(s)
e.step('',300); print('left the room:',q,'map',e.wram[0xB]==0xC3,'spot',e.wram[0x9E5]); shot(e,os.path.join(OUT,'ffuse_%s_map.png'%tag)); s=e.save(); pickle.dump(s,open(os.path.join(OUT,'ffuse_%s_map.st'%tag),'wb'))
from collections import deque as dq
seen={e.wram[0x9E5]:''}; Q=dq([(s,'')]); N=0
while Q:
    st,q=Q.popleft()
    for d in 'UDLRA':
        e.load(st); e.step(d,3 if d=='A' else 6); e.step('',260 if d=='A' else 150); sp=e.wram[0x9E5]
        if e.wram[0xB]==0xC3 and sp not in seen: seen[sp]=q+d; Q.append((e.save(),q+d))
print('map spots reachable',len(seen),seen); json.dump({str(k):v for k,v in seen.items()},open(os.path.join(OUT,'ffuse_%s_map.json'%tag),'w'))
