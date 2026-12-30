# FORCED: the 61 packs that never ended before. Enemies held at 1 HP, party held at full HP, attack only, until the fight ends. part i of 2
from packs import *
part,cap=int(sys.argv[1]),float(sys.argv[2])
L=[int(l.split()[0]) for l in open('../out/packs_1.txt') if 'timeout' in l][part::2]; e=new(); s=state('JP',25); random.seed(7+part); T=time.time()
out=open('../out/longend_%d.txt'%part,'w',buffering=1)
for p in L:
    if time.time()-T>cap: out.write('stopped before %d\n'%p); break
    if not prep(e,s,p,random.choice((4,0x25,3)),0): out.write('%d no fight\n'%p); continue
    e.wram[0x17062]&=0xFB; ref=bytes(e.wram[P0:P1]); f=0; odd=[]
    while f<4200 and e.wram[0xB]==0xC2:
        for bt in ('A','','A',''): e.step(bt,2); e.step('',6); f+=8
        if f>160:
            for q in range(8):
                o=0xFC11+0x80*q
                if o<0x10000 and 1<(e.wram[o]|e.wram[o+1]<<8)<0x8000: e.wram[o]=1; e.wram[o+1]=0
            for q in range(3):
                o=0xFA91+0x80*q-0x80+0x80
                o=0xFA80+0x80*q+0x11
                if e.wram[o-0x11]&0x80==0: e.wram[o]=e.wram[o+2]; e.wram[o+1]=e.wram[o+3]
        cur=bytes(e.wram[P0:P1])
        if cur!=ref and e.wram[0xB]==0xC2:
            d=['%04X'%(0x5000+i) for i in range(P1-P0) if cur[i]!=ref[i] and i!=0x2040]
            if d: odd.append((f,len(d),d[:4])); break
    r=ref[0x2040:0x20A0]
    if e.wram[0xB]!=0xC2: e.step('',40)
    l=bytes(e.bwram[0x3040:0x30A0]); x=['%04X:%02X>%02X'%(0x7040+i,r[i],l[i]) for i in range(1,0x60) if l[i]!=r[i]]
    out.write('%d frames %d %s parked %s flags after %s\n'%(p,f,'ENDED' if e.wram[0xB]!=0xC2 else 'still running',odd,x[:5] if e.wram[0xB]!=0xC2 else '-'))
out.write('DONE %d s\n'%(time.time()-T))
