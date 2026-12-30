"""state right after loading a Mario's Pad save (preset 000): from which spots does Up+B hit the block, and what camera comes out"""
import sys; sys.argv=['x','1','1','LUL']
from cam3h import *
import glob
P=open(glob.glob(SAVES+'/000 *.srm')[0],'rb').read()[:0x7FE]; m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=P; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('',320); g=e.save(); cam=lambda:(e.u16(e.bwram,0x2120)/16,e.u16(e.bwram,0x2122)/16)
for x in range(140,184,6):
    o=[]
    for y in(270,276,282,286,290,296,302,310):
        e.load(g)
        for k in range(120):
            p=e.pos()
            if abs(p[0]-x)<=1 and abs(p[1]-y)<=1: break
            e.step(('L' if p[0]>x+1 else 'R' if p[0]<x-1 else '')+('U' if p[1]>y+1 else 'D' if p[1]<y-1 else ''))
        e.step('',8); p=e.pos(); ok=hop('U'); o.append('%d,%d %s'%(p[0],p[1],'%s/%s'%cam() if ok else '-'))
    print(x,o)
