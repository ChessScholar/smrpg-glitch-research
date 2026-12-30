# FORCED: junk in leftovers, then same walk into a fight and same A mashing until it ends; compare flags, items, coins, EXP
import junk; from tr import *
import time
tag,n,ns=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); t=time.time()
st0,P,bad,good=pickle.load(open('../out/j_%s2.pk'%tag,'rb')); e,st=setup(tag,n)
FP=[x for x in good+[y for _,F in bad for y in F] if not(x[0]==0 and 0x1D00<=x[1]<0x1E00)]
def go(F,J):
    junk.JUNK=J; e.load(st); m=mem(e)
    for r,i in F: m[r][i]^=J
    e.step('A',2); e.step('',24)
    for i in range(18): press(e,'A',2,26)
    rnd=random.Random(1)
    for i in range(400):
        if e.in_battle(): break
        e.step(rnd.choice(('R','L','U','D','RD','RU','LD','LU')),rnd.choice((4,12,24))); e.step('',2)
    else: return None
    before=bytes(e.bwram[0x3000:0x3100]); f=e.frame; [e.wram.__setitem__(S+k*20+o,250) for k in range(5) for o in(6,7,9)]; b4=bytes(e.wram[S:S+0x3C0])
    q=0
    while q<12 and e.frame-f<14000:
        q=0 if e.in_battle() else q+1
        for k in range(5): e.wram[S+k*20+1]=e.wram[S+k*20+3]; e.wram[S+k*20+2]=e.wram[S+k*20+4]; e.wram[S+k*20+6]=250; e.wram[S+k*20+7]=250; e.wram[S+k*20+9]=250
        e.step('A',2); e.step('',14)
    end=e.in_battle(); fr=e.frame-f
    for i in range(30): press(e,'A',2,26)
    if J==0: shot(e,'../out/fend_%s%d.png'%(tag,n))
    e.step('',60); a=bytes(e.bwram[0x3000:0x3100]); s=bytes(e.wram[S:S+0x3C0])
    return {'exp':[e.wram[S+k*20+10]|e.wram[S+k*20+11]<<8 for k in range(5)],'exp0':[b4[k*20+10]|b4[k*20+11]<<8 for k in range(5)],'ended':not end,'frames':fr,'room':e.room(),'flags40-9F':['%02X:%02X>%02X'%(i,before[i],a[i]) for i in range(0x40,0xA0) if before[i]!=a[i]],'S':['%03X:%02X>%02X'%(i,b4[i],s[i]) for i in range(0x3C0) if b4[i]!=s[i]][:14]}
for nm,F,J in(('normal',[],0),('5A all',FP,0x5A),('01 all',FP,1),('FF 40:2xxx',[x for x in FP if x[0]==2 and x[1]<0x3000],0xFF)):
    if time.time()-t<50: print(tag,n,nm,go(F,J),'t%.0f'%(time.time()-t),flush=True)
