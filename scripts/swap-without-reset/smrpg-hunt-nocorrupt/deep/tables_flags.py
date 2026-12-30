# totals behind the saved bit fields 40:2D20 (object shown), 3D80 (box taken), 3DA0 (tile mods), 3DB0 (solidity mods)
from tables_rooms import *
from tables_tilemods import tmods
def smods(n):
    s=D+u(D+u(D+0x3A)+2*n); e=D+u(D+u(D+0x3A)+2*n+2); out=[]
    while s<e:
        b0,b1,b2=r[s:s+3]
        if b1&0x80: w=h=1; L=4
        else: w=(b2&15)+1; h=(b2>>4)+1; L=3+w*h+((w*h+3)>>2)
        out.append((b0&0x7f,b1&0x7f,w,h,bool(b0&0x80),s)); s+=L
    return out,s==e
def objs(n):                      # C0:9870
    B=0x140000; s=B+u(0x148000+2*n); e=B+u(0x148002+2*n); a=b=0; L=[]
    if s==e: return 0,0,L,None
    part=r[s]; s+=1
    while s<e:
        t=r[s]>>4&3; k=(r[s]&15)+1; g=r[s:s+8]; s+=8
        for i in range(k): L.append((t,g,r[s:s+4])); s+=4; a+=1; b+=t==1
    return a,b,L,part
if __name__=='__main__':
    R=range(511)
    pt=[sum(1 for m in tmods(n)[0] if r[m[6]]&0x80) for n in R]; ps=[sum(1 for m in smods(n)[0] if m[4]) for n in R]
    print('saved tile mods',sum(pt),'of 128   saved solidity mods',sum(ps),'of 128   parse ok',all(smods(n)[1] for n in R))
    mis=[n for n in R if [bool(r[m[6]]&0x80) for m in tmods(n)[0]]!=sorted([bool(r[m[6]]&0x80) for m in tmods(n)[0]],reverse=True)]
    mis2=[n for n in R if [m[4] for m in smods(n)[0]]!=sorted([m[4] for m in smods(n)[0]],reverse=True)]
    print('rooms with saved mods not first',mis,mis2)
    o=[objs(n) for n in R]; print('objects',sum(x[0] for x in o),'bits, field ends at',(0x2ECC-0x2D20)*8,' boxes',sum(x[1] for x in o),'of 256')
    print('largest rooms',sorted(((x[0],n,x[3]) for n,x in enumerate(o)),reverse=True)[:10],nm(496))
    print('solidity mods largest',sorted(((m[2]*m[3],n,i) for n in R for i,m in enumerate(smods(n)[0])),reverse=True)[:5])
