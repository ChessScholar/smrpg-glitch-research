# hold a direction through the L230->L232 warp and log when Mario first moves, script flags, and whether ev2448 starts
import sys,os
from lab import *
import smrpg_static as S, smrpg_events as E
t=sys.argv[1]; R=S.Rom(ROMS[t]); e=emu(t); e.load(state(t,10))
q=[f for f in R.fields(227)[2] if any(o['op']==0x68 and int(o['raw'][2:4],16)==230 for o in E.decode_event(R,f['event'])[2])][0]
e.setpos(q['x']*32+16*(q['y']&1),q['y']*8,q['z']*16)
for k in range(300):
    e.step('',1)
    if e.room()==230: break
e.step('',200); base=e.save()
def run(hold,label):
    e.load(base); e.bwram[0x3045]=0x10; e.bwram[0x3046]=0; e.setpos(112,368,0)
    for k in range(90):
        e.step('YU',1)
        if e.room()==232: break
    log=[]; last=None
    for f in range(260):
        e.step(hold(f),1); c=(e.pos(),e.iram[0x16C]&15,e.iram[0x115],'178=%d 180=%d'%(e.iram[0x178],e.iram[0x180]))
        if c!=last: log.append((f,)+c); last=c
        if e.room()!=232 : break
    print(t,label,len(log)); [print('   ',*x) for x in log[:14]]
run(lambda f:'YU','hold run+up')
run(lambda f:'YUB' if f%6<3 else 'YU','run+up, tap B')
