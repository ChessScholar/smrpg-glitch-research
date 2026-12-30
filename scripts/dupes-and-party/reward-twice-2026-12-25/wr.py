# who writes / reads a word variable $7000+2n in event scripts. usage: wr.py 12 [13 ..] (hex n)
from scan import E,R,H
import sys
W={0xB0:'=',0xB1:'+=',0xB2:'++',0xB3:'--',0xB7:'rand',0xBB:'=$7000',0xBC:'copy',0xBD:'swap'}
for a in sys.argv[1:]:
    n=int(a,16); print('$%04X'%(0x7000+2*n))
    for ev,(b,cm) in E.items():
        r=[]
        for o,c in cm:
            if c[0] in W and c[0] not in (0xBC,0xBD) and c[1]==n: r.append(W[c[0]]+(str(c[2]|c[3]<<8) if c[0] in(0xB0,0xB1,0xB7) else ''))
            elif c[0] in(0xBC,0xBD) and n in (c[1],c[2]): r.append('%02X %s'%(c[0],c[1:3].hex()))
            elif c[0]==0xB5 and 0: pass
        if r: print('  ev%d'%ev,sorted({x[1] for x in H[ev]})[:3],r[:5])
