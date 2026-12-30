from scan import *
from smrpg_events import decode
import functools
@functools.lru_cache(None)
def dec(ev):
    b,cm=E[ev]; out=[]
    for o,c in cm:
        try: q=decode('ev',o,c,b); out.append((c,[r[0] for r in q['r']],[w_[0] for w_ in q['w']]))
        except Exception: out.append((c,[],[]))
    return out
def clo(ev,ops=(0xD0,0xD1)):
    s={ev};q=[ev]
    while q:
        for c,_,_ in dec(q.pop()):
            if c[0] in ops and p16(c) not in s: s.add(p16(c)); q.append(p16(c))
    return s
REW=lambda c:c[0] in(0x50,0x51,0x52,0x53,0x68,0x4A,0x49,0x4C) or c[0]==0xFD and c[1] in(0x50,0x51,0x52,0x53,0x54,0x55,0x56,0x57)
if __name__=='__main__':
    seen=set()
    for L in range(510):
        evs={ev for ev in H if isinstance(ev,int) and 0<=ev<4096 and any(l==L for t,l in H[ev])}
        allc=set().union(*[clo(e) for e in evs]) if evs else set()
        bg={p16(c) for e in allc for c,_,_ in dec(e) if c[0] in(0x40,0x44,0x45)}
        bw=collections.defaultdict(set)
        for b in bg:
            for r in clo(b):
                for c,rr,ww in dec(r):
                    for a in ww:
                        if a>0x700F and a<0x7100 and not 0x7040<=a<0x70A0: bw[a].add(b)
        for e in allc-set().union(*[clo(b) for b in bg]) if bg else ():
            wait=False; fresh=set(); d_=dec(e)
            for i,(c,rr,ww) in enumerate(d_):
                if c[0] in(0x60,0x61,0x62,0x63,0x64,0xF0,0xF1) or c[0]==0xFD and c[1]==0x60: wait=True
                for a in rr:
                    if wait and a in bw and any(REW(x[0]) for x in d_[i:i+5]):
                        k=(e,a)
                        if k not in seen: seen.add(k); print('L',L,R.level_name(L)[:34],'ev',e,'reads $%04X'%a,'then',[x[0].hex()[:10] for x in d_[i:i+5]],'bg writer',sorted(bw[a])[:4])
