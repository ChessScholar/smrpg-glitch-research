# race.py: main-thread events that read the shared accumulator $7000 after a pause, in rooms where a
# background event also writes $7000. Static candidates only (JP ROM).
from who import *
A={}; o2e={}
for e in range(4096):
    try: A[e]=decode_event(rom,e)[2]
    except Exception: A[e]=[]
    for k,o in enumerate(A[e]): o2e[o['off']]=(e,k)
def reach(roots,skip=()):
    seen=set(); st=[(r,0) for r in roots]; bgs=set()
    while st:
        p=st.pop()
        if p in seen: continue
        seen.add(p); e,k=p; ops=A.get(e,[])
        if k>=len(ops): continue
        o=ops[k]
        if 'bg_event' in o: bgs.add(o['bg_event'])
        for q in ('call_event','jump_event'):
            if q in o: st.append((o[q],0))
        for q in ('goto','gosub'):
            if q in o and o[q] in o2e: st.append(o2e[o[q]])
        for t,_ in o['cond']:
            if t in o2e: st.append(o2e[t])
        if not(o.get('ret') or 'goto' in o or 'jump_event' in o or o.get('end')): st.append((e,k+1))
    return seen,bgs
def isyield(o):
    op=o['op']; r=bytes.fromhex(o['raw'])
    if op in(0xF0,0xF1): return 'pause'
    if op in(0x60,0x61,0x62,0x63): return 'dialog'
    if op in(0x70,0x72,0x74,0x76,0x7F): return 'fade'
    if op<=0x2F and len(r)>1 and r[1]<0xF0 and not r[1]&0x80 and r[1]&0x7F: return 'objwait'
    if op==0x4C or op==0x4A or op==0x49 or op in(0x4E,0x4F): return 'battle/shop'
    if op==0xD7 : return 'loop'
    return None
def dirty_reads(ev):
    out={}; seen=set(); st=[(ev,0,None,())]
    while st:
        e,k,d,stack=st.pop()
        if (e,k,d) in seen or len(stack)>6: continue
        seen.add((e,k,d)); ops=A.get(e,[])
        if k>=len(ops):
            if stack: st.append(stack[-1]+(d,stack[:-1]))
            continue
        o=ops[k]
        if d and any(t[0]==0x7000 for t in o['r']): out[(e,o['off'])]=(d,s(o))
        nd=d
        if any(t[0]==0x7000 for t in o['w']): nd=None
        y=isyield(o)
        if y: nd=y
        if 'call_event' in o: st.append((o['call_event'],0,nd,stack+((e,k+1),))); continue
        if 'gosub' in o and o['gosub'] in o2e: st.append(o2e[o['gosub']]+(nd,stack+((e,k+1),))); continue
        if 'jump_event' in o: st.append((o['jump_event'],0,nd,stack)); continue
        if 'goto' in o:
            if o['goto'] in o2e: st.append(o2e[o['goto']]+(nd,stack))
            continue
        if o.get('ret'):
            if stack: st.append(stack[-1]+(nd,stack[:-1]))
            continue
        for t,_ in o['cond']:
            if t in o2e: st.append(o2e[t]+(nd,stack))
        if not o.get('end'): st.append((e,k+1,nd,stack))
    return out
if __name__=='__main__':
    seenp=set()
    for L in range(512):
        m,en,f=rom.fields(L)
        if en is None: continue
        mains=set(x['event'] for x in f)|{i['event'] for n in rom.npcs(L) for i in n['instances'] if 'event' in i}
        _,bg=reach([en]); _,bg2=reach(mains); bgw={}
        for b in bg|bg2:
            sn,_=reach([b]); 
            if any(t[0]==0x7000 for (e,k) in sn if k<len(A[e]) for t in A[e][k]['w']): bgw[b]='entr' if b in bg else 'main'
        if not bgw: continue
        for mv in sorted(mains):
            dr=dirty_reads(mv)
            if dr: 
                print('L%d %s | bg %s | main ev%d %s'%(L,rom.level_name(L)[:40],bgw,mv,''))
                for (e,off),(d,t) in sorted(dr.items()):
                    if (e,off) in seenp: continue
                    seenp.add((e,off)); print('     after %-8s ev%d %s'%(d,e,t[:120]))
