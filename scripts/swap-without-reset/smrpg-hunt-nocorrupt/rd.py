# recursive-descent disassembly of the JP ROM with M/X/DB tracking; lists every store that could reach BW-RAM 40:2000-3FFF
import sys, collections, pickle
from da import r
from d65 import OPS, LEN, file_off
sys.setrecursionlimit(100000)
CODE=[(0xC00000,0xC50000),(0xC90000,0xCA0000)]
def inrom(a): return any(lo<=a<hi for lo,hi in CODE)
def norm(a):                       # map to C0+ address
    f=file_off(a); return None if f is None else 0xC00000+f
def w(a): f=a-0xC00000; return r[f]|r[f+1]<<8
def l(a): f=a-0xC00000; return r[f]|r[f+1]<<8|r[f+2]<<16
seen={}      # (pc,m,x)->set of db values
exits={}     # func (pc,m,x)->set of (m,x)
stores={}    # pc -> (mn,mode,val,dbset)
ij=collections.defaultdict(set); brk=collections.Counter(); tables={}
U=None
def table(base,bank,pc):           # words at base until the table runs into its own first target
    if (base,bank) in tables: return tables[(base,bank)]
    out=[]; lo=0x10000; a=base
    while a<0xFFFE and a<lo and len(out)<512:
        t=w(bank|a)
        if t<0x20 and bank!=0xC00000: break
        if t in (0,0xFFFF): break
        out.append(t); a+=2
        if t>base and t<lo: lo=t
    tables[(base,bank)]=out; return out
work=[]; callers=collections.defaultdict(set)
def add(pc,m,x,db,fn): work.append((pc,m,x,db,(),fn))
def run():
    while work:
        pc,m,x,db,stk,fn=work.pop()
        while True:
            if not inrom(pc): break
            k=(pc,m,x); s=seen.setdefault(k,set()); key=(db,fn)
            if key in s: break
            if len(s)>60: break
            s.add(key)
            f=pc-0xC00000; op=r[f]; mn,mode=OPS[op]; L=LEN[mode]
            if mode=='immM': L=1 if m else 2
            if mode=='immX': L=1 if x else 2
            v=int.from_bytes(r[f+1:f+1+L],'little') if L else 0; nx=pc+1+L; bank=pc&0xFF0000
            if op==0: brk[pc]+=1; break
            if mn in('STA','STX','STY','STZ','INC','DEC','ASL','LSR','ROL','ROR','TSB','TRB','MVN','MVP') and mode not in('acc',):
                stores.setdefault(pc,[mn,mode,v,set()])[3].add(db)
            if mn=='REP': m=0 if v&0x20 else m; x=0 if v&0x10 else x
            elif mn=='SEP': m=1 if v&0x20 else m; x=1 if v&0x10 else x
            elif mn=='PHP': stk=stk+(('P',m,x),)
            elif mn=='PLP':
                if stk and stk[-1][0]=='P': m,x=stk[-1][1:]; stk=stk[:-1]
            elif mn=='PHB': stk=stk+(('B',db),)
            elif mn=='PHK': stk=stk+(('B',bank>>16),)
            elif mn=='PHA':
                p=r[f-2] if r[f-2]==0xA9 else None
                stk=stk+(('B',r[f-1]) if (m and r[f-2]==0xA9) else ('A',m),)
            elif mn in('PHX','PHY','PHD','PEI','PER'): stk=stk+(('Z',),)
            elif mn=='PEA': stk=stk+(('B',v>>8),('B',v&255))
            elif mn=='PLB':
                if stk and stk[-1][0]=='B': db=stk[-1][1]
                else: db=U
                stk=stk[:-1]
            elif mn in('PLA','PLX','PLY','PLD'): stk=stk[:-1]
            elif mn=='MVN' or mn=='MVP': db=v&255
            if len(stk)>12: stk=stk[-12:]
            if mode=='rel' and mn!='BRA':
                t=(nx+(v-256 if v>127 else v))&0xFFFF|bank; work.append((t,m,x,db,stk,fn))
            elif mn=='BRA': pc=(nx+(v-256 if v>127 else v))&0xFFFF|bank; continue
            elif mn=='BRL': pc=(nx+(v-65536 if v>32767 else v))&0xFFFF|bank; continue
            elif mn=='JMP' and mode=='abs': pc=bank|v; continue
            elif mn=='JML' and mode=='long':
                t=norm(v)
                if t is None: ij['JML?'].add(pc); break
                pc=t; continue
            elif mn=='JMP' and mode=='(abs,x)':
                for t in table(v,bank,pc): work.append((bank|t,m,x,db,stk,fn))
                break
            elif mn in('JMP','JML'): ij[mode].add(pc); break
            elif mn in('JSR','JSL'):
                ts=[]
                if mode=='abs': ts=[bank|v]
                elif mode=='long':
                    t=norm(v); ts=[t] if t else []
                    if not t: ij['JSL ram'].add(pc)
                else: ts=[bank|t for t in table(v,bank,pc)]
                outs=set()
                for t in ts:
                    g=(t,m,x); callers[g].add((nx,db,stk,fn,m,x))
                    if g not in exits: exits[g]=set()
                    work.append((t,m,x,db,(),g)); outs|=exits[g]
                if not ts: outs={(m,x)}
                if not outs: break
                outs=list(outs); 
                for o in outs[1:]: work.append((nx,o[0],o[1],db,stk,fn))
                m,x=outs[0]; pc=nx; continue
            elif mn in('RTS','RTL'):
                if fn is not None and (m,x) not in exits[fn]:
                    exits[fn].add((m,x))
                    for c in list(callers[fn]): work.append((c[0],m,x,c[1],c[2],c[3]))
                break
            elif mn in('RTI','STP'): break
            pc=(nx&0xFFFF)|bank
if __name__=='__main__':
    v=lambda a:r[a]|r[a+1]<<8
    print('vectors native',['%04X'%v(0x7FE4+2*i) for i in range(6)],'emu',['%04X'%v(0x7FF4+2*i) for i in range(6)])
    import re
    for reg in (0x2203,0x2205,0x2207,0x220C,0x220E,0x2224,0x2225,0x2235,0x2230,0x2231):
        print('%04X'%reg,[('%06X'%(0xC00000+m.start()),r[m.start()-3:m.start()].hex(),r[m.start()]) for m in re.finditer(b'[\x8D\x8E\x8C\x9C\x8F]'+re.escape(bytes([reg&255,reg>>8])),r[:0x50000]+r[0x90000:0xA0000])][:8])
