import junk; from junk import *
def setup(tag,n):
    e=emu(tag); e.load(state(tag,n)); sv=bytes(e.bwram[:0x2000]); e.load(state(tag,2)); random.seed(2)
    for k in range(5): e.wram[S+k*20+1]=1; e.wram[S+k*20+2]=0
    for i in range(0x2000): e.bwram[i]=sv[i]
    sc=sv[sv[0x7fe]*0x800+0xAF]; e.wram[S+0xAF]=0x77 if sc!=0x77 else 0x55
    return e,load_go(e)
def frames(e,st,fill,watch,nstep):
    """frame-by-frame log of watched bytes, and all memory snapshots near the end"""
    L=[]; os=e.step
    def step(b='',n=1):
        for _ in range(n): os(b,1); L.append((e.frame,e.in_battle(),tuple(mem(e)[r][i] for r,i in watch)))
    e.step=step; run(e,st,fill,1,nstep); e.step=os; return L
if __name__=='__main__':
    for tag,n,b,w,ns in(('JP',29,0x254F,0x306F,45),):
        e,st=setup(tag,n); W=[(2,b),(2,w)]+[(2,0x2540+i) for i in(0,1,2,3,4,5)]
        A=frames(e,st,[],W,ns);B=frames(e,st,[(2,b)],W,ns)
        for nm,L in(('normal',A),('junk',B)):
            p=None
            for x in L:
                q=(x[1],x[2][:2]); 
                if q!=p: print(nm,x[0],'bat',x[1],['%02X'%v for v in x[2]]); p=q
