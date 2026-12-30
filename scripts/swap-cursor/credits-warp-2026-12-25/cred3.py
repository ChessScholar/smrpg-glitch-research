import sys,io,contextlib,pickle,glob
sys.argv=['x','JP']
with contextlib.redirect_stdout(io.StringIO()):
    import credsrch as C
from pairs import *
from collections import Counter
TG=C.TG; r={}
for f in glob.glob('../out/iram_JP_*.pkl'): r.update(pickle.load(open(f,'rb')))
r={R:x for R,x in r.items() if x[1]==0xC3}
W={}; stab={}
for v in range(0x80,0x100):
    i=24*(v&127); c=Counter(x[4][i]|x[4][i+1]<<8 for x in r.values()); w,n=c.most_common(1)[0]; W[v]=w; stab[v]=n/len(r)
print('unstable words:',['%02X %.2f'%(v,stab[v]) for v in W if stab[v]<.95])
av={v:{R:[s for s in range(3,251) if s!=226 and (x[2][s]==v or x[3][s]==v)] for R,x in r.items() if v in x[2][3:251] or v in x[3][3:251]} for v in W}
av={v:{R:s for R,s in d.items() if s} for v,d in av.items()}
# ops: easy rooms (floor/entry) plus the final Keep exit
EV={ev:C.full(ev) for ev in H_} if 0 else dict(C.EV)
for ev,h in hostmap([0x1DC,0x15E,0xDC]).items():
    x=C.full(ev)
    if x: EV[ev]=x; Q.H[ev]=Q.H.get(ev) or [(z,'','') for z in h]
ops=defaultdict(dict)
for A in Q.easy:
    if A not in r: continue
    m=M[A]
    for ev,x in EV.items():
        for c in {rm//64 for rm,_,_ in x}:
            y=[(rm%64*2,o,st) for rm,o,st in x if rm//64==c]
            for s in Q.src:
                hit={}
                for k,o,st in y:
                    for v,b in C.where.get((m[0x80*s+k]|m[0x80*s+k+1]<<8)+o,()):
                        h=hit.setdefault(v,[0,0]); q=1<<b
                        if st: h[0]|=q; h[1]&=~q
                        else: h[1]|=q; h[0]&=~q
                for v,(a,b) in hit.items(): ops[v].setdefault((a,b),[]).append((walk([(s,171+c)])[0],A,s,171+c,ev))
res=[]
for v in W:
    if stab[v]<.95 or not av[v]: continue
    fr={W[v]:[]}; seen=set(fr)
    for d in range(1,5):
        nx={}
        for w,p in fr.items():
            for (a,b),z in ops[v].items():
                w2=(w|a)&~b
                if w2 in seen: continue
                seen.add(w2); nx[w2]=p+[(a,b)]
                if (w2&0x1FF) in TG and w2&0x8000: res.append((d,'credits' in TG[w2&0x1FF],v,w2,p+[(a,b)]))
        fr=nx
        if len(seen)>60000: break
res.sort(key=lambda z:(not z[1],z[0]))
seen=set(); n=0
for d,c,v,w,p in res:
    if (v,w&0x1FF,d) in seen: continue
    seen.add((v,w&0x1FF,d)); n+=1
    if n>30: break
    print(d,'table swaps, index %02X in rooms'%v,['%03X:%s'%(R,s[:2]) for R,s in list(av[v].items())[:7]],'word %04X > %04X'%(W[v],w),TG[w&0x1FF])
    for q in p: 
        o=sorted(ops[v][q])[:3]; print('       bits +%04X -%04X'%q,[(z[0],'%03X %s'%(z[1],L[z[1]][:18]),z[2],z[3],z[4],Q.H[z[4]][:1]) for z in o])
print('#### full room lists')
def lst(v,q):
    d=defaultdict(set)
    for c,A,s,ch,ev in ops[v][q]: d[(c,s,ch,ev)].add(A)
    for k,a in sorted(d.items()): print('  %02X +%04X -%04X'%(v,*q),k,Q.H[k[3]][:3],' '.join('%03X'%x for x in sorted(a)))
for v,q in ((0x8C,(0x07F8,0)),(0x8C,(0xFF01,0)),(0xAF,(0,7)),(0xAF,(0xFF01,0)),(0xA8,(0xC,0)),(0xA8,(1,2))): lst(v,q)
print('8C full',av[0x8C],'AF',av[0xAF],'A8',av[0xA8])
