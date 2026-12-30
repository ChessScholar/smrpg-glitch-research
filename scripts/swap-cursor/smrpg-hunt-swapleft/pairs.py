# cheapest press counts: (first flag by an event hosted in an easy room) + (second flag by an event hosted there or in the final Keep entrance), both swaps in one menu visit
import sys,pickle,glob
sys.path.insert(0,'.')
import io,contextlib,itertools
from collections import defaultdict
with contextlib.redirect_stdout(io.StringIO()):
    import srch2 as Q
H=Q.H; acc=Q.acc; L=acc.L; M=Q.M
def hostmap(rooms):
    h=defaultdict(list)
    for l in rooms:
        for ev,how in acc.hosts(l).items():
            if how!='npc':
                for c in acc.closure(ev): h[c].append('%03X %s'%(l,how))
    return h
def shows(h):
    d={}
    for ev in h:
        x=[]
        for o,r in acc.dec(ev):
            if r[0]==0xF2 and len(r)>2:
                w=r[1]|r[2]<<8; ob=(w>>9)&0x3F
                if w&0x8000 and ob>=20: x.append((w&0x1FF,ob-20))
        if x: d[ev]=x
    return d
bit=Q.bit
def opts(A,D,F):
    """list of (flag name, s, c, ev) for one menu room"""
    m=M[A]; out=[]
    for ev,x in D.items():
        for c in {rm//64 for rm,_ in x}:
            y=[(rm%64*2,o) for rm,o in x if rm//64==c]
            for s in Q.src:
                g={(m[0x80*s+k]|m[0x80*s+k+1]<<8)+o for k,o in y}
                for n,v in F.items():
                    if v in g: out.append((n,s,171+c,ev))
    return out
def walk(ops):
    """fewest cursor moves for the swaps in order, each in either direction; row starts at 0"""
    best=(9**9,None)
    for dirs in itertools.product((0,1),repeat=len(ops)):
        r=0; t=0; p=[]
        for (s,c),d in zip(ops,dirs):
            a,b=(s,c) if d==0 else (c,s); t+=abs(a-1-r)+abs(a-1-(b-3)); p.append((a,b,a-1,b-3)); r=b-3
        if t<best[0]: best=(t,p)
    return best
if __name__=='__main__':
    D1=shows(H); hk=hostmap([0x1DC,0x1DD]); D2=shows(hk); F1={'7070.7':bit((0x7070,7))}; F2={'7070.5':bit((0x7070,5))}; res=[]
    for A in Q.easy:
        if A not in M: continue
        a=opts(A,D1,F1); b=opts(A,D1,F2)+opts(A,D2,F2)
        for x in a:
            for y in b:
                for o in ([x,y],[y,x]):
                    if x[2]==y[2] and x[1:3]!=y[1:3]: continue
                    w=walk([z[1:3] for z in o]); res.append((w[0],'%03X %s'%(A,L[A][:26]),x,y,w[1]))
    res.sort(key=lambda z:z[0]); seen=set(); n=0
    for z in res:
        k=(z[0],z[2],z[3])
        if k in seen: continue
        seen.add(k); print(z); n+=1
        if n>12: break
    k=res[0]; print('rooms with the best pair',[z[1] for z in res if z[2:4]==k[2:4]][:40])
