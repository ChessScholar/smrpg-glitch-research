# FORCED (Beetle Mania flag $7062.3 set by hand), one emulator. Its exit jumps to C3:15CF and skips the menu list rebuild: does play change the list (091B-0924), cursor (0928) or tutorial bytes (09AA-09B6)?
from lab import *
import random,time,sys
T=time.time(); e=emu('JP')
def P(b,h=2,w=14): e.step(b,h); e.step('',w)
e.load(state('JP',11)); e.step('',10); e.bwram[0x3062]|=8; e.bwram[0x30E4]=0x50; e.step('X',3); e.step('',140)
lst=list(e.wram[0x91C:0x91C+e.wram[0x91B]]); print('list',lst)
while e.wram[0x928]!=lst.index(8): P('D')
keys=[*range(0x91B,0x929),*range(0x9AA,0x9B7)]; a={k:e.wram[k] for k in keys}; full=bytes(e.wram[0:0x2000])
P('A',3,240); shot(e,'../out/bm0.png'); s=e.save(); print('in game, module %02X'%e.wram[0xB],'low bytes changed',sum(x!=y for x,y in zip(full,bytes(e.wram[0:0x2000]))))
tot=0; hit={}; ranges=set(); rng=int(sys.argv[1]); random.seed(rng); prev=bytes(e.wram[0:0x2000])
while time.time()-T<44:
    e.load(s); st=0
    for k in range(260):
        b=random.choice(['A','A','L','R','LA','RA','B','Y','','E' if k>5 else '','S','D','U']); e.step(b,random.choice([2,4,20])); e.step('',random.choice([1,3])); tot+=1
        now=bytes(e.wram[0:0x2000]); ranges|={i>>4 for i in range(0x200,0x2000) if now[i]!=full[i]} if k%20==0 else set()
        for q in keys:
            if e.wram[q]!=a[q]: hit.setdefault(q,[]).append((k,b,e.wram[q]))
        if e.wram[0xB]!=0xC3: break
        if time.time()-T>44: break
shot(e,'../out/bm1.png')
print('samples',tot,'watched bytes changed',{hex(k):v[:4] for k,v in hit.items()}); print('16-byte rows used below 2000:',' '.join('%02X0'%x for x in sorted(ranges)))
for b in ('E','S','X','B','Y'):
    e.load(s); P(b,3,200); print('press',b,'-> module %02X'%e.wram[0xB],'cursor',e.wram[0x928],'list',list(e.wram[0x91B:0x925])); shot(e,'../out/bmx_%s.png'%b)
