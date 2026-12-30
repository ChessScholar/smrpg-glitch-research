"""part B party: Moleville inn, the two swaps from SWAP_STORY_SKIP_RESULT.md, then the walk to the Keep and Factory. buttons only. usage: skip.py TAG [noswap]"""
from nav import *
import json
tag=sys.argv[1]; ctl=len(sys.argv)>2; L=json.load(open('../../smrpg-hunt-early3/scripts/names.json'))['LevelNames']; R=rom(tag); e=emu(tag); e.load(pickle.load(open(os.path.join(OUT,'back_%s_town.st'%tag),'rb'))); e.step('',30)
P=lambda: list(e.iram[0x33:0x33+e.iram[0x32]])
print(tag,'start',e.room(),L[e.room()][:30],e.pos(),'party',P())
if e.room()!=337:
    go(e,R,[(14,85)])
    for d in ('UR','U','R','UR','U'):
        for k in range(50):
            if e.room()!=108: break
            e.step(d)
        if e.room()!=108: break
    e.step('',120); print('room',e.room(),e.pos(),'free',controllable(e),'party',P())
if e.room()!=337: sys.exit('not in the inn')
shot(e,os.path.join(OUT,'skip_%s_inn.png'%tag))
cur=lambda:(e.wram[0x929],e.wram[0x92A])
def dn(k,n):
    for _ in range(n): e.step(k,2); e.step('',4)
    e.step('',12)
F0=bytes(e.bwram[0x3040:0x3100]); 
if not ctl:
    e.step('X',2); e.step('',110)
    for _ in range(12):
        if e.wram[0x91C+e.wram[0x928]]==7: break
        e.step('D',2); e.step('',14)
    e.step('A',2); e.step('',110); tr=[cur()]
    dn('R',1); tr.append(cur()); dn('D',224); tr.append(cur()); dn('L',1); tr.append(cur()); e.step('A',2); e.step('',30); dn('R',1); tr.append(cur()); dn('U',55); tr.append(cur()); e.step('A',2); e.step('',60)
    tr.append(cur()); dn('D',58); tr.append(cur()); dn('L',1); tr.append(cur()); e.step('A',2); e.step('',30); dn('R',1); tr.append(cur()); dn('U',52); tr.append(cur()); e.step('A',2); e.step('',60)
    for _ in range(3): e.step('B',2); e.step('',90)
    e.step('',120); print('cursor',tr,'party',P(),'free',controllable(e),'0B=%02X'%e.wram[0xB])
print('room table 057/1DE',hex(e.u16(e.wram,0x3000+2*0x57)),hex(e.u16(e.wram,0x3000+2*0x1DE)))
pickle.dump(e.save(),open(os.path.join(OUT,'skip_%s_swapped%s.st'%(tag,'_ctl' if ctl else '')),'wb'))
L2=lambda: L[e.room()][:34]
def leave():
    for d in ('DL','D','L','DR','R'):
        q=e.save()
        for k in range(150):
            e.step(d)
            if e.wram[0xB]==0xC3 or e.iram[0x115]: break
        e.step('',300)
        if e.wram[0xB]==0xC3: return True
        e.load(q)
def mv(d): e.step(d,3 if d=='A' else 6); e.step('',300 if d=='A' else 150); return e.wram[0x9E5]
print('exit inn',go(e,R,[(2,18)])); e.step('',90); print('town',e.room(),e.pos()); leave(); print('map',e.wram[0xB]==0xC3,'spot',e.wram[0x9E5]); s0=e.save(); pickle.dump(s0,open(os.path.join(OUT,'skip_%s_map%s.st'%(tag,'_ctl' if ctl else '')),'wb'))
