# exact replay of tabwatch.py (seed 77) up to save 028, then follow the change: who, parked copy, and state after leaving the menu
from lab import *
import random
e=emu('JP'); random.seed(77); order=list(range(55)); random.shuffle(order); T=lambda:bytes(e.wram[0x3000:0x3800]); P=lambda:bytes(e.wram[0x15000:0x15800])
for i in order:
    e.load(state('JP',i)); e.step('',5); t=T(); hist=[]; prevm=e.wram[0xB]; hit=False
    for k in range(110):
        b=random.choice(['U','D','L','R','UL','UR','DL','DR','UB','RB','A','X','B','']); w=random.choice([2,8,16]); hist.append((b,w)); s0=e.save(); e.step(b,w); e.step('',2)
        if i==28 and e.wram[0xB]!=prevm: print('sample',k,'module %02X->%02X'%(prevm,e.wram[0xB]),'room %03X'%e.room(),'last',hist[-5:]); prevm=e.wram[0xB]
        if T()!=t: hit=True; break
    if hit: print('state',i,'k',k,'bytes',sum(x!=y for x,y in zip(t,T())),'module %02X'%e.wram[0xB])
    if i==28: break
if hit:
    cur=e.save(); pickle.dump((s0,hist,t),open('../out/tab28.pk','wb'))
    e.load(s0); m0=T(); print('before press: parked==table',P()==t,'press',hist[-1])
    for f in range(20):
        e.step(hist[-1][0] if f<hist[-1][1] else '',1)
        if T()!=t: break
    d=[j for j in range(0x800) if T()[j]!=t[j]]; print('changed at frame',f,'%04X-%04X'%(0x3000+d[0],0x3000+d[-1]),'new',bytes(T()[d[0]:d[0]+24]).hex(),'old',t[d[0]:d[0]+24].hex(),'parked still equal',P()==t)
    shot(e,'../out/tab_a.png')
    for mode in ('B','A'):
        e.load(cur)
        for q in range(80):
            e.step(mode,2); e.step('',20)
            if e.wram[0xB]==0xC0: break
        e.step('',200); print('leave with',mode,'presses',q,'module %02X'%e.wram[0xB],'room %03X'%e.room(),'different after',sum(x!=y for x,y in zip(t,T()))); shot(e,'../out/tab_%s.png'%mode)
