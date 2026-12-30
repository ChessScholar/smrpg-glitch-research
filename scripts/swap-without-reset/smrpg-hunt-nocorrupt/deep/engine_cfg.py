# follows every event script byte by byte with the engine's own call / loop memory and reports odd states
import sys,os,collections
sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'scripts'))
os.chdir(sys.path[0])
import smrpg_events as E, smrpg_static as S
from paths import ROMS
rom=S.Rom(ROMS['JP']); b=rom.b
def evptr(ev):
    for bank,base,n in S.EVENT_BANKS:
        if base<=ev<base+n: return bank,bank+S.u16(b,bank+2*(ev-base))
start={}
for ev in range(4096):
    bank,off=evptr(ev); start[ev]=off
DEC={}
def parse(ev):
    return E.decode_event(rom,ev)
D={}
for ev in range(4096):
    try: D[ev]=parse(ev)
    except Exception as x: print('bad',ev,x)
at={}   # offset -> op (first event that holds it)
own={}
for ev,(bank,s,ops) in D.items():
    for o in ops:
        at.setdefault(o['off'],o); own.setdefault(o['off'],ev)
if __name__=='__main__':
    print(len(D),len(at))
    # 1 falling off the end, jump targets outside a script or into the middle of a command
    for ev,(bank,s,ops) in D.items():
        offs={o['off'] for o in ops}
        if not ops: print('empty',ev); continue
        l=ops[-1]
        if not (l.get('ret') or l.get('end') or 'goto' in l or l.get('restart')): print('runs past end',ev,'%06X'%l['off'],l['raw'])
        for o in ops:
            T=[t for t,_ in o['cond']]
            for k in('goto','gosub'):
                if k in o: T.append(o[k])
            for t in T:
                if t not in offs: print('jump out',ev,'%06X'%o['off'],o['raw'][:16],'->%06X'%t,'in ev',own.get(t))
