# one emulator: is the room table put back after the X menu and after a fight?
from lab import *
e=emu('JP'); G=lambda:bytes(e.wram[0x3000:0x3800])
for n in (28,5,11):
    e.load(state('JP',n)); e.step('',5); t=G(); worst=0
    e.step('X',3); e.step('',130); inm=(e.wram[0xB],sum(a!=b for a,b in zip(t,G())))
    for b in ('D','D','A','','B','','X'): e.step(b,3); e.step('',90); worst=max(worst,sum(a!=b for a,b in zip(t,G())))
    e.step('',200); print('state',n,'in menu',hex(inm[0]),inm[1],'worst',worst,'after closing: module',hex(e.wram[0xB]),'bytes different',sum(a!=b for a,b in zip(t,G())))
