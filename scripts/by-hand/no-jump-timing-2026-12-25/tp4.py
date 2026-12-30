"""walk to near the block at Melody Bay, save a state, list walkable spots around it, picture"""
import sys; WHO=sys.argv[1]; sys.argv=['x','1','1','LUL']
src=open('tp.py').read(); exec(src[src.index('from cam3h'):src.index("T0=time")]); T0=time.time()
from lab import shot
e.load(pickle.load(open('../out/tp74_%s.st'%WHO,'rb'))); e.step('R',80)
for i in range(400):
    e.step('A' if i%2==0 else '',12)
    if (e.iram[0x16C]&15)==0 and e.wram[0xB]==0xC0 and i>4: break
e.step('',30)
def bfs(tx,ty,rad,lim,near=None):
    r=e.room(); q=itertools.count(); H=[(0,next(q),e.save(),[])]; seen={}; t1=time.time()
    while H and time.time()-t1<lim:
        _,_,s,p=heapq.heappop(H)
        for d in ('R','L','U','D','UR','DR','UL','DL'):
            e.load(s); ev=0
            for i in range(16 if near is None else 5):
                e.step(d)
                if e.iram[0x16C]&15 or e.room()!=r or e.wram[0xB]!=0xC0: ev=1; break
            if ev: continue
            x,y,z=e.pos(); k=(x//12,y//8) if near is None else (x//4,y//3)
            if near is None and abs(x-tx)<=rad and abs(y-ty)<=rad: return p+[d]
            if near is not None and (abs(x-tx)>near or abs(y-ty)>near): continue
            if k in seen: continue
            seen[k]=(x,y,z); heapq.heappush(H,((abs(x-tx)+1.3*abs(y-ty) if near is None else 0)+len(p)*2,next(q),e.save(),p+[d]))
    return seen
r=bfs(656,270,16,30); print(WHO,'path',r if isinstance(r,list) else ('none',len(r),max(r.values())),e.pos()); e.step('',20); pickle.dump(e.save(),open('../out/tpn_%s.st'%WHO,'wb')); print('camera',e.u16(e.bwram,0x2120)/16,e.u16(e.bwram,0x2122)/16)
if WHO=='N':
    shot(e,'../out/tp4.png'); s=e.save(); v=bfs(656,270,0,20,near=70).values(); rows={}
    for x,y,z in v: rows.setdefault(y//6*6,[]).append(x)
    for y in sorted(rows): print(y,min(rows[y]),max(rows[y]),len(rows[y]))
