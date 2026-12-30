"""after the two swaps: out of Moleville, Rose Town in and out, on to the Keep and Factory. buttons only. usage: skip2.py TAG [ctl]"""
from nav import *
import json
tag=sys.argv[1]; x='_ctl' if len(sys.argv)>2 else ''; L=json.load(open('../../smrpg-hunt-early3/scripts/names.json'))['LevelNames']; R=rom(tag); e=emu(tag); e.load(pickle.load(open(os.path.join(OUT,'skip_%s_swapped%s.st'%(tag,x)),'rb'))); e.step('',30)
onmap=lambda: e.wram[0xB]==0xC3
def leave(ds=('DL','D','L','DR','R','U','UL','UR')):
    for d in ds:
        q=e.save()
        for k in range(200):
            e.step(d)
            if onmap() or e.iram[0x115]: break
        e.step('',300)
        if onmap(): return d
        e.load(q)
def mv(d):
    a=e.wram[0x9E5]
    for _ in range(3):
        e.step(d,3 if d=='A' else 6); e.step('',300 if d=='A' else 150)
        if e.wram[0x9E5]!=a or not onmap(): break
    return e.wram[0x9E5]
fl=lambda: ['%04X.%d'%(0x7040+i,b) for i in range(0xC0) for b in range(8) if (e.bwram[0x3040+i]>>b&1) and not (F0[i]>>b&1)]
F0=bytes(e.bwram[0x3040:0x3100])
go(e,R,[(2,18)]); e.step('',90); go(e,R,[(14,89)]); print(tag+x,'left Moleville by',leave(),'spot',e.wram[0x9E5])
print('to Rose Town',[mv(d) for d in 'RAR']); e.step('A',3); e.step('',400); print('room',e.room(),L[e.room()][:30],e.pos()); print('new flags',fl())
print('left by',leave(),'spot',e.wram[0x9E5]); print('to Vista Hill',[mv(d) for d in 'RURRRAULUAU'],'map',onmap()); shot(e,os.path.join(OUT,'skip2_%s_a.png'%(tag+x)))
pickle.dump(e.save(),open(os.path.join(OUT,'skip2_%s_a.st'%(tag+x)),'wb'))
e.step('A',3); e.step('',400); print('room',e.room(),L[e.room()][:40],e.pos(),'party',list(e.iram[0x32:0x38]))
for k in range(1500):
    if controllable(e) and not e.iram[0x16C]&15: break
    e.step('A' if k%30<2 else '')
print('free after',k); shot(e,os.path.join(OUT,'skip2_%s_b.png'%(tag+x))); print('left by',leave(('D','DL','DR','L','R')),'spot',e.wram[0x9E5]); print('up',mv('U')); shot(e,os.path.join(OUT,'skip2_%s_c.png'%(tag+x))); e.step('A',3); e.step('',500); print('room',e.room(),L[e.room()][:40],e.pos(),'0B=%02X'%e.wram[0xB],'party',list(e.iram[0x32:0x38]),'free',controllable(e)); shot(e,os.path.join(OUT,'skip2_%s_d.png'%(tag+x))); print('new flags',fl()); pickle.dump(e.save(),open(os.path.join(OUT,'skip2_%s_end.st'%(tag+x)),'wb'))
