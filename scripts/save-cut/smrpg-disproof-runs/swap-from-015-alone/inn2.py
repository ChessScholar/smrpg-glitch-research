"""map spot -> Moleville inn -> save block, many bob waits. inn.py IN KEY"""
from nav import *
R=rom('JP'); e=emu('JP'); e.load(pickle.load(open('../out/'+sys.argv[1],'rb'))); e.step('',60)
def mv(d): e.step(d,3 if d=='A' else 6); e.step('',300 if d=='A' else 160); return e.wram[0x9E5]
if e.wram[0xB]==0xC3:
    for _ in range(4):
        if e.wram[0x9E5]==24: break
        mv('R')
    print('spot',e.wram[0x9E5]); mv('A')
print('at',e.room(),e.pos())
for d in(('UR','U','R','UR','U') if e.room()==108 else ()):
    for k in range(50):
        if e.room()!=108: break
        e.step(d)
    if e.room()!=108: break
e.step('',120); print('inn',e.room(),e.pos())
for k in range(80):
    if e.pos()[0]<=48: break
    e.step('UL')
e.step('',10); print('at block',e.pos(),bytes(e.bwram[0x2000:0x2006]).hex(),'party',list(e.iram[0x32:0x38]),'coins',e.u16(e.wram,0x1F8AF)); pickle.dump(e.save(),open('../out/inn_%s.st'%sys.argv[2],'wb'))
base=e.save(); D={}
for w in range(0,66,3):
    e.load(base); e.step('',w) if w else None; a0=bytes(e.bwram[:0x2000]); e.step('U',10); e.step('',4); e.step('B',10); e.step('BU',9); e.step('',150)
    if e.wram[0xB]!=0xC3: continue
    for q in('A','U','A','A','A'):
        e.step(q,2); e.step('',45); z=bytes(e.bwram[:0x2000])
        if z!=a0: break
    e.step('',20); z=bytes(e.bwram[:0x2000]); ch=[s for s in range(4) if z[s*0x800:s*0x800+0x7FE]!=a0[s*0x800:s*0x800+0x7FE]]
    if len(ch)==1: D[w]=z[ch[0]*0x800:][:0x7FE]
print('saves',len(D),[D[w][0x3D4] for w in D]); pickle.dump(D,open('../out/inn_%s.pkl'%sys.argv[2],'wb'))
