# FORCED position: hit the event 1546 box in L137 (save 028), leave by the exit, come back, hit it again. usage: t3.py TAG
from lab import *
from smrpg_static import cell_center
tag=sys.argv[1] if len(sys.argv)>1 else 'JP'; e=emu(tag); e.load(state(tag,28)); w=e.wram; print()
bag=lambda: sorted(x for x in bytes(w[S+0x82:S+0x82+29]) if x!=0xFF)
trig=lambda: bytes(e.bwram[0x3D80:0x3DA0]); O=lambda k:[e.u16(e.bwram,0x2000+0x60*k+i)>>4 for i in(0,2,4)]
def hit(lbl):
    b0,t0=bag(),trig(); x,y,z=O(11); got=None
    for dz in (0,40,60,80,100):
        for ox,oy in ((0,0),(-8,4),(0,8),(8,4),(-8,-4)):
            st=e.save(); e.setpos(x+ox,y+oy,max(z-dz-16,0)); e.step('',30); p=e.pos(); e.step('B',14); e.step('',50)
            for _ in range(6): e.step('A',2); e.step('',20)
            if bag()!=b0 or trig()!=t0:
                new=bag(); [b0.remove(q) if q in b0 else None for q in ()]; print('  %s: HIT from %s'%(lbl,p),'items',b0,'->',new,'trigger bytes changed',[(hex(0x3D80+i),'%02X>%02X'%(a,b)) for i,(a,b) in enumerate(zip(t0,trig())) if a!=b],'saved copy same',bytes(w[S+0x69C:S+0x6BC])==trig()); return True
            e.load(st)
    print('  %s: nothing from 25 spots under it, box at'%lbl,(x,y,z)); return False
def go(cell,z,room):
    x,y=cell_center(*cell)
    if e.room()==room: return 'already there'
    st=e.save()
    for dz in (0,8,16,24,-8):
        for ox,oy in ((0,0),(16,8),(-16,8),(16,-8),(-16,-8),(0,16),(0,-16)):
            for d in ('','U','R','L','D'):
                e.load(st); e.setpos(x+ox,y+oy,max(z*16+dz,0))
                for _ in range(45):
                    e.step(d,1)
                    if e.room()==room: e.step('',220); return True
    return False
print(tag,'room',e.room()); a=hit('first'); shot(e,'../out/%s_hit.png'%tag)
print('  left to L138',go((11,17),6,138),'room',e.room()); print('  back to L137',go((16,40),0,137),'room',e.room(),'at',e.pos()); e.step('',60); hit('second'); shot(e,'../out/%s_back.png'%tag)
# positive control: switch the trigger bit back on by hand, re-enter, and the same presses must collect again
e.bwram[0x3D86]|=0x20; go((11,17),6,138); print('  control, bit forced back on: left and returned',go((16,40),0,137)); e.step('',60); hit('control')
