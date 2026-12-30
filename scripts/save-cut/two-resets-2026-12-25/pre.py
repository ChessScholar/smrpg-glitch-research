# pick a one-time trade for 016 so that 012's repair trades stay short
from pl import *; from trade import *; import math
from collections import Counter
buy=[8,9,0xA,0x29,0x2A,0x2B,0x2C,0x61,0x64]; x,y=S['012'],S['016']
TA=table(x,buy,4,inn=0); TO=table(y,buy,4,inn=0); print('012 trades',len(TA),min(TA),max(TA),'| 016 trades',len(TO),min(TO),max(TO))
bob=Counter(int(round(128+59*math.sin(2*math.pi*k/64))) for k in range(64))  # height byte, 64-frame cycle, 45-BB hex as measured
base=Counter(); d=sum(x[:0x3C3])-sum(y[:0x3C3])
for c in range(0x3C3,0x453):
    base[(-d,c>0x3D4)]+=1
    if c!=0x3D4: d+=x[c]-y[c]
def score(e,obob=0x80):
    t=Counter()
    for (n,b),v in base.items():
        for q,w in (bob.items() if b else {0:64}.items()):
            T=n+e-(q-obob if b else 0); t[TA[T][0] if T in TA else 9]+=v*w/64/144
    return t
R=sorted(((-sum(v for k,v in score(e).items() if k<=4),sum(k*v for k,v in score(e).items()),v[0],e,v) for e,v in TO.items() if v[0]<=3),key=lambda q:(round(q[0],2),q[2],q[1]))
for r in R[:8]: print('covered %.0f%%, mean steps %.1f, 016 trade %+d %s'%(-100*r[0],r[1],r[3],r[4]),{k:round(100*v) for k,v in sorted(score(r[3]).items())})
