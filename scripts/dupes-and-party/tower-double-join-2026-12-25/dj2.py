# FORCED file (hand-joined at cut CUT) + FORCED jump to the Tower map spot, then buttons only: does Bowser join again?  dj2.py CUT(hex) OUTNAME [infile]
import sys,pickle
from t4 import *
from nav import *
from pr import slots,D
from mk import fix,card
party=lambda e:(e.iram[0x32],bytes(e.iram[0x33:0x3C]).hex())
def tower(e,R):
    p=R.exits(202)[0]['off']&0xFFFF; e.iram[0x172]=p&255; e.iram[0x173]=p>>8; e.iram[0x115]=1; e.step('',400); e.step('A',3); e.step('',400)
def scene(e,R,tag):
    print('room',e.room(),e.pos(),'script',ev(e) and e.u16(e.iram,0x16E),party(e),'swap',e.flag(0x7062,2)); shot(e,'../out/dj_%s_a.png'%tag)
    n0=e.iram[0x32]; print('to the door:',go(e,R,[(7,110),(8,111),(7,111)]))
    for k in range(200):
        if ev(e) or e.room()!=202: break
        e.step(('UR' if k%60<40 else 'U') if k%30<20 else ('A' if k%30<23 else ''),1)
    print('event',ev(e) and e.u16(e.iram,0x16E),e.pos(),'room',e.room()); shot(e,'../out/dj_%s_b.png'%tag)
    if e.room()!=202: return False
    settle2(e); print('7043.0',e.flag(0x7043,0),e.pos()); print('back:',go(e,R,[(5,113),(5,112),(4,113)]),ev(e) and e.u16(e.iram,0x16E))
    for k in range(7000):
        e.step('A' if k%16<2 else '',1)
        if e.iram[0x32]!=n0: break
    print('frames',k,party(e),'room',e.room()); e.step('',60); shot(e,'../out/dj_%s_c.png'%tag); return e.iram[0x32]!=n0
if __name__=='__main__':
    cut=int(sys.argv[1],16); tag=sys.argv[2]; _,sl=slots(D+'corner-routine-015-alone/card_ON.bin'); N=sl[0][1]; O=sl[1][1]
    f=fix(N[:cut]+O[cut:]) if cut else O; R=rom('JP'); e=emu('JP'); boot_checkpoint(e,card([f])); e.step('',60); print('cut %03X'%cut,party(e),'swap',e.flag(0x7062,2))
    tower(e,R); r=scene(e,R,tag); print('JOINED AGAIN' if r else 'no second join'); pickle.dump(e.save(),open('../out/dj_%s.st'%tag,'wb'))
