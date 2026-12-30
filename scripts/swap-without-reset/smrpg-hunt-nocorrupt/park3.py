# FORCED, one emulator: the two states where the parked flag did not carry over. Log every change of module, room, live flag, parked flag, party HP.
from lab import *
import sys
e=emu('JP'); print('ROM header bytes FFAC-FFAF (battle debug menu check):',open(ROMS['JP'],'rb').read()[0x7FAC:0x7FB0].hex() if 'ROMS' in globals() else 'n/a')
for nm in sys.argv[1:]:
    s=pickle.load(open(os.path.join(STATES,nm+'.st'),'rb')); s=s if not isinstance(s,dict) else s.get('state',s)
    e.load(s); e.step('',1); e.wram[0x17062]|=4; last=None; print('==',nm,'party',list(e.iram[0x32:0x38]) if hasattr(e,'iram') else '')
    f=0; lines=0
    while f<5200 and lines<26:
        e.step('A',2); e.step('',4); f+=6
        n=max(1,min(5,e.iram[0x32])) if hasattr(e,'iram') else 5
        hp=[int.from_bytes(bytes(e.wram[0x1F801+0x14*c:0x1F803+0x14*c]),'little') for c in range(5)]
        cur=('%02X'%e.wram[0xB],'%03X'%e.room(),'live %02X'%e.bwram[0x3062],'parked %02X'%e.wram[0x17062],'result %02X'%e.wram[0x17040])
        if cur!=last: print(f,*cur,hp); last=cur; lines+=1
