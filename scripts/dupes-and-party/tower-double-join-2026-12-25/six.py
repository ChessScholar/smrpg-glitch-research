# FORCED file: size 6, saved list 0 4 3 2 2, at the Moleville inn. Then buttons only: Swap a Bowser into place 6, save, power off, load. Twice.
import sys,pickle
from t4 import *
from pr import slots,D
from mk import fix,card
_,sl=slots(D+'corner-routine-015-alone/card_ON.bin'); N=bytearray(sl[0][1]); N[0x3C2]=6; N[0x3C3:0x3C8]=bytes([0,4,3,2,2]); f=fix(N)
party=lambda e:(e.iram[0x32],bytes(e.iram[0x33:0x3C]).hex()); P=lambda e,k,w=20:(e.step(k,3),e.step('',w))
e=emu('JP'); boot_checkpoint(e,card([f])); e.step('',60); print('loaded',party(e),'swap',e.flag(0x7062,2),'room %03X'%e.room())
def swapscreen(e):
    P(e,'X',110)
    for _ in range(14):
        if e.wram[0x91C+e.wram[0x928]]==7: break
        P(e,'D',14)
    print('menu ids',bytes(e.wram[0x91C:0x926]).hex(),'at',e.wram[0x928]); P(e,'A',110)
if __name__=='__main__':
    swapscreen(e); shot(e,'../out/six_swap.png'); print('screen size',e.wram[0x925],'row',e.wram[0x92A],'col',e.wram[0x928]); s=e.save()
    for seq in ('D D D','R D D D','A','R A','R D A'):
        e.load(s); r=[]
        for k in seq.split(): P(e,k,14); r.append((e.wram[0x928],e.wram[0x929],e.wram[0x92A],e.wram[0x92B]))
        print(seq,r,party(e))
    pickle.dump(s,open('../out/six_swap.st','wb'))
