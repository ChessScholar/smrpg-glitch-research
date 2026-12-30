# where do runs that end with no script stand? holds of 100 frames from real arrival, no position edits after the state
from common import *
t,slot=sys.argv[1],int(sys.argv[2]); e=start(t,slot); base=free232(e,t); seen=collections.Counter(); end=collections.Counter()
for d in D8:
    for d2 in D8:
        for y in ('','Y'):
            for n in (2,4,6,8,12,16):
                e.load(base); r=None
                for f in range(100):
                    e.step((d if f<n else d2)+y,1); k,v=look(e)
                    if k in('event','room'): r=(k,v); break
                    seen[e.pos()[:2]]+=1
                end[r or ('stand',)+e.pos()[:2]]+=1
xs=[p[0] for p in seen]; ys=[p[1] for p in seen]; print(t,'free spots',len(seen),'x',min(xs),max(xs),'y',min(ys),max(ys)); print('ends',end.most_common(12))
print('leftmost',sorted(seen)[:6],'topmost',sorted(seen,key=lambda p:p[1])[:6])
