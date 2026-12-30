from lab import *
def objs(e): return {k:[e.u16(e.bwram,0x2000+0x60*k+i)>>4 for i in (0,2,4)] for k in range(0,28)}
if __name__=='__main__':
    e=emu('JP'); s=state('JP',29); e.load(s); e.step('',30); shot(e,'../out/s0.png'); print(e.pos(),objs(e))
    for d in ('L','R','U','D','UL','UR','DL','DR'):
        e.load(s); t=[]
        for _ in range(12): e.step(d,8); t.append(e.pos())
        print(d,t,hex(e.room()),e.flag(0x7076,0))
    e.load(s); e.setpos(224,778,0); e.step('',20); shot(e,'../out/s1.png'); print(e.pos()); s1=e.save()
    e.step('B',1)
    for i in range(16): e.step('',1); print(e.pos()[2],e.flag(0x7076,0),end=' ')
