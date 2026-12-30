from legD import *
def fight(e,k=12,cap=1500,step=10,runbtn=''):
    """buttons: best-first walk toward object k until a battle starts"""
    c=itertools.count(); H=[(0,next(c),e.save(),0)]; seen=set(); r=e.room()
    for n in range(cap):
        if not H: return False
        _,_,q,g=heapq.heappop(H)
        for d in ('U','D','L','R','UL','UR','DL','DR'):
            e.load(q); e.step(d,step)
            if e.wram[0xB]!=0xC0 or e.in_battle():
                for t in range(400):
                    e.step('')
                    if e.in_battle(): return True
                continue
            if e.room()!=r: continue
            x,y,z=e.pos(); o=[e.u16(e.bwram,0x2000+0x60*k+i)>>4 for i in (0,2)]
            key=(x//10,y//6,g//40)
            if key in seen: continue
            seen.add(key); heapq.heappush(H,(abs(x-o[0])+2*abs(y-o[1])+g//8,next(c),e.save(),g+step))
    return False
