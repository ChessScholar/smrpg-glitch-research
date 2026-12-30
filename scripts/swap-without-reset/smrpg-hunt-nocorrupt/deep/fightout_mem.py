# walked animation commands that STORE to fixed 7E / 7F addresses (operand type 1 / 2), grouped by address
from fightout_walk import b,L,src
import re,collections
w=lambda a:b[a]|b[a+1]<<8
H=[w(0x20D31+2*k) for k in range(0xE7)]
ST={}
for k,h in enumerate(H):
    e=sorted(x for x in H if x>h)[0] if any(x>h for x in H) else h+0x80
    c=b[0x20000+h:0x20000+e]
    if b'\x20\xA6\x29' in c: ST[k]='S' if b'\x87\xEA' in c else 'r'
print('ops using address routine:',{'%02X'%k:v for k,v in ST.items()})
g=collections.defaultdict(list)
for o in L:
    op=b[o]
    if ST.get(op)=='S':
        t=b[o+1]>>4
        if t in(1,2,11,12): g[({1:'7E',2:'7F',11:'00',12:'40'}[t],w(o+2))].append((o,op))
for k in sorted(g): print(k[0]+':%04X'%k[1],len(g[k]),['%06X:%02X'%x for x in g[k][:4]],src(g[k][0][0])[:70])
