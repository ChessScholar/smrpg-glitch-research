from h import *
import glob
SV=os.path.join(H,'..','..','saves')
def srm(n):
    f=[x for x in os.listdir(SV) if x.startswith('%03d'%n)][0]
    return bytearray(open(os.path.join(SV,f),'rb').read()[:0x800])
def card(e,slots,last=0):
    d=bytearray(b'\xff'*0x2000)
    for i,s in enumerate(slots):
        if s is not None: d[i*0x800:i*0x800+0x7FE]=s[:0x7FE]
    d[0x7FE]=last; d[0x7FF]=0
    for i in range(0x2000): e.bwram[i]=d[i]
    e.lib.retro_reset(); e.frame=0
def tofs(e):
    e.step('',200)
    for i in range(60):
        e.step('S',2); e.step('',38)
        if e.wram[0x92A]==1 and e.wram[0x964]==0 and e.wram[0xB]==0xC3: break
    e.step('',30); return e.frame
