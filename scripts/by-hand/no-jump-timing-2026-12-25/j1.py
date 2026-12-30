"""Mario's Pad: hit the block at phase p, then leave the save menu by tapping B (Up held) and let the taps hit the block again. next height?"""
import sys; PART=int(sys.argv[1]); sys.argv=['x','1','1','LUL']
from cam3h import *
c=open('../bz/img/ng2.bin','rb').read(); F=c[0x800:0xFFE]
m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=F; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('U',228); s=e.save(); z=lambda:e.u16(e.bwram,0x2004)
def again(per,on=3,lim=700):
    """tap B with period per until the menu has closed and opened again"""
    closed=None
    for f in range(lim):
        e.step('UB' if f%per<on else 'U')
        if e.wram[0xB]==0xC0 and closed is None: closed=f
        if closed is not None and e.wram[0xB]==0xC3: return closed,f-closed,z()&0xFF
    return closed,None,None
for n in range(232+PART*16,232+PART*16+16,1):
    e.load(s); e.step('U',n-228); e.step('UB',5)
    for f in range(80):
        e.step('U')
        if e.wram[0xB]==0xC3: break
    h=z()&0xFF; r=[]; t=e.save()
    for per in(6,8,11):
        e.load(t); e.step('U',60); q=[]
        for k in range(4):
            a=again(per); q.append(('%02X'%a[2] if a[2] is not None else '--')+'(%s,%s)'%(a[0],a[1]));
            if a[2] is None: break
        r.append(' '.join(q))
    print(n,'%02X'%h,'|',' | '.join(r),flush=True)
