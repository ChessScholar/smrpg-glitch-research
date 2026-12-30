# 012 and 016: same shop visit, then corner routine and save. which bytes still differ?
from r1 import *
import heapq,itertools
BU='UDLR'
ev=lambda: e.iram[0x115]
V=lambda: bytes(e.bwram[0x3000:0x3044])
log=[]
def note(tag):
    v=V()
    if log and log[-1][1]!=v: print('   ',tag,' '.join('%X:%02X>%02X'%(0x7000+i,log[-1][1][i],v[i]) for i in range(0x44) if v[i]!=log[-1][1][i]))
    log.append((tag,v))
def srch(goal,stop,cap=1500):
    c=itertools.count(); r=e.room(); H=[(0,next(c),e.save(),[])]; seen=set(); n=0
    while H and n<cap:
        _,_,s,p=heapq.heappop(H)
        for d in('U','D','L','R','UL','UR','DL','DR'):
            e.load(s); e.step(d,16); n+=1
            if e.room()!=r or ev():
                e.step('',150)
                if e.room()==stop: e.step('',60); return True
                continue
            x,y,z=e.pos(); q=(x//10,y//6,z//8)
            if q in seen: continue
            seen.add(q); heapq.heappush(H,(abs(x-goal[0])+2*abs(y-goal[1])+4*len(p),next(c),e.save(),p+[d]))
    print('not reached',stop,e.room()); return False
P=lambda k,w=30:(e.step(k,2),e.step('',w))
def visit(n):
    bootd(D[n]); log.clear(); note('start'); e.step('D',70); e.step('',150); note('left inn room %d'%e.room())
    if not srch((272,560),336): return
    note('in shop')
    for t in range(150):
        x,y,z=e.pos(); e.step(('L' if x>435 else 'R' if x<429 else '')+('U' if y>131 else 'D' if y<125 else ''),2)
        if t%8==0:
            e.step('A',2); e.step('',4)
            if ev() or e.wram[0xB]!=0xC0: break
    for t in range(60):
        if e.wram[0xB]!=0xC0: break
        e.step('A',2); e.step('',20)
    e.step('',90); note('shop menu %02X'%e.wram[0xB]); pickle.dump(e.save(),open('../out/shop_%s.st'%n,'wb'))
    for _ in range(8):
        if e.wram[0xB]==0xC0: break
        P('B',90)
    e.step('',120); note('shop closed'); srch((368,150),108); note('town'); srch((496,672),337); note('inn'); pickle.dump(e.save(),open('../out/back_%s.st'%n,'wb'))
    c=corner(); note('corner %s'%c); ok=lowhop(); q=saveto(3); return q
if __name__=='__main__':
    out={}
    for n in('012','016'): print(n); out[n]=visit(n)
    pickle.dump(out,open('../out/r2.pkl','wb')); a,b=out['012'],out['016']
    print('012 vs 016 after the same shop visit:',' '.join('%X:%02X/%02X'%(c,a[c],b[c]) for c in range(0x3C0,0x455) if a[c]!=b[c]))
