"""FORCED: old save with only the party size byte 3C2 taken from the new one (cut 3C3), sum repaired by hand. Party? Swap?"""
import sys,os; sys.path.insert(0,os.getcwd())
from b2 import *
c=bytearray(open('../out/card_ON.bin','rb').read()); O,N=bytes(c[:0x800]),bytes(c[0x800:0x1000])
def mix(cut):
    m=bytearray(N[:cut]+O[cut:0x7FC]); s=(sum(m)&0xFFFF)^0xFFFF; return bytes(m)+bytes((s&255,s>>8))
for cut in(0x3C2,0x3C3,0x3C7,0x452,0x453):
    for sl in range(4): c[sl*0x800:sl*0x800+0x7FE]=mix(cut)
    for i,b in enumerate(c): e.bwram[i]=b
    e.lib.retro_reset()
    for f in range(1300):
        e.step(('S' if f<620 else 'A') if f%8<3 and not(e.room()==337 and f>600) else '')
        if f>700 and e.room()==337 and e.wram[0xB]==0xC0 and e.u16(e.bwram,0x2004)==0: break
    party=list(e.iram[0x33:0x33+e.iram[0x32]]); e.step('',20); e.step('X',3); e.step('',90)
    ls=[x for x in e.wram[0x91C:0x925]]; print('cut %X'%cut,'party',e.iram[0x32],party,'(2 = Bowser) menu list',ls,'Swap on the menu',7 in ls)
