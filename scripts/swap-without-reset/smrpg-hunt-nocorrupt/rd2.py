from rd import *
import rd, re
BADOP={0x00,0x02,0x42,0xDB,0xCB}
def straight(pc,m,x,n=14):          # plausibility: straight-line decode without BRK/COP/WDM/STP
    for _ in range(n):
        if not inrom(pc): return False
        f=pc-0xC00000; op=r[f]
        if op in BADOP: return False
        mn,mode=OPS[op]; L=LEN[mode]
        if mode=='immM': L=1 if m else 2
        if mode=='immX': L=1 if x else 2
        v=r[f+1] if L else 0
        if mn=='REP': m=0 if v&0x20 else m; x=0 if v&0x10 else x
        if mn=='SEP': m=1 if v&0x20 else m; x=1 if v&0x10 else x
        if mn in('RTS','RTL','RTI','JMP','JML','BRL','BRA'): return True
        pc+=1+L
    return True
cand=collections.Counter()
for m in re.finditer(rb'(?=[\x22\x5C]([\x00-\xFF][\x00-\xFF])([\xC0-\xC4\xC9]))',r[:0x50000]+r[0x90000:0xA0000],re.S):
    cand[m.group(2)[0]<<16|m.group(1)[0]|m.group(1)[1]<<8]+=1
def tbl(a,n): b=a&0xFF0000; return [b|w(a+2*i) for i in range(n)]
seeds=[(0xC00088,1,1),(0xC08002,1,1)]
seeds+=[(t,1,0) for t in tbl(0xC0C6A5,256)+tbl(0xC0EEB1,256)]
seeds+=[(t,0,0) for t in tbl(0xC0C6A5,256)+tbl(0xC0EEB1,256)]
seeds+=[(t,1,0) for t in tbl(0xC31862,9)]
def go(first):
    for pc,m,x in first:
        exits.setdefault((pc,m,x),set()); add(pc,m,x,U,(pc,m,x))
    run()
go(seeds); done=set(cand)
def size(): return len({k[0] for k in seen})
print('after tables',size())
# RAM-pointer constants: LDA/LDX #imm16 ; STA/STX to a pointer used by JMP (abs) / JSR (abs,x) in RAM
for rnd in range(4):
    new=[]
    ptrs=set()
    for p in ij.get('(abs)',()): ptrs.add(w(p+1))
    for p in ij.get('[abs]',()): ptrs.add(w(p+1))
    for (pc,m,x) in list(seen):
        f=pc-0xC00000; op=r[f]
        if op in (0xA9,0xA2,0xA0) and (m==0 if op==0xA9 else x==0):
            v=r[f+1]|r[f+2]<<8; n=r[f+3]; d=None
            if n in (0x8D,0x8E,0x8C): d=r[f+4]|r[f+5]<<8
            elif n in(0x85,0x86,0x84): d=r[f+4]
            elif n==0x8F: d=r[f+4]|r[f+5]<<8
            if d is not None and (d in ptrs or (d&0xFFF) in {q&0xFFF for q in ptrs}) and v>=0x20:
                for mx in ((1,0),(0,0)):
                    if straight(pc&0xFF0000|v,*mx): new.append((pc&0xFF0000|v,)+mx); break
    new=[s for s in new if s not in exits]
    n0=size(); go(new); print('round',rnd,'ptrs',[hex(p) for p in sorted(ptrs)][:30],'new seeds',len(new),'size',size())
# raw JSL/JML targets not yet reached
miss=[(t,c) for t,c in cand.items() if not any((t,m,x) in seen for m in(0,1) for x in (0,1))]
ok=[(t,c) for t,c in miss if (c>=2) and straight(t,1,0,20)]
print('raw targets',len(cand),'unreached',len(miss),'plausible with 2+ sites',len(ok)); go([(t,1,0) for t,c in ok]); print('size',size())
c=collections.Counter(p>>16 for p in {k[0] for k in seen}); print({hex(k):v for k,v in c.items()},'BRK hits',len(brk))
print({k:len(v) for k,v in ij.items()})
for k,v in ij.items(): print(k,['%06X:%s'%(p,r[p-0xC00000:p-0xC00000+3].hex()) for p in sorted(v)][:50])
pickle.dump((dict(seen),stores,exits),open('../out/rd2.pk','wb'))
