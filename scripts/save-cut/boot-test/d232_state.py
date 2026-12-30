import os,pickle
from lab import *
import smrpg_static as S0, smrpg_events as E
def go(e,t):
    R=S0.Rom(ROMS[t]); e.load(state(t,os.path.join(OUT,t+'_D.st')))
    pt=lambda:bytes(e.iram[0x32:0x38]).hex()
    q=[f for f in R.fields(227)[2] if any(o['op']==0x68 and int(o['raw'][2:4],16)==230 for o in E.decode_event(R,f['event'])[2])][0]
    e.setpos(q['x']*32+16+16*(q['y']&1),q['y']*8,q['z']*16)
    for k in range(300):
        e.step('',1)
        if e.room()==230: break
    e.step('',200); print(t,'room',e.room(),e.pos(),pt())
    base=e.save(); ok=False
    for (cx,cy) in ((3,45),(4,44),(3,46)):
        for d in ('','YU','YL','YR','YD'):
            e.load(base); e.bwram[0x3045]=0x10; e.bwram[0x3046]=0; e.setpos(cx*32+16+16*(cy&1),cy*8,0)
            for k in range(90):
                e.step(d,1)
                if e.room()!=230: break
            if e.room()==232: ok=True; break
        if ok: break
    for k in range(400):
        e.step('',1)
        if e.room()==232 and e.iram[0x115]==0 and controllable(e): break
    print(t,'room',e.room(),e.pos(),'ev %02X'%e.iram[0x16C],pt(),'7083.6',e.flag(0x7083,6)); free=e.save(); shot(e,os.path.join(OUT,t+'_D232.png'))
