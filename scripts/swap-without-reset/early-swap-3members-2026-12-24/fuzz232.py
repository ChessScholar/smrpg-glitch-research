# random buttons from the L232 arrival point. Oracle: Mario inside the ev2448 trigger cells for more than 2 frames, or past them, with no script running. args: tag seconds seed
import sys,pickle,os,random,time
from lab import *
t,sec,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rnd=random.Random(seed)
e=emu(t); e.load(pickle.load(open(os.path.join(OUT,t+'_L232.st'),'rb'))); e.step('',40); s=e.save()
def inside(x,y): return any(abs(x-cx)/16+abs(y-cy)/8<0.9 for cx,cy in ((512,304),(528,296)))
eps=ev=out=far=0; worst=0; menus=0; t0=time.time(); odd=[]; zmax=0; best=999
while time.time()-t0<sec:
    e.load(s); eps+=1; run=0; hist=[]
    for k in range(60):
        r=rnd.random()
        if r<.12: b,n=rnd.choice('XXSEA'),rnd.randint(1,4)
        else:
            b=rnd.choice(('U','U','U','UL','UR','L','R','D','UL',''))+rnd.choice(('','Y','Y'))+('B' if rnd.random()<.4 else ''); n=rnd.randint(1,14)
        hist.append((b,n)); stop=False
        for _ in range(n):
            e.step(b,1)
            if e.wram[0xB]==0xC3: menus+=1
            if e.room()!=232: out+=1; stop=True; break
            x,y,z=e.pos(); a=e.iram[0x16C]&15
            if a:
                if y<313: ev+=1; stop=True; break
                continue
            zmax=max(zmax,z); best=min(best,y)
            run=run+1 if inside(x,y) else 0; worst=max(worst,run)
            if run>2 or y<290: far+=1; odd.append((run,(x,y,z),list(hist))); stop=True; break
        if stop: break
print(t,'seed',seed,'episodes',eps,'frames',e.frame,'event fired',ev,'left room',out,'menu frames',menus,'max frames in trigger with no event',worst,'zmax',zmax,'ymin free',best,'PAST TRIGGER',far); [print(o) for o in odd[:3]]
