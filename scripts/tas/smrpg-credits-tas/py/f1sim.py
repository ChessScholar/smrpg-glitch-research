step=lambda s:((s+1)*0x3D09)&0xFFFF
for s in (0x31A0,0xB474,0x3FC8,0x8BAC,0x7200,0xAB7E): print('%04X>%04X'%(s,step(s)),end=' ')
print()
import itertools
def adv(s,n):
    for _ in range(n): s=step(s)
    return s
# state: seed before the per-frame call of frame f
def turn(s,f,b5,off,nen,gap):
    """from frame f (seed before its call) to the enemy rolls; returns ok, seed, frame of next menu"""
    hit=b5+15; ex={hit:3}
    for k in (40,42,44,46,48): ex[hit+k]=1
    rolls=[hit+off+3*i for i in range(nen)]; end=(rolls[-1] if rolls else hit)+gap; vals=[]
    while f<end:
        s=step(s)
        for _ in range(ex.get(f,0)): s=step(s)
        if f in rolls:
            s=step(s); vals.append(s)
            if s>=0x5556: return False,s,f,vals
        f+=1
    return True,s,f,vals
if __name__=='__main__':
    T=[(131,3,19),(134,2,21),(140,1,22)]; M=[30,29,29]
    print('movie',turn(0x1140,4757,4826,131,3,19))
    r=turn(0x1140,4757,4826,131,3,19); r2=turn(r[1],r[2],5032,134,2,21); print(r2); r3=turn(r2[1],r2[2],5234,140,1,22); print(r3)
    best=[]
    for w1 in range(0,60):
        a=turn(0x1140,4757,4757+M[0]+w1,*T[0])
        if not a[0]: continue
        for w2 in range(0,60-w1):
            b=turn(a[1],a[2],a[2]+M[1]+w2,*T[1])
            if not b[0]: continue
            for w3 in range(0,60-w1-w2):
                c=turn(b[1],b[2],b[2]+M[2]+w3,*T[2])
                if c[0]: best.append((w1+w2+w3,w1,w2,w3,c[2])); break
    best.sort(); print(best[:12])
