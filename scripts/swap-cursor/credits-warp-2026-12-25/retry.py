# retry chance of the last step: word prepared by the robust route, saved at Moleville, power cycle with junk battery RAM, then the last swap at 64 wait phases. arg: part of 4
from hop import *
k=int(sys.argv[1]); e=emu('JP'); T=time.time(); f=os.path.join(OUT,'retry_04A.st')
W=lambda:'%02X%02X'%(e.bwram[0x308A],e.bwram[0x3089])
if not os.path.exists(f):
    LOG,MARK=pickle.load(open(os.path.join(OUT,'full2_a.pkl'),'rb')); e.load(pickle.load(open(os.path.join(OUT,'card_JP.st'),'rb'))); n=0
    for b,c in LOG:
        e.step(b,c); n+=1
        if n>MARK['t2'] and W()=='FFF9' and e.wram[0xB]==0xC3: break
    print('prepared, map stop',loc(e),W(),'after',n,'steps',round(time.time()-T),flush=True); e.step('',120); print('to Moleville',mapto(e,24,10)); enter(e,40); goto(e,496,676,3,500)
    for d in ('','UR','U','R'):
        if e.room()==0x151: break
        e.step(d,24) if d else None; e.step('',30)
    e.step('',150); goto(e,48,117,2,400); e.step('',5)
    for i in range(40): e.step('U'+('B' if i<16 else ''))
    e.step('',150); m0=bytes(e.bwram[:0x2000]); 
    for j in range(6):
        e.step('A',2); e.step('',70)
        if bytes(e.bwram[:0x2000])!=m0: break
    e.step('',200); b=bytearray(bytes(e.bwram)); b[0x2000:]=b'\x55'*(len(b)-0x2000); print('saved',bytes(e.bwram[:0x2000])!=m0,'reload with 55 in all other battery RAM',boot_checkpoint(e,bytes(b))); e.step('',60); print('word after reload',W(),'room %03X'%e.room(),party(e),round(time.time()-T),flush=True)
    leaveinn(e); mapto(e,16,15); enter(e,40)
    for i in range(6):
        goto(e,880,584,6,500); e.step('',60)
        if e.room()==0x4A: break
    settle(e); e.step('',60); print('room %03X'%e.room(),W(),round(time.time()-T)); pickle.dump(e.save(),open(f,'wb')); sys.exit()
e.load(pickle.load(open(f,'rb'))); s0=e.save()
for i in range(k,64,4):
    if time.time()-T>52: print('time',i); break
    e.load(s0); e.step('',i+1); openswap(e); v=e.iram[0xCE]; direct(e,155,226); closem(e); e.step('',120); print('%d:%02X>%03X'%(i,v,e.room()),end=' ',flush=True)
print()
