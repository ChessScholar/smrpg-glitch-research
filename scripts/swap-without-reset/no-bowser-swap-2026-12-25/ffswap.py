"""swap from the blank-slot file, buttons only: pick member (0 Mario row, 1 Mallow row), Right, Down x n, A, B, B. usage: ffswap.py TAG SAVE"""
from lab import *
import sys
tag,sv=sys.argv[1],int(sys.argv[2]); e=emu(tag); e.load(pickle.load(open(os.path.join(OUT,'ff_%s_%03d.st'%(tag,sv)),'rb'))); e.step('',60); s0=e.save()
for pick in (0,1):
    for n in (171,172,173,174):
        e.load(s0); b0=bytes(e.wram[0x1F800:0x1F8B5]); e.step('X',2); e.step('',110)
        for _ in range(12):
            if e.wram[0x91C+e.wram[0x928]]==7: break
            e.step('D',2); e.step('',14)
        e.step('A',2); e.step('',110)
        for _ in range(pick): e.step('D',2); e.step('',10)
        c=(e.wram[0x929],e.wram[0x92A]); e.step('A',2); e.step('',20); e.step('R',2); e.step('',12); r0=(e.wram[0x929],e.wram[0x92A])
        for _ in range(n): e.step('D',2); e.step('',8)
        r1=(e.wram[0x929],e.wram[0x92A]); e.step('A',2); e.step('',60); p=bytes(e.iram[0x32:0x38]).hex()
        for _ in range(3): e.step('B',2); e.step('',90)
        e.step('',120); b1=bytes(e.wram[0x1F800:0x1F8B5]); d=[(i,y) for i,(x,y) in enumerate(zip(b0,b1)) if x!=y]
        print(tag,'pick',pick,'at',c,'Right',r0,'Down x%d'%n,r1,'party',p,'free',controllable(e),'0B=%02X'%e.wram[0xB],'changed',len(d),' '.join('%X:%02X'%q for q in d[:22]),flush=True)
        if d and n==172 and pick==1: pickle.dump(e.save(),open(os.path.join(OUT,'ffswapped_%s.st'%tag),'wb'))
