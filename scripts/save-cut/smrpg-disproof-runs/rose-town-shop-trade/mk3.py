"""save at the Rose Town inn 2F block at many waits. mk3.py KEY statefile"""
import sys
from lab import *
k,f=sys.argv[1:3]; e=emu('JP'); e.load(pickle.load(open(f,'rb'))); e.step('',30)
for _ in range(20):
    if e.pos()[0]>=80: break
    e.step('R')
e.step('',60); print(k,e.room(),e.pos(),bytes(e.bwram[0x2000:0x2006]).hex()); base=e.save(); D={}
ck=lambda d:((sum(d[:0x7FC])&0xFFFF)^0xFFFF)==(d[0x7FC]|d[0x7FD]<<8)
for w in range(0,66,1 if len(sys.argv)<4 else int(sys.argv[3])):
    e.load(base); e.step('',w) if w else None; a0=bytes(e.bwram[:0x2000]); e.step('U',10); e.step('',4); e.step('B',10); e.step('BU',9); e.step('',150)
    if e.wram[0xB]!=0xC3: D[w]=None; continue
    for q in('A','U','A','A','A'):
        e.step(q,2); e.step('',45); z=bytes(e.bwram[:0x2000])
        if z!=a0: break
    e.step('',20); z=bytes(e.bwram[:0x2000]); ch=[s for s in range(4) if z[s*0x800:s*0x800+0x7FE]!=a0[s*0x800:s*0x800+0x7FE]]
    D[w]=z[ch[0]*0x800:][:0x7FE] if len(ch)==1 and ck(z[ch[0]*0x800:][:0x7FE]) else None
G={w:d for w,d in D.items() if d}; pickle.dump(G,open('../out/rose_%s.pkl'%k,'wb')); print(k,'saves',len(G),'of',len(D),'3D4',[G[w][0x3D4] for w in sorted(G)])
