# FORCED junk before the load, save 28, walk out to the world map, press A; 09F0 left at 0 (already covered elsewhere)
import junk; from tr import *
import time
tag=sys.argv[1]; t=time.time()
st0,P,bad,good=pickle.load(open('../out/j_%s2.pk'%tag,'rb')); e,st=setup(tag,28)
FP=[x for x in good+[y for _,F in bad for y in F] if not(x[0]==0 and 0x1D00<=x[1]<0x1E00)]
Z=[(0,i) for i in range(0x900,0xA00) if i not in(0x9F0,0x9F1)]
def go(F,J,sd):
    junk.JUNK=J; e.load(st); m=mem(e)
    for r,i in F: m[r][i]^=J
    e.step('A',2); e.step('',24)
    for i in range(18): press(e,'A',2,26)
    rnd=random.Random(sd); n=0
    while e.wram[0x9E5]!=0x25 and n<900:
        e.step(rnd.choice(['D','L','DL','LU','DR','R']),rnd.choice((8,16,30))); n+=1
        if e.in_battle(): return 'battle',n
    e.step('',200); log=[('map steps',n,e.wram[0x9E5])]
    for b in ('R','L','U','D','R','A','A','A','A'):
        e.step(b,3); e.step('',80); log.append((e.wram[0x9F0],e.room(),e.ev(0x70DE)))
    e.step('',400); return log,e.room(),e.pos(),bytes(e.wram[S:S+0x3C0]),bytes(e.bwram[0x3040:0x30E0])
for sd in range(1,6):
    if time.time()-t>40: break
    A=go([],0,sd)
    if A[0]=='battle' or A[0][0][2]!=0x25: print('seed',sd,A[:1]); continue
    print(tag,'seed',sd,A[0],A[1:3]); 
    for J in(0x5A,1): B=go(FP+Z,J,sd); print('   junk %02X'%J,'identical' if A==B else ('DIFF',B[:3]),'t%.0f'%(time.time()-t))
    break
