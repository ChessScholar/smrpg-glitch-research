# offline: a Monstro Town save written over every preset. Longest stretch where the cut can sit (bytes equal, so the sum stays put), by what the cut keeps
from fs import *
N=open('../out/U_N.bin','rb').read(); ms=lambda n:'%.2f'%(n*0.002578)
rows=[]
for n in range(55):
    O=bytes(srm(n)); d=[i for i in range(0x7FC) if N[i]!=O[i]]; runs=[(a+1,b) for a,b in zip(d,d[1:]) if b-a>1]+[(a+1,a+1) for a in []]
    def best(lo,hi): 
        r=[(min(b,hi)-max(a,lo)+1,max(a,lo),min(b,hi)) for a,b in runs if min(b,hi)>=max(a,lo)]; return max(r) if r else (0,0,0)
    A=best(0xB5,0x3C0); F=best(0x440,0x4EF); Z=best(0x4F0,0x69C); rows.append((n,A,F,Z,O[0x452]>>2&1,O[0x3C2]))
    print('%03d'%n,'stats+items new, story old: %s ms at %X-%X'%(ms(A[0]),A[1],A[2]),'| inside story flags: %s ms at %X-%X'%(ms(F[0]),F[1],F[2]),'| after story flags: %s ms at %X-%X'%(ms(Z[0]),Z[1],Z[2]),'| Swap flag',rows[-1][4],'party size',O[0x3C2])
