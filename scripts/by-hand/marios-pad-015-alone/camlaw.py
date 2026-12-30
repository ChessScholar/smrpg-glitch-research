"""how does the resting camera follow Mario? residual = camera - position, by last walking direction"""
import sys; A=[int(x) for x in sys.argv[1:]]; sys.argv=['x','1','1','LUL']
from cam3h import *
import glob,random,time
from collections import defaultdict,Counter
sg=lambda v:v-65536 if v>32767 else v
for n in A:
    P=open(glob.glob(SAVES+'/%03d *.srm'%n)[0],'rb').read()[:0x7FE]; random.seed(n); T0=time.time()
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=P; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('',330); r=e.room(); s=e.save(); D=defaultdict(Counter); Y=defaultdict(Counter)
    while time.time()-T0<14:
        e.load(s)
        for _ in range(random.randint(1,6)): d=random.choice(['U','D','L','R','UL','UR','DL','DR']); k=random.randint(8,70); e.step(d,k)
        e.step('',25)
        if e.room()!=r or e.wram[0xB]!=0xC0 or e.in_battle(): continue
        x,y,z=e.pos(); cx,cy=sg(e.u16(e.bwram,0x2120))/16,sg(e.u16(e.bwram,0x2122))/16
        D[d][round(cx-x,1)]+=1; Y[d][round(cy-y+z/16,1)]+=1
    print('preset',n,'room',r); [print('  ',d,'x',dict(D[d].most_common(6)),'y',dict(Y[d].most_common(6))) for d in sorted(D)]
