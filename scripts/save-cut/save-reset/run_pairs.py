from lib import slots
from itertools import accumulate
S=[(f[:26],d) for f,s,d in slots('saves/jp19') if s==0]
E=[x for x in S if x[1][0x3C2]<=3 and not x[1][0x452]&4]; L=[x for x in S if x[1][0x452]&4]
A,B=0x3C3,0x452
def pre(d): return [0]+list(accumulate(d))
def runs(e,l):
    pe,pl=pre(e),pre(l); out=[];k=A
    while k<=B:
        D=pe[k]-pl[k]; j=k
        while j<B and pe[j+1]-pl[j+1]==D: j+=1
        out.append((j-k+1,k,j,D)); k=j+1
    return out
if __name__=='__main__':
    print(len(E),'early',len(L),'late',len(E)*len(L),'pairs')
    ex=[(n,a,b,en,ln) for en,e in E for ln,l in L for n,a,b,D in runs(e,l) if D%65536==0]
    print('exact, nothing changed:',len(ex)); [print('  ',n,hex(a),hex(b),en,'<-over-',ln) for n,a,b,en,ln in sorted(ex,reverse=True)[:8]]
    best=[(max(runs(e,l)),en,ln) for en,e in E for ln,l in L]
    w=sorted(b[0][0] for b in best); print('longest run per pair: min %d median %d max %d'%(w[0],w[len(w)//2],w[-1]))
    print('widest runs:'); [print('  ',n,hex(a),hex(b),'new-old',D,en,'|',ln) for (n,a,b,D),en,ln in sorted(best,reverse=True)[:10]]
    print('smallest change for a run of 30+ cuts:')
    c=sorted((abs(D),D,n,hex(a),hex(b),en,ln) for en,e in E for ln,l in L for n,a,b,D in runs(e,l) if n>=30)
    [print('  ',x[1:]) for x in c[:12]]
    print('016 Boosters Tower as the old file:')
    for en,e in E:
        r=sorted(runs(e,L[0][1]),reverse=True)[:3]; print('  %-26s'%en,[(n,hex(a),hex(b),D) for n,a,b,D in r])
