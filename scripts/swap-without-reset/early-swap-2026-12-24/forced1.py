# FORCED: set $7062.2 by edit in early states (party 1-3), open the swap screen with buttons, hold Down in the right column
import sys, os
from lab import *
t=sys.argv[1]; e=emu(t); seen={}
for n in range(0,40):
    try: e.load(state(t,n))
    except Exception: continue
    sz=e.iram[0x32]
    if sz>3 or sz in seen or e.wram[0xB]==0xC3: continue
    e.bwram[0x3062]|=4
    e.step('X',2); e.step('',110)
    if e.wram[0xB]!=0xC3: continue
    for _ in range(12):
        if e.wram[0x91C+e.wram[0x928]]==7: break
        e.step('D',2); e.step('',14)
    lst=bytes(e.wram[0x91C:0x925]).hex(); cur=e.wram[0x928]
    e.step('A',2); e.step('',110); seen[sz]=n
    c0=(e.wram[0x925],e.wram[0x929],e.wram[0x92A])
    e.step('R',2); e.step('',10); r0=e.wram[0x92A]
    for _ in range(12): e.step('D',2); e.step('',8)
    print(t,'save',n,'size',sz,'party',bytes(e.iram[0x33:0x38]).hex(),'list',lst,'cursor',cur,'| 0925,col,row',c0,'-> after Right+12 Down col',e.wram[0x929],'row',e.wram[0x92A],'menu %02X'%e.wram[0xB])
    shot(e,os.path.join(OUT,'forced_%s_size%d.png'%(t,sz)))
