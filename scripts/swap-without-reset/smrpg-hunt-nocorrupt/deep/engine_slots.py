# which slot(s) each script can run in, then: does a script ever start something in its own slot and go on to a wait?
import collections
from engine_cfg import *
import smrpg_static as S
slots=collections.defaultdict(set)
for lv in range(512):
    m,en,fs=rom.fields(lv)
    if en is not None: slots[en&0xFFF].add(1)
    for f in fs: slots[f['event']].add(0); 
    for g in rom.npcs(lv):
        for it in g['instances']:
            if 'event' in it: slots[it['event']].add(0)
for e in range(16,24): slots[e].add(0)
def reach(ev):  # offsets reachable from the script start, following jumps, calls and jumps to other scripts
    st=[start[ev]]; seen=set()
    while st:
        p=st.pop()
        if p in seen or p not in at: continue
        seen.add(p); o=at[p]; r=bytes.fromhex(o['raw']); op=r[0]; nx=p+o['n']; B=p&0xFF0000
        if op==0xD0: st.append(start[(r[1]|r[2]<<8)&0xFFF]); continue
        if op==0xD1: st+= [start[(r[1]|r[2]<<8)&0xFFF],nx]; continue
        if op==0xD2: st.append(B|r[1]|r[2]<<8); continue
        if op==0xD3: st+=[B|r[1]|r[2]<<8,nx]; continue
        if op in(0xFE,0xFF,0xFB,0xFC): continue
        st+=[t for t,_ in o['cond']]; st.append(nx)
    return seen
RE={}
todo=list(slots)
while todo:
    ev=todo.pop()
    if ev not in RE: RE[ev]=reach(ev)
    for p in RE[ev]:
        r=bytes.fromhex(at[p]['raw'])
        if r[0]==0x40: t,s=(r[1]|r[2]<<8)&0xFFF,4+min(2,r[2]>>6)
        elif r[0] in(0x44,0x45): t,s=(r[1]|r[2]<<8)&0xFFF,3
        elif r[0]==0xFD and r[1]==0x46: t,s=(r[2]|r[3]<<8)&0xFFF,0
        else: continue
        if s not in slots[t]: slots[t].add(s); todo.append(t)
if __name__=='__main__':
    for ev in sorted(RE):
        for p in sorted(RE[ev]):
            r=bytes.fromhex(at[p]['raw']); s=None
            if r[0]==0x40: s=4+min(2,r[2]>>6)
            elif r[0]==0xFD and r[1]==0x46: s=0
            if s is not None and s in slots[ev]:
                a=at.get(p+at[p]['n']); print('SELF ev%d slot %d at %06X %s in ev%d, next op %s'%(ev,s,p,at[p]['raw'],own[p],a and a['raw'][:12]))
    print('never started:',len([e for e in range(4096) if D[e] and e not in RE]))
