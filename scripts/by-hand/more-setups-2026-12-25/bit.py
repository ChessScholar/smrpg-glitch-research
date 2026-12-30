import sys,os; sys.path.insert(0,os.getcwd())
from scan import *
# every script command that can write $7062 (bit ops on base 7060, word writes to variable 31 = $7062, and the byte form if any)
for ev,(b,cm) in E.items():
    for o,c in cm:
        h=bytes(c); hit=None
        if len(h)>1 and h[0] in(0xA1,0xA5) and h[1]>>3==2: hit='bit %d %s'%(h[1]&7,'set' if h[0]==0xA1 else 'clear')
        elif len(h)>1 and 0xB0<=h[0]<=0xBF and h[1]==0x31: hit='word'
        elif h[0]==0xFD and len(h)>2 and 0xA8<=h[1]<=0xBF and h[2]==0x31: hit='FD word'
        if hit and (hit!='' and ('bit 2' in hit or 'word' in hit)): print(ev,h.hex(),hit,sorted(H[ev])[:3],callers(ev)[:4])
b,cm=E[1331]; print('EV1331',' '.join(c.hex()[:12] for o,c in cm[:60]))
