# FORCED second pass on the 61 packs that outlasted packs.py: Swap bit cleared, normal enemy HP, new random menu choices; then enemies to 1 HP, and compare the flags after the fight with those before it
from packs import *
L=[int(l.split()[0]) for l in open('../out/packs_1.txt') if 'timeout' in l]; e=new(); s=state('JP',25); random.seed(99); T=time.time(); tot=0; odd=[]; back=0; bad=[]; lose=0
for p in L:
    if time.time()-T>85: print('stopped at pack',p); break
    if not prep(e,s,p,random.choice((4,0x25,3)),0): print(p,'no fight'); continue
    e.wram[0x17062]&=0xFB; ref=bytes(e.wram[P0:P1]); f=0
    while f<1500 and e.wram[0xB]==0xC2:
        for bt in random.choice((['A','','A'],['Y','','A','','A'],['Y','D','A','','A'],['Y','R','A','','A'],['Y','D','D','A','A'],['X','','A','','A'],['B','','B'],['A'])): e.step(bt,2); e.step('',10); f+=12
        if f>800:
            for q in range(8):
                o=0xFC11+0x80*q
                if o<0x10000 and (e.wram[o]|e.wram[o+1]<<8)>1 and (e.wram[o+2]|e.wram[o+3]<<8)<0x4000: e.wram[o]=1; e.wram[o+1]=0
        cur=bytes(e.wram[P0:P1]); d=['%04X'%(0x5000+i) for i in range(P1-P0) if cur[i]!=ref[i] and i!=0x2040]
        if d: odd.append((p,f,'%02X'%e.wram[0xB],len(d),d[:4])); break
    tot+=f
    if e.wram[0xB]!=0xC2:
        e.step('',40); l=bytes(e.bwram[0x3040:0x30A0]); back+=1; r=ref[0x2040:0x20A0]
        x=['%04X:%02X>%02X'%(0x7040+i,r[i],l[i]) for i in range(1,0x60) if l[i]!=r[i]]
        if x: bad.append((p,x[:5]))
print('packs',len(L),'frames',tot,'parked changed',odd[:6],'returned to field',back,'flags different after',bad[:6],'sec',round(time.time()-T))
