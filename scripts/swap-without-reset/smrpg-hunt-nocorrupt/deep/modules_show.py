# modules_show.py START-END ... : prints mapped C3 code compactly with correct m/x; '*' = more than one m/x state
import pickle,sys,collections
from modules_lib import *
seen,src,tb=pickle.load(open('modules_c3map.pk','rb'))
P=collections.defaultdict(set)
for (pc,m,x) in seen: P[pc].add((m,x))
M=Map(lambda a:True)
def show(lo,hi):
    a=lo; out=[]
    while a<=hi:
        if a not in P: 
            n=a
            while n<=hi and n not in P: n+=1
            out.append('  -- %04X-%04X not mapped: %s'%(a&0xffff,(n-1)&0xffff,r[a-0xC00000:min(n,a+16)-0xC00000].hex())); a=n; continue
        s=sorted(P[a]); m,x=s[-1] if len(s)==1 else s[0]
        t=dis(r,a,1,m,x,out=1); L=t[:7]+t[21:]
        if a in src: L='\n'+L+'   ; <- '+src[a]
        out.append(L.replace('C3:','',1).replace('$C3','$')+('  *%s'%s if len(s)>1 else ''))
        a+=1+M.ins(a,m,x)[3]
    # join short lines
    print('\n'.join(out))
for q in sys.argv[1:]:
    lo,hi=q.split('-'); show(0xC30000|int(lo,16),0xC30000|int(hi,16)); print('=====')
