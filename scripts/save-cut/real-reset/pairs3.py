# both files saved with free block-bob phase (3D4 anywhere in 45..BB), nothing else edited: widest runs of passing cuts per pair
import re
src=open('pairs2.py').read().split('def runs')[0]; exec(src)
R=[]
for en,e in F:
    if e[0x3C2]>3 or e[0x452]>>2&1: continue
    for ln,l in F:
        if not l[0x452]>>2&1: continue
        base=(e[0x3D4]-l[0x3D4]); diff=sum(e[:0x3D5])-sum(l[:0x3D5]); d={}
        for k in range(0x3D5,0x453):
            need=base-diff                    # wanted (early 3D4 - late 3D4)
            if abs(need)<=0xBB-0x45: d.setdefault(need,[]).append(k)
            diff+=e[k]-l[k]
        for v,ks in d.items():
            r=m=1;end=ks[0]
            for a,b in zip(ks,ks[1:]):
                r=r+1 if b==a+1 else 1
                if r>m: m,end=r,b
            R.append((m,en,ln,'early-late %d'%v,'%X-%X'%(end-m+1,end),'party %d'%e[0x3C2]))
R.sort(reverse=True); print(len({(r[1],r[2]) for r in R}),'of',len({e[0] for e in F if e[1][0x3C2]<=3 and not e[1][0x452]>>2&1})*len([1 for n,l in F if l[0x452]>>2&1]),'pairs can pass'); print(*R[:5],sep='\n')
