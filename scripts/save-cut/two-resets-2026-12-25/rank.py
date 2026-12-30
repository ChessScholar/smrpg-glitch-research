# one reset, Swap with no Bowser in the party. Odds = window / 16.64 ms, times the chance that the height byte fits (64-frame cycle, 45-BB hex)
from pl import *; import math
from collections import Counter
US=2.58; h=Counter(int(round(128+59*math.sin(2*math.pi*k/64))) for k in range(64)); hd=Counter()
for a,p in h.items():
    for b,q in h.items(): hd[a-b]+=p*q/4096
best=max(hd.values()); print('chance that two random jumps give one wanted height difference: %.1f%% on average need, best case %.1f%%'%(100*hd[0],100*best))
def nb(s): return 2 not in s[0x3C3:0x3C3+s[0x3C2]]
rows=[]
for a in S:
    for o in S:
        x,y=S[a],S[o]
        if not nb(x) or fl(x,0x7062,2) or not fl(y,0x7062,2): continue
        n=size(x); st=next(c for c in range(0x3C3,0x3C9) if (x[:c]+y[c:])[0x3C3:0x3C3+n]==x[0x3C3:0x3C3+n]); spot=x[0x3C9]==y[0x3C9] and x[0x3D1:0x3D4]==y[0x3D1:0x3D4]
        d=sum(x[:st])-sum(y[:st]); g=Counter()
        for c in range(st,0x453):
            if spot or c>=0x3E8: g[(d,c>0x3D4)]+=1
            if c not in (0x3D4,)+tuple(range(0x3D8,0x3E8)): d+=x[c]-y[c]      # camera bytes taken as equal (load and hop, no walk)
        for (dd,b),v in g.items(): rows.append((v*US/1000*(hd[0] if b else 1),v,a,o,-dd,b,spot))
rows.sort(reverse=True); seen=Counter(); k=0
for r in rows:
    if seen[r[2:4]]: continue
    seen[r[2:4]]+=1; k+=1; print('%2d. %s over %s: %d cuts %.3f ms, height %s, trade %+d, same spot %s, about 1 in %d'%(k,r[2],r[3],r[1],r[1]*US/1000,'1 in %d'%round(1/hd[0]) if r[5] else 'free',r[4],r[6],round(16.64/r[0])))
    if k>=12: break
