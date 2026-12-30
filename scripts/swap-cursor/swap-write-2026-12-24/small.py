# size 1-2 parties: swap a REAL member (size 2: spot 1 = left row 0; size 1: spot 0 = right row 253) with spot 174/176
import sys, os, pickle
from lab import *
t=sys.argv[1]; e=emu(t); B=0xFA80; W=lambda a,k: bytes(e.wram[a:a+k])
def cur(row):
    k=0
    while e.wram[0x92A]!=row and k<300: e.step('D',2); e.step('',6); k+=1
    return k
def openswap(n):
    e.load(state(t,n)); e.bwram[0x3062]|=4; e.step('X',2); e.step('',110)
    for _ in range(12):
        if e.wram[0x91C+e.wram[0x928]]==7: break
        e.step('D',2); e.step('',14)
    e.step('A',2); e.step('',110)
def close():
    for _ in range(3):
        e.step('B',2); e.step('',60)
        if e.wram[0xB]!=0xC3: break
    e.step('',60)
for n,spot in ((2,174),(2,176),(0,174)):
    openswap(n); sz=e.iram[0x32]; before=W(S,0xB5); a=B+0x80*spot; bid=e.wram[a+1]; data=W(a+0x10,20)
    if sz>=2:
        e.step('A',2); e.step('',12); p1=2*e.wram[0x929]+e.wram[0x92A]+1; e.step('R',2); e.step('',10); cur(spot-3); e.step('A',2); e.step('',40)
    else:
        e.step('R',2); e.step('',10); cur(spot-3); e.step('A',2); e.step('',12); k=cur(253); p1=(2*e.wram[0x929]+e.wram[0x92A]+1)&255; e.step('A',2); e.step('',40)
    close(); after=W(S,0xB5)
    print(t,'save',n,'size',sz,'member spot',p1,'<>',spot,'id',bid,'| party now',bytes(e.iram[0x32:0x38]).hex(),'| MODEL','OK' if after[20*bid:20*bid+20]==data else 'WRONG','| other bytes changed',sum(before[i]!=after[i] for i in range(0xB5) if not 20*bid<=i<20*bid+20),flush=True)
    p=e.pos(); e.step('L',30); e.step('R',10); print('   menu %02X walks'%e.wram[0xB],p,'->',e.pos(),flush=True); pickle.dump(e.save(),open(os.path.join(OUT,'small_%s_%03d_%d.st'%(t,n,spot)),'wb'))
