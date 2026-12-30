from ma24 import *
def tomenu(e,n=60):
    for i in range(n):
        if mode(e)==0xC3: e.step('',60); return True
        pr(e,'A',2,18)
    return False
if __name__=='__main__':
    e=new(None); ld(e,'m_sh2'); b0=B(e); s0=sum(b0); print(tomenu(e)); png(e,'v0'); print(inf(e)); print('change so far',sum(B(e))-s0)
    print([buy(e,0x60),coins(e),buy(e,0x60),coins(e)]); print([sellone(e,0x60),coins(e),sellone(e,0x60),coins(e)],[hex(x) for x in bag(e)],'change',sum(B(e))-s0); png(e,'v1'); print(closeshop(e),st(e)); sv(e,'m_traded'); png(e,'v2'); print('flags 472 %02X'%e.bwram[0x3082])
