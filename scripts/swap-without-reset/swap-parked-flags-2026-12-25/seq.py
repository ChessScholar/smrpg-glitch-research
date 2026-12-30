# FORCED: run event commands 4E n / 4F n / FD 4D n from save 025 with the Swap bit cleared first; watch the live story flags 40:3040-309F every sample
from packs import *
def go(ev,frames=1500):
    e.load(s); prep_ev(ev); f0=bytes(e.bwram[0x3040:0x30A0]); ch={}; mods=[]; k=0; back=None
    while k<frames:
        e.step(random.choice(['A','','A','B','']),2); e.step('',4); k+=6; m='%02X'%e.wram[0xB]
        if not mods or mods[-1]!=m: mods.append(m)
        c=e.bwram[0x3062]
        if c!=f0[0x22] and 'swapbyte' not in ch: ch['swapbyte']=(k,f0[0x22],c,m)
    f1=bytes(e.bwram[0x3040:0x30A0]); d=['%04X:%02X>%02X'%(0x7040+i,f0[i],f1[i]) for i in range(0x60) if f0[i]!=f1[i]]
    print(' '.join('%02X'%b for b in ev[:-1]),'mods',mods[:8],'room %03X'%e.room(),ch,'end diffs',len(d),d[:8],flush=True)
def prep_ev(ev):
    R=e.R; p=0x200000+2*(3126-3072); off=0x200000+(R[p]|R[p+1]<<8)
    for i,b in enumerate(ev): R[off+i]=b
    e.bwram[0x3062]&=0xFB; e.setpos(960,920,0); e.step('',20); e.step('B',12)
e=new(); s=state('JP',25); random.seed(4)
for a in list(range(0,17)): go((0x4E,a,0xFE))
for a in range(0,10): go((0x4F,a,0xFE))
for a in range(1,8): go((0xFD,0x4D,a,0xFE))
