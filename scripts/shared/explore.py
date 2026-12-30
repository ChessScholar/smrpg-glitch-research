# BFS over positions with the real emulator: finds a button walk to a new room or script. usage: explore.py state out [max]
import sys, pickle
from lab import *
from collections import deque
def bfs(e,st,goal,step=8,maxn=3000,run='',extra=()):
    e.load(st); r0=e.room(); p0=e.pos(); seen={(p0[0]//6,p0[1]//6,p0[2]//8)}; Q=deque([(st,[])]); n=0
    while Q and n<maxn:
        s,path=Q.popleft()
        for d in ('U','D','L','R','UL','UR','DL','DR')+tuple(extra):
            e.load(s); e.step(d,step); n+=1; g=goal(e)
            if g: return path+[(d,step)],g,e.save()
            p=e.pos(); k=(p[0]//6,p[1]//6,p[2]//8)
            if k in seen: continue
            seen.add(k); Q.append((e.save(),path+[(d,step)]))
    return None,n,[k for k in seen]
if __name__=='__main__':
    e=emu('JP'); st=pickle.load(open('../out/%s.st'%sys.argv[1],'rb')); e.load(st); r0=e.room()
    def goal(e):
        if e.room()!=r0: return 'room %03X'%e.room()
        v=e.iram[0x16C]&15
        if v: return 'event %d'%e.u16(e.iram,0x16E)
        return None
    p,g,s=bfs(e,st,goal,maxn=int(sys.argv[3]) if len(sys.argv)>3 else 3000)
    if p is None: print('none',g,sorted((a*6,b*6,c*8) for a,b,c in s)[:200]); sys.exit()
    print(g,p); e.load(s); e.step('',240); print('%03X'%e.room(),e.pos(),e.iram[0x16C]&15,e.u16(e.iram,0x16E)); shot(e,'../out/%s.png'%sys.argv[2]); pickle.dump(e.save(),open('../out/%s.st'%sys.argv[2],'wb'))
