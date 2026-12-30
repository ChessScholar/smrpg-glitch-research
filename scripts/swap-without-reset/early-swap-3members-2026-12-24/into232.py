# FORCED setup: from save 10 into L230 by its own exit data, set 7045.4, stand on the ev2433 field -> L232. Saves out/<tag>_L232.st the first frame Mario can move.
import sys,pickle,os
from lab import *
import smrpg_static as S
from wm import D
def src(R,L): return [(a,x['off']&0xFFFF) for a in range(510) for x in R.exits(a) if x['type']==0 and x['dest']==L]
def enter(e,R,L):
    p=src(R,L)[0][1]; e.iram[0x172]=p&255; e.iram[0x173]=p>>8; e.iram[0x115]=1; e.step('',300)
def cellpx(x,y): return x*32+16*(y&1), y*8     # same as pair.py after its +16
if __name__=='__main__':
    for t in ('JP','US'):
        R=S.Rom(ROMS[t]); e=emu(t); e.load(state(t,10)); 
        q=[f for f in R.fields(227)[2] if any(o['op']==0x68 and int(o['raw'][2:4],16)==230 for o in __import__('smrpg_events').decode_event(R,f['event'])[2])][0]
        e.setpos(q['x']*32+16+16*(q['y']&1),q['y']*8,q['z']*16)
        for k in range(300):
            e.step('',1)
            if e.room()==230: break
        e.step('',200); print(t,'room',e.room(),e.pos())
        fs=[f for f in R.fields(230)[2] if f['event']==2433]
        for f in fs[:1]:
            e.bwram[0x3045]=0x10; e.bwram[0x3046]=0
            x,y=f['x'],f['y']; e.setpos(x*32+16+16*(y&1),y*8,f['z']*16)
            base=e.save()
            for (cx,cy) in ((3,45),(4,44),(3,46)):
                for d in ('','YU','YL','YR','YD'):
                    e.load(base); e.bwram[0x3045]=0x10; e.bwram[0x3046]=0; e.setpos(cx*32+16+16*(cy&1),cy*8,0)
                    for k in range(90):
                        e.step(d,1)
                        if e.room()!=230: break
                    if e.room()==232: break
                if e.room()==232: break
            print(t,'room',e.room(),'after',k,(cx,cy),d,e.pos())
            for k in range(400):
                e.step('',1)
                if e.room()==232 and e.iram[0x115]==0 and controllable(e): break
            print(t,'free at',k,e.pos(),'ev',e.iram[0x16C],'cell'); pickle.dump(e.save(),open(os.path.join(OUT,t+'_L232.st'),'wb')); shot(e,os.path.join(OUT,t+'_L232.png'))
