from scan import *
from smrpg_events import decode
def isrew(c): return c[0] in(0x50,0x52,0x53) or c[0]==0xFD and c[1] in(0x50,0x51,0x52,0x54,0x57,0x4B)
sets=lambda c:(0x7040+(c[0]-0xA0)*32+c[1]//8,c[1]&7) if c[0] in(0xA0,0xA1,0xA2) else None
out=[]
for ev,(b,cm) in E.items():
    if not H[ev] : continue
    rw=[(o,c) for o,c in cm if isrew(c)]
    if not rw: continue
    pers=[sets(c) for o,c in cm if sets(c) and sets(c)[0]>=0x7045]
    gone=any(c[0]==0xF2 and not c[2]&0x80 for o,c in cm)
    cost=any(c[0]==0x51 or c[0]==0xFD and c[1] in(0x53,0x55) for o,c in cm)
    if not pers and not gone: out.append((ev,sorted(H[ev])[:3],[c.hex() for o,c in rw][:4],'cost' if cost else 'FREE'))
for x in out: print(x[0],x[1],x[2],x[3],R.level_name(x[1][0][1])[:40])
