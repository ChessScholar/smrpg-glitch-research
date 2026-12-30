# Rank every pair that turns on Swap without Bowser (3 or fewer members), one Reset -> out/swap_pairs.csv
import csv,sys,collections
from lib import *
def good(d): 
    n=d[0x3C2]; return d[0x452]>>2&1 and 1<=n<=3 and 2 not in d[0x3C3:0x3C3+n] and all(x<5 for x in d[0x3C3:0x3C3+n])
def pairs(cards=(),modes='ABC'):
    S=load(cards); out=[]
    for N in S:
        if N.d[0x452]>>2&1 and not good(N.d): continue            # new save already has Swap: its party holds Bowser
        for O in S:
            if N is O or not O.d[0x452]>>2&1: continue
            for m in modes:
                if m=='B' and (room(N.d),N.d[0x3C9:0x3D4])!=(room(O.d),O.d[0x3C9:0x3D4]): continue
                g=collections.defaultdict(list)
                for a,b,off in runs(N,O,m):
                    a2,b2=max(a,0x3C3),min(b,0x452)
                    if a2<=b2 and good(N.d[:a2]+O.d[a2:]): g[sgn(off)].append((a2,b2))
                for off,v in g.items(): out.append((sum(b-a+1 for a,b in v),m,N,O,off,v))
    out.sort(key=lambda x:(-x[0],max(x[2].step,x[3].step),abs(x[4]))); return out
if __name__=='__main__':
    R=pairs(); print(len(R),'pair stretches;',len({(r[2].key,r[3].key) for r in R}),'pairs')
    with open(H+'/out/swap_pairs.csv','w',newline='',encoding='utf8') as f:
        w=csv.writer(f); w.writerow('points ms odds_10ms mode new old off stretches party room_or_box latest'.split())
        for p,m,N,O,off,v in R: w.writerow([p,'%.2f'%ms(p),round(odds(v[0][0],v[-1][1])*(v[-1][1]-v[0][0]+1)/p),m,N.key,O.key,off,' '.join('%X-%X'%x for x in v),ptxt(party(N.d)[:3]),'box' if m=='C' else rname(room(N.d)),max(N.step,O.step)])
    for m in 'ABC':
        c=collections.Counter(r[0] for r in R if r[1]==m); print(m,sorted(c.items(),reverse=True)[:10])
        k=0; seen=set()
        for p,mm,N,O,off,v in R:
            if mm!=m or k>=14: continue
            k+=1; print('  ',p,'new',N.key,'old',O.key,'off',off,' '.join('%X-%X'%x for x in v),ptxt(party(N.d)),'| latest',max(N.step,O.step))
