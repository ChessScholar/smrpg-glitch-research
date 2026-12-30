# FORCED packs that end quickly, Swap bit cleared: flags 7040-709F after the fight vs before. First run is a positive control (bit set by hand mid-fight, must be reported).
from packs import *
import re
L=[int(l.split()[0]) for l in open('../out/packs_1.txt') if 'left' in l and int(l.split()[1])<1000]; random.seed(5); random.shuffle(L); e=new(); s=state('JP',25); T=time.time(); res=[]; odd=[]; bad=[]; n=0
for j,p in enumerate([L[0]]+L):
    if time.time()-T>45: break
    if not prep(e,s,p,4,1): continue
    e.wram[0x17062]&=0xFB; ref=bytes(e.wram[P0:P1]); f=0; w=0
    while f<1800 and e.wram[0xB]==0xC2:
        for bt in ('A','','A'): e.step(bt,2); e.step('',8); f+=10
        if j==0 and f>150: e.wram[0x17062]|=4
        if f>400:
            for q in range(8):
                o=0xFC11+0x80*q
                if o<0x10000 and (e.wram[o]|e.wram[o+1]<<8)>1 and (e.wram[o+2]|e.wram[o+3]<<8)<0x4000: e.wram[o]=1; e.wram[o+1]=0
        cur=bytes(e.wram[P0:P1])
        if any(cur[i]!=ref[i] for i in range(P1-P0) if i!=0x2040): w=1
    if e.wram[0xB]!=0xC0: continue
    e.step('',30); r=ref[0x2040:0x20A0]; l=bytes(e.bwram[0x3040:0x30A0]); x=['%04X:%02X>%02X'%(0x7040+i,r[i],l[i]) for i in range(1,0x60) if l[i]!=r[i]]
    if j==0: print('control pack',p,'watch fired',w,'after',x); continue
    n+=1
    if w: odd.append(p)
    if x: bad.append((p,x[:4]))
print('fights ended',n,'parked changed',odd[:8],'flags different after',bad[:8],'sec',round(time.time()-T))
