# FORCED: from save 15 use L202's own map exit record to stand on Booster Tower on the world map, then A (event 3855) -> L202 (2,120). args: tag
import sys,os,pickle
from lab import *
import smrpg_static as S
t=sys.argv[1]; R=S.Rom(ROMS[t]); e=emu(t); e.load(state(t,15))
p=R.exits(202)[0]['off']&0xFFFF; e.iram[0x172]=p&255; e.iram[0x173]=p>>8; e.iram[0x115]=1; e.step('',400)
shot(e,os.path.join(OUT,t+'_l202map.png')); e.step('A',3); e.step('',400)
print(t,'room',e.room(),e.pos(),'free',controllable(e),'7053 %02X 7043 %02X 7062 %02X'%(e.ev(0x7053),e.ev(0x7043),e.ev(0x7062)),bytes(e.iram[0x32:0x38]).hex())
if e.room()==202:
    shot(e,os.path.join(OUT,t+'_l202.png')); s=e.save(); pickle.dump(s,open(os.path.join(OUT,t+'_L202.st'),'wb'))
    for d in ('U','R','UR','UL'):
        e.load(s); tr=[]
        for k in range(150):
            e.step('Y'+d,1)
            if k%15==14: tr.append(e.pos()[:2])
            if e.iram[0x16C]&15: tr.append(('ev',e.u16(e.iram,0x16E),e.pos())); break
        print(d,tr)
