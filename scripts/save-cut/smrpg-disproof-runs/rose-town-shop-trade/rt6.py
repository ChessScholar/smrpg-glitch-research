"""shop -> town -> inn -> block, buttons only"""
from nav import *
import heapq,itertools
e=emu('JP'); e.load(pickle.load(open('../out/sold15.st','rb'))); e.step('',30)
def srch(goal,stop,cap,jump=False,step=16):
    c=itertools.count(); r=e.room(); H=[(0,next(c),e.save(),[])]; seen=set(); n=0; best=(9999,)
    D=('U','D','L','R','UL','UR','DL','DR')+(('UB','RB','LB','DB','URB') if jump else ())
    while H and n<cap:
        _,_,s,p=heapq.heappop(H)
        for d in D:
            e.load(s)
            if 'B' in d: e.step(d,8); e.step(d.replace('B',''),18); e.step('',14)
            else: e.step(d,step); e.step('',2)
            n+=1
            if e.room()!=r or e.iram[0x115]:
                e.step('',150)
                if e.room()==stop: settle2(e); print('reached',stop,e.pos(),len(p)+1); return True
                continue
            if ev(e): continue
            x,y,z=e.pos(); w=abs(x-goal[0])+2*abs(y-goal[1])+2*abs(z-goal[2])
            if w<best[0]: best=(w,e.save(),e.pos())
            q=(x//(step*5//8),y//(step*3//8),z//8)
            if q in seen: continue
            seen.add(q); heapq.heappush(H,(w+2*len(p),next(c),e.save(),p+[d]))
        if stop is None and best[0]<=2: break
    e.load(best[1]); print('best',best[0],best[2],'n',n); return stop is None
ok=srch((80,549,0),84,900) and srch((176,290,16),86,2000) and srch((208,104,40),96,2500,True,8) and srch((80,357,32),None,1500,True,8)
shot(e,'../out/rt6.png'); print(ok); pickle.dump(e.save(),open('../out/rt6.st','wb'))
