from sl import *
import heapq
def nav(e,goal,tx=None,maxn=2500,step=10,jump=True,cell=12):
    """A* with the emulator itself: goal = room number (int) or function(e); tx = (x,y) to pull towards. returns the list of (keys,frames)"""
    G=(lambda e: e.room()==goal) if isinstance(goal,int) else goal
    r0=e.room(); s=e.save(); p=e.pos(); H0=lambda p: (abs(p[0]-tx[0])+2*abs(p[1]-tx[1]))/10 if tx else 0
    Q=[(H0(p),0,0,s,[])]; seen={(p[0]//cell,p[1]//cell,p[2]//24)}; c=0; n=0
    mv=['U','D','L','R','UL','UR','DL','DR']
    while Q and n<maxn:
        _,g,_,s,path=heapq.heappop(Q)
        for m in mv+([m+'j' for m in ('U','L','R','UL','UR','D')] if jump else []):
            n+=1; e.load(s)
            if m.endswith('j'):
                k=m[:-1]; seq=[(k+'BY',14),(k+'Y',34)]
            else: seq=[(m+'Y',step)]
            for k,f in seq:
                for _ in range(f):
                    e.step(k,1)
                    if e.room()!=r0 or mode(e)!=0xC0: break
            np=path+seq
            if G(e): return np
            if e.room()!=r0 or mode(e)!=0xC0 or e.iram[0x113]!=0xFF: continue
            q=e.pos(); key=(q[0]//cell,q[1]//cell,q[2]//24)
            if key in seen: continue
            seen.add(key); c+=1; ng=g+sum(f for _,f in seq)/10; heapq.heappush(Q,(ng+H0(q),ng,c,e.save(),np))
    return None
def play(e,path):
    r=e.room()
    for k,f in path:
        for _ in range(f):
            e.step(k,1)
            if e.room()!=r or mode(e)!=0xC0: return
