# From L232 (mixed/D): buttons only to the far exit, then the world map, then Moleville. BFS over 16 px cells.
import sys,os,json,pickle
from collections import deque
from lab import *
LN=json.load(open('names.json'))['LevelNames']
import d232_state
for t in sys.argv[1].split(','):
    e=emu(t); d232_state.go(e,t); start=e.save()
    # control: same walk with $7083.6 and $706E.4 cleared must start Geno's scene
    e.bwram[0x3083]&=~0x40; e.bwram[0x306E]&=~0x10; e.step('U',150); e.step('',600); print(t,'control, flags cleared: size',e.iram[0x32],'free',controllable(e),'pos',e.pos())
    e.load(start); Q=deque([(start,())]); seen={tuple(c//16 for c in e.pos()[:2])}; hit=None; n=0
    while Q and not hit and n<6000:
        st,path=Q.popleft()
        for d in ('U','L','UL','UR','DL','R','D','DR'):
            e.load(st); n+=1
            out=False
            for k in range(12):
                pp=e.pos(); e.step('Y'+d,1)
                if e.room()!=232 or e.iram[0x115]:
                    out=True
                    if pp[1]<250: hit=path+(d,); print(t,'left at',pp)
                    break
            if hit: break
            if out: continue
            c=tuple(v//16 for v in e.pos()[:2])
            if c not in seen: seen.add(c); Q.append((e.save(),path+(d,)))
    print(t,'tries',n,'cells',len(seen),'exit found',bool(hit),'last pos',e.pos(),'path len',hit and len(hit)*12)
    if not hit: continue
    e.step('',500); shot(e,os.path.join(OUT,t+'_Dmap.png')); print(t,'after exit: room',e.room(),LN[e.room()] if e.room()<len(LN) else '','706E',hex(e.ev(0x706E)),'size',e.iram[0x32])
    pickle.dump(e.save(),open(os.path.join(OUT,t+'_Dmap.st'),'wb'))
    m=e.save()
    for seq in ('A','UA','DA','LA','RA','UUA','LLA','RRA','DDA','ULA','URA'):
        e.load(m)
        for b in seq: e.step(b,4); e.step('',100)
        e.step('',300); r=e.room(); print('   map',seq,'-> room',r,LN[r][:40] if r<len(LN) else '',bytes(e.iram[0x32:0x38]).hex())
