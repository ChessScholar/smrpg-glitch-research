import sys,json
from f2x import *
from dump import P
SR=[7,0x10,0x21,0x31,0x3E,0x43,0x4A,0x4C,0x5F,0x60,0x70,0x84,0x89,0x8D,0x99,0xA4,0xB0,0xB8,0xC7,0xC9,0xD1,0xDC,0xE3,0xED,0xFB,0x107,0x120,0x12D,0x131,0x13D,0x144,0x148,0x151,0x157,0x16E,0x183,0x19B,0x19E,0x1B1,0x1C0,0x1C4,0x1D8,0x1E5,0x1ED,0x1FC]
NM=json.load(open('names.json'))['LevelNames']
FL=sorted({(r^0x100) for r in SR})
w,k=int(sys.argv[1]),int(sys.argv[2]); e=new(None); base=P[int(sys.argv[3])][1]
boot(e,[base]); goslot(e,0); s0=e.save()
for i,r in enumerate(FL):
    if i%k!=w: continue
    d=bytearray(base); d[0x3C0]=r&255; d[0x3C1]=r>>8; d=cs(d); e.load(s0)
    for j in range(0x7FE): e.bwram[j]=d[j]
    f0=e.frame; e.step('A',2); seq=[]; ctl=None; last=None
    for t in range(150):
        e.step('A' if t%3==0 and t>25 else '',10 if t%3 else 2)
        q=(e.room(),mode(e))
        if q!=last: seq.append('%d:%X/%02X'%(e.frame-f0,q[0],q[1])); last=q
        if ctl is None and e.room() and mode(e)==0xC0 and e.iram[0x113]==0xFF and controllable(e): ctl=e.frame-f0
        if ctl: break
    png(e,'sp_%03X'%r); print('%03X %-62s ctl %s %s %s'%(r,NM[r][:62],ctl,e.pos(),' '.join(seq)),flush=True)
