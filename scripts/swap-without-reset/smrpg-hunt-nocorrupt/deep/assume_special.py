# the shared decoder uses five US-only length exceptions on JP scripts: decode those scripts by the plain rule and list what was hidden
import sys; sys.path.insert(0,'../deep')
from assume_lib import *
import smrpg_static as S, ctx
sp=dict(S.EVENT_SPECIAL)
for (ev,off),n in sp.items():
    S.EVENT_SPECIAL.clear(); ops=E.decode_event(R,ev)[2]; S.EVENT_SPECIAL.update(sp)
    old={o['off'] for o in D[ev]}
    base,start,ln=R.event_bounds(ev)
    print('== ev',ev,sorted(homes(ev))[:4],'commands hidden',sum(o['off'] not in old for o in ops),'ends exactly',ops[-1]['off']+len(bytes.fromhex(ops[-1]['raw']))==start+ln)
    for k,o in enumerate(ops):
        if o['off'] in old: continue
        if o['w'] or o['cond'] or o['op'] in(0x36,0x4A,0x4B,0x68,0xD0,0xD1,0xD2,0xD3,0xF2,0xF3,0x34,0x35,0xFE,0x40): print('   ',k,'%06X'%o['off'],o['raw'][:16],ctx.line(o)[24:90])
