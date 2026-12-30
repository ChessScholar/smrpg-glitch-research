# BUTTONS ONLY: after the win, leave Booster Pass, back to the Moleville inn block, save, power cycle, load, compare
from walk import *
t,seed=sys.argv[1],sys.argv[2]; T=time.time(); e=emu(t); e.load(pickle.load(open(os.path.join(OUT,'won_%s_%s.st'%(t,seed)),'rb'))); a=inv(e); R=S0=None
import smrpg_static as SS
ex=[(x['x']*32+(16 if x['xh'] else 0),x['y']*8,x['dest'],x['type']) for x in SS.Rom(ROMS['US']).exits(0x64)]; print(t,'room %03X'%e.room(),e.pos(),'exits',ex,flush=True)
cand=[x for x in ex if x[3]==1] or ex; tx,ty=min(cand,key=lambda x:abs(x[0]-112)+abs(x[1]-325))[:2]
sv=e.save(); ok=0
for tol in (4,2):
    e.load(sv); goto(e,tx,ty,tol,900); 
    for d in ('','DL','L','D','UL'):
        if d: e.step(d,30)
        e.step('',60)
        if e.wram[0xB]==0xC3: ok=1; break
    if ok: break
print('  map',ok,'mode %02X'%e.wram[0xB],e.pos(),'room %03X'%e.room(),flush=True)
if ok:
    e.step('',200); e.step('R',4); e.step('',100); e.step('A',3)
    for i in range(40):
        e.step('',15)
        if e.wram[0xB]==0xC0 and controllable(e): break
    print('  town? room %03X'%e.room(),e.pos(),flush=True); goto(e,496,676,3,500); 
    for d in ('','UR','U','R'):
        if e.room()==0x151: break
        e.step(d,24) if d else None; e.step('',30)
    e.step('',150); print('  inn? room %03X'%e.room(),e.pos(),flush=True); goto(e,48,117,2,400); e.step('',5)
    for i in range(40): e.step('U'+('B' if i<16 else ''))
    e.step('',150); print('  save menu %02X'%e.wram[0xB],e.pos(),'fight change since win',diff(a,inv(e)),flush=True)
    if e.wram[0xB]==0xC3:
        m0=bytes(e.bwram[:0x2000])
        for k in range(6):
            e.step('A',2); e.step('',70)
            if bytes(e.bwram[:0x2000])!=m0: break
        e.step('',200); q=boot_checkpoint(e,bytes(e.bwram)); e.step('',60); b=inv(e); print(t,'RELOADED',q,'party',party(e),'level %d EXP %d HP %d/%d atk %d'%(b[0],b[10]|b[11]<<8,b[1]|b[2]<<8,b[3]|b[4]<<8,b[6]),'| differs from after the win:',diff(a,b),round(time.time()-T),'s')
shot(e,os.path.join(OUT,'back_%s.png'%t))
