# buttons only: after the skip, go back to the Moleville inn, save, power cycle, load, walk to Smithy Factory on the map again
from nav import *
t=sys.argv[1]; T=time.time(); e=emu(t); e.load(pickle.load(open(os.path.join(OUT,'t4_%s_map.st'%t),'rb'))); e.step('',60)
print(t,'loc',loc(e),'to Moleville',mapto(e,24),round(time.time()-T),flush=True); enter(e,40); print('  room %03X'%e.room(),e.pos(),flush=True)
goto(e,496,676,3,500)
for d in ('','UR','U','R'):
    if e.room()==0x151: break
    e.step(d,24) if d else None; e.step('',30)
e.step('',150); print('  inn? room %03X'%e.room(),e.pos(),flush=True); goto(e,48,117,2,400); e.step('',5)
for i in range(40): e.step('U'+('B' if i<16 else ''))
e.step('',150); print('  save menu %02X'%e.wram[0xB],flush=True); f=fl(e); i0=inv(e); m0=bytes(e.bwram[:0x2000])
for k in range(6):
    e.step('A',2); e.step('',70)
    if bytes(e.bwram[:0x2000])!=m0: break
e.step('',200); srm=bytes(e.bwram); open(os.path.join(OUT,'t8_%s.srm'%t),'wb').write(srm)
q=boot_checkpoint(e,srm); e.step('',60)
print('  RELOADED',q,'party',party(e),'inv',diff(i0,inv(e)) or 'same','flags 7040-70EF differ:',fd(f[:0xB0],fl(e)[:0xB0]),'T[057]=%04X T[1DE]=%04X'%(tb(e,0x57),tb(e,0x1DE)),round(time.time()-T),flush=True)
print('  map',leaveinn(e),'to stop 5',mapto(e,5,30),round(time.time()-T),flush=True); enter(e,30); print('  room %03X'%e.room(),'party',party(e),round(time.time()-T)); shot(e,os.path.join(OUT,'t8_%s.png'%t)); pickle.dump(e.save(),open(os.path.join(OUT,'t8_%s.st'%t),'wb'))
