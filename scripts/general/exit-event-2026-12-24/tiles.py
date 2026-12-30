"""Exact cells (C9:6F6F, C9:6DA9) shared by an exit and an event trigger, per room."""
import sys
from paths import *; from smrpg_static import Rom
R=Rom(ROMS[sys.argv[1] if len(sys.argv)>1 else 'JP'],'names.json')
def cells(t):
    c=(t['y']>>1)*33+t['x']+(17 if t['y']&1 else 0); st=17 if t['f'] else -16
    return [c+st*i for i in range(t['width']+1)]
n=0; rooms=set()
for L in range(510):
    ex=R.exits(L); fl=R.fields(L)[2]
    allv=set(c for v in fl for c in cells(v))
    for e in ex:
        C=cells(e); hit=[v for v in fl if set(cells(v))&set(C)]
        if not hit: continue
        n+=1; rooms.add(L)
        zr=lambda t:'z%d%s+%d'%(t['z'],'h' if t['yh'] else '',t['h'])
        print('L%d->%s%d exit %s cells%s | %s | exit cells without event: %d'%(L,'WM' if e['type'] else 'L',e['dest'],zr(e),C,' '.join('EV%d %s'%(v['event'],zr(v)) for v in hit),len(set(C)-allv)))
print(n,'exits in',len(rooms),'rooms')
