# who sets, clears or tests a flag. usage: fl.py 7059.1 ...
from scan import E,H
import sys
for a in sys.argv[1:]:
    ad,bit=a.split('.'); t=(int(ad,16),int(bit)); print('$'+a)
    for ev,(b,cm) in E.items():
        for o,c in cm:
            k=c[0]; g=None
            if k in(0xA0,0xA1,0xA2): g='SET'
            elif k in(0xA4,0xA5,0xA6): g='CLEAR'
            elif k in(0xD8,0xD9,0xDA,0xDC,0xDD,0xDE): g='test'
            if g and (0x7040+(k&3)*32+(c[1]>>3),c[1]&7)==t: print('  ev%d %06X %s rooms %s'%(ev,o,g,sorted({x[1] for x in H[ev]})[:3]))
