# after running / after winning: where are the vines, can Mario climb to the next room?
from lab import *
import pickle,time
e=emu('JP'); b=e.bwram; T=time.time()
ob=lambda k:tuple((b[0x2000+96*k+i]|b[0x2001+96*k+i]<<8)>>4 for i in (0,2,4))
for n in ('bean0','bean_run1','bean_run2','bean_win1'):
    st=pickle.load(open('../out/%s.st'%n,'rb')); e.load(st); print(n,e.pos(),{k:(ob(k),'%02X'%b[0x2007+96*k]) for k in (8,9,10,11)},end=' ')
    best=0; res=None
    for dx in (0,-4,-8,-12,4):
        for dy in ('U','UL','L'):
            e.load(st); 
            if dx: e.step('L' if dx<0 else 'R',abs(dx))
            for k in range(40):
                e.step(dy+('B' if k%30<14 else ''),4); best=max(best,e.pos()[2])
                if e.room()!=379: res=(dx,dy,k*4,e.room()); break
            if res: break
        if res: break
    print('highest z',best,'left the room',res)
print('%d s'%(time.time()-T))
