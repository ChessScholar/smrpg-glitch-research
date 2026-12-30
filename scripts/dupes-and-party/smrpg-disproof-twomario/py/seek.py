from explore import *
import heapq
def seek(e,tx,ty,want,tz=0,secs=20,w=1,zw=2,l=1,nz=0,c=20,h=20,seed=0,jump=True):
    """finds buttons to a room change (or 'map') with save states and leaves e there; e.log then holds only the buttons of that path"""
    rn=random.Random(seed); r0=e.room(); m0=e.mode(); s0=e.save(); t=time.time()
    goal=(lambda: e.mode()==0xC3) if want=='map' else (want if callable(want) else (lambda: e.room()==want and r0!=want))
    def play(p):
        for b,k in p:
            for i in range(k):
                e.r(b)
                if goal(): return 'goal'
                if e.in_battle() or e.mode()==0xC2: return 'bad'
                if e.room()!=r0 or e.mode()!=m0: return 'out'
    seen={}; k0=0; heap=[(0,0,s0,0)]
    while heap and time.time()-t<secs:
        _,_,st0,dep=heapq.heappop(heap); e.load(st0); x0,y0,z0=e.pos(); ds=DIRS[:]; rn.shuffle(ds)
        for d in ds:
            dx=('R' in d)-('L' in d); dy=('D' in d)-('U' in d); opts=[[(d+'Y',h)]]
            for q in opts:
                e.load(st0); r=play(q)
                if r is None:
                    x,y,z=e.pos(); mv=(x-x0)*dx+(y-y0)*dy*(2 if dx else 1)
                    if jump and q is opts[0] and len(opts)==1 and mv<h*1.2: opts+=[[('B'+d+'Y',16),(d+'Y',16)],[('B',10),('B'+d+'Y',12),(d+'Y',10)]]
                    for i in range(40):
                        if e.z()>>4==z and i>0: break
                        z=e.z()>>4; r=play([('',2)])
                        if r: break
                if r=='goal': return True
                if r: continue
                x,y,z=e.pos(); k=(x//c,y//c,z//8)
                if k in seen: continue
                seen[k]=1; k0+=1; heapq.heappush(heap,((abs(x-tx)+2*abs(y-ty)+zw*abs(z-tz))/32*w+dep*l+rn.random()*nz,k0,e.save(),dep+1))
    e.load(s0); return False
