# FORCED: 40:07FE=FF (as after New Game with no save made), lose, land on the title. What is 7E:092A?
import junk; from tr import *
import time
tag=sys.argv[1]; n=int(sys.argv[2]); pk=int(sys.argv[3],16) if len(sys.argv)>3 else None
e=emu(tag); e.load(state(tag,n)); random.seed(n); t=time.time()
sv=bytes(e.bwram[:0x2000]); f0=e.frame
for k in range(5): e.wram[S+k*20+1]=1; e.wram[S+k*20+2]=0
e.bwram[0x7fe]=0xFF
while not e.in_battle() and e.frame-f0<15000: e.step(random.choice(['R','L','U','D','RD','RU','LD','LU']),random.choice((6,16,30)))
f=e.frame; out=0; p=None
while e.frame-f<9000 and time.time()-t<45:
    for k in range(5):
        if not out: e.wram[S+k*20+7]=0; e.wram[S+k*20+9]=0
    if out==0 and not e.in_battle(): out=e.frame; print('fight over'); 
    if pk is not None and not out: e.wram[0x92A]=pk
    e.step('B' if not out else ('A' if e.frame-out<700 else ''),2)
    for _ in range(12):
        e.step('',1); q=(e.wram[0x92A],e.wram[0x931],e.iram[0x58] if 0 else 0,e.bwram[0x7fe])
        if out and q!=p: print(e.frame-out,'092A %02X 0931 %02X %s last slot %02X'%q); p=q
    if out and e.frame-out>1500: break
shot(e,'../out/ff_%s%d.png'%(tag,n)); pickle.dump(e.save(),open('../out/ff_%s%d.st'%(tag,n),'wb')); print('room',e.room(),'t%.0f'%(time.time()-t))
