"""count.py LOGDIR : tries, hits and the other results per spread"""
import sys,glob,math
from collections import Counter,defaultdict
D=defaultdict(list); lost=0
for f in glob.glob(sys.argv[1]+'/g*.log'):
    for l in open(f):
        q=l.split()
        if len(q)<13 or q[0] in('lost','no'): lost+=1; continue
        D[q[1],q[2]].append(q)
def ci(h,n):   # 95% range of the rate (Wilson)
    p=h/n; z=1.96; m=(p+z*z/2/n)/(1+z*z/n); s=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 1/(m+s),1/max(m-s,1e-9)
for k in sorted(D,key=lambda k:(float(k[1]),float(k[0]))):
    R=D[k]; n=len(R); C=Counter(q[9] for q in R); h=C.get('HIT',0); K=[int(q[3]) for q in R]; on=sum((x-245)%64 in(0,1,2) for x in K); hh=[q for q in R if q[9]=='HIT' and (int(q[3])-245)%64 in(0,1,2)]
    print('gap %s ms, jump %s frames: %d tries, %d hits = 1 in %s (95%%: %.0f to %.0f)'%(k[0],k[1],n,h,'%.0f'%(n/h) if h else '-',*ci(h,n)),dict(C),'height 45: %.0f%%, hits there %d'%(100*on/n,len(hh)),'new cards',sum('newcard' in q for q in R),'emulator frames per try %.0f'%(sum(int([z for z in q[11:] if z!='newcard'][0]) for q in R)/n))
print('lines that are not tries',lost)
