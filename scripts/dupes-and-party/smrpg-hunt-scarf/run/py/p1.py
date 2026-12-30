# from power-on: slot 1 = Swap file (hit_1, real Reset), slot 2 = preset 031. buttons + one real mid-frame Reset
from o2 import *
import hook2 as HK, random, time
def saveto(e,t):
    goslot(e,t); used=e.bwram[t*0x800]!=0xFF; pr(e,'A',2,40)
    if used: pr(e,'U',2,40); pr(e,'A',2,60)
    e.step('',40); return bytes(e.bwram[t*0x800:t*0x800+0x7FE])
def bagsum(b): return sum(b[:0xCF])&0xFFFF
def step1(e,R):
    """throw away 12 items, save over slot 1 at the inn"""
    boot(e,[C1,P31]); loadslot(e,0); e.step('',300+R(0,40)); pr(e,'X',2,110); pr(e,'A',2,110)
    for it in (0x61,0x63,0x66,0x66,0x66,0x67,0x67,0x67,0x69,0x6B,0x75,0x81): assert toss(e,it)[0],hex(it)
    for _ in range(4):
        if mode(e)==0xC0: break
        pr(e,'B',2,90)
    e.step('',60+R(0,30)); f=hop(e,'U'); assert f is not None; O=saveto(e,0); return O
def step2(e,R):
    """reset, load slot 2, put the scarf on Mario, open the save menu (hole in the Monstro Town room)"""
    e.lib.retro_reset(); e.step('',400)
    for i in range(6): pr(e,'S',2,60)
    loadslot(e,1); e.step('',300+R(0,40)); pr(e,'X',2,110)
    for _ in range(3): pr(e,'D',2,20)
    pr(e,'A',2,110)
    for _ in range(9):
        if e.wram[0x929]==2: break
        pr(e,'D',2,14)
    pr(e,'A',2,60); L=items(e); i=L.index(0x51)
    if e.wram[0x931]==0: pr(e,'R',2,30)
    for _ in range(20):
        if e.wram[0x92A]==i: break
        pr(e,'D' if e.wram[0x92A]<i else 'U',2,14)
    pr(e,'A',2,60); png(e,'eqm')
    for _ in range(4):
        if mode(e)==0xC0: break
        pr(e,'B',2,90)
    e.step('',60+R(0,30))
    for i in range(700):
        if mode(e)==0xC3: break
        e.step('U',1)
    e.step('',150)
if __name__=='__main__':
    T=time.time(); rr=random.Random(1); R=lambda a,b: rr.randint(a,b)
    e=new(); O=step1(e,R); print('slot 1 saved',bagsum(O),'ok',sum(O[:0x7FC])%65536+O[0x7FC]+256*O[0x7FD]==0xFFFF, O[0x3C0:0x3C8].hex(),'swap',O[0x452]&4,round(time.time()-T)); pickle.dump(e.save(),open('../st/s1','wb'))
    step2(e,R); print('mode %02X'%mode(e),inf(e)); pickle.dump(e.save(),open('../st/s2','wb')); png(e,'sm')
    N=saveto(e,2); print('N',bagsum(N),'cuts that load',wins(N,O),round(time.time()-T)); open('../out/N.bin','wb').write(N); open('../out/O.bin','wb').write(O)
