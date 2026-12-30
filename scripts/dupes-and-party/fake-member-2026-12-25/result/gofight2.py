# BUTTONS ONLY: explore from the fake-member state until a battle starts; keeps the full input log
from fm import *
import random, json
t,seed=sys.argv[1],int(sys.argv[2]); r=random.Random(seed); e=emu(t); T=time.time(); src=os.path.join(OUT,'stop_%s_064.st'%t); e.load(pickle.load(open(src,'rb')))
cell=lambda:(e.room(),e.pos()[0]//40,e.pos()[1]//40); A={cell():[e.save(),[],0]}; rooms={e.room():0}
D=['U','D','L','R','UL','UR','DL','DR']
while time.time()-T<40:
    k=min(r.sample(list(A),min(6,len(A))),key=lambda c:(A[c][2]+5*(sum(1 for x in A if x[0]==c[0])>25))); A[k][2]+=1; sv,log,_=A[k]; e.load(sv); L=[]
    for _ in range(r.randint(2,6)):
        d=r.choice(D); n=r.randint(8,45); b=r.random()<.25
        for i in range(n): e.step(d+('B' if b and i<14 else ''))
        L.append((d,n,int(b)))
        if e.wram[0xB]==0xC2: break
        for i in range(12):                                   # talk/doors/map: clear any text or fade
            if controllable(e): break
            e.step('A' if i%3==2 else '',2); e.step('',20); L.append(('wait/A' if i%3==2 else 'wait',22,0))
        c=cell()
        if e.wram[0xB]==0xC0 and controllable(e) and c not in A:
            A[c]=[e.save(),log+L[:],0]
            if c[0] not in rooms: rooms[c[0]]=round(time.time()-T); print(t,seed,'new room %03X'%c[0],'at',rooms[c[0]],'s',flush=True)
    if e.wram[0xB]==0xC2:
        print(t,seed,'BATTLE in room %03X'%k[0],'party',party(e),'steps',len(log+L),round(time.time()-T),'s',flush=True)
        pickle.dump(e.save(),open(os.path.join(OUT,'fight_%s_%d.st'%(t,seed)),'wb')); json.dump(log+L,open(os.path.join(OUT,'fight_%s_%d.json'%(t,seed)),'w')); break
print(t,seed,'cells',len(A),'rooms',['%03X'%x for x in rooms],round(time.time()-T),'s')
