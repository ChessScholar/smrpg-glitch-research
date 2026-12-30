"""shop.py : from the Moleville inn room to the item shop, trade, and back. buttons only. searches a path once (with states), then plays it as plain buttons."""
from cam import *
import heapq,itertools
ev=lambda e: e.iram[0x115]
P=lambda e,k,w=30:(e.step(k,2),e.step('',w))
coins=lambda e:e.u16(e.wram,0x1F8AF); gear=lambda e:[x for x in e.wram[0x1F864:0x1F882] if x!=255]; items=lambda e:[x for x in e.wram[0x1F882:0x1F8A0] if x!=255]
LIST=[8,9,0xA,0x29,0x2C,0x2A,0x2B,0x61,0x64]
def srch(e,goal,stop,cap=1500):
    c=itertools.count(); r=e.room(); s0=e.save(); H=[(0,next(c),s0,[])]; seen=set(); n=0
    while H and n<cap:
        _,_,s,p=heapq.heappop(H)
        for d in('U','D','L','R','UL','UR','DL','DR'):
            e.load(s); e.step(d,16); n+=1
            if e.room()!=r or ev(e):
                e.step('',150)
                if e.room()==stop:
                    e.load(s0)
                    for q in p+[d]: e.step(q,16)
                    e.step('',210); return e.room()==stop
                continue
            x,y,z=e.pos(); q=(x//10,y//6,z//8)
            if q in seen: continue
            seen.add(q); heapq.heappush(H,(abs(x-goal[0])+2*abs(y-goal[1])+4*len(p),next(c),e.save(),p+[d]))
    return False
def toshop(e):
    e.step('D',70); e.step('',150)
    if not srch(e,(272,560),336): return False
    for t in range(150):
        x,y,z=e.pos(); e.step(('L' if x>435 else 'R' if x<429 else '')+('U' if y>131 else 'D' if y<125 else ''),2)
        if t%8==0:
            e.step('A',2); e.step('',4)
            if ev(e) or mode(e)!=0xC0: break
    for t in range(40):
        if mode(e)!=0xC0: break
        e.step('A',2)
        for _ in range(70):
            e.step('',1)
            if mode(e)!=0xC0: break
    e.step('',120); return mode(e)!=0xC0
def trade(e,ops,log=print,pics=None):
    """ops: ('buy',id) or ('sell',id). the cursor starts on line 1 of the top left box"""
    line=0
    for n,(o,i) in enumerate(ops):
        want=0 if o=='buy' else 1 if i>=0x60 else 2
        while line<want: P(e,'D',20); line+=1
        while line>want: P(e,'U',20); line-=1
        P(e,'A',60); L=LIST if o=='buy' else items(e) if i>=0x60 else gear(e); idx=L.index(i)
        for _ in range(idx): P(e,'D',14)
        if pics: png(e,'%s%d'%(pics,n))
        c=coins(e); P(e,'A',50)
        if coins(e)==c: P(e,'A',50)
        log(o,'%02X'%i,'place',idx+1,'coins',c,'->',coins(e)); P(e,'B',60)
        if coins(e)==c: return False
    return True
def home(e):
    for _ in range(8):
        if mode(e)==0xC0: break
        P(e,'B',90)
    e.step('',120); return srch(e,(368,150),108) and srch(e,(496,672),337)
if __name__=='__main__':
    import pickle
    e=new(); d=open('../cards/card_ON.bin','rb').read()[:0x2000]
    for i in range(0x2000): e.bwram[i]=d[i]
    e.lib.retro_reset(); tofs(e); print('cursor',e.wram[0x929]); e.step('A',2); e.step('',300); print(settle(e),'members',e.iram[0x32],coins(e)); ok=toshop(e); print('in shop',ok,coins(e)); png(e,'sh0'); pickle.dump(e.save(),open('../st/shop015.st','wb'))
    print(trade(e,[('buy',8),('buy',8),('sell',0x66),('sell',0x66)],pics='sh_'),coins(e)); print('home',home(e),e.room()); pickle.dump(e.save(),open('../st/home015.st','wb'))
