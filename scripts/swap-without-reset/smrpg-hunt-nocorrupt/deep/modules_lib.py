# own recursive descent for banks C2/C3/C9/FF (JP 1.0). State = (pc,m,x). JSR assumed to come back with its exit m/x if known, else caller m/x.
import sys, collections, re
sys.path.insert(0, r'C:\SMRPG\smrpg-hunt-nocorrupt\scripts')
from da import r
from d65 import OPS, LEN, dis
def w(a): f=a-0xC00000; return r[f]|r[f+1]<<8
def b(a): return r[a-0xC00000]
STOP={0x00,0x02,0x42,0xDB}
class Map:
    def __init__(s, inside): s.seen={}; s.exits=collections.defaultdict(set); s.callers=collections.defaultdict(set); s.ij=[]; s.bad=set(); s.inside=inside; s.work=[]; s.src={}; s.tables={}
    def add(s,pc,m,x,fn=None,why=''):
        if fn is None: fn=(pc,m,x)
        s.work.append((pc,m,x,(),fn)); s.src.setdefault(pc,why)
    def ins(s,pc,m,x):
        op=b(pc); mn,mode=OPS[op]; L=LEN[mode]
        if mode=='immM': L=1 if m else 2
        if mode=='immX': L=1 if x else 2
        v=int.from_bytes(r[pc-0xC00000+1:pc-0xC00000+1+L],'little') if L else 0
        return op,mn,mode,L,v
    def table(s,base,bank):
        if (base,bank) in s.tables: return s.tables[(base,bank)]
        out=[]; a=base; lo=0x10000
        while a<lo and len(out)<200:
            t=w(bank|a)
            if t<0x20 or t>=0xFFF0 or not s.inside(bank|t): break
            out.append(t); a+=2
            if t>base and t<lo: lo=t
        s.tables[(base,bank)]=out; return out
    def run(s):
        while s.work:
            pc,m,x,stk,fn=s.work.pop()
            while True:
                if not s.inside(pc): break
                k=(pc,m,x); st=s.seen.setdefault(k,set())
                if fn in st or len(st)>25: break
                st.add(fn)
                op,mn,mode,L,v=s.ins(pc,m,x); bank=pc&0xFF0000; nx=bank|((pc+1+L)&0xFFFF)
                if op in STOP: s.bad.add(pc); break
                if mn=='REP': m=0 if v&0x20 else m; x=0 if v&0x10 else x
                elif mn=='SEP': m=1 if v&0x20 else m; x=1 if v&0x10 else x
                elif mn=='PHP': stk=stk+((m,x),)
                elif mn=='PLP':
                    if stk: m,x=stk[-1]; stk=stk[:-1]
                if len(stk)>6: stk=stk[-6:]
                # task registration: LDY #addr ; JSR 015B in bank C3
                if bank==0xC30000 and mn=='JSR' and mode=='abs' and v in(0x015B,0x018A) and b(pc-3)==0xA0:
                    t=w(pc-2); s.add(bank|t,1,0,why='task %06X'%pc)
                if mode=='rel':
                    t=bank|((nx+(v-256 if v>127 else v))&0xFFFF)
                    if mn=='BRA': pc=t; continue
                    s.work.append((t,m,x,stk,fn))
                elif mn=='BRL': pc=bank|((nx+(v-65536 if v>32767 else v))&0xFFFF); continue
                elif mn=='JMP' and mode=='abs': pc=bank|v; continue
                elif mn=='JML' and mode=='long':
                    pc=v; continue
                elif mode=='(abs,x)' and mn in('JMP','JSR'):
                    for t in s.table(v,bank):
                        if mn=='JMP': s.work.append((bank|t,m,x,stk,fn))
                        else: s.add(bank|t,m,x,why='tbl %06X'%pc)
                    if mn=='JMP': break
                elif mn in('JMP','JML'): s.ij.append((pc,mode,v)); break
                elif mn in('JSR','JSL'):
                    t=(bank|v) if mode=='abs' else v
                    if s.inside(t):
                        g=(t,m,x); s.callers[g].add((nx,stk,fn)); s.src.setdefault(t,'call %06X'%pc)
                        if g not in s.exits: s.exits[g]=set(); s.work.append((t,m,x,(),g))
                        o=list(s.exits[g])
                        if not o: break      # come back when the exit is known
                        for q in o[1:]: s.work.append((nx,q[0],q[1],stk,fn))
                        m,x=o[0]
                elif mn in('RTS','RTL','RTI'):
                    if (m,x) not in s.exits[fn]:
                        s.exits[fn].add((m,x))
                        for c in list(s.callers[fn]): s.work.append((c[0],m,x,c[1],c[2]))
                    break
                pc=nx
    def flush(s):       # calls that never return a known exit: assume caller m/x
        n=0
        for g,c in list(s.callers.items()):
            if not s.exits[g]:
                s.exits[g].add((g[1],g[2])); n+=1
                for q in c: s.work.append((q[0],g[1],g[2],q[1],q[2]))
        s.run(); return n
    def lines(s,lo,hi):
        a=lo; out=[]
        pcs=collections.defaultdict(list)
        for (pc,m,x) in s.seen:
            if lo<=pc<hi: pcs[pc].append((m,x))
        return pcs
