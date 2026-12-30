# From L232 near the exit: buttons to the world map, then try directions and A. Then the same with $706E.4 cleared as control.
import sys,os,time,json
from lab import *
LN=json.load(open('names.json'))['LevelNames']; t=sys.argv[1]; T=time.time(); e=emu(t); base=state(t,os.path.join(OUT,t+'_D232.st'))
for ctl in (0,1):
    e.load(base); e.setpos(208,144,0); e.step('',4); e.step('UL',40); e.step('',300)
    if ctl: print('-- control: $706E.4 cleared'); e.bwram[0x306E]&=~0x10
    if not ctl: shot(e,os.path.join(OUT,t+'_Dmap.png'))
    m=e.save()
    for seq in ('DLA','DLLA','DLLLA'):
        e.load(m)
        for b in seq: e.step(b,4); e.step('',150)
        e.step('',260); r=e.room(); print(t,seq,'-> room',r,LN[r][:44] if r<len(LN) else '','0B %02X'%e.wram[0xB],'pos',e.pos()[:2],'party',bytes(e.iram[0x32:0x38]).hex())
        if r==337 and not ctl: shot(e,os.path.join(OUT,t+'_Dmole.png'))
print('s %.1f'%(time.time()-T))
