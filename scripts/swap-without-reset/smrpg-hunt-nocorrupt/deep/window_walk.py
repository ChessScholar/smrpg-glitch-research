# abstract walk of S-CPU field code: tracks m, x, data bank, small constant stack. Reports stores by bank.
import sys,re,struct,pickle
from window_dis import r,one
STO={'STA','STX','STY','STZ','INC','DEC','ASL','LSR','ROL','ROR','TSB','TRB'}
BK={0xC0,0xC9,0xDD}
BAD=[]
def tbl(a,n,b=0xC0): return [(b<<16)|struct.unpack_from('<H',r,((b-0xC0)<<16)+a+2*i)[0] for i in range(n)]
JT={0xC03CEA:tbl(0xC64F,0x2B),0xC03EA2:tbl(0xC6A5,256)}
# find all JMP/JSR (abs,x) tables lazily: read entries until a value looks out of range
def table(a,op):
    b=(a>>16)-0xC0; t=struct.unpack_from('<H',r,(a&0x3FFFFF)+1)[0]; out=[]; lo=0x10000
    for i in range(256):
        p=t+2*i
        if p>=lo or p>0xFFFE: break
        v=struct.unpack_from('<H',r,(b<<16)+p)[0]
        if v<0x0100: break
        out.append(((b+0xC0)<<16)|v); 
        if v>t: lo=min(lo,v)
    return out
class W:
    def __init__(s): s.seen=set(); s.st={}; s.todo=[]; s.unk=[]; s.calls={}
    def add(s,a,m,x,d,A,stk): s.todo.append((a,m,x,d,A,stk))
    def run(s,lim=400000):
        while s.todo and len(s.seen)<lim:
            a,m,x,d,A,stk=s.todo.pop()
            while True:
                k=(a,m,x,d)
                if k in s.seen: break
                s.seen.add(k)
                if not 0xC00000<=a<=0xFFFFF0: break
                L,mn,arg,t=one(a,m,x); nA=None
                if mn in STO and arg and arg[0]!='#': s.st.setdefault((a),set()).add((mn,arg,d,m,x))
                if mn in('MVN','MVP'): s.st.setdefault(a,set()).add((mn,arg,d,m,x)); d2=int(arg.split('dst $')[1],16); d=d2; 
                if mn=='LDA' and arg.startswith('#'): nA=int(arg[2:],16)
                elif mn in('PHA','PHB','PHP','PHK','PHX','PHY','PHD','PEA','PEI','PER','STA','STX','STY','STZ','BIT','CMP','SEI','CLI','CLC','SEC','NOP','LDX','LDY','TAX','TAY','INX','INY','DEX','DEY','TSB','TRB'): nA=A
                if mn=='TDC': nA=0
                if mn=='PHB': stk=stk+(('b',d),)
                elif mn=='PHK': stk=stk+(('b',a>>16),)
                elif mn=='PHA': stk=stk+((('b',A if A is not None and m else None),) if m else (('w',A),))
                elif mn=='PHP': stk=stk+(('p',(m,x)),)
                elif mn in('PHX','PHY'): stk=stk+((('b',None),) if x else (('w',None),))
                elif mn in('PHD','PEA','PEI','PER'): stk=stk+(('w',int(arg[1:],16) if mn=='PEA' else None),)
                elif mn in('PLA','PLX','PLY','PLD','PLP','PLB'):
                    top=stk[-1] if stk else ('?',None); 
                    if mn=='PLB':
                        if top[0]=='w':
                            v=top[1]; stk=stk[:-1]+(('b',v>>8 if v is not None else None),); d=(v&255) if v is not None else None
                        else: d=(top[1] if top[1] is not None else 0x99) if top[0]=='b' else None; stk=stk[:-1]
                        if d is None: s.unk.append(a)
                    elif mn=='PLP': 
                        if top[0]=='p': m,x=top[1]
                        stk=stk[:-1]
                    elif mn=='PLA' and m and top[0]=='w': stk=stk[:-1]+(('b',None),)
                    elif mn=='PLA' and (not m) and top[0]=='b': stk=stk[:-2]
                    else: stk=stk[:-1]
                elif mn=='SEP': v=int(arg[2:],16); m|=(v>>5)&1; x|=(v>>4)&1; nA=A if A is None else A&255
                elif mn=='REP': v=int(arg[2:],16); m&=~(v>>5)&1; x&=~(v>>4)&1
                A=nA; stk=stk[-12:]
                if mn in('JSR','JSL'):
                    if t: 
                        tt=(a&0xFF0000)|(t&0xFFFF) if mn=='JSR' else t
                        if (tt>>16) in BK: s.add(tt,m,x,d,A,()); s.calls.setdefault(tt,set()).add(a)
                    elif arg.startswith('('):
                        for v in JT.get(a) or table(a,mn): s.add(v,m,x,d,None,())
                elif mn in('BPL','BMI','BVC','BVS','BCC','BCS','BNE','BEQ'): s.add(t,m,x,d,A,stk)
                elif mn in('BRA','BRL') or (mn in('JMP','JML') and t): 
                    a=t; 
                    if (a>>16) not in BK: break
                    continue
                elif mn=='JMP' and arg.endswith(',x)'):
                    for v in JT.get(a) or table(a,mn): s.add(v,m,x,d,None,stk)
                    break
                elif mn in('RTS','RTL','RTI','JMP','JML','STP','BRK'): break
                a+=L
if __name__=='__main__':
    w=W()
    for a in (0xC002C3,0xC00283,0xC002A2): w.add(a,1,0,0,None,())
    for i in range(16): w.add(tbl(0x83AE,16)[i],1,0,0,None,())
    for v in tbl(0xC845,256): w.add(v,1,0,0x99,None,())  # FD commands, bank set by caller
    w.run(); print('instr',len(w.seen),'stores',len(w.st),'unknown PLB',len(set(w.unk)))
    pickle.dump((w.seen,w.st,w.unk,w.calls),open('window_walk.pk','wb'))
