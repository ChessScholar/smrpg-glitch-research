# who writes or reads a byte variable $70A0+n. usage: wb.py 12 (hex n)
from scan import E,R,H
import sys
W={0xA8:'=',0xA9:'+=',0xAA:'++',0xAB:'--',0xB5:'=$7000',0xB4:'read',0xE0:'if ==',0xE1:'if !='}
n=int(sys.argv[1],16); print('$%04X'%(0x70A0+n))
for ev,(b,cm) in E.items():
    r=[W[c[0]]+(str(c[2]) if c[0] in(0xA8,0xA9,0xE0,0xE1) else '') for o,c in cm if c[0] in W and c[1]==n]
    if r: print('  ev%d'%ev,[(x,R.level_name(x)[:28]) for x in sorted({x[1] for x in H[ev]})[:2]],r[:6])
