# save the 64K the swap cursor can reach (7E:FA80 on) with the swap screen open, from a saved state in several places
from fm import *
t=sys.argv[1]; r={}
for lab,f in [a.split('=') for a in sys.argv[2:]]:
    e=emu(t) if not r else e
    e.load(pickle.load(open(os.path.join(OUT,f),'rb'))); e.step('X',2); e.step('',110)
    for _ in range(12):
        if e.wram[0x91C+e.wram[0x928]]==7: break
        e.step('D',2); e.step('',14)
    e.step('A',2); e.step('',110); r[lab]=bytes(e.wram[0xFA80:0xFA80+0x80*256]); print(t,lab,'room %03X'%e.room(),'mode %02X'%e.wram[0xB],'nonzero',sum(1 for x in r[lab] if x))
pickle.dump(r,open(os.path.join(OUT,'menu_%s.pkl'%t),'wb'))
