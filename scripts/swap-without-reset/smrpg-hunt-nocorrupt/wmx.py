# world map: does X (or anything held with X) open a menu? out to the map by placing Mario on an exit strip (FORCED position), then buttons only
from lab import *
import struct,random
from wm import rom
r=open(ROMS['JP'],'rb').read()
if len(r)%0x8000==0x200: r=r[0x200:]
e=emu('JP')
def P(b,h=3,w=60): e.step(b,h); e.step('',w)
import sys
sys.path.insert(0,'.')
def tomap(n):
    e.load(state('JP',n)); e.step('',10)
    base=bytes(e.bwram[0x2000:0x2006]); x,y=struct.unpack('<HH',base[:4])
    for d in ('L','R','U','D','LU','LD','RU','RD'):
        e.load(state('JP',n)); e.step('',10); last=None
        for t in range(40):
            e.step(d,12)
            if e.wram[0xB]==0xC3: e.step('',200); return d,t
    return None
for n in (2,6,8,18,22,28,31,32,34,35,39,43,46,47,49):
    t=tomap(n)
    if not t: print(n,'no walk out in a straight line'); continue
    st=e.save() if hasattr(e,'save') else None
    before=(e.wram[0xB],e.wram[0x58],bytes(e.wram[0x9E5:0x9F1]).hex(),bytes(e.wram[0x91B:0x925]).hex(),e.bwram[0x3062])
    for b in ('X','X','XA','XB','XS','XE'):
        if b=='XA': break
        P(b)
    after=(e.wram[0xB],e.wram[0x58],bytes(e.wram[0x9E5:0x9F1]).hex(),bytes(e.wram[0x91B:0x925]).hex(),e.bwram[0x3062])
    print(n,'out with',t,'same after X, X:',before==after,before,after if before!=after else ''); shot(e,'../out/wmx_%d.png'%n)
