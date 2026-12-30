# FORCED: Swap bit set in the parked copy during a fight, more start states. Reads the live flag right after the fight and again later.
from lab import *
import sys
e=emu('JP')
for nm in sys.argv[1:]:
    s=pickle.load(open(os.path.join(STATES,nm+'.st'),'rb')); s=s if not isinstance(s,dict) else s.get('state',s)
    for poke in (1,0):
        e.load(s); e.step('',1); par=bytes(e.wram[0x17000:0x17100]); live=bytes(e.bwram[0x3000:0x3100]); r0=e.room()
        if poke: e.wram[0x17062]|=4
        kept=None
        for k in range(600):
            e.step('A',2); e.step('',6)
            if e.wram[0xB]!=0xC2: break
        else: print(nm,poke,'fight did not end'); break
        kept='%02X'%e.wram[0x17062]; e.step('',60); a=e.bwram[0x3062]; e.step('',300)
        print(nm,'poke' if poke else 'control','parked at start %02X'%par[0x62],'parked at end',kept,'live after 60 frames %02X'%a,'after 360 %02X'%e.bwram[0x3062],'module %02X'%e.wram[0xB],'room %03X->%03X'%(r0,e.room()),'result flag %02X'%e.bwram[0x3040])
