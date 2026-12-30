# longest stretches where a late 5-member save N equals an early save O, inside 3C8..59C (cut must keep byte 59C old)
from sv import *
P={n:load(n)[1][:0x800] for n in range(55)}
def runs(N,O,lo=0x3C8,hi=0x59C):
    L=[]; st=lo
    for i in range(lo,hi):           # cuts st..i pass together when bytes st..i-1 equal
        if N[i]!=O[i]:
            L.append((i-st+1,st,i)); st=i+1
    L.append((hi-st+1,st,hi)); return sorted(L,reverse=True)
if __name__=='__main__':
    for o in (11,12,13,14,15):
        R=[]
        for n in range(16,55):
            R.append((runs(P[n],P[o])[0],n))
        R.sort(reverse=True); print('O=%03d'%o,' '.join('%03d:%d(%03X-%03X)'%(n,r[0],r[1],r[2]) for r,n in R[:14]))
    for n in (16,20,28,30,31): print('N=%03d O=015'%n,[ '%03X-%03X (%d)'%(a,b,l) for l,a,b in runs(P[n],P[15])[:6]])
