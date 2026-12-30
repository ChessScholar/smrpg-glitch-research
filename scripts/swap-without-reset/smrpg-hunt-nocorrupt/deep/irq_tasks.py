# irq_tasks.py: for each queued menu task: does every path clear its own slot (STZ/STY/STA $A0,x)? plus direct JSR callers of the task body, plus all stores that touch $A0-$A8
import modules_lib as L, collections
from modules_lib import r,w,b
T={}
for i in range(0x30000,0x3FFF0):
    if r[i]==0xA0 and r[i+3]==0x20 and (r[i+4]|r[i+5]<<8)==0x015B: T.setdefault(r[i+1]|r[i+2]<<8,[]).append(i&0xFFFF)
for t,s in sorted(T.items()):
    M=L.Map(lambda a:0xC30000<=a<0xC40000); M.add(0xC30000|t,1,0); M.run()
    for _ in range(9):
        if not M.flush(): break
    clr=[]; 
    for pc,m,x in M.seen:
        op,mn,mode,ln,v=M.ins(pc,m,x)
        if mode=='dp,x' and v==0xA0 and mn in('STZ','STY','STA'): clr.append('%04X'%(pc&0xFFFF))
    # is there a path from entry to RTS that avoids the clear?
    seen=set(); st=[(0xC30000|t,1,0)]; esc=False
    while st:
        pc,m,x=st.pop()
        if (pc,m,x) in seen: continue
        seen.add((pc,m,x)); op,mn,mode,ln,v=M.ins(pc,m,x); nx=0xC30000|((pc+1+ln)&0xFFFF)
        if mode=='dp,x' and v==0xA0 and mn in('STZ','STY','STA'): continue
        if mn=='REP': m=0 if v&0x20 else m; x=0 if v&0x10 else x
        if mn=='SEP': m=1 if v&0x20 else m; x=1 if v&0x10 else x
        if mn in('RTS','RTL'): esc=True; continue
        if mode=='rel':
            st.append((0xC30000|((nx+(v-256 if v>127 else v))&0xFFFF),m,x))
            if mn=='BRA': continue
        if mn=='BRL': st.append((0xC30000|((nx+(v-65536 if v>32767 else v))&0xFFFF),m,x)); continue
        if mn=='JMP' and mode=='abs': st.append((0xC30000|v,m,x)); continue
        if mn in('JMP','JML'): esc='jump'; continue
        st.append((nx,m,x))
    dc=['%04X'%(i&0xFFFF) for i in range(0x30000,0x3FFFD) if r[i] in(0x20,0x4C) and w(0xC00000+i+1)==t]
    print('%04X queued at %s clears %s %s direct callers %s'%(t,['%04X'%q for q in s],sorted(set(clr)),'CAN RETURN WITHOUT CLEAR (%s)'%esc if esc else 'always clears',dc))
