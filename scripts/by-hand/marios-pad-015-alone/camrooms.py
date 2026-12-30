"""how far does the camera move in each preset's save room (random walking, camera at rest)?"""
import sys; A=[int(x) for x in sys.argv[1:]]; sys.argv=['x','1','1','LUL']
from cam3h import *
import glob,os,random,time
from collections import Counter
for n in A:
    P=open(glob.glob(SAVES+'/%03d *.srm'%n)[0],'rb').read()[:0x7FE]; random.seed(n); T0=time.time()
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=P; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('',330); r=e.room(); s=e.save(); C=Counter(); sg=lambda v:v-65536 if v>32767 else v; cam=lambda:(sg(e.u16(e.bwram,0x2120)),sg(e.u16(e.bwram,0x2122))); p0=e.pos(); c0=cam(); ps=set()
    while time.time()-T0<8:
        e.load(s)
        for _ in range(random.randint(1,7)): e.step(random.choice(['U','D','L','R','UL','UR','DL','DR']),random.randint(8,60))
        e.step('',20)
        if e.room()!=r or e.wram[0xB]!=0xC0 or e.in_battle(): continue
        C[cam()]+=1; ps.add(e.pos())
    xs=[c[0] for c in C]; ys=[c[1] for c in C]
    print('%03d room %d place %02X start %s cam %s | walks %d spots %d cameras %d x %s y %s'%(n,r,P[0x4CF],p0,c0,sum(C.values()),len(ps),len(C),(min(xs),max(xs)) if xs else '-',(min(ys),max(ys)) if ys else '-'))
