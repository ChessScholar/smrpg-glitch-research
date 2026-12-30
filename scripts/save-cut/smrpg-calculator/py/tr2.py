from trade import *
S={0x6f:1,0x70:1,0x71:5,0x72:7,0x83:1,0x66:3,0x14:1}; Bu=[0x17,0x36,0x61,0x64,0x66,0x67,0x7f]
val=lambda a,i:(price[i]//2-i) if a=='sell' else (i-price[i])
A=[('sell',i) for i in S]+[('buy',i) for i in Bu]
res=[]
for n in range(1,7):
    for cb in itertools.combinations_with_replacement(A,n):
        kinds=len(set(cb))
        if kinds>3: continue
        if any(cb.count(('sell',i))>k for i,k in S.items()): continue
        if any(('sell',i) in cb and ('buy',i) in cb for i in S): continue
        T=sum(val(*x) for x in cb)
        if (T-105)%255: continue
        ns=sum(a=='sell' for a,i in cb); dc=sum(price[i]//2 if a=='sell' else -price[i] for a,i in cb)
        # needed: 255*(ns-nb) - ids.. + f(c2)-f(c1) == 360
        d=sum(255-i if a=='sell' else i-255 for a,i in cb)
        ok=[c for c in range(0,1000) if 0<=c+dc<=999 and d+f(c+dc)-f(c)==360]
        if ok: res.append((kinds,n,[(cb.count(x),x[0],nm[x[1]][1:]) for x in sorted(set(cb))],'coins change',dc,'O coins ok: %d values, %d..%d'%(len(ok),ok[0],ok[-1]), 115 in ok))
res.sort(key=lambda r:(r[0],r[1]))
for r in res[:30]: print(r)
print(len(res))
