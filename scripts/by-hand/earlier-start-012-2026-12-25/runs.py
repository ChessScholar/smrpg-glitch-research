# longest stretch without a break for every pair of presets saved at one block (camera, height, facing, menu bytes taken as equal), N without the swap flag, O with it
from ff import D
free=set(range(0x3D4,0x3F0))|{0x3CF,0x40A,0x3C0,0x3C1}|set(range(0x401,0x406))
best={}
for n,a in D.items():
    if a[0x452]>>2&1: continue
    for m,b in D.items():
        if not b[0x452]>>2&1 or int(m)>21: continue
        x=[c for c in range(0x3C7,0x452) if a[c]!=b[c] and c not in free]; e=[0x3C6]+x+[0x452]
        r=max((q-p,p+1,q) for p,q in zip(e,e[1:])); best.setdefault(n,[]).append((r[0],m,hex(r[1]),hex(r[2]),a[0x4C5]!=b[0x4C5],a[0]!=b[0]))
for n in best: print(n,sorted(best[n],reverse=True)[:2])
