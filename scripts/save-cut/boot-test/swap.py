# From the booted mixed files: buttons only. Opens the swap screen, tests the endless cursor, does one out-of-range swap.
import sys,os
from lab import *
for t in sys.argv[1].split(','):
    e=emu(t)
    for k in 'AB':
        st=state(t,os.path.join(OUT,'%s_%s.st'%(t,k))); e.load(st)
        e.step('X',2); e.step('',110); lst=bytes(e.wram[0x91C:0x925]).hex()
        for _ in range(12):
            if e.wram[0x91C+e.wram[0x928]]==7: break
            e.step('D',2); e.step('',14)
        e.step('A',2); e.step('',110); shot(e,os.path.join(OUT,'swap_%s_%s.png'%(t,k)))
        sz=e.iram[0x32]; before=bytes(e.iram[0:0x800])
        # pick up a party slot on the left, then go right and down
        for _ in range(sz-2): e.step('D',2); e.step('',10)
        e.step('A',2); e.step('',12); e.step('R',2); e.step('',10); r0=e.wram[0x92A]; rows=[]
        for _ in range(30): e.step('D',2); e.step('',8); rows.append(e.wram[0x92A])
        print(t,k,'list',lst,'party size',sz,'menu %02X'%e.wram[0xB],'0925=%d'%e.wram[0x925],'picked',e.wram[0x931],'col',e.wram[0x929],'row',r0,'->',rows[-1],'(30 presses, normal last row 1)')
        e.step('A',2); e.step('',40); a=bytes(e.iram[0:0x800])
        print('   after the swap: party',a[0x33:0x38].hex(),'size',a[0x32],'changed',['%04X:%02X>%02X'%(0x3000+i,before[i],a[i]) for i in range(0x30,0x140) if before[i]!=a[i]][:10])
        shot(e,os.path.join(OUT,'swapped_%s_%s.png'%(t,k)))
        for _ in range(4): e.step('B',2); e.step('',60)
        p0=e.pos(); e.step('L',30); e.step('R',10); print('   back in field: menu %02X room %d pos %s -> %s'%(e.wram[0xB],e.room(),p0,e.pos()))
