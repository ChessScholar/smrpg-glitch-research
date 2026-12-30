# after hit 2 (real Reset): scene, inn, save, Reset, load (6th = Mario), Swap 5<->6 and 2<->5, walk to Booster Pass, touch an enemy, win, back to the inn, save, Reset, load. arg: n
from fightlib import *
import time; T=time.time(); n=int(sys.argv[1]); I='../bz%d/img/run_'%n
r=Legs(open(I+'h2.bin','rb').read()[:0x2000],n+190); e=r.e; r.load(0); r.tower(); r.home(); r.inn(); r.corner(); r.hop(); r.save(0); r.reset(); r.load(0); print('A after load',r.party())
d=End(r); d.swapscreen(); d.swap(5,6); d.swap(2,5); d.close(); print('B after Swap',r.party())
r.outside(); r.tomap([(12,92)]); r.mapto(25,['L']); S=e.save()
obj=lambda k:[e.u16(e.bwram,0x2000+0x60*k+i)>>4 for i in (0,2,4)]
def chase(k,secs=12,step=10):
    T=time.time(); c=itertools.count(); H=[(0,next(c),e.save())]; seen=set(); rm=e.room()
    while H and time.time()-T<secs:
        q=heapq.heappop(H)[2]
        for dd in ('U','D','L','R','UL','UR','DL','DR'):
            e.load(q); e.step(dd,step)
            if ev(e) or e.wram[0xB]!=0xC0:
                e.step('',240)
                if e.in_battle(): return True
                continue
            if e.room()!=rm: continue
            x,y,z=e.pos(); o=obj(k); key=(x//8,y//6)
            if key in seen: continue
            seen.add(key); heapq.heappush(H,(abs(x-o[0])+2*abs(y-o[1]),next(c),e.save()))
    return False
for k in (12,10,13):
    e.load(S)
    if chase(k): break
e.step('',300); shot(e,'../out/run%d_fight.png'%n); x0=e.u16(e.wram,0x1F80A); ids=[e.wram[a+1] for a in (0xFB80,0xFB00,0xFA80)]
for k in range(20000):
    e.step('A' if k%24<3 else '')
    if e.wram[0xB]==0xC0 and k>300: break
settle2(e); print('C fight: front three',ids,'enemies left',[e.u16(e.wram,0xFC11+0x80*q) for q in range(3) if e.wram[0xFC00+0x80*q]==0],'frames',k,'Mario EXP',x0,'->',e.u16(e.wram,0x1F80A),'party',r.party(),'room',e.room())
q=r.goto([(3,42)]); ok=r.waitmap(300)
if not ok:
    for dd in ('L','DL','D','UL'):
        b=e.save(); e.step(dd,120)
        if r.waitmap(300): ok=True; break
        e.load(b)
r.mapto(24,['R','L']); r.inn(); r.corner(); r.hop(); r.save(0); r.reset(); r.load(0); print('D saved and loaded',r.party(),info(e)[1],'EXP',e.u16(e.wram,0x1F80A),'%.0fs'%(time.time()-T)); r.P('X',110,2); shot(e,'../out/run%d_menu.png'%n); open(I+'end.bin','wb').write(r.card)
