# FORCED, vanilla ROM: star flag on, event 254 re-armed again and again until it gets stuck waiting for a free object
from lab import *
from cap4x import ex,R
for tag in ('JP','US'):
    e=emu(tag)
    for dst in (263,78,206,207,378,358,283,82,162,57,362):
        e.load(state(tag,29))
        if dst!=263:
            o=ex[dst]&0xFFFF; e.iram[0x172]=o&255; e.iram[0x173]=o>>8; e.iram[0x115]=1; e.step('',300)
        e.bwram[0x3076]|=1; e.bwram[0x307C]&=~4&255
        res='no stall in 40'
        for i in range(40):
            for k in range(200):
                if e.iram[0x16C]&15==0 and e.iram[0x180]==1: break
                e.step('',1)
            else: res='busy'; break
            e.wram[0x250]=0xFE; e.wram[0x251]=0xF0; e.bwram[0x301C]=1; e.bwram[0x301D]=0
            e.bwram[0x3076]|=1; n=0
            for k in range(60):
                e.step('',1); n+=bool(e.iram[0x16C]&8)
                if k>3 and not e.iram[0x16C]&8: break
            if n>10:
                p0=e.pos(); e.step('L',20); p1=e.pos(); res='made %d then stalled; still running after 80 frames: %s; Mario moved %s->%s; room %d'%(i,bool(e.iram[0x16C]&8),p0,p1,e.room()); break
        print(tag,dst,'npcs',sum(len(g['instances']) for g in R.npcs(dst)),res)
    e.lib.retro_unload_game()
