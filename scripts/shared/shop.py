from nav import *
def openshop(e,targets=((480,150),(496,170),(536,150))):
    """walk near the counter and press A until the shop menu opens"""
    for tx,ty in targets:
        s=e.save()
        nav(e,lambda e:abs(e.pos()[0]-tx)+abs(e.pos()[1]-ty)<=22,(tx,ty),maxn=160,jump=False)
        for d in ('R','UR','U','L','UL','D'):
            q=e.save(); e.step(d,8); e.step('A',3); e.step('',12)
            if e.iram[0x113]!=0xFF or mode(e)!=0xC0:
                for i in range(60):
                    if mode(e)==0xC3: e.step('',60); return True
                    pr(e,'A',2,18)
            e.load(q)
        e.load(s)
    return False
def closeshop(e):
    for i in range(30):
        if idle(e): return True
        pr(e,'B',3,30)
    return False
if __name__=='__main__':
    e=new(None); ld(e,'sroom'); print(mash(e,3000),e.pos()); png(e,'sh_a',2); sv(e,'sroom2')
    print(openshop(e),e.pos(),'%02X'%mode(e)); png(e,'sh_b',2); sv(e,'shop')
    pr(e,'D',2,20); png(e,'sh_c',2); pr(e,'A',2,50); png(e,'sh_d',2)
