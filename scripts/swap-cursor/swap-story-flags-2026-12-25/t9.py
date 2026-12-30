# presses only, fixed list, no reading of memory to steer the menu; rhythm from the command line. Ends with the two flags checked after Rose Town and the Keep
from nav import *
t,gap,hold=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=time.time(); e=emu(t); e.load(pickle.load(open(os.path.join(OUT,'card_%s.st'%t),'rb')))
def p(k,n=1,w=None):
    for _ in range(n): e.step(k,hold); e.step('',gap if w is None else w)
openswap(e)
p('R'); p('D',224); r1=e.wram[0x92A]; p('L',1,12); p('A',1,14); p('R',1,12); p('U',55); r2=e.wram[0x92A]; p('A',1,45)
p('D',58); r3=e.wram[0x92A]; p('L',1,12); p('A',1,14); p('R',1,12); p('U',52); r4=e.wram[0x92A]; p('A',1,45)
print(t,gap,hold,'rows',r1,r2,r3,r4,'expected 224 169 227 175'); closem(e); print('  party',party(e),'T',[hex(tb(e,r)) for r in (0x57,0x5B,0x1DC,0x1DD,0x1DE,0x1DF,0x1C5)],round(time.time()-T),flush=True)
def path(s):
    for d in s: e.step(d,4); e.step('',200+gap if d=='A' else 110+gap)
    return loc(e)
f=fl(e); leaveinn(e); print('  stop',path('RAR'),'want 18'); enter(e); print('  7070 after Rose Town %02X'%e.bwram[0x3070],round(time.time()-T),flush=True)
def out_():
    sv=e.save()
    for d in ('DL','D','DR','L','R'):
        e.load(sv); e.step(d,60); e.step('',200)
        if e.wram[0xB]==0xC3: return d
out_(); e.step('',60); print('  stop',path('RURRRAULUAU'),'want 4'); enter(e,40)
for i in range(60):
    if e.wram[0xB]==0xC0 and controllable(e): break
    e.step('A',2); e.step('',gap+6)
print('  Keep room %03X'%e.room(),flush=True); out_(); e.step('',60); print('  stop',path('U'),'want 5'); enter(e,45); shot(e,os.path.join(OUT,'t9_%s_%d.png'%(t,gap))); print('  FINAL room %03X'%e.room(),'party',party(e),'7070=%02X'%e.bwram[0x3070],round(time.time()-T))
