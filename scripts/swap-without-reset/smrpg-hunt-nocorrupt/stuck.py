# FORCED: why do these packs not end? run each with strong stats and natural enemy HP, list who is alive, picture at the end. args: seed frames packs...
from packs import *
TMAX=int(sys.argv[4]) if len(sys.argv)>4 else 52
seed=int(sys.argv[1]); lim=int(sys.argv[2]); L=[int(x) for x in sys.argv[3].split(',')]; T=time.time()
e=new(); s=state('JP',25); random.seed(seed)
def foes(): return [(q,'%02X'%e.wram[0xFC00+0x80*q],e.wram[0xFC01+0x80*q],e.wram[0xFC11+0x80*q]|e.wram[0xFC12+0x80*q]<<8) for q in range(8) if e.wram[0xFC00+0x80*q]&0x80==0]
for p in L:
    if time.time()-T>TMAX: print('stopped before',p); break
    if not prep(e,s,p,random.choice((4,0x25,3)),1): print(p,'no fight'); continue
    e.wram[0x17062]&=0xFB; ref=bytes(e.wram[P0:P1]); f=0; odd=[]; start=None; hist=[]
    while f<lim and e.wram[0xB]==0xC2:
        for bt in random.choice((['A','','A'],['Y','','A','','A'],['Y','','D','','A','','A'],['Y','','R','','A','','A'],['Y','A','A'],['Y','D','A','A'],['A','R','A'],['A','D','A'],['Y','R','A','A'],['A','L','A'])): e.step(bt,2); e.step('',random.choice((6,10,16))); f+=12
        for q in range(3):
            o=0xFA91+0x80*q
            if e.wram[o-0x11]&0x80==0 and f>120: e.wram[o]=e.wram[o+2]; e.wram[o+1]=e.wram[o+3]
        e.wram[0xFA0C]=99
        if f>150 and start is None: start=foes()
        cur=bytes(e.wram[P0:P1])
        if cur!=ref and e.wram[0xB]==0xC2:
            d=['%04X'%(0x5000+i) for i in range(P1-P0) if cur[i]!=ref[i] and i!=0x2040]
            if d: odd.append((f,len(d),d[:4])); ref=cur
    done=e.wram[0xB]!=0xC2; r=ref[0x2040:0x20A0]
    if not done:
        try: e.png('../out/stuck_%d.png'%p)
        except Exception as x: pass
    if done: e.step('',40)
    l=bytes(e.bwram[0x3040:0x30A0]); x=['%04X:%02X>%02X'%(0x7040+i,r[i],l[i]) for i in range(1,0x60) if l[i]!=r[i]]
    print(p,f,'ENDED' if done else 'running','start',start,'now',foes() if not done else '','parked',odd[:3],'flags',x[:5] if done else '-',flush=True)
print('%d s'%(time.time()-T))
