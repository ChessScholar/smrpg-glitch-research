from a import *
import json,sys,heapq,time
DIRS=('L','R','U','D','UL','UR','DL','DR')
class Rec:
    """emulator + input log; writes no game memory"""
    def __init__(s,tag): s.e=emu(tag); s.e.load(state(tag,29)); s.log=[]
    def do(s,b,n=1): s.e.step(b,n); s.log.append([b,n])
def ok(e): return e.room()==0x107 and not e.in_battle() and e.pos()[0]<2000 and e.pos()[1]<2000
def walk(e,goal,tol=(3,3),lim=4000):
    s0=e.save(); h=lambda p:max(abs(p[0]-goal[0]),abs(p[1]-goal[1])*1)+abs(p[2])/8
    q=[(h(e.pos()),0,0,s0,[])]; seen=set(); c=0
    while q and c<lim:
        _,_,g,s,path=heapq.heappop(q); 
        for d in DIRS:
            for n in (8,2):
                e.load(s); e.step(d,n); 
                if not ok(e): continue
                p=e.pos(); k=(p[0]//2,p[1]//2,p[2]//8)
                if k in seen: continue
                seen.add(k); c+=1; np=path+[[d,n]]
                if abs(p[0]-goal[0])<=tol[0] and abs(p[1]-goal[1])<=tol[1] and p[2]==0:
                    e.step('',10)
                    if ok(e): e.load(s0); return np+[['',10]]
                heapq.heappush(q,(h(p)*1.5+(g+n)/8,c,g+n,e.save(),np))
    e.load(s0); return None
if __name__=='__main__':
    for tag in ('JP','US'):
        R=Rec(tag); e=R.e; t=time.time(); p=walk(e,(224,778)); print(tag,'path',p,round(time.time()-t))
        if not p: continue
        for b,n in p: R.do(b,n)
        print(e.pos()); s=e.save(); good=[]
        for hold in (1,2,3,4):
            for gap in range(0,12):
                e.load(s); e.step('B',hold); e.step('',gap); e.step('X',2); e.step('',130)
                if e.wram[0xB]==0xC3: good.append((hold,gap,e.flag(0x7076,0)))
        print('hold/gap/star',good); json.dump(p,open('../out/path_%s.json'%tag,'w'))
