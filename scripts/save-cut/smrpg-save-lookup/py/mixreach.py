# Every mix of two presets: which places could it reach that NEITHER file could? -> out/mixreach.txt
import sys,time
from multiprocessing import Pool
from why import *
P=[s for s in load() if s.kind=='preset']
BANS={3125}      # Kero Sewers pipe to the Land's End tunnel: Mario can't get up there (known)
def init(): banev(BANS)
def base(k): s=P[k]; L,W,_=reach(room(s.d),s.d[0x430:0x490]); return L,W
def job(a):
    i,j,B=a; N,O=P[i].d,P[j].d; out=[]
    cuts=[0x3C1,0x3C2]+[k+1 for k in range(0x430,0x490) if N[k]!=O[k]]; seen=set()
    for c in cuts:
        m=N[:c]+O[c:]; key=(room(m),bytes(m[0x430:0x490]))
        if key in seen or key[0] not in NL: continue
        seen.add(key); L,W,_=reach(key[0],key[1]); X=L-B[i][0]-B[j][0]; Y=W-B[i][1]-B[j][1]
        if X or Y: out.append((i,j,c,key[0],len(X),tuple(sorted(X)),tuple(sorted(Y))))
    return out,len(seen)
if __name__=='__main__':
    t=time.time(); init()
    with Pool(15,init) as p:
        B=p.map(base,range(55)); R=[]; n=0
        for o,k in p.imap_unordered(job,[(i,j,B) for i in range(55) for j in range(55) if i!=j],chunksize=20): R+=o; n+=k
    print(n,'different mixes,',len(R),'reach somewhere new, %.0f s'%(time.time()-t))
    g={}
    for r in R: g.setdefault((r[5],r[6]),[]).append(r)
    with open(H+'/out/mixreach.txt','w',encoding='utf8') as f:
        for (X,Y),v in sorted(g.items(),key=lambda x:-len(x[0][0])):
            print(len(X),'rooms',len(v),'mixes',[ '%03d>%03d@%X'%(a[0],a[1],a[2]) for a in v[:5]],'|',', '.join('%X %s'%(x,rname(x)[:30]) for x in X[:8]),'| map:',[G['maps'][y] for y in Y],file=f)
