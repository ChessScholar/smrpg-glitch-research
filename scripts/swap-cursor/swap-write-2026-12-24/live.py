# LIVE TEST. FORCED: $7062.2 poked, then buttons only.
# usage: live.py ROM save spot     spot 0 = control (normal swap of the two left-column members)
# Predicts the write-back from the live dump, does the swap, closes the menu, compares. WRONG prediction = model is wrong, stop.
import sys, os, pickle
from lab import *
t,n,spot=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); e=emu(t); e.load(state(t,n))
B=0xFA80; W=lambda a,k: bytes(e.wram[a:a+k])
e.bwram[0x3062]|=4; e.step('X',2); e.step('',110)
for _ in range(12):
    if e.wram[0x91C+e.wram[0x928]]==7: break
    e.step('D',2); e.step('',14)
e.step('A',2); e.step('',110)
sz=e.iram[0x32]; print(t,'save',n,'size',sz,'party',bytes(e.iram[0x33:0x38]).hex(),'0925=',e.wram[0x925])
print('live ids spots 0-10',[e.wram[B+1+0x80*s] for s in range(11)],'| useful',['%d:%d'%(s,e.wram[B+1+0x80*s]) for s in range(3,256) if e.wram[B+1+0x80*s] in(5,6,7,8,102,103)])
pickle.dump((W(0,0x20000),bytes(e.iram[0:0x800])),open(os.path.join(OUT,'dump_%s_%03d.pkl'%(t,n)),'wb'))
if spot and spot!=999:
    a=B+0x80*spot; bid=e.wram[a+1]; data=W(a+0x10,20); dst=S+20*bid; before=W(S,0xB5)
    e.step('D',2); e.step('',10); e.step('A',2); e.step('',12); src=2*e.wram[0x929]+e.wram[0x92A]+1
    e.step('R',2); e.step('',10); k=0
    while e.wram[0x92A]!=spot-3 and k<300: e.step('D',2); e.step('',8); k+=1
    print('picked spot',src,'cursor col,row',e.wram[0x929],e.wram[0x92A],'id',bid,'predict 7F:%04X <-'%(0xF800+20*bid),data.hex(),'party byte in = %02X, n = %02X'%(e.iram[0x33+spot],e.wram[0x2A00+spot]))
    e.step('A',2); e.step('',40); shot(e,os.path.join(OUT,'live_%s_%03d_%d.png'%(t,n,spot)))
elif spot==0:
    before=W(S,0xB5); e.step('A',2); e.step('',12); e.step('D',2); e.step('',10); e.step('A',2); e.step('',40)
if spot!=999:
    for _ in range(3):
        e.step('B',2); e.step('',60)
        if e.wram[0xB]!=0xC3: break
    e.step('',60); after=W(S,0xB5)
    print('closed: menu byte %02X'%e.wram[0xB],'party now',bytes(e.iram[0x32:0x38]).hex(),'7E0008',W(8,8).hex())
    print('changed in 7F:F800-F8B4:',' '.join('%02X:%02X>%02X'%(i,before[i],after[i]) for i in range(0xB5) if before[i]!=after[i]) or 'nothing')
    if spot: print('MODEL','OK' if bid<9 and after[20*bid:20*bid+20]==data else ('CHECK low memory' if bid>8 else 'WRONG'))
    p=e.pos(); e.step('L',30); e.step('R',10); print('walks:',p,'->',e.pos()); shot(e,os.path.join(OUT,'field_%s_%03d_%d.png'%(t,n,spot)))
    pickle.dump(e.save(),open(os.path.join(OUT,'after_%s_%03d_%d.st'%(t,n,spot)),'wb'))
