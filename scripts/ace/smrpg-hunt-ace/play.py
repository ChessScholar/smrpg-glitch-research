from best import *
from chain import openswap, closem
import probe
KEY=lambda e: ' '.join('%02X'%e.bwram[a] for a in (0x3081,0x30A0,0x30A1,0x30A2,0x30A3))
def swap(e,s1,s2,need):
    """FORCED only for the unlock flag $3062 bit 2 (step 4 replaces it with the Reset trick)"""
    e.bwram[0x3062]|=4; openswap(e)
    got=['%d+%02X=%04X(want %04X)'%(s,k,e.wram[0xFA80+0x80*s+k]|e.wram[0xFA81+0x80*s+k]<<8,v) for s,k,v in need]
    A=bytes(e.wram[0xFA80+0x80*s1:0xFA80+0x80*s1+0x80]); B=bytes(e.wram[0xFA80+0x80*s2:0xFA80+0x80*s2+0x80])
    direct(e,s1,s2)
    ok=bytes(e.wram[0xFA80+0x80*s1:0xFA80+0x80*s1+0x80])==B and bytes(e.wram[0xFA80+0x80*s2:0xFA80+0x80*s2+0x80])==A
    closem(e); e.step('',90)
    print('swap %d<->%d values'%(s1,s2),got,'swapped in menu',ok,'closed: mode %02X ctl %s room %03X'%(e.wram[0xB],controllable(e),e.room()))
    for s,o in ((s1,A),(s2,B)):
        other=B if s==s1 else A
        if 171<=s<=178: print('  table 7E:%04X now holds the other block:'%(0x3000+0x80*(s-171)), bytes(e.wram[0x3000+0x80*(s-171):0x3080+0x80*(s-171)])==other)
    return ok
