from ma22 import *
def openMK(e):
    if e.room()!=0x2F: to(e,0x2F); calm(e)
    nav(e,lambda e:abs(e.pos()[0]-490)+2*abs(e.pos()[1]-176)<=20,(490,176),maxn=200,jump=False)
    for t in range(4):
        e.step('U',14); e.step('',2); e.step('A',3); e.step('',20)
        for i in range(400):
            if mode(e)==0xC3: e.step('',60); return True
            if e.iram[0x113]==0xFF and i>3: break
            pr(e,'A',2,18)
        print('  talk',t,i,st(e))
    return False
if __name__=='__main__':
    e=new(None); ld(e,'m_joined'); print('shop',openMK(e)); png(e,'v0'); sv(e,'m_shop')
    if mode(e)==0xC3:
        print([buy(e,0x60),coins(e),buy(e,0x60),coins(e)]); print([sellone(e,0x60),coins(e),sellone(e,0x60),coins(e)],[hex(x) for x in bag(e)]); png(e,'v1'); print(closeshop(e),st(e)); sv(e,'m_traded')
