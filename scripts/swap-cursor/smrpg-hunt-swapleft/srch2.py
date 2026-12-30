import sys,pickle,glob,json
sys.path.insert(0,'.')
import acc
from collections import defaultdict
t=sys.argv[1]; M={}
for f in glob.glob('../out/rooms_%s_*.pkl'%t): M.update({k:v[1] for k,v in pickle.load(open(f,'rb')).items()})
print(t,'rooms dumped',len(M))
L=acc.L
BAD=('Volcano','Nimbus','Factory','Bean','Monstro','Land\'s End','Seaside','CREDITS','Belome Temple','Sunken','Keep','Sea,','Star Hill','Culex','Marrymore','dummy','during','before','Scene','Booster Hill','Hidden','Casino','Smithy')
easy=[r for r in sorted(acc.rooms) if not any(x in L[r] for x in BAD)]
print('easy rooms',len(easy))
H=defaultdict(list)   # event -> [(room,how)]
for l in easy:
    for ev,how in acc.hosts(l).items():
        if how!='npc':
            for c in acc.closure(ev): H[c].append(('%03X'%l,how,ev))
SH={}
for ev in H:
    x=[]
    for o,r in acc.dec(ev):
        if r[0]==0xF2 and len(r)>2:
            w=r[1]|r[2]<<8; ob=(w>>9)&0x3F
            if w&0x8000 and ob>=20: x.append((w&0x1FF,ob-20))
    if x: SH[ev]=x
print('hosted SHOW events',len(SH))
def cost(s,c):
    f=lambda a,b_:(a-1)+abs(a-1-(b_-3)) if a>=1 and b_>=3 else 9999
    return min(f(s,c),f(c,s))
def bit(a): return (a[0]-0x6D20)*8+a[1]
F={'70.7':bit((0x7070,7)),'70.5':bit((0x7070,5))}
best=defaultdict(list)
src=[s for s in range(3,256) if not(171<=s<=202) and not(243<=s<=248)]
for A in easy:
    if A not in M: continue
    m=M[A]
    for ev,x in SH.items():
        for c in {rm//64 for rm,_ in x}:
            y=[(rm%64*2,o) for rm,o in x if rm//64==c]
            for s in src:
                g=set()
                for k,o in y:
                    v=(m[0x80*s+k]|m[0x80*s+k+1]<<8)+o
                    g.add(v)
                h=tuple(n for n,v in F.items() if v in g)
                if h: best[h].append((cost(s,171+c),'%03X %s'%(A,L[A][:24]),s,171+c,ev,H[ev][:2]))
for h,v in best.items():
    v.sort(key=lambda z:z[0]); print('==',h,len(v))
    for z in v[:14]: print('  ',z)
