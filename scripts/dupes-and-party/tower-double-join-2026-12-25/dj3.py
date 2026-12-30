# continue the second Bowser scene to its end, buttons only
from t4 import *
from nav import *
import pickle
e=emu('JP'); e.load(pickle.load(open('../out/dj_c59C.st','rb'))); rom('JP')
for k in range(9000):
    if e.wram[0xB]==0xC0 and ev(e)==0 and e.iram[0x115]==0 and e.iram[0x180]==1 and not e.in_battle(): break
    e.step('B' if k%20<2 else ('A' if k%20 in(10,11) and e.wram[0xB]==0xC0 else ''),1)
print('control back after',k,'room',e.room(),e.pos(),'party',e.iram[0x32],bytes(e.iram[0x33:0x3B]).hex(),'swap',e.flag(0x7062,2)); shot(e,'../out/dj3.png')
e.step('X',3); e.step('',120); shot(e,'../out/dj3_menu.png')
