# distinct sprite numbers per room = entries in the sprite list I-RAM $3490 + 12*n, count $3102 (C0:9C4A), 52 fit before the SA-1 stack page
from tables_rooms import *
from tables_flags import objs
NP=0x1DB800; POP=0x1DB000; PT=0x1DDE00
EXTRA={0:6,7:5,0xD:5,0x13:5,0x19:5}
def pack(part):
    b=r[PT+4*part:PT+4*part+4]; s=[]
    for v in b[1:]:
        k=v&7
        if k==2: s.append(0x5E)
        elif k==3: s.append(0x5F)
        elif k==4: s+= [0xC0,0xC1,0xC2,0xCA]
    return b,s
def spr(rec):
    a=NP+7*rec; return (r[a]|r[a+1]<<8)&0x3FF
def room_sprites(n):
    a,b,L,part=objs(n); S=[]
    def add(x):
        if x not in S: S.append(x)
        return S.index(x)
    pb,ps=pack(part or 0)
    order=ps[:]
    for x in ps: add(x)
    for x in range(7): add(x)       # Mario 0 + 6
    recs=[]
    for t,g,o in L:
        base=((g[3]|g[4]<<8)>>2)&0x3FF
        rec=base+(o[0]&7) if t==0 else base
        s=spr(rec)
        if s==0x3FF: recs.append((None,rec)); continue
        i=add(s); recs.append((i,s))
        if s in EXTRA:
            for k in range(1,EXTRA[s]+1): add(s+k)
        if s==0x31: add(0x32);add(0x33)
    return S,recs,part,pb
if __name__=='__main__':
    c=sorted(((len(room_sprites(n)[0]),n) for n in range(511)),reverse=True)
    print('sprite kinds at room load, most:',[(k,n,nm(n)[:36]) for k,n in c[:8]])
    ty=[r[POP+5*i:POP+5*i+5] for i in range(64)]
    for i in range(64): print(i,bytes(ty[i]).hex(),'sprite','%X'%(0xC0+(ty[i][0]&0x3F)) if ty[i][0]!=0xFF else 'none')
