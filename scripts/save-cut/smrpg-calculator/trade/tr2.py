from r2 import *
e.load(pickle.load(open('../out/shop_012.st','rb'))); coins=lambda:e.u16(e.wram,0x1F8AF); gear=lambda:list(e.wram[0x1F864:0x1F882]); items=lambda:list(e.wram[0x1F882:0x1F8A0])
nz=lambda l:[hex(x)[2:] for x in l if x!=255]
tot=lambda:sum(e.wram[0x1F800:0x1FBC0]); O=D['014']; print('need',sum(O[:0x3C0])-tot())
P('B',60); P('D',20); P('D',20); P('A',60); shot(e,'../out/a_open.png')
def sell(x,n):
    for _ in range(n):
        g=[y for y in gear() if y!=255]; i=g.index(x)
        c=coins(); 
        for _ in range(i): P('D',14)
        k=0
        while coins()==c and k<3: P('A',50); k+=1
        print('sold %x'%x,coins()-c,coins(),nz(gear()),'cursor',e.wram[0x92A])
        for _ in range(12): P('U',14) if False else None
        P('B',60); P('A',60)
sell(8,6); sell(0x2B,1); shot(e,'../out/a_sold.png')
for _ in range(8):
    if e.wram[0xB]==0xC0: break
    P('B',90)
e.step('',120); print('coins',coins(),'need',sum(O[:0x3C0])-tot(),nz(gear()),nz(items())); pickle.dump(e.save(),open('../out/t2.st','wb'))
P('X',100); shot(e,'../out/m0.png'); P('A',60); shot(e,'../out/m1.png')
for _ in range(20): P('D',10)
shot(e,'../out/m2.png'); pickle.dump(e.save(),open('../out/t3.st','wb'))
