from seek import *
im=[]
def pic(e): im.append(e.raw())
def quiet(e): return e.thr()==0 and e.mode()==0xC0 and not e.in_battle()
def mash(e,done,mx=1500,q=6):
    k=0
    for i in range(mx):
        e.r('' if quiet(e) else 'A',2,8+e.j(0,4)); k=k+1 if done() else 0
        if k>=q: return i
    raise Exception('mash '+e.info())
def leave_inn(e):      # inn room -> town -> world map
    e.r('',40); assert seek(e,64,144,0x6C),e.info(); e.r('',60+e.j(0,20)); assert seek(e,384,736,'map'),e.info(); e.r('',230)
def to_tower(e):
    for i in range(2): e.r('L',4,90)
    e.r('A',3,250); assert e.room()==0xCA,e.info()
def scene(e,intro):    # Bowser's scene, returns True when he joined
    n=len(e.party())
    if intro: mash(e,lambda: quiet(e),q=12)
    e.r('',30+e.j(0,20)); assert seek(e,250,876,lambda: abs(e.pos()[0]-238)+2*abs(e.pos()[1]-882)<16,c=12,h=12,jump=False),e.info()
    door=0
    for d in ('R','RU','R','RU','R'):
        e.r(d,3); e.r('A',2)
        for i in range(16):
            e.r('')
            if e.thr()&1: door=1; break
        if door: break
    e.r('',60); pic(e); print('door reacted',door,d,e.info())
    if e.room()!=0xCA: return False
    mash(e,lambda: quiet(e),q=2) if e.thr() else 0
    for k in range(16):
        e.r('LD',10)
        if e.thr()&3 or e.mode()!=0xC0: break
    print('walk away',k,e.info())
    if e.mode()==0xC3: return False
    mash(e,lambda: quiet(e)); pic(e); print('after scene',e.info()); return len(e.party())==n+1
def back_to_town(e):   # Tower -> world map -> Moleville
    e.r('',20); assert seek(e,48,968,'map',c=12,h=12),e.info(); e.r('',230)
    for i in range(2): e.r('R',4,90)
    e.r('A',3,250); assert e.room()==0x6C,e.info()
def shopopen(e):
    e.r('',40)
    while e.pos()[0]<406: e.r('R')
    for i in range(20):
        if e.mode()!=0xC0: break
        e.r('A',2,18+e.j(0,6))
    e.r('',100); assert e.mode()==0xC3,e.info()
def keys(e,q): 
    for b in q: e.r(b,2,26+e.j(0,8))
def trade(e,buys,sell):   # places in the lists as in the written steps; each number is counted from 1
    shopopen(e); co=[e.coins()]
    for n in buys: 
        e.r('A',2,75); keys(e,'D'*(n-1)); pic(e); e.r('A',2,40); co.append(e.coins()); e.r('B',2,75)
    keys(e,'DD'); e.r('A',2,75); keys(e,'D'*(sell-1)); pic(e); e.r('A',2,60); co.append(e.coins()); pic(e); e.r('B',2,75); e.r('B',2,75)
    for i in range(10):
        if quiet(e) : break
        e.r('A' if e.mode()==0xC0 else 'B',2,40)
    pic(e); print('coins',co,e.info()); return co
def shop_to_inn(e): e.r('',30); assert seek(e,336,152,0x6C),e.info(); e.r('',60); assert seek(e,496,672,0x151),e.info()
def cornersave(e,n):
    corner(e); e.topjump(); ok=e.saveto(n); assert ok; e.reboot()
def window(N,O):       # which cuts give a valid sum
    ok=[c for c in range(1,0x7FC) if off(N[:c]+O[c:])==0]; r=[]
    for c in ok:
        if r and c==r[-1][1]+1: r[-1][1]=c
        else: r.append([c,c])
    return ['%X-%X (%d)'%(a,b,b-a+1) for a,b in r]
