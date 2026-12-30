# from the state after the scene: walk everywhere near Peach's leftover object and press A in 4 directions; list every script that starts
from lab import *
from collections import deque
import time
e=Emu(CORE,os.path.join(OUT,'wed_patched.smc'),SYS); e.tag='JP'; st=pickle.load(open('../out/wed_end.st','rb')); e.load(st); T=time.time()
Q=deque([(st,())]); seen={(e.pos()[0]//8,e.pos()[1]//8)}; ev={}; n=0
def script(): return e.u16(e.iram,0x16E) if e.iram[0x16C]&15 else None
near=[]
while Q and time.time()-T<50:
    s,path=Q.popleft()
    for d in ('U','D','L','R','UL','UR','DL','DR'):
        e.load(s); e.step(d,8); n+=1; v=script(); p=e.pos()
        if e.room()!=154: ev.setdefault('room %03X'%e.room(),(path+(d,),p)); continue
        if v is not None: ev.setdefault(v,(path+(d,),p,'touch')); continue
        s2=e.save(); near.append((abs(p[0]-678)+abs(p[1]-599),p))
        e.step('A',3); e.step('',4)
        v=script()
        if v is not None: ev.setdefault(v,(path+(d,),p,'A'))
        k=(p[0]//8,p[1]//8)
        if k in seen: continue
        seen.add(k); Q.append((s2,path+(d,)))
print('positions',len(seen),'tries',n,'closest to her object',sorted(near)[:4]); print('scripts started:',{k:(len(v[0]),)+v[1:] for k,v in ev.items()})
pickle.dump(ev,open('../out/wed_ev.pk','wb'))
