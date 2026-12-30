# FORCED unlock ($7062.2), then buttons only: swap party slot 3 (left column, row 1) with an out-of-range byte holding 1 (Peach) or 2 (Bowser)
import sys, os
from lab import *
t=sys.argv[1]; want=int(sys.argv[2]); e=emu(t); e.load(state(t,11))
e.bwram[0x3062]|=4; e.step('X',2); e.step('',110)
while e.wram[0x91C+e.wram[0x928]]!=7: e.step('D',2); e.step('',14)
e.step('A',2); e.step('',110)
c=[i for i in range(4,0x103) if e.iram[0x33+i]==want]
print(t,'want',want,'candidate offsets from $3033:',[hex(i) for i in c][:20])
if c:
    k=c[0]; before=bytes(e.iram[0:0x800]); 
    e.step('D',2); e.step('',10); e.step('A',2); e.step('',12); e.step('R',2); e.step('',10)
    n=0
    while e.wram[0x92A]!=k-3 and n<300: e.step('D',2); e.step('',8); n+=1
    print(t,'col,row',e.wram[0x929],e.wram[0x92A],'picked',e.wram[0x931],'target $%04X'%(0x3033+k))
    e.step('A',2); e.step('',40); a=bytes(e.iram[0:0x800])
    print(t,'party now',a[0x33:0x38].hex(),'size',a[0x32],'| changed bytes 3033-3135:',['%04X:%02X>%02X'%(0x3000+i,before[i],a[i]) for i in range(0x33,0x136) if before[i]!=a[i]][:14])
    shot(e,os.path.join(OUT,'swap2_%s_%d.png'%(t,want)))
    for _ in range(4): e.step('B',2); e.step('',60)
    p0=e.pos(); e.step('L',30); e.step('R',10); print(t,'back in field: menu %02X room %03X pos %s -> %s party %s'%(e.wram[0xB],e.room(),p0,e.pos(),bytes(e.iram[0x32:0x38]).hex()))
