# step 3. L230 -> L232 through event 2433 with buttons held. FORCED: maze flag $7045.4 and the spot below the warp in L230. args: tag slot shard nshards seconds
from common import *
import smrpg_static as S, smrpg_events as E
t,slot,sh,ns,sec=sys.argv[1],*map(int,sys.argv[2:6]); R=S.Rom(ROMS[t]); e=start(t,slot); ck=Clock(sec); e.load(state(t,10))
q=[f for f in R.fields(227)[2] if any(o['op']==0x68 and int(o['raw'][2:4],16)==230 for o in E.decode_event(R,f['event'])[2])][0]
e.setpos(q['x']*32+16*(q['y']&1),q['y']*8,q['z']*16)
for k in range(300):
    e.step('',1)
    if e.room()==230: break
e.step('',200); assert e.room()==230; e.bwram[0x3045]=0x10; e.bwram[0x3046]=0; e.setpos(112,368,0); base=e.save()
ap=[('walk','U',99),('run','YU',99)]+[('run jump %d'%j,'YU',j) for j in (0,3,6,9,12)]
jobs=[(a,d,h) for a in ap for d in ['']+D8 for h in ('','Y','B','YB','tap')]; random.Random(2).shuffle(jobs); jobs=jobs[sh::ns]
res=collections.Counter(); hit=[]; land=collections.Counter(); wt=collections.Counter(); zf=0; done=0; nowarp=collections.Counter()
for (a,d,h) in jobs:
    if not ck.ok(): break
    e.load(base); ok=0
    for f in range(130):
        e.step(a[1]+('B' if a[2]<=f<a[2]+14 else ''),1)
        if e.room()==232: ok=1; break
        if f>4 and e.iram[0x16C]&15: break
    wz=e.pos()[2]; free=0; r='timeout'
    if not ok:          # script running, still in L230: go on with the held buttons
        pass
    for f in range(420):
        b=d+('Y' if h=='Y' else 'B' if h=='B' else 'YB' if h=='YB' else ('YB' if f%6<3 else 'Y') if h=='tap' else ''); e.step(b,1); k,v=look(e)
        if k=='room':
            if ok: r='left to room %s'%v; break
            continue
        ok=1
        if k=='menu': r='menu'; break
        if k=='event':
            if v in (2448,2436): r=v; break
            continue
        if e.iram[0x115]: continue
        if not free: land[e.pos()]+=1
        free+=1; zf=max(zf,e.pos()[2])
        if k=='OUT': r='OUT'; hit.append((a,d,h,f,e.pos(),v)); break
        if free>120: r='still free'; break
    if not ok: nowarp[a[0]]+=1; r='never warped'
    res[r]+=1; done+=1; wt[wz]+=1
print(t,'arrival shard',sh,'runs',done,'of',len(jobs),'%.0fs'%(time.time()-ck.t0),dict(res),'| first free spots',land.most_common(5),'| height at the warp',dict(wt),'| zmax once free',zf,'| no warp',dict(nowarp)); [print('   hit',x) for x in hit[:5]]
