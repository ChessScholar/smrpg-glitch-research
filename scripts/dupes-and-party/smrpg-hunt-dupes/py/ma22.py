from join import *
from smrpg_static import cell_center
import rt1; from rt1 import buy,sellone,coins,bag,closeshop
rt1.GOODS=[96,99,102,103,37,38,76,84]
def shopMK(e):
    to(e,0x2F); calm(e); a=cell_center(15,19); b=cell_center(14,19); print(st(e),'counter',a,b)
    for (tx,ty) in (b,a):
        p=nav(e,lambda e:abs(e.pos()[0]-tx)+abs(e.pos()[1]-ty)<=40,(tx,ty),maxn=300,jump=False); print('near',bool(p),e.pos())
        for d in ('U','UR','UL','R','L','D'):
            q=e.save(); e.step(d,8); e.step('A',3); e.step('',12)
            if e.iram[0x113]!=0xFF or mode(e)!=0xC0:
                for i in range(60):
                    if mode(e)==0xC3: e.step('',60); return True
                    if e.iram[0x113]==0xFF: break
                    pr(e,'A',2,18)
            e.load(q)
    return False
if __name__=='__main__':
    e=new(None); ld(e,'m_joined'); print('shop open',shopMK(e)); png(e,'v0'); sv(e,'m_shop')
    if mode(e)==0xC3:
        print([buy(e,0x60),coins(e),buy(e,0x60),coins(e),sellone(e,0x60),coins(e),sellone(e,0x60),coins(e)],[hex(x) for x in bag(e)]); png(e,'v1'); print(closeshop(e),st(e)); sv(e,'m_traded')
