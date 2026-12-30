import sys,bisect
from reach import *
import smrpg_static as S, os
R=S.Rom(os.path.dirname(H)+r'\smrpg-calculator\jp.sfc',H+r'\py\names.json')
ST=sorted((R.event_bounds(i)[1],i) for i in range(4096) if R.event_bounds(i)[2]>0)
def evof(a): return ST[bisect.bisect_right(ST,(a,9999))-1][1]
def chain(par,x):
    out=[]; last=None
    while x!=-1:
        k,v=INV[x]; t='%s%X'%(k,v) if k!='A' else 'ev%d'%evof(v)
        if k=='L': t+='('+rname(v)[:26]+')'
        if t!=last: out.append(t); last=t
        x=par[x]
    return ' < '.join(out)
def banev(es): BAN.clear(); BAN.update(i for i,(k,v) in enumerate(INV) if k=='A' and evof(v) in es)
if __name__=='__main__':
    P=[s for s in load() if s.kind=='preset']; ban=set(int(x) for x in sys.argv[2:])
    banev(ban)
    for k in map(int,sys.argv[1].split(',')):
        s=P[k]; L,W,par=reach(room(s.d),s.d[0x430:0x490]); print(s.key,len(L),chain(par,NL[0x89]) if 0x89 in L else 'no'); print()
