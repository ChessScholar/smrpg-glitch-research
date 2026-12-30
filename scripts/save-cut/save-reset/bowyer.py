# Early file from before Bowyer (party of 2) over a later file from after Bowyer: cuts after the party, before byte 45E ($706E)
from lib import slots
from run_pairs import pre
S=[(f[:3],f[4:24],d) for f,s,d in slots('saves/jp19') if s==0]
bit=lambda d,v,b:d[0x3F0+v-0x7000]>>b&1
for n,t,d in S[:18]: print(n,'%-20s'%t,'n%d'%d[0x3C2],'706E=%02X .4=%d  7083=%02X .6=%d  7043.0=%d 7062.2=%d'%(d[0x45E],bit(d,0x706E,4),d[0x473],bit(d,0x7083,6),bit(d,0x7043,0),bit(d,0x7062,2)))
def runs(e,l,A=0x3C8,B=0x45E):
    pe,pl=pre(e),pre(l);o=[];k=A
    while k<=B:
        D=pe[k]-pl[k];j=k
        while j<B and pe[j+1]-pl[j+1]==D:j+=1
        o.append((j-k+1,k,j,D));k=j+1
    return o
if __name__=='__main__':
    E=[x for x in S if x[2][0x3C2]==2 and not bit(x[2],0x706E,4)]; L=[x for x in S if bit(x[2],0x706E,4) and not bit(x[2],0x7062,2)]
    print('early',[x[0] for x in E],'late (no Bowser yet)',[x[0] for x in L])
    for l in L:
        for e in E:
            r=sorted(runs(e[2],l[2]),reverse=True)[:3]; print(e[0],'over',l[0],[(n,'%X-%X'%(a,b),D) for n,a,b,D in r])
    a,b=S[10][2],S[11][2]; print('010 vs 011 differ:',' '.join('%X:%02X>%02X'%(i,a[i],b[i]) for i in range(0x7FC) if a[i]!=b[i]))
