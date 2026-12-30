# FORCED flag, one emulator: play Beetle Mania to its end, leave it, and check that the X menu list, cursor and entries still match (its exit skips the rebuild)
from lab import *
import random,time
T=time.time(); e=emu('JP')
def P(b,h=2,w=14): e.step(b,h); e.step('',w)
e.load(state('JP',11)); e.step('',10); e.bwram[0x3062]|=8; e.bwram[0x30E4]=0x50; e.step('X',3); e.step('',140)
L=lambda:list(e.wram[0x91B:0x925])+[e.wram[0x928]]
while e.wram[0x928]!=6: P('D')
a=L(); P('A',3,240); s=e.save(); done=0
for seed in range(12):
    if time.time()-T>44: break
    e.load(s); random.seed(seed); back=None; bad=None; seen=set()
    for k in range(2600):
        # move without shooting for a while so the shells hit, then tap the leave buttons
        e.step(random.choice(['L','R','','','A' if k%40==0 else '']),4); e.step(random.choice(['','B','E','S']) if k%25==24 else '',2)
        if L()!=a and bad is None: bad=(k,L())
        if e.wram[0x94]!=0: seen.add(e.wram[0x94])
        if e.wram[0xB]!=0xC3: back=('left menu',k); break
        if e.wram[0x9B7]==0 and False: break
        if k%200==0 and time.time()-T>50: break
    shot(e,'../out/bm2_%d.png'%seed); print('seed',seed,'steps',k,'list/cursor changed',bad,'end',back,'module %02X'%e.wram[0xB],'$94 values',sorted(seen)[:6]); done+=1
print('start list',a)
