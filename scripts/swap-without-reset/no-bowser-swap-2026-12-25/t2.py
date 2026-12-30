"""later file (015, party of 3) walks to Midas River room L67 with buttons. usage: t2.py TAG STATE_IN"""
from nav import *
tag=sys.argv[1]; R=rom(tag); e=emu(tag); e.load(pickle.load(open(os.path.join(OUT,sys.argv[2]),'rb'))); e.step('',30); r=e.room()
for d in ('DL','D','L','DR'):
    s=e.save()
    for k in range(60):
        e.step(d); 
        if e.wram[0xB]==0xC3 or e.iram[0x115]: break
    e.step('',300)
    if e.wram[0xB]==0xC3: break
    e.load(s)
print('map',e.wram[0xB]==0xC3,'spot',e.wram[0x9E5],d); s=e.save(); pickle.dump(s,open(os.path.join(OUT,'t2_%s_map.st'%tag),'wb'))
from collections import deque as dq
import json; L=json.load(open('../../smrpg-hunt-early3/scripts/names.json'))['LevelNames']
seen={}; Q=dq([(s,'')]); seen[(e.wram[0x9E5])]=''
while Q and len(seen)<26:
    st,q=Q.popleft()
    for d in 'UDLRA':
        e.load(st); e.step(d,3 if d=='A' else 6); e.step('',300 if d=='A' else 150); sp=e.wram[0x9E5]
        if e.wram[0xB]!=0xC3: continue
        if sp not in seen: seen[sp]=q+d; Q.append((e.save(),q+d))
print(seen); json.dump({str(k):v for k,v in seen.items()},open(os.path.join(OUT,'t2_%s_map.json'%tag),'w'))
for sp,q in seen.items():
    if q.endswith('A') or sp in(24,25,26): continue
    e.load(s)
    for d in q: e.step(d,3 if d=='A' else 6); e.step('',300 if d=='A' else 150)
    e.step('A',3); e.step('',400)
    if e.room()!=r: print(sp,q,'-> room',e.room(),L[e.room()][:34],e.pos()); 
    if e.room()==67: pickle.dump(e.save(),open(os.path.join(OUT,'t2_%s_67.st'%tag),'wb')); shot(e,os.path.join(OUT,'t2_67.png')); break
