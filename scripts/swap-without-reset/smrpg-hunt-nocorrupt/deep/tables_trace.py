# clean recursive disassembly of the JP field code (banks C0, C4, C9, DD) from the real entry points only.
# tracks M, X, data bank and direct page; writes one listing per bank to deep/../out? no: scratch dir given as argv[1]
import sys,pickle,collections
sys.path.insert(0,'C:/SMRPG/smrpg-hunt-nocorrupt/scripts')
from da import r
from d65 import OPS,LEN,file_off
OKB={0xC0,0xC4,0xC9,0xDD,0xC1,0xC2,0xC3}
STOPB={0xC1,0xC2,0xC3}                 # call targets here are noted, not followed
def w(a): f=a-0xC00000; return r[f]|r[f+1]<<8
U=None
TAB={}                                # manual table lengths: base(bank addr) -> n
def table(base,bank):
    k=bank|base
    if k in TAB: n=TAB[k]; return [w(k+2*i) for i in range(n)]
    out=[]; lo=0x10000; a=base
    while a<lo and len(out)<256 and a<0xFFFE:
        if any(bank|a==t and a!=base for t in STARTS): break
        t=w(bank|a)
        if t<0x20: break
        out.append(t); a+=2
        if t>base and t<lo: lo=t
    return out
STARTS=set()
seen=collections.defaultdict(set); lab=collections.defaultdict(set); exits={}; callers=collections.defaultdict(set); ij=set(); brk={}; ext=collections.defaultdict(set); tabs={}
work=[]
def flow(pc,m,x,db,dp,stk,fn,src): work.append((pc,m,x,db,dp,stk,fn,src))
def run():
    while work:
        pc,m,x,db,dp,stk,fn,src=work.pop()
        while True:
            bk=pc>>16
            if bk not in OKB or bk in STOPB: ext[pc].add(src); break
            st=(m,x,db,dp)
            if (st,fn) in seen[pc] or len(seen[pc])>40: break
            seen[pc].add((st,fn))
            f=pc-0xC00000; op=r[f]; mn,mode=OPS[op]; L=LEN[mode]
            if mode=='immM': L=1 if m else 2
            if mode=='immX': L=1 if x else 2
            v=int.from_bytes(r[f+1:f+1+L],'little') if L else 0; nx=((pc+1+L)&0xFFFF)|pc&0xFF0000; bank=pc&0xFF0000
            if op in(0,2,0x42,0xDB,0xCB): brk[pc]=src; break
            if mn=='REP': m=0 if v&0x20 else m; x=0 if v&0x10 else x
            elif mn=='SEP': m=1 if v&0x20 else m; x=1 if v&0x10 else x
            elif mn=='PHP': stk=stk+(('P',m,x),)
            elif mn=='PLP':
                if stk and stk[-1][0]=='P': m,x=stk[-1][1:]
                stk=stk[:-1]
            elif mn=='PHB': stk=stk+(('B',db),)
            elif mn=='PHK': stk=stk+(('B',bk),)
            elif mn=='PHD': stk=stk+(('D',dp),)
            elif mn=='PHA':
                if m and r[f-2]==0xA9: stk=stk+(('B',r[f-1]),)
                else: stk=stk+(('A',),)
            elif mn in('PHX','PHY','PEI','PER'): stk=stk+(('Z',),)
            elif mn=='PEA': stk=stk+(('D',v),) 
            elif mn=='PLB': db=stk[-1][1] if stk and stk[-1][0]=='B' else (stk[-1][1]&255 if stk and stk[-1][0]=='D' and stk[-1][1] is not None else U); stk=stk[:-1]
            elif mn=='PLD': dp=stk[-1][1] if stk and stk[-1][0]=='D' else U; stk=stk[:-1]
            elif mn=='TCD':
                if r[f-3]==0xA9 and not m: dp=r[f-2]|r[f-1]<<8
                elif r[f-5]==0xA9 and r[f-2]==0xC2: dp=U
                else: dp=U
            elif mn in('PLA','PLX','PLY'): stk=stk[:-1]
            elif mn in('MVN','MVP'): db=v&255
            if len(stk)>14: stk=stk[-14:]
            if mode=='rel' and mn!='BRA':
                t=(nx+(v-256 if v>127 else v))&0xFFFF|bank; lab[t].add(pc); flow(t,m,x,db,dp,stk,fn,pc)
            elif mn=='BRA': src=pc; pc=(nx+(v-256 if v>127 else v))&0xFFFF|bank; lab[pc].add(src); continue
            elif mn=='BRL': src=pc; pc=(nx+(v-65536 if v>32767 else v))&0xFFFF|bank; lab[pc].add(src); continue
            elif mn=='JMP' and mode=='abs': src=pc; pc=bank|v; lab[pc].add(src); continue
            elif mn=='JML' and mode=='long': src=pc; pc=v; lab[pc].add(src); continue
            elif mn=='JMP' and mode=='(abs,x)':
                tb=table(v,bank); tabs[bank|v]=(tb,pc)
                for t in tb: lab[bank|t].add(pc); flow(bank|t,m,x,db,dp,stk,fn,pc)
                break
            elif mn in('JMP','JML'): ij.add(pc); break
            elif mn in('JSR','JSL'):
                if mode=='abs': ts=[bank|v]
                elif mode=='long': ts=[v]
                else: ts=[bank|t for t in table(v,bank)]; tabs[bank|v]=(ts,pc)
                outs=set()
                for t in ts:
                    lab[t].add(pc)
                    if (t>>16) not in OKB or (t>>16) in STOPB: ext[t].add(pc); outs.add((m,x)); continue
                    g=(t,m,x)
                    callers[g].add((nx,db,dp,stk,fn,pc)); exits.setdefault(g,set())
                    flow(t,m,x,db,dp,(),g,pc); outs|=exits[g]
                for o in outs: flow(nx,o[0],o[1],db,dp,stk,fn,pc)
                break
            elif mn in('RTS','RTL'):
                if fn is not None and (m,x) not in exits[fn]:
                    exits[fn].add((m,x))
                    for c in list(callers[fn]): flow(c[0],m,x,c[1],c[2],c[3],c[4],pc)
                break
            elif mn=='RTI': break
            src=pc; pc=nx
def seed(pc,m,x,db=0,dp=0):
    g=(pc,m,x); exits.setdefault(g,set()); lab[pc].add(0); flow(pc,m,x,db,dp,(),g,0)
if __name__=='__main__':
    out=sys.argv[1]
    for t in (0xC08376,0xC0EEB1,0xC0C6A5,0xC0C845): STARTS.add(t)
    TAB.update({0xC083AE:16,0xC0EE35:31,0xC0EE73:31,0xC06860:29,0xC0689A:10,0xC0FBCC:16,0xC0C8A5:0xD0,0xC40893:48,0xC408F3:17,0xC409B1:12,0xC0C6A5:256,0xC08376:28,0xC01AC0:8,0xC01AD0:8,0xC0C64F:27,0xC0C685:16})
    TAB[0xC0EEB1]=256; TAB[0xC0F0B1]=256
    for a in (0xC00000,0xC00002,0xC00283,0xC002A2,0xC00088,0xC08002,0xC0808F,0xC080AB): seed(a,1,0)
    run()
    # tables found: second pass stops tables at other tables' starts
    for a in tabs: STARTS.add(a)
    for d in (seen,lab,exits,callers,brk,ext): d.clear()
    ij.clear(); tb0=dict(tabs); tabs.clear()
    for a in (0xC00000,0xC00002,0xC00283,0xC002A2,0xC00088,0xC08002,0xC0808F,0xC080AB): seed(a,1,0)
    run()
    print('instructions',len(seen),collections.Counter(p>>16 for p in seen))
    print('BRK etc',['%06X<%06X'%(a,b) for a,b in sorted(brk.items())][:60])
    print('indirect',['%06X:%s'%(p,r[p-0xC00000:p-0xC00000+3].hex()) for p in sorted(ij)])
    for a,(t,p) in sorted(tabs.items()): print('table %06X n=%d used at %06X'%(a,len(t),p),' '.join('%04X'%(q&0xffff) for q in t)[:200])
    print('external',{'%06X'%a:['%06X'%z for z in s] for a,s in sorted(ext.items())})
    pickle.dump((dict(seen),dict(lab),tabs),open(out+'/trace.pk','wb'))
    for bk in (0xC0,0xC4,0xC9,0xDD):
        with open(out+'/L%02X.txt'%bk,'w') as g:
            last=None
            for pc in sorted(p for p in seen if p>>16==bk):
                f=pc-0xC00000; mn,mode=OPS[r[f]]; ss={s[0] for s in seen[pc]}
                m=min(s[0] for s in ss); x=min(s[1] for s in ss); mx=len({(s[0],s[1]) for s in ss})>1
                L=LEN[mode]
                if mode=='immM': L=1 if m else 2
                if mode=='immX': L=1 if x else 2
                v=int.from_bytes(r[f+1:f+1+L],'little') if L else 0
                if last is not None and pc!=last: g.write('  ......\n')
                if pc in lab: 
                    cs=[c for c in lab[pc]]; js=[c for c in cs if c and OPS[r[c-0xC00000]][0] in('JSR','JSL','JMP','JML') or c==0]
                    if js: g.write('\n; ---- %06X from %s\n'%(pc,' '.join('%06X'%c for c in sorted(js))[:200]))
                if mode in('imp','acc'): arg=''
                elif mode in('imm8','immM','immX'): arg='#$%0*X'%(2*L,v)
                elif mode=='rel': arg='$%04X'%((pc+2+(v-256 if v>127 else v))&0xFFFF)
                elif mode=='rell': arg='$%04X'%((pc+3+(v-65536 if v>32767 else v))&0xFFFF)
                elif mode=='mv': arg='src $%02X dst $%02X'%(v>>8,v&255)
                else: arg=mode.replace('dp','$%0*X'%(2*L,v)).replace('abs','$%0*X'%(2*L,v)).replace('long','$%0*X'%(2*L,v)).replace('sr','$%02X,s'%v)
                dbs=sorted({('??' if s[2] is None else '%02X'%s[2]) for s in ss}); dps=sorted({('??' if s[3] is None else '%04X'%s[3]) for s in ss})
                g.write('%s%04X %s %s%s\n'%('>' if pc in lab else ' ',pc&0xFFFF,mn,arg,('   ; B=%s D=%s'%(','.join(dbs)[:20],','.join(dps)[:20]) if (mode not in('imp','acc','rel','rell','immM','immX','imm8') and (dbs!=['00'] or dps!=['0000'])) else '')+('  MIX' if mx else '')))
                last=pc+1+L
