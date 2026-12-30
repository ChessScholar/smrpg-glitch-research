import sys, pickle
from explore import *
def bfsx(e,st,ok,avoid=(),step=8,maxn=2500,cell=8):
    """ok(e) -> label when the goal is met; events in avoid are treated as walls"""
    e.load(st); r0=e.room(); p0=e.pos(); seen={(p0[0]//cell,p0[1]//cell,p0[2]//8)}; Q=deque([(st,[])]); n=0; other=set()
    while Q and n<maxn:
        s,path=Q.popleft()
        for d in ('U','D','L','R','UL','UR','DL','DR'):
            e.load(s); e.step(d,step); n+=1; g=ok(e)
            if g: return path+[(d,step)],g,e.save()
            if e.iram[0x16C]&15 or e.room()!=r0: other.add((e.room(),e.u16(e.iram,0x16E))); continue
            p=e.pos(); k=(p[0]//cell,p[1]//cell,p[2]//8)
            if k in seen: continue
            seen.add(k); Q.append((e.save(),path+[(d,step)]))
    return None,(n,len(seen),other),None
def isev(n): return lambda e: ('ev %d'%n) if (e.iram[0x16C]&15 and e.u16(e.iram,0x16E)==n) else None
def isroom(r): return lambda e: ('room %03X'%r) if e.room()==r else None
def settle(e,n=900):
    for k in range(n):
        if (e.iram[0x16C]&15)==0 and k>30: return k
        e.step('',1)
if __name__=='__main__':
    nm=sys.argv[1]; e=emu('JP'); e.load(pickle.load(open('../out/%s.st'%nm,'rb')))
    e.step('D',56); settle(e); print('%03X'%e.room(),e.pos()); 
    p,g,s=bfsx(e,e.save(),isev(673)); print(g,p)
    if s: e.load(s); settle(e); e.step('',60); print('%03X'%e.room(),e.pos()); shot(e,'../out/t4_%s.png'%nm); pickle.dump(e.save(),open('../out/t4_%s.st'%nm,'wb'))
