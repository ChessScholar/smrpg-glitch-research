# Easiest trades for every 125 / 112+ point Swap pair -> out/swap_trades.txt
import sys
from multiprocessing import Pool
from swap import *
from trades import *
def pl(s): return s.key,plans(s.d,open_shops(s.step))
if __name__=='__main__':
    R=[r for r in pairs(modes='C') if r[0]>=112 and r[2].kind=='preset' and r[3].kind=='preset' or r[0]==125]
    seen=set(); R=[r for r in R if not ((r[2].key,r[3].key) in seen or seen.add((r[2].key,r[3].key)))]
    ss={s.key:s for r in R for s in r[2:4]}
    with Pool(15) as p: PL=dict(p.map(pl,ss.values()))
    out=[]
    for p,m,N,O,off,v in R:
        q=solve(N,O,off,PL[N.key],PL[O.key],top=2); out.append((p,q[0][0] if q else 99,N,O,off,v,q))
    out.sort(key=lambda x:(-x[0],x[1],max(x[2].step,x[3].step)))
    with open(H+'/out/swap_trades.txt','w',encoding='utf8') as f:
        for p,c,N,O,off,v,q in out:
            print('%d points new %s over old %s (%s) off %d'%(p,N.key,O.key,ptxt(party(N.d)),off),file=f)
            for x in q: print('    ',x,file=f)
    print(len(out),'pairs')
