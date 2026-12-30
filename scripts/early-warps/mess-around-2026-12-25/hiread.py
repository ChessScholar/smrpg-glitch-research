# scripts that touch $7120-$71FF (survives Reset + load)
import smrpg_events as E, smrpg_static as S, collections, json
from paths import ROMS
rom=S.Rom(ROMS['JP'],'names.json')
R=collections.defaultdict(list); W=collections.defaultdict(list)
def walk(o,tag):
    if isinstance(o,dict):
        for x in o.get('r') or []:
            if isinstance(x,(list,tuple)) and isinstance(x[0],int) and 0x7120<=x[0]<0x7200: R[x[0]].append((tag,o.get('raw')))
        for x in o.get('w') or []:
            if isinstance(x,(list,tuple)) and isinstance(x[0],int) and 0x7120<=x[0]<0x7200: W[x[0]].append((tag,o.get('raw')))
        for q in o.get('queue') or []: walk(q,tag+'q')
    return
for ev in range(4096):
    try: b,s,ops=E.decode_event(rom,ev)
    except Exception as x: continue
    for o in ops: walk(o,'ev%d'%ev)
for a in range(1024):
    try: b,s,ops=E.decode_action(rom,a)
    except Exception as x: continue
    for o in ops: walk(o,'act%d'%a)
if __name__=='__main__':
    for a in sorted(set(R)|set(W)): print('%04X'%a,'reads',len(R[a]),sorted(set(t for t,_ in R[a]))[:12],'writes',len(W[a]),sorted(set(t for t,_ in W[a]))[:12])
