# most tiles one sprite shape puts in one draw group (JP): group size field is 6 bits (C0:6DAB)
import sys; sys.path.insert(0,r'C:\SMRPG\smrpg-hunt-nocorrupt\scripts')
from absfind import r
w=lambda a:r[a]|r[a+1]<<8
def tiles(a,base,end):
    n=0; y=a; g=0
    while y<end and g<400:
        g+=1; b=r[y]
        if b==0: return n
        f=b&3
        if f==2: n+=b>>4; y+=5; continue
        q=b&0xF0; k=2 if f else 1
        if q==0xF0: y+= (11 if f else 7)
        else: y+=3+k*sum(1 for i in range(4) if b&(0x80>>i))
        n+=1
    return None
R=[];bad=0;grid=0;tot=0
owner={}
for s in range(1024):
    a=0x250000+4*s; an=w(a+2); owner.setdefault(an,[]).append(s)
for an,ss in owner.items():
    p=0x252000+3*an
    if an>=1024: continue
    q=r[p]|r[p+1]<<8|(r[p+2]&0x3F)<<16
    if not 0x250000<=q<0x370000: continue
    L=w(q); mp=w(q+4); nm=r[q+7]
    if mp>=L or L>0x8000: bad+=1; continue
    for m in range(nm):
        v=w(q+mp+2*m); tot+=1
        if v==0xFFFF: continue
        if v&0x8000: grid+=1; continue
        t=tiles(q+v,q,q+L)
        if t is None: bad+=1; continue
        R.append((t,an,m,ss[:4]))
R.sort(key=lambda t:-t[0]); print(tot,'shapes',grid,'grid, bad',bad); print(R[:25])
