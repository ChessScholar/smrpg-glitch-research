"""get from the Mario's Pad save (slot 2 = before Bowser, slot 3 = after) to the save block at Tadpole Pond, best-first search with states; pickles states"""
import sys; WHO=sys.argv[1]; sys.argv=['x','1','1','LUL']
from cam3h import *
import heapq,itertools,pickle,time
T0=time.time(); c=open('../../smrpg-hunt-newgame/img/ez1.bin','rb').read(); F=c[0x800:0xFFE] if WHO=='N' else c[0x1000:0x17FE]
m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=F; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('',330); print('start',e.room(),e.pos())
def srch(tx,ty,rad=12,goal=None,cap=4000,step=16,wx=1,wy=1.3):
    r=e.room(); q=itertools.count(); x,y,_=e.pos(); H=[(0,next(q),e.save(),[])]; seen=set(); n=0; best=(9e9,)
    while H and n<cap and time.time()-T0<55:
        _,_,s,p=heapq.heappop(H); n+=1
        for d in ('R','L','U','D','UR','DR','UL','DL'):
            e.load(s)
            for i in range(step):
                e.step(d)
                if e.room()!=r or e.wram[0xB]!=0xC0: break
            if goal is not None and (e.room()==goal or (goal=='map' and e.wram[0xB]==0xC3)): return p+[d],n
            if e.room()!=r or e.wram[0xB]!=0xC0: continue
            x,y,z=e.pos(); 
            if goal is None and abs(x-tx)<=rad and abs(y-ty)<=rad: return p+[d],n
            k=(x//12,y//8,z//64)
            if k in seen: continue
            seen.add(k); h=wx*abs(x-tx)+wy*abs(y-ty); best=min(best,(h,x,y)); heapq.heappush(H,(h+len(p)*2,next(q),e.save(),p+[d]))
    return None,n,best,len(H)
sp=lambda:e.wram[0x9E5]
print('to the map',srch(304,400,goal='map')); e.step('',400); t='%02X'%sp()
for k in 'RDRADLA':
    e.step(k,5 if k!='A' else 3); e.step('',340 if k=='A' else 190); t+=' %s>%02X'%(k,sp())
print(t,e.room(),e.pos()); e.step('',100)
r=srch(890,586,goal=74); print('to 74',r,e.room()); e.step('',200); print(e.pos()); pickle.dump(e.save(),open('../out/tp74_%s.st'%WHO,'wb'))
r=srch(656,292); print('to the block',r,e.pos(),'%.0fs'%(time.time()-T0)); 
if r[0]: pickle.dump(e.save(),open('../out/tpb_%s.st'%WHO,'wb')); pickle.dump(r[0],open('../out/tpp_%s.pkl'%WHO,'wb'))
