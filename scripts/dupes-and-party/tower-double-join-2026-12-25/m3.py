from route import *
def walk(e,goal,ok,cap=4000,step=12,secs=50):
    """best-first walk with buttons; fights and unwanted scripts are walls. ok(e)->True ends"""
    import time; T=time.time(); c=itertools.count(); r=e.room(); H=[(0,next(c),e.save())]; seen=set(); n=0; best=None
    while H and n<cap and time.time()-T<secs:
        _,_,q=heapq.heappop(H)
        for d in ('U','D','L','R','UL','UR','DL','DR','UB','ULB','URB','LB','RB'):
            e.load(q); e.step(d,step); n+=1
            if 'B' in d: e.step(d[:-1],16)
            if e.in_battle(): continue
            if ok(e): return True,n
            if e.room()!=r or ev(e) or e.iram[0x115]:
                for _ in range(30):
                    e.step('',10)
                    if ok(e): return True,n
                continue
            x,y,z=e.pos(); k=(x//10,y//6,z//8)
            if k in seen: continue
            seen.add(k); h=abs(x-goal[0])+2*abs(y-goal[1]); heapq.heappush(H,(h,next(c),e.save()))
            if best is None or h<best[0]: best=(h,(x,y,z))
    return False,n,best
if __name__=='__main__':
    r=Run(bytes(0x2000)); e=r.e; e.load(pickle.load(open('../out/m2_pass.st','rb'))); print(e.room(),e.pos())
    g=[(3,14),(19,25)][int(sys.argv[1])]; res=walk(e,ctr(g),lambda e:e.room()!=100 and e.room()<510); print(g,res,'room',e.room(),e.pos()); e.step('',200); print(e.room(),e.pos(),'map',e.wram[0xB]==0xC3,e.wram[0x9E5]); shot(e,'../out/m3_%s.png'%sys.argv[1]); pickle.dump(e.save(),open('../out/m3_%s.st'%sys.argv[1],'wb'))
