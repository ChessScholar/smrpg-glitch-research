# do opposite directions together (Left+Right, Up+Down) or three or four at once do anything normal directions can't? buttons only, plain saves
from lab import *
import sys,time
T=time.time(); e=emu('JP')
C=['U','D','L','R','UR','UL','DR','DL','LR','UD','ULR','DLR','UDL','UDR','UDLR']
def u16(o): return e.bwram[o]|e.bwram[o+1]<<8
def s16(o): v=u16(o); return v-65536 if v&0x8000 else v
print('button letters ok' if hasattr(e,'step') else '')
for n in (13,2,10,28):
    s=state('JP',n)
    for run in ('','Y'):
        row=[]
        for c in C:
            e.load(s); x0,y0,z0=u16(0x2000),u16(0x2002),u16(0x2004); mx=0; mz=0; px,py=x0,y0
            for k in range(40):
                e.step(c+run,1); x,y,z=u16(0x2000),u16(0x2002),u16(0x2004); d=abs(x-px)+abs(y-py); mx=max(mx,d if d<3000 else 0); mz=max(mz,z-z0); px,py=x,y
            row.append('%s:%+d,%+d max%d%s'%(c,(px-x0)/16,(py-y0)/16,mx,' z%+d'%mz if mz else ''))
        print(n,'run' if run else 'walk',' '.join(row))
print('%d s'%(time.time()-T))
