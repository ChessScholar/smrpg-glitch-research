import sys; from pairs import *
# record words at the card, for every index byte the cursor range offers (still or slow blinking)
from nav import emu,openswap,OUT
import os
e=emu('JP'); e.load(pickle.load(open(os.path.join(OUT,'card_JP.st'),'rb'))); openswap(e); bw=bytes(e.bwram[:0x4000])
have=[0x80,0x88,0x90,0x99,0xA3,0xA5,0xB5,0xC0,0xC9,0xD2,0xD8,0xE0,0xE7,0xE9,0xEA,0xF0,0xF2,0xFB,0xFC,0xFF]
allv=list(range(0x80,0x100)); TG={0x1F9:'Yoster credits',0x1B9:'choir credits',0x1FA:'wedding credits',0x10D:'Nimbus credits',0x1F0:'Smithy fight',0x1FD:"Smithy's Pad"}
W0={v:bw[0x2F69+24*(v&127)]|bw[0x2F6A+24*(v&127)]<<8 for v in allv}; base={v:(0x6F69+24*(v&127)-0x6D20)*8 for v in allv}
where={}
for v in allv:
    for b in range(16): where.setdefault(base[v]+b,[]).append((v,b))
def full(ev):
    x=[]
    for o,r in acc.dec(ev):
        if r[0]==0xF2 and len(r)>2:
            w=r[1]|r[2]<<8; ob=(w>>9)&0x3F
            if ob>=20: x.append((w&0x1FF,ob-20,w>>15))
    return x
EV={ev:full(ev) for ev in H}; EV={k:v for k,v in EV.items() if v}; print('events',len(EV))
ops=defaultdict(dict)     # v -> {(set mask, clear mask): [(cost,A,s,c,ev)]}
for A in Q.easy:
    m=M[A]
    for ev,x in EV.items():
        for c in {rm//64 for rm,_,_ in x}:
            y=[(rm%64*2,o,st) for rm,o,st in x if rm//64==c]
            for s in Q.src:
                hit={}
                for k,o,st in y:
                    for v,b in where.get((m[0x80*s+k]|m[0x80*s+k+1]<<8)+o,()):
                        sc=hit.setdefault(v,[0,0]); bit_=1<<b
                        if st: sc[0]|=bit_; sc[1]&=~bit_
                        else: sc[1]|=bit_; sc[0]&=~bit_
                for v,(a,b) in hit.items(): ops[v].setdefault((a,b),[]).append((walk([(s,171+c)])[0],A,s,171+c,ev))
good=lambda w:(w&0x1FF) in TG and w&0x8000
print('index bytes with any usable write:',{'%02X'%v:len(ops[v]) for v in sorted(ops)})
if __name__=='__main__':
    for label,vs in (('available now',have),('any',allv)):
        found=[]
        for v in vs:
            L_=list(ops[v].items()); one=[((W0[v]|a)&~b,(a,b),z) for (a,b),z in L_]
            for w,k,z in one:
                if good(w): found.append((1,v,w,[min(z)]))
            if len(L_)<900:
                for w,k,z in one:
                    for (a,b),z2 in L_:
                        w2=(w|a)&~b
                        if good(w2) and not good(w) : found.append((2,v,w2,[min(z),min(z2)]))
        found.sort(key=lambda f:(f[0],sum(q[0] for q in f[3]))); print('==',label,len(found))
        for n,v,w,z in found[:12]: print('  ',n,'swaps, index %02X word %04X %s'%(v,w,TG[w&0x1FF]),'start %04X'%W0[v],[(q[0],'%03X %s'%(q[1],L[q[1]][:22]),q[2],q[3],q[4],H[q[4]][:1]) for q in z])
