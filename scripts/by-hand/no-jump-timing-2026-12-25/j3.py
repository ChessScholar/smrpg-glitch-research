"""Mario's Pad: load, Up held, mash X until the menu is open, then mash B: height as a function of the frame the X menu opened"""
import sys; PART=int(sys.argv[1]); sys.argv=['x','1','1','LUL']
from cam3h import *
c=open('../bz/img/ng2.bin','rb').read(); z=lambda:e.u16(e.bwram,0x2004); F=c[0x800:0xFFE]
m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=F; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('U',190); s=e.save(); print('mode at 190 %02X'%e.wram[0xB])
for n in range(224+PART*4,224+PART*4+4):
    e.load(s); e.step('U',n-190); e.step('UX',3); op=None; tr=[]; last=None
    for f in range(40):
        e.step('U')
        if e.wram[0xB]!=last: last=e.wram[0xB]; tr.append('%d:%02X'%(n+3+f,last))
    e.step('U',50); t=e.save(); r=[]
    for per in(6,7,8,10):
        for off in(0,3):
            e.load(t); e.step('U',off); h=None
            shut=False
            for f in range(260):
                e.step('UB' if f%per<3 else 'U')
                if e.wram[0xB]==0xC0: shut=True
                if shut and e.wram[0xB]==0xC3: h=z()&0xFF; break
            r.append('%02X'%h if h is not None else '--')
    print(n,' '.join(tr),'|',' '.join(r),flush=True)
