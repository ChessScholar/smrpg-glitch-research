# Moleville inn, corner spot, Up held after a load: which box height (save byte 3D4) does each jump frame give?
from fightlib import *
import time; T=time.time()
r=Legs(open('../out/1_before_first_reset.bin','rb').read(),3); e=r.e; r.nav(e.bwram[0x7FE]&3,1); e.step('A',2); e.step('U',224); z=lambda:e.u16(e.bwram,0x2364)
S0=e.save(); zs=[]
for k in range(140): zs.append(z()); e.step('U')
print('box z per frame from 224:',zs)
out=[]
for f in range(0,132):
    e.load(S0); e.step('U',f); e.step('UB',6); ok=False
    for j in range(60):
        e.step('U')
        if e.wram[0xB]==0xC3: ok=True; break
    if not ok: out.append((f,None)); continue
    e.step('',140); r.LS=1; a=bytes(e.bwram[0x1000:0x1000+0x7FE]); r.nav(1,2); used=e.bwram[0x1000]!=0xFF; r.P('A',30)
    if used: r.P('U',20); r.P('A',30)
    e.step('',90); out.append((f,'%02X'%e.bwram[0x1000+0x3D4]))
    if time.time()-T>50: break
print(out)
