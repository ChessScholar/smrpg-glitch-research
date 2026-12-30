# FORCED: junk leftovers, strong stats, same inputs, WIN a fight; compare everything kept afterwards
import junk; from tr import *
import time
tag,n=sys.argv[1],int(sys.argv[2]); t=time.time()
st0,P,bad,good=pickle.load(open('../out/j_%s2.pk'%tag,'rb')); e,st=setup(tag,n)
FP=[x for x in good+[y for _,F in bad for y in F] if not(x[0]==0 and 0x1D00<=x[1]<0x1E00)]
def go(F,J):
    junk.JUNK=J; e.load(st); m=mem(e)
    for r,i in F: m[r][i]^=J
    e.step('A',2); e.step('',24)
    for i in range(18): press(e,'A',2,26)
    for k in range(5):
        a=S+k*20
        for o,v in((1,0xE7),(2,3),(3,0xE7),(4,3),(6,250),(7,250),(8,250),(9,250)): e.wram[a+o]=v
    rnd=random.Random(1); b4=bytes(e.wram[S:S+0x3C0]); ev=bytes(e.bwram[0x3000:0x3100]); f0=e.frame
    for i in range(500):
        if e.in_battle(): break
        e.step(rnd.choice(('R','L','U','D','RD','RU','LD','LU')),rnd.choice((4,12,24))); e.step('',2)
    else: return 'no fight'
    x=lambda: sum(e.wram[S+k*20+10]|e.wram[S+k*20+11]<<8 for k in range(5)); x0=x(); f=e.frame; w=None
    while e.frame-f<9000:
        e.step('A',2); e.step('',14)
        if x()!=x0 and w is None: w=e.frame-f
        if w and e.frame-f-w>1500: break
    if J==0: shot(e,'../out/win_%s%d.png'%(tag,n))
    s=bytes(e.wram[S:S+0x3C0]); a=bytes(e.bwram[0x3000:0x3100])
    return 'won at',w,'room',e.room(),'flags',['%02X:%02X>%02X'%(i,ev[i],a[i]) for i in range(0x40,0xA0) if ev[i]!=a[i]],'S',['%03X:%02X>%02X'%(i,b4[i],s[i]) for i in range(0x3C0) if b4[i]!=s[i]]
for nm,F,J in(('normal',[],0),('5A all',FP,0x5A),('01 all',FP,1),('FF 40:2xxx',[x for x in FP if x[0]==2 and x[1]<0x3000],0xFF)):
    if time.time()-t<52: print(tag,n,nm,*go(F,J),'t%.0f'%(time.time()-t),flush=True)
