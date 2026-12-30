# best-first walk (buttons only) toward a pixel position until the room changes
from probe import *
import heapq, itertools
DIRS=('U','D','L','R','UL','UR','DL','DR','UB','DB','LB','RB','ULB','URB')
def best(start,tx,ty,secs=240,want=None,near=None):
    e.load(start); c=itertools.count(); r0=e.room(); seen=set(); T=time.time(); closest=(1e9,None)
    Q=[(0,next(c),e.save(),0)]
    while Q and time.time()-T<secs:
        _,_,sv,g=heapq.heappop(Q)
        for d in DIRS:
            e.load(sv); e.step(d,16); 
            if 'B' in d: e.step(d.replace('B',''),10); e.step('',8)
            if e.room()!=r0:
                e.step('',200)
                for _ in range(8):
                    if e.wram[0xB]==0xC0 and controllable(e): break
                    e.step('A',3); e.step('',40)
                if want is None or e.room() in want: return e.room(),e.save(),closest
                continue
            if e.wram[0xB]!=0xC0 or not controllable(e):
                e.step('',60)
                if e.wram[0xB]!=0xC0 or not controllable(e): continue
            x,y,z=e.pos(); k=(x//10,y//10,z//10)
            if k in seen: continue
            seen.add(k); h=((x-tx)**2+(2*(y-ty))**2)**.5; s=e.save()
            if h<closest[0]: closest=(h,s,(x,y,z))
            if near and h<near: return e.room(),s,closest
            heapq.heappush(Q,(h+0.15*g,next(c),s,g+1))
    return None,None,closest
