# FORCED: party list 00 67 00, then the inn. Watch the interrupt jump at 7E:000C, the CPU and the room
from fm import *
t=sys.argv[1]; e=emu(t); a,b,k=open(os.path.join(OUT,'inn_JP.txt')).read().split()
def cpu():
    raw=e.save()[0]; i=raw.find(b'REG:')+11; r=raw[i:i+16].hex(); return 'PB:%s PC:%s S:%s'%(r[0:2],r[28:32],r[16:20])
for l in ((0,4,0),(0,103,0)):
    e.load(state(t,15)); setparty(e,l); e.wram[S+1]=1; v0=inv(e); j0=bytes(e.wram[8:0x14]).hex(); print(t,l,'7E:0008-0013 before',j0,flush=True)
    e.step('R',int(b)); e.step(k,5); e.step('',4); c=coins(e); last=j0; asleep=0
    for i in range(1100):
        e.step('A' if (i%39)<1 and not asleep else '',2); j=bytes(e.wram[8:0x14]).hex()
        if coins(e)<c and not asleep: asleep=i; print('   paid at',i*2,flush=True)
        if j!=last: print('   frame',i*2,'jump area',j,cpu(),'mode %02X'%e.wram[0xB],flush=True); last=j
        if asleep and i>asleep+420: break
    f0=bytes(e.wram); e.step('',60); f1=bytes(e.wram); p=e.pos(); e.step('L',30); print('   end: room %03X'%e.room(),'control',controllable(e),'mode %02X'%e.wram[0xB],cpu(),'WRAM bytes moving in 1 s',sum(x!=y for x,y in zip(f0,f1)),'walks',p,'->',e.pos(),'| changed',diff(v0,inv(e)),flush=True); shot(e,os.path.join(OUT,'n103_%s_%d.png'%(t,l[1])))
