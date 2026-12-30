# Cleaner code map: python iram_map.py sa1|scpu   (manual jump table sizes, no guessed garbage)
import sys,os,pickle,collections,re
sys.path.insert(0,r'C:\SMRPG\smrpg-hunt-nocorrupt\scripts')
from da import r
from d65 import OPS,LEN,file_off
here=os.path.dirname(os.path.abspath(__file__))
SIZES={0xC08376:28}
w=lambda a:r[a-0xC00000]|r[a-0xC00000+1]<<8
def norm(a):
    f=file_off(a); return None if f is None else 0xC00000+f
tabs={}
def table(tb,site):
    if tb in tabs: return tabs[tb]
    out=[]; n=SIZES.get(tb)
    if n: out=[w(tb+2*i) for i in range(n)]
    else:
        lo=0x10000; a=tb&0xFFFF; bank=tb&0xFF0000
        while a<lo and len(out)<256:
            t=w(bank|a)
            if t<0x40 or abs(t-(tb&0xFFFF))>0x4000: break
            out.append(t); a+=2
            if t>(tb&0xFFFF): lo=min(lo,t)
    tabs[tb]=out; print('table %06X from %06X n=%d %s'%(tb,site,len(out),['%04X'%t for t in out][:6])); return out
seen={}; exits={}; stores={}; ram=collections.Counter(); callers=collections.defaultdict(set); brk=set(); work=[]; dset={}
STO={'STA','STX','STY','STZ','INC','DEC','ASL','LSR','ROL','ROR','TSB','TRB','MVN','MVP'}
def push(pc,m,x,d,fn): work.append((pc,m,x,d,(),fn))
def run():
    while work:
        pc,m,x,d,stk,fn=work.pop()
        while True:
            f=pc-0xC00000
            if f<0 or f>=0x400000: break
            k=(pc,m,x,d); s=seen.setdefault(k,set())
            if fn in s or len(s)>40: break
            s.add(fn)
            op=r[f]; mn,mode=OPS[op]; L=LEN[mode]
            if mode=='immM': L=1 if m else 2
            if mode=='immX': L=1 if x else 2
            v=int.from_bytes(r[f+1:f+1+L],'little') if L else 0; nx=pc+1+L; bank=pc&0xFF0000
            if op in(0,2,0x42,0xDB): brk.add((pc,)+(fn or ())); break
            if mn in STO and mode!='acc': stores.setdefault((pc,m,x),[mn,mode,v,set(),set()])[3].add(d)
            if mn=='PLB':
                q=stk[-1] if stk else (None,)
                nb=q[1] if q[0] in('PHB','PHK','PHA','PEA') and len(q)>1 else -1
                d=(d[0],nb); 
                if q[0]=='PEA' and len(q)==3: stk=stk[:-1]+(('PEA',q[2]),)
                else: stk=stk[:-1]
            elif mn=='TCD':
                q=r[f-3:f]; d=((q[1]|q[2]<<8) if q[0]==0xA9 and not m else -1,d[1])
            elif mn=='PLD':
                d=(stk[-1][1] if stk and stk[-1][0]=='D' else -1,d[1]); stk=stk[:-1]
            elif mn=='REP': m=0 if v&0x20 else m; x=0 if v&0x10 else x
            elif mn=='SEP': m=1 if v&0x20 else m; x=1 if v&0x10 else x
            elif mn=='PHP': stk=stk+(('P',m,x),)
            elif mn=='PLP':
                if stk and stk[-1][0]=='P': m,x=stk[-1][1:]
                stk=stk[:-1]
            elif mn=='PHD': stk=stk+(('D',d[0]),)
            elif mn=='PHB': stk=stk+(('PHB',d[1]),)
            elif mn=='PHK': stk=stk+(('PHK',bank>>16),)
            elif mn=='PHA':
                if m: stk=stk+((('PHA',r[f-1]) if r[f-2]==0xA9 else ('PHA',)),)
                else: stk=stk+((('PEA',r[f-2],r[f-1]) if r[f-3]==0xA9 else ('PHA',)),)
            elif mn in('PHX','PHY','PEI','PER'): stk=stk+((mn,),)
            elif mn=='PEA': stk=stk+(('PEA',v&255,v>>8),)
            elif mn in('PLA','PLX','PLY'): stk=stk[:-1]
            elif mn in('MVN','MVP'): d=(d[0],v&255)
            if len(stk)>14: stk=stk[-14:]
            if mode=='rel' and mn!='BRA': work.append(((nx+(v-256 if v>127 else v))&0xFFFF|bank,m,x,d,stk,fn))
            elif mn=='BRA': pc=(nx+(v-256 if v>127 else v))&0xFFFF|bank; continue
            elif mn=='BRL': pc=(nx+(v-65536 if v>32767 else v))&0xFFFF|bank; continue
            elif mn=='JMP' and mode=='abs': pc=bank|v; continue
            elif mn=='JML' and mode=='long':
                t=norm(v)
                if t is None: ram[('JML',pc,v)]+=1; break
                pc=t; continue
            elif mn=='JMP' and mode=='(abs,x)':
                for t in table(bank|v,pc): work.append((bank|t,m,x,d,stk,fn))
                break
            elif mn in('JMP','JML'): ram[(mn+mode,pc,v)]+=1; break
            elif mn in('JSR','JSL'):
                if mode=='abs': ts=[bank|v]
                elif mode=='long':
                    t=norm(v); ts=[t] if t else []
                    if not t: ram[('JSL',pc,v)]+=1
                else: ts=[bank|t for t in table(bank|v,pc)]
                outs=set()
                for t in ts:
                    g=(t,m,x,d); callers[g].add((nx,stk,fn)); exits.setdefault(g,set()); outs|=exits[g]
                    work.append((t,m,x,d,(),g))
                if not ts: outs={(m,x,d)}
                for o in outs: work.append((nx,)+o+(stk,fn))
                break
            elif mn in('RTS','RTL'):
                if fn in exits and (m,x,d) not in exits[fn]:
                    exits[fn].add((m,x,d))
                    for c in list(callers[fn]): work.append((c[0],m,x,d,c[1],c[2]))
                break
            elif mn=='RTI': break
            pc=(nx&0xFFFF)|bank
if __name__=='__main__':
    which=sys.argv[1]
    S={'sa1':[(0xC08002,1,1,(0,0)),(0xC0808F,1,1,(0,0)),(0xC080AB,1,1,(0,0))],'scpu':[(0xC00004,1,0,(0,0)),(0xC0006D,1,0,(0,0)),(0xC00088,1,1,(0,0))]}[which]
    for s in S: exits[s]=set(); push(*s,s)
    run()
    pcs={k[0] for k in seen}
    print('size',len(pcs),{hex(k):v for k,v in sorted(collections.Counter(p>>16 for p in pcs).items())}); print('brk',[('%06X in %06X'%(b[0],b[1] if len(b)>1 else 0)) for b in sorted(brk)][:40])
    for k in sorted(ram): print(k[0],'%06X -> %06X'%k[1:],end='; ')
    print('\nD values',collections.Counter(k[3] for k in seen))
    pickle.dump((seen,stores,exits,dict(ram),dict(callers)),open(os.path.join(here,'iram_map_%s.pk'%which),'wb'))
