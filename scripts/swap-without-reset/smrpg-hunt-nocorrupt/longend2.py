# FORCED: the packs still running after longend.py, now with specials and attacks mixed, enemies held at 1 HP, party HP and FP held full. part i of 3; part 2 also rechecks flags after a full cart ride
from packs import *
part=int(sys.argv[1]); T=time.time()
L=[int(l.split()[0]) for k in (0,1) for l in open('../out/longend_%d.txt'%k) if 'still running' in l]
L=sorted(L)[part::3] if part<2 else sorted(L)[2::3]
e=new(); s=state('JP',25); random.seed(31+part); out=open('../out/longend2_%d.txt'%part,'w',buffering=1)
def hold():
    for q in range(8):
        o=0xFC11+0x80*q
        if o<0x10000 and 1<(e.wram[o]|e.wram[o+1]<<8)<0x8000: e.wram[o]=1; e.wram[o+1]=0
    for q in range(3):
        o=0xFA91+0x80*q
        if e.wram[o-0x11]&0x80==0: e.wram[o]=e.wram[o+2]; e.wram[o+1]=e.wram[o+3]
    e.wram[0xFA0C]=99
if part==2:
    e.load(s); prep(e,s,0,0,0,(0xFD,0x4E,0xFE)); ref=None; f=0
    while f<15000:
        e.step('',20); f+=20
        if e.wram[0xB]!=0xC0 and ref is None: ref=bytes(e.wram[P0:P1])
        if ref and e.wram[0xB]==0xC0: break
    e.step('',40); r=ref[0x2040:0x20A0]; l=bytes(e.bwram[0x3040:0x30A0]); out.write('cart ride ended at %d, flags different: %s\n'%(f,['%04X:%02X>%02X'%(0x7040+i,r[i],l[i]) for i in range(1,0x60) if l[i]!=r[i]]))
for p in L:
    if time.time()-T>50: out.write('stopped before %d\n'%p); break
    if not prep(e,s,p,random.choice((4,0x25,3)),0): out.write('%d no fight\n'%p); continue
    e.wram[0x17062]&=0xFB; ref=bytes(e.wram[P0:P1]); f=0; odd=[]
    while f<5000 and e.wram[0xB]==0xC2:
        for bt in random.choice((['Y','A','A'],['Y','D','A','A'],['Y','R','A','A'],['Y','D','D','A','A'],['A','A'],['Y','R','D','A','A'])): e.step(bt,2); e.step('',8); f+=10
        if f>160: hold()
        cur=bytes(e.wram[P0:P1])
        if cur!=ref and e.wram[0xB]==0xC2:
            d=['%04X'%(0x5000+i) for i in range(P1-P0) if cur[i]!=ref[i] and i!=0x2040]
            if d: odd.append((f,len(d),d[:4])); break
    r=ref[0x2040:0x20A0]; done=e.wram[0xB]!=0xC2
    if done: e.step('',40)
    l=bytes(e.bwram[0x3040:0x30A0]); x=['%04X:%02X>%02X'%(0x7040+i,r[i],l[i]) for i in range(1,0x60) if l[i]!=r[i]]
    out.write('%d frames %d %s parked %s flags after %s\n'%(p,f,'ENDED' if done else 'still running',odd,x[:5] if done else '-'))
out.write('DONE %d s\n'%(time.time()-T))
