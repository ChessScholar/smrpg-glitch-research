"""Mario's Pad. for base files saved at height hs: first frame a B press is taken, and height for every press frame"""
import sys; HS=[int(x,16) for x in sys.argv[1].split(',')]; sys.argv=['x','1','1','LUL']
from cam3h import *
c=open('../bz/img/ng2.bin','rb').read(); z=lambda:e.u16(e.bwram,0x2004)
for hs in HS:
    F=bytearray(c[0x800:0xFFE]); F[0x3D4]=hs; F=cs(F)
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=F; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('U',190); s=e.save(); land=None; p=z()
    for n in range(191,300):
        e.step('U'); q=z()
        if q==0 and p>0: land=n
        p=q
    out=[]
    for n in range(205,275):
        e.load(s); e.step('U',n-190); e.step('UB',5); ok=False
        for f in range(75):
            e.step('U')
            if e.wram[0xB]==0xC3: ok=True; break
        out.append('%02X'%(z()&0xFF) if ok else '--')
    print('saved height %02X landing frame'%hs,land,'press 205..274:',' '.join(out),flush=True)
