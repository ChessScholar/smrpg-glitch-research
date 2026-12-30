from shop import *
from m2 import ds,one
bag=lambda e:[x for x in B(e)[0x82:0x9F] if x!=0xFF]
coins=lambda e:B(e)[0xAF]|B(e)[0xB0]<<8
def sell(e,ids):
    pr(e,'D',2,20); pr(e,'A',2,60)
    for t in ids:
        n0=bag(e).count(t); row=bag(e).index(t); cur=e.wram[0x92A] if 0 else None
        for i in range(30): pr(e,'U',2,8) if 0 else None
        for i in range(row): pr(e,'D',2,14)
        pr(e,'A',2,50); ok=bag(e).count(t)==n0-1
        print('   sold %02X'%t,ok,'coins',coins(e)); 
        if not ok: png(e,'sellfail',2); return False
        # back to the first line: leave the list and open it again
        pr(e,'B',2,40); pr(e,'A',2,60)
    pr(e,'B',2,40); return True
def tohole(e):
    if e.room()!=0x144:
        assert nav(e,0x144,None,maxn=1500,jump=False); e.step('',200)
    p=nav(e,lambda e:mode(e)==0xC3,(720,712),maxn=3000)
    if p: e.step('',60)
    return bool(p)
