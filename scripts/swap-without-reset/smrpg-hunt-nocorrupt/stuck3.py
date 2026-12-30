# FORCED: finish the packs that never ended, with Mario, Geno, Mallow and only their hit-all specials (specials also kill the 0 HP skeletons). args: seed cap packs
from packs import *
seed=int(sys.argv[1]); lim=int(sys.argv[2]); L=[int(x) for x in sys.argv[3].split(',')]; T=time.time()
e=new(); s=state('JP',25); random.seed(seed)
def foes(): return [(q,e.wram[0xFC01+0x80*q],e.wram[0xFC11+0x80*q]|e.wram[0xFC12+0x80*q]<<8) for q in range(8) if e.wram[0xFC00+0x80*q]&0xC0==0]
def pr(p,bg):
    e.load(s); R=e.R; q=0x200000+2*(3126-3072); off=0x200000+(R[q]|R[q+1]<<8); w=e.wram
    for i,b in enumerate((0x4A,p&255,p>>8,bg,0xFE)): R[off+i]=b
    for c in range(5):
        o=0x1F800+20*c; w[o]=30; w[o+1]=w[o+3]=0xE7; w[o+2]=w[o+4]=3; w[o+5]=60
        for k in (6,7,8,9): w[o+k]=255
        sp={0:5,3:20,4:26}.get(c,11)
        for k in range(4): w[o+16+k]=(1<<(sp&7)) if k==sp>>3 else 0
    w[0x1F8B1]=w[0x1F8B2]=99; e.iram[0x32]=3
    for i,c in enumerate((0,3,4)): e.iram[0x33+i]=c
    e.setpos(960,920,0); e.step('',20); e.step('B',12)
    for k in range(400):
        if w[0xB]==0xC2: return True
        e.step('',2)
for p in L:
    if time.time()-T>50: print('stopped before',p); break
    if not pr(p,random.choice((4,0x25,3))): print(p,'no fight'); continue
    e.wram[0x17062]&=0xFB; ref=bytes(e.wram[P0:P1]); f=0; odd=[]; start=None
    while f<lim and e.wram[0xB]==0xC2:
        seq=random.choice(([('Y',36),('A',26),('A',12)],[('Y',36),('A',26),('A',12)],[('A',20),('A',20)],[('A',8),('A',8),('A',8)]))
        for b,wt in seq: e.step(b,2); e.step('',wt); f+=wt+2
        if f>120:
            for q in range(3):
                o=0xFA91+0x80*q
                if e.wram[o-0x11]&0x80==0: e.wram[o]=e.wram[o+2]; e.wram[o+1]=e.wram[o+3]
        e.wram[0xFA0C]=99; e.wram[0x1F8B1]=99
        if f>150 and start is None: start=foes()
        cur=bytes(e.wram[P0:P1])
        if cur!=ref and e.wram[0xB]==0xC2:
            d=['%04X'%(0x5000+i) for i in range(P1-P0) if cur[i]!=ref[i] and i!=0x2040]
            if d: odd.append((f,len(d),d[:4])); ref=cur
    done=e.wram[0xB]!=0xC2; r=ref[0x2040:0x20A0]; now=foes()
    if not done: shot(e,'../out/stuck_%d.png'%p)
    else: e.step('',60)
    l=bytes(e.bwram[0x3040:0x30A0]); x=['%04X:%02X>%02X'%(0x7040+i,r[i],l[i]) for i in range(1,0x60) if l[i]!=r[i]]
    print(p,f,'ENDED' if done else 'running','start',start,'now',now if not done else '','fp',e.wram[0xFA0C],'parked',odd[:3],'flags',x[:5] if done else '-',flush=True)
print('%d s'%(time.time()-T))
