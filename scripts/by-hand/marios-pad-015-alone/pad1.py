"""file (O|N) from the inn -> map -> Mario's Pad, buttons only; keep the state at the entrance"""
import sys; WHO=sys.argv[1]; sys.argv=['x','1','1','LUL']
from nav import *
from cam3h import *
R=rom('JP'); b=open('../out/card_ON.bin','rb').read(); P=b[0:0x7FE] if WHO=='O' else b[0x800:0xFFE]
m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=P; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('',300)
onmap=lambda: e.wram[0xB]==0xC3
e.step('D',80); e.step('',150); print(WHO,e.room(),e.pos(),go(e,R,[(14,89)]))
for d in('DL','D','L'):
    q=e.save()
    for j in range(200):
        e.step(d)
        if onmap() or e.iram[0x115]: break
    e.step('',300)
    if onmap(): break
    e.load(q)
tr=['%02X'%e.wram[0x9E5]]
for d in 'RARRURUUAULA': e.step(d,3 if d=='A' else 6); e.step('',330 if d=='A' else 170); tr.append('%s:%02X'%(d,e.wram[0x9E5]))
print(' '.join(tr),'room',e.room(),e.pos(),'party',list(e.iram[0x32:0x38])); pickle.dump(e.save(),open('../out/pad_%s.st'%WHO,'wb')); shot(e,'../out/padent_%s.png'%WHO)
