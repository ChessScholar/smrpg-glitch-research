"""Make real saves with buttons from preset states, at many waits before the hop. usage: mk.py TAG save:maxwait ...  -> out/mk_TAG.pkl {save:{wait:2046 bytes}}"""
import sys,os,pickle
from lab import *
tag=sys.argv[1]; P=os.path.join(OUT,'mk_%s.pkl'%tag); D=pickle.load(open(P,'rb')) if os.path.exists(P) else {}
ck=lambda d:((sum(d[:0x7FC])&0xFFFF)^0xFFFF)==(d[0x7FC]|d[0x7FD]<<8)
e=emu(tag)
for a in sys.argv[2:]:
    sv,mx=map(int,a.split(':')); D.setdefault(sv,{}); bad=0
    e.load(state(tag,sv)); e.step('',60); base=e.save()
    for w in range(0,mx):
        if w in D[sv]: continue
        e.load(base); e.step('',w) if w else None; a0=bytes(e.bwram[:0x2000])
        e.step('U',10); e.step('',4); e.step('B',10); e.step('BU',9); e.step('',250)
        if e.wram[0xB]!=0xC3: bad+=1; continue
        for k in ('A','U','A','A','A'):
            e.step(k,2); e.step('',50); z=bytes(e.bwram[:0x2000])
            if z!=a0: break
        e.step('',40); z=bytes(e.bwram[:0x2000]); ch=[s for s in range(4) if z[s*0x800:s*0x800+0x7FE]!=a0[s*0x800:s*0x800+0x7FE]]
        if len(ch)!=1: bad+=1; continue
        d=z[ch[0]*0x800:ch[0]*0x800+0x7FE]
        if ck(d): D[sv][w]=d
        else: bad+=1
    pickle.dump(D,open(P,'wb')); v=[d[0x3D4] for d in D[sv].values()]; print(tag,sv,'saves',len(D[sv]),'failed',bad,'3D4 range',v and (hex(min(v)),hex(max(v)),len(set(v))),'party',list(next(iter(D[sv].values()))[0x3C2:0x3C8]) if D[sv] else None,flush=True)
pickle.dump(D,open(P,'wb'))
