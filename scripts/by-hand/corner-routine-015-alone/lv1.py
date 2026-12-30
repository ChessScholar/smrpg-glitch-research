"""N file: inn -> town -> map -> Booster Pass, list where things are"""
import sys; sys.argv=['x','1','1','LUL']
from nav import *
from cam3h import *
R=rom('JP'); b=open('../out/card_ON.bin','rb').read(); N=b[0x800:0xFFE]
m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=N; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('',300)
print(e.room(),e.pos()); onmap=lambda: e.wram[0xB]==0xC3
e.step('D',80); e.step('',150); print(e.room(),e.pos()); print(go(e,R,[(14,89)]))
for d in('DL','D','L'):
    q=e.save()
    for j in range(200):
        e.step(d)
        if onmap() or e.iram[0x115]: break
    e.step('',300)
    if onmap(): break
    e.load(q)
print('map',onmap(),e.wram[0x9E5]); pickle.dump(e.save(),open('../out/lv_map.st','wb')); q=e.save()
for d in 'ULRD':
    e.load(q); e.step(d,6); e.step('',160); s=e.wram[0x9E5]; e.step('A',3); e.step('',300); print(d,s,e.room(),R.level_name(e.room()),e.pos(),e.wram[0xB]); shot(e,'../out/lv_%s.png'%d); pickle.dump(e.save(),open('../out/lv_%s.st'%d,'wb'))
