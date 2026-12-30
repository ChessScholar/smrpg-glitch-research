# one emulator, buttons only: which menu variables (7E:0900-09FF) differ after a visit to the World Map or Beetle Mania from the X menu (their exits skip the list rebuild at 157B)
from lab import *
import random,time
T=time.time(); e=emu('JP'); random.seed(5)
def P(b,h=2,w=14): e.step(b,h); e.step('',w)
for n in (2,11,29,50):
    e.load(state('JP',n)); e.step('',10); e.step('X',3); e.step('',120); lst=list(e.wram[0x91C:0x91C+e.wram[0x91B]]); s=e.save(); print('state',n,'list',lst,'flags %02X'%e.bwram[0x3062])
    for ent in (5,6,8):
        if ent not in lst: continue
        e.load(s)
        while e.wram[0x928]!=lst.index(ent): P('D')
        a=bytes(e.wram[0x900:0xA00]); P('A',3,150); ch=set(); mid=e.wram[0xB]
        for k in range(260):
            if time.time()-T>55: break
            P(random.choice(['A','A','U','D','L','R','X','Y','','S','E'] if ent!=5 else ['U','D','L','R','A','A','X','Y','']),random.choice([2,6]),random.choice([4,14])); b=bytes(e.wram[0x900:0xA00]); ch|={i for i in range(256) if b[i]!=a[i]}
        end=e.wram[0xB]; shot(e,'../out/mb_%d_%d.png'%(n,ent)); 
        for k in range(6): P('B',3,60)
        b=bytes(e.wram[0x900:0xA00]); 
        print('  entry',ent,'module %02X->%02X'%(mid,end),'touched during',['%03X'%(0x900+i) for i in sorted(ch)][:60],'| after leaving, module %02X'%e.wram[0xB],{'%03X'%(0x900+i):(a[i],b[i]) for i in range(256) if a[i]!=b[i]} if len([1 for i in range(256) if a[i]!=b[i]])<30 else 'many')
