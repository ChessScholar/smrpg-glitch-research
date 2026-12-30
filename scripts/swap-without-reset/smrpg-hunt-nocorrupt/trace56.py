# follow every event script and report which values can sit in the object-number bytes $70A8-$70AB when a command is aimed through them.
# value = (kind, offset): 'C' constant, 'T' the touched object, 'S9'.. stale byte from before this event, 'Vxxxx' a script word set elsewhere, '?' not followed
import sys,time,collections,multiprocessing as mp
import wm
from wm import D,homes
AD={}
KEEP={0x12,0x13,0x14,0x15,0x16,0x17,0x0B,0x0C}
for i,ops in D.items():
    for k,o in enumerate(ops): AD.setdefault(o['off'],(i,k))
def add(v,n,m=0xFFFF): return v if v[0]=='?' else (v[0],(v[1]+n) if v[0]!='C' else (v[1]+n)&m)
def explore(i0,cap=int(sys.argv[1]) if len(sys.argv)>1 else 6000):
    st0=(i0,0,(),(),(('A8',('T',0)),('R',('?',0))))
    seen=set(); q=[st0]; res=collections.defaultdict(set); full=False
    while q:
        s=q.pop()
        if s in seen: continue
        seen.add(s)
        if len(seen)>cap: full=True; break
        ev,k,calls,loops,mem=s
        ops=D.get(ev)
        if not ops or k>=len(ops): 
            if calls: q.append((calls[-1][0],calls[-1][1],calls[:-1],loops,mem))
            continue
        o=ops[k]; b=bytes.fromhex(o['raw']); op=b[0]; M=dict(mem); R=M.get('R',('?',0))
        def rd(x): return M.get('%02X'%x,('S%02X'%x,0) if x in (0xA9,0xAA,0xAB) else ('T',0) if x==0xA8 else ('?',0))
        def wr(x,v):
            if 0xA8<=x<=0xAB:
                M['%02X'%x]=(v[0],v[1]&0xFF) if v[0]=='C' else v; res[('W',x,ev)].add(M['%02X'%x])
        def rw(n): return M.get('W%02X'%n,('V%04X'%(0x7000+2*n),0))
        def ww(n,v):
            if n in KEEP: M['W%02X'%n]=v if v[0]=='C' or abs(v[1])<=64 else ('?',0)
        nxt=[(ev,k+1)]; c2,l2=calls,loops
        if 0x10<=op<=0x13: res[(ev,k,op)].add(rd(0xA8+op-0x10))
        elif op==0xA8: wr(0xA0+b[1],('C',b[2]))
        elif op==0xA9: wr(0xA0+b[1],add(rd(0xA0+b[1]),b[2]))
        elif op==0xAA: wr(0xA0+b[1],add(rd(0xA0+b[1]),1))
        elif op==0xAB: wr(0xA0+b[1],add(rd(0xA0+b[1]),-1))
        elif op==0xB4: R=rd(0xA0+b[1])
        elif op==0xB5: wr(0xA0+b[1],R)
        elif op==0xAC: R=('C',b[1]|b[2]<<8)
        elif op==0xAD: n=b[1]|b[2]<<8; R=add(R,n-65536 if n&0x8000 else n)
        elif op==0xAE: R=add(R,1)
        elif op==0xAF: R=add(R,-1)
        elif op==0xBA: R=rw(b[1])
        elif op==0xBB: ww(b[1],R)
        elif op==0xB0: ww(b[1],('C',b[2]|b[3]<<8))
        elif op==0xB1: n=b[2]|b[3]<<8; ww(b[1],add(rw(b[1]),n-65536 if n&0x8000 else n))
        elif op==0xB2: ww(b[1],add(rw(b[1]),1))
        elif op==0xB3: ww(b[1],add(rw(b[1]),-1))
        elif op==0xBC: ww(b[2],rw(b[1]))
        elif op==0xBD: x,y=rw(b[1]),rw(b[2]); ww(b[1],y); ww(b[2],x)
        elif op in (0xB6,0xB7,0xB8,0xB9,0xC3,0xC4,0xC5,0xC6,0xC9,0xCA,0xCB) or (op==0xFD and len(b)>1 and 0xB0<=b[1]<=0xB7): R=('?',0)
        elif op==0xD4: l2=loops+((ev,k+1,b[1]),)
        elif op==0xD7 and loops:
            e1,k1,n=loops[-1]
            if n>0: nxt=[(e1,k1)]; l2=loops[:-1]+((e1,k1,n-1),)
            else: l2=loops[:-1]
        elif op in (0xD0,0xD1):
            t=(b[1]|b[2]<<8)&0xFFF
            if op==0xD1 and len(calls)<3: c2=calls+((ev,k+1),)
            nxt=[(t,0)]
        elif op in (0xD2,0xD3):
            t=AD.get((o['off']&0xFF0000)|b[1]|b[2]<<8)
            if op==0xD3 and len(calls)<3: c2=calls+((ev,k+1),)
            nxt=[t] if t else []
        elif op in (0xFE,0xFF):
            nxt=[calls[-1]] if calls else []; c2=calls[:-1]
        elif o['cond']:
            for t in o['cond']:
                a=AD.get(t[0]); cc=t[1]
                take=None
                if cc[0]=='var' and 0x70A8<=cc[1]<=0x70AB and cc[3]=='==':
                    v=rd(cc[1]-0x7000)
                    if v[0]=='C': take=(v[1]==cc[4])
                if take is True: nxt=[a] if a else []
                elif take is None and a: nxt=nxt+[a]
        M['R']=R; m2=tuple(sorted(M.items()))
        if any(abs(v[1])>60 and v[0]!='C' for a,v in M.items() if a in ('A8','A9','AA','AB')): res[(ev,k,op)].add(('GROWS',0)); continue
        for n in nxt: q.append((n[0],n[1],c2,l2,m2))
    return i0,dict(res),full
if __name__=='__main__':
    T=time.time(); use={i for i,ops in D.items() if any(0x10<=o['op']<=0x13 or o['raw'][:4] in ('b508','b509','b50a','b50b') or (o['op'] in (0xA8,0xA9,0xAA,0xAB) and 8<=int(o['raw'][2:4],16)<=11) for o in ops)}
    # start only from events something really starts, plus every event holding such a command
    with mp.Pool(3) as p: out=p.map(explore,sorted(use if len(sys.argv)<3 else [int(x) for x in sys.argv[2].split(',')]),chunksize=1)
    big=[]; kinds=collections.defaultdict(set); fullc=[]
    W=collections.defaultdict(set)
    for i0,res,full in out:
        if full: fullc.append(i0)
        for key,vs in res.items():
            if key[0]=='W':
                for v in vs: W[key[1]].add((v,key[2]))
                continue
            for v in vs:
                if v[0]=='C': 
                    if not 0x14<=v[1]<=0x2F and v[1]>7: big.append((i0,key,v))
                elif v[0]=='T':
                    if v[1]>0: big.append((i0,key,v))
                else: kinds[v[0]].add((key[0],key[1],v[1]))
    print('events followed',len(out),'%d s'%(time.time()-T),'hit the state cap:',fullc)
    print('constants outside 14-2F, or touched object plus something:'); [print('  ',x) for x in sorted(set(big))[:40]]
    for a in sorted(kinds): print(a,len(kinds[a]),sorted(kinds[a])[:24])
    for x in sorted(W):
        c=[(v[1],e) for v,e in W[x] if v[0]=='C']; print('   constants 30 and up:',sorted({('%02X'%a,e) for a,e in c if a>=0x30})[:20]); o=collections.defaultdict(set)
        for v,e in W[x]:
            if v[0]!='C': o[v].add(e)
        print('writes to $70%02X: constants up to %02X'%(x,max(c)[0] if c else 0),sorted(c)[-4:],{k:sorted(v)[:8] for k,v in sorted(o.items())})
