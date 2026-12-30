# FORCED: does an exit under Mario fire when the timer script ends? L207 exits (JP/US), stall made as in cap5
from lab import *
from cap4x import ex,R
from smrpg_static import cell_center
for tag in ('JP','US'):
    e=emu(tag)
    for src,dst in ((207,76),(263,264)):
        x=[q for q in R.exits(src) if q['dest']==dst][0]
        px,py=x['x']*32+(16 if x['xh'] else 0)+8,x['y']*8+4
        for stall in (0,1):
            e.load(state(tag,29))
            if src!=263:
                o=ex[src]&0xFFFF; e.iram[0x172]=o&255; e.iram[0x173]=o>>8; e.iram[0x115]=1; e.step('',300)
            ok=not stall
            if stall:
                e.bwram[0x307C]&=~4&255
                for i in range(12):
                    e.bwram[0x3076]|=1; e.wram[0x250]=0xFE; e.wram[0x251]=0xF0; e.bwram[0x301C]=1; e.bwram[0x301D]=0; e.step('',9)
                    if e.iram[0x16C]&8: ok=True; break
            hit=None
            for cy in range(-24,25,8):
                pass
            sv=e.save()
            for dx in (0,8,16,-8):
              for dy in (0,8,16):
                e.load(sv); e.setpos(px+dx,py+dy,x['z']*16); tr=[]
                for k in range(140):
                    e.step('',1); tr.append((e.iram[0x16C]&8,e.iram[0x115]!=0 or e.room()!=src))
                    if tr[-1][1]: break
                if tr[-1][1]:
                    hit=(dx,dy,'exit starts frame',k+1,'script ended frame',next((i+1 for i,t in enumerate(tr) if not t[0]),None)); break
              if hit: break
            print(tag,src,'stall' if stall else 'control','stalled' if ok else 'NO',hit)
    e.lib.retro_unload_game()
