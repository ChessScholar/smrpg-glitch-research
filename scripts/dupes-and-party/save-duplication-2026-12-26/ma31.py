from ma27 import *
def talkshop(e):
    """stand at the counter; talk until the shop menu is open (the first talk is Mallow's scene, the second a gift)"""
    for i in range(400):
        if mode(e)==0xC3: e.step('',60); return True
        if i%4==3 and mode(e)!=0xC3: e.step('U',10); e.step('',2)
        pr(e,'A',2,18)
    return False
def tradeMK(e,log=print):
    s0=sum(B(e)); r=[]
    r.append(sellone(e,0x66))
    for i in range(3): r+= [buy(e,0x60),sellone(e,0x60)]
    log('trade',r,'coins',coins(e),'bag',[hex(x) for x in bag(e)]); return all(r)
def blockN(e,t=3):
    if e.room()!=0x31: to(e,0x17); calm(e); to(e,0x31); calm(e)
    nav(e,lambda e:abs(e.pos()[0]-176)+abs(e.pos()[1]-661)<16,(176,661),maxn=700,jump=False); f=hop(e); assert f is not None; return saveto(e,t)
if __name__=='__main__':
    e=new(None); ld(e,'m_joined'); s0=sum(B(e)); to(e,0x2F); calm(e); nav(e,lambda e:abs(e.pos()[0]-490)+2*abs(e.pos()[1]-176)<=20,(490,176),maxn=200,jump=False)
    print('shop',talkshop(e),st(e),coins(e),[hex(x) for x in bag(e)]); png(e,'w0'); print(tradeMK(e),'total change',sum(B(e))-s0); closeshop(e); sv(e,'m_traded'); print(st(e))
    N=blockN(e); N2=resave(e,N); O=open('../out/M2_O.bin','rb').read(); print('O>N',diff(O,N2)); print('stopping points',wins(N2,O)); open('../out/MR_O.bin','wb').write(O); open('../out/MR_N.bin','wb').write(N2)
