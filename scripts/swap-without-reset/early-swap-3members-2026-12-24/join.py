# FORCED party + room: does event 1331 work with 2 or 3 members, and does the swap screen then break with buttons only? args: tag
import sys,os
from lab import *
import smrpg_static as S
from into232 import src
t=sys.argv[1]; R=S.Rom(ROMS[t]); e=emu(t)
def party(): return bytes(e.iram[0x32:0x38]).hex()
for P in ([0,4,3],[0,4],[0,3],[0]):
    e.load(state(t,15)); 
    for i in range(5): e.iram[0x33+i]=P[i] if i<len(P) else 0
    e.iram[0x32]=len(P); a=party()
    p=src(R,202)[0][1]; e.iram[0x172]=p&255; e.iram[0x173]=p>>8; e.iram[0x115]=1; e.step('',300)
    if e.room()!=202: print('room',e.room()); continue
    e.bwram[0x3043]|=1; e.setpos(5*32+16,113*8,0); started=0
    for k in range(9000):
        e.step('A' if k%16<2 and k>30 else '',1); started|=e.iram[0x16C]&1
        if e.flag(0x7062,2) and e.wram[0xB]==0xC3: break
    k1=k
    for k in range(6000):                                   # tutorial prompt: B until control returns
        if e.iram[0x16C]&15==0 and e.wram[0xB]!=0xC3 and e.iram[0x180]==1 and controllable(e): break
        e.step('B' if k%20<2 else '',1)
    b=party(); f=e.flag(0x7062,2)
    e.step('X',2); e.step('',110)
    for _ in range(12):
        if e.wram[0x91C+e.wram[0x928]]==7: break
        e.step('D',2); e.step('',14)
    e.step('A',2); e.step('',110); e.step('R',2); e.step('',10); r0=e.wram[0x92A]; rows=[]
    for _ in range(10): e.step('D',2); e.step('',8); rows.append(e.wram[0x92A])
    print(t,'party before',a,'event ran',started,'frames',k1,k,'after',b,'7062.2',f,'| swap screen size',e.wram[0x925],'row',r0,'then Down x10',rows,flush=True)
    shot(e,os.path.join(OUT,'join_%s_%s.png'%(t,''.join(map(str,P)))))
