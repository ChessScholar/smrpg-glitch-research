# buttons only from the card: swaps 225<>172 and 228<>178 in one menu visit, Rose Town, Vista Hill, Bowser's Keep, straight back out, then try the next map stop (Smithy Factory)
from nav import *
t=sys.argv[1]; T=time.time(); e=emu(t); e.load(pickle.load(open(os.path.join(OUT,'card_%s.st'%t),'rb'))); f0=fl(e); i0=inv(e)
openswap(e); print(t,'presses',direct(e,225,172),direct(e,228,178)); closem(e)
print('closed party',party(e),'T',{'%03X'%r:hex(tb(e,r)) for r in (0x57,0x5B,0x1DC,0x1DD,0x1DE,0x1DF,0x1C5)},'inv',diff(i0,inv(e)),round(time.time()-T),flush=True)
def out_():
    sv=e.save()
    for d in ('DL','D','DR','L','R'):
        e.load(sv); e.step(d,60); e.step('',200)
        if e.wram[0xB]==0xC3: return d
f=fl(e); leaveinn(e); print('path',mapto(e,18),'enter',enter(e),'%03X'%e.room(),fd(f,fl(e)),flush=True); print('out',out_(),'path',mapto(e,4),round(time.time()-T),flush=True)
f=fl(e); enter(e,40)
for i in range(60):
    if e.wram[0xB]==0xC0 and controllable(e): break
    e.step('A',2); e.step('',14)
print('Keep room %03X'%e.room(),e.pos(),'control',controllable(e),fd(f,fl(e)),round(time.time()-T),flush=True); f=fl(e); shot(e,os.path.join(OUT,'t4_%s_keep.png'%t)); pickle.dump(e.save(),open(os.path.join(OUT,'t4_%s_keep.st'%t),'wb'))
print('out',out_(),'loc',loc(e),'flags',fd(f,fl(e)),round(time.time()-T),flush=True); shot(e,os.path.join(OUT,'t4_%s_map.png'%t)); pickle.dump(e.save(),open(os.path.join(OUT,'t4_%s_map.st'%t),'wb'))
p=mapto(e,5,12); print('to stop 5',p,round(time.time()-T),flush=True)
if p is not None:
    shot(e,os.path.join(OUT,'t4_%s_five.png'%t)); print('entered',enter(e,100),'room %03X'%e.room(),e.pos(),'party',party(e),round(time.time()-T)); shot(e,os.path.join(OUT,'t4_%s_in.png'%t)); pickle.dump(e.save(),open(os.path.join(OUT,'t4_%s_in.st'%t),'wb'))
