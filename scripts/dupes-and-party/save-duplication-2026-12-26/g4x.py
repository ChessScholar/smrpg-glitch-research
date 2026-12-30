import sys
from g1x import *
def nearfight(e,seed,secs=45):
    random.seed(seed); ob=lambda e:{k:tuple((e.bwram[0x2000+0x60*k+j]|e.bwram[0x2001+0x60*k+j]<<8)//16 for j in (0,2)) for k in range(7,24)}
    t0=time.time()
    while time.time()-t0<secs:
        a=ob(e); e.step('',30); b=ob(e); x0,y0,_=e.pos(); mv_=[(abs(b[k][0]-x0)+abs(b[k][1]-y0),k) for k in a if a[k]!=b[k] and abs(a[k][0]-b[k][0])<60]
        if mv_:
            k=min(mv_)[1]; r=nav(e,lambda e:mode(e)==0xC2,b[k],maxn=60,jump=False)
            if mode(e)==0xC2: return True
            for i in range(60):
                x,y=ob(e)[k]; x0,y0,_=e.pos(); e.step(('R' if x>x0+2 else 'L' if x<x0-2 else '')+('D' if y<y0-2 else 'U' if y>y0+2 else ''),1)
                if mode(e)==0xC2: return True
        for i in range(3):
            d=random.choice(['U','D','L','R','UL','UR','DL','DR'])
            for j in range(random.randint(15,60)):
                e.step(d,1)
                if mode(e)==0xC2: return True
        if e.room()!=0x64 or mode(e)==0xC3: return False
    return False
if __name__=='__main__':
    s=int(sys.argv[1]); tag=sys.argv[2]; e=new(None); ld(e,'d_pass%d'%s)
    if nearfight(e,int(sys.argv[3])):
        a=allch(e); e.step('',250); png(e,'bt_%d_0'%s); q=fightA(e); calm(e); b=allch(e); print(tag,'EXP gained',{k:b[k][1]-a[k][1] for k in a},st(e),q,'%.0fs'%(time.time()-T)); sv(e,'d_pf%d_%s'%(s,sys.argv[3]))
    else: print(tag,'no fight',st(e)); png(e,'bt_%d_0'%s)
