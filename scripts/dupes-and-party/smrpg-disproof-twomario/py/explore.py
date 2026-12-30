from lab import *
import collections,time
DIRS=['L','R','U','D','LU','RU','LD','RD']
def free(e): return e.mode()==0xC0 and not e.in_battle() and e.thr()&0x0B==0
def explore(e,goal,secs=60,jump=False,h=14,cell=10,exits=None,cap=20000,run='Y',score=None):
    """breadth-first with save states, returns the button list to the first state where goal(e) holds"""
    t=time.time(); s0=e.save(); r0=e.room(); seen={}; q=collections.deque([(s0,[])]); n=0
    acts=[(d+run,h) for d in DIRS]+([('B'+d+run,h+12) for d in DIRS]+[('B',30)] if jump else [])
    import heapq
    heap=[(0,0,s0,[])]; c=0
    while heap and time.time()-t<secs and n<cap:
        _,_,st,path=heapq.heappop(heap)
        for b,k in acts:
            e.load(st); n+=1; bad=False; done=0
            for i in range(k):
                e.r(b if 'B' not in b or i<12 else b.replace('B','')); done+=1
                if e.in_battle(): bad=True; break
                if e.room()!=r0 or e.mode()!=0xC0 or goal(e): break
            p=path+[(b,done)]
            if bad: continue
            if goal(e): return p,e.save(),n
            if e.room()!=r0 or e.mode()!=0xC0:
                k2=(e.room(),e.mode()); 
                if exits is not None and k2 not in exits: exits[k2]=(p,e.save(),e.pos())
                continue
            x,y,z=e.pos(); ck=(x//cell,y//cell,z//cell)
            if ck in seen: continue
            seen[ck]=1; c+=1; heapq.heappush(heap,(len(p) if score is None else score(e,p),c,e.save(),p))
    e.load(s0); return None,seen,n
