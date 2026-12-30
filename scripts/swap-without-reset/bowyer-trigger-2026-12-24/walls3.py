# step 2, full set, no repeated frames: every reachable spot x 8 directions x walk/run/run+jump at 0,4,8 (45 frames). Jump runs branch off the run; a run ends early once Mario stands still for 6 frames on the ground with no jump due.
from common import *
t,slot,sh,ns,sec=sys.argv[1],*map(int,sys.argv[2:6]); e=start(t,slot); base=free232(e,t); ck=Clock(sec); seen=set(); free=set(); hit=[]; res=collections.Counter(); ztop=0
def go(d,run,j,f0,snaps,tag):   # play frames f0..44; returns result
    global ztop
    last=None; still=0
    for f in range(f0,45):
        if f in snaps: snaps[f]=e.save()
        e.step(d+('Y' if run else '')+('B' if j is not None and j<=f<j+14 else ''),1); k,v=look(e)
        if k=='event': return v
        if k in('room','menu'): return k
        q=e.pos(); ztop=max(ztop,q[2]); free.add(q[:2])
        if k=='OUT': hit.append((tag,d,run,j,f,q,v)); return 'OUT'
        still=still+1 if q==last and q[2]==0 and (j is None or f>j+2) else 0; last=q
        if still>=6 and not any(x>f for x in snaps): return 'stuck'
    return 'still free'
for d in D8:
    for d2 in D8:
        for y in ('','Y'):
            for n in (2,4,6,8,12,16):
                e.load(base); L=None; s=0
                for f in range(60):
                    e.step((d if f<n else d2)+y,1)
                    if look(e)[0] in('event','room'): break
                    q=e.pos()[:2]; s=s+1 if q==L else 0; L=q; seen.add(q)
                    if f>n and s>5: break
st=sorted(seen); jobs=[(p,d) for p in st for d in D8]; random.Random(1).shuffle(jobs); jobs=jobs[sh::ns]; done=0
for p,d in jobs:
    if not ck.ok(): break
    def begin(): e.load(base); e.setpos(*p,0)
    begin(); res[go(d,False,None,0,{},p)]+=1
    begin(); sn={4:None,8:None}; res[go(d,True,None,0,sn,p)]+=1
    begin(); res[go(d,True,0,0,{},p)]+=1
    for j in (4,8):
        if sn[j] is None: res['same as run (ended before the jump)']+=1; continue
        e.load(sn[j]); res[go(d,True,j,j,{},p)]+=1
    done+=1
new=sorted(free-seen); print(t,'walls3 shard',sh,'starts',len(st),'start+direction pairs',done,'of',len(jobs),'%.0fs'%(time.time()-ck.t0),dict(res),'zmax',ztop,'| extra free spots',len(new)); [print('   hit',h) for h in hit[:5]]
pickle.dump((hit,new,sorted(seen)),open(os.path.join(OUT,'walls3_%s_%d.pkl'%(t,sh)),'wb'))
