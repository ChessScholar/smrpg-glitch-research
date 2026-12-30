# entskip.py: warps that skip the entrance event AND hand control back in that room without running it
from who import *
sys.setrecursionlimit(9999)
off2ev={}
allops={}
for e in range(4096):
    try: allops[e]=decode_event(rom,e)[2]
    except Exception: allops[e]=[]
    for k,o in enumerate(allops[e]): off2ev[o['off']]=(e,k)
def walk(e,k,E,seen,cur):
    """explore after warp; yield outcome: 'E' reached entrance event, 'W' another warp, 'RET' control returned"""
    out=set(); st=[(e,k)]
    while st:
        e,k=st.pop()
        if (e,k) in seen: continue
        seen.add((e,k)); 
        if e==E: out.add('runs-entrance'); continue
        ops=allops[e]
        if k>=len(ops): out.add('RET'); continue
        o=ops[k]
        if 'warp' in o: out.add('warp L%d%s'%(o['warp']['level'],'' if o['warp']['entrance'] else ' noent')); continue
        if 'location' in o: out.add('worldmap'); continue
        if 'menu' in o: out.add('menuseq'); 
        if o.get('ret'): out.add('RET'); continue
        if 'jump_event' in o: st.append((o['jump_event'],0)); continue
        if o.get('call_event')==E: out.add('runs-entrance'); continue
        if 'goto' in o:
            t=off2ev.get(o['goto']); st.append(t) if t else out.add('goto?'); continue
        if o['op'] in(0xFB,0xFC): out.add('reset'); continue
        for t,_ in o['cond']:
            u=off2ev.get(t); st.append(u) if u else out.add('cond?')
        st.append((e,k+1))
    return out
def eff(E):
    r=[]
    for o in allops[E]:
        if 'mod' in o: r.append('mod')
        if 'objlvl' in o: r.append('obj')
        if 'battle' in o: r.append('battle')
        r+=['%04X.%s'%(t[0],t[1]) for t in o['w'] if t[1] is not None and t[0]>=0x7045]
    return r
rows=[]
for e in range(4096):
    for k,o in enumerate(allops[e]):
        w=o.get('warp')
        if not w or w['entrance']: continue
        E=rom.fields(w['level'])[1]
        if E is None or E==15: continue
        ef=eff(E)
        if not ef: continue
        r=walk(e,k+1,E,set(),None)
        rows.append((e,w,E,r,ef))
print(len(rows),'warps skipping a meaningful entrance event')
import collections
print(collections.Counter('RET w/o entrance' if 'RET' in r[3] else 'never returns control' for r in rows))
for e,w,E,r,ef in rows:
    if 'RET' in r: print('ev%d %s -> L%d (%d,%d,%d) %s | skipped ev%d: %s | %s'%(e,sorted(homes[e])[:3],w['level'],w['x'],w['y'],w['z'],rom.level_name(w['level'])[:45],E,' '.join(sorted(set(ef)))[:90],sorted(r)))
