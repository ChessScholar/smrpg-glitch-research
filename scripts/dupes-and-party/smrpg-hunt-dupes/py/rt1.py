from mk import *
import json,random,time
from items import I
GOODS=[0x17,0x36,0x61,0x64,0x66,0x67,0x7f]
gearl=lambda e:[x for x in B(e)[0x64:0x82] if x!=0xFF]
def buy(e,i):
    """shop menu open, hand on the first line: kaimono"""
    c=coins(e); pr(e,'A',2,60)
    for _ in range(GOODS.index(i)): pr(e,'D',2,14)
    pr(e,'A',2,60); ok=coins(e)==c-I[i][2]; pr(e,'B',2,40); return ok
def sellone(e,i):
    """uru / aitemu (2nd line) or uru / soubihin (3rd line)"""
    g=i<0x60; L=gearl if g else bag; n=2 if g else 1; c=coins(e)
    for _ in range(n): pr(e,'D',2,20)
    pr(e,'A',2,60); l=L(e); k=l.index(i)   # the list sorts itself when it opens; 15 lines a page, Right = next page
    for _ in range(k//15): pr(e,'R',2,40)
    for _ in range(k%15): pr(e,'D',2,14)
    pr(e,'A',2,60); ok=coins(e)==c+I[i][2]//2 and len(L(e))==len(l)-1
    if not ok: png(e,'sellfail',1)
    pr(e,'B',2,40)
    for _ in range(n): pr(e,'U',2,20)
    return ok

L_,F_=0x17,0x7f
def bagset(e,gear,items,c):
    w=e.wram; a=0x1F800
    for i in range(30): w[a+0x64+i]=gear[i] if i<len(gear) else 0xFF
    for i in range(29): w[a+0x82+i]=items[i] if i<len(items) else 0xFF
    w[a+0xAF]=c&255; w[a+0xB0]=c>>8
def togift(e):
    P=json.load(open('../out/path_jump.json')); play(e,P)
    if e.room()!=0x18D: assert nav(e,0x18D,(336,456))
    e.step('',250); t=(124,167); nav(e,lambda e:abs(e.pos()[0]-t[0])+2*abs(e.pos()[1]-t[1])<=44,t,jump=False)
    g=len(gearl(e)); e.step('R',6); e.step('A',3); e.step('',40); mash(e,2500); return len(gearl(e))-g
def toshop(e):
    if e.room()!=0x144: assert nav(e,0x144,None,maxn=1500,jump=False); e.step('',200)
    assert nav(e,0x18E,(480,528)); e.step('',250); mash(e,3000) if e.iram[0x113]!=0xFF else 0; assert openshop(e)
def prep(e): return [buy(e,L_),buy(e,F_)]                                  # before the first save
def trade(e): return [sellone(e,L_),sellone(e,F_),buy(e,L_),buy(e,F_),sellone(e,L_),sellone(e,F_)]   # after the gifts
def good(d): return (sum(d[:0x7FC])+d[0x7FC]+d[0x7FD]*256)&65535==65535
def routine(e,log=print):
    """e stands in the shop room on arrival. returns O,N (saved the way the player leaves them)"""
    t=time.time(); assert openshop(e); a=prep(e); c0=coins(e); closeshop(e); assert tohole(e); e.step('',120); Oa=saveto(e,0)
    O,_=one(e,Oa,0); boot(e,[O]); loadslot(e); e.step('',300); g=togift(e); toshop(e); b=trade(e); c1=coins(e); closeshop(e); assert tohole(e); e.step('',120); Na=saveto(e,1)
    N,_=one(e,Na,0); w=wins(N,O); log('bought',a,'gifts',g,'trade',b,'coins at the two saves',c0,c1,'| both saves good',good(O),good(N),'| stopping points that load',w,'%.0fs'%(time.time()-t)); return O,N
if __name__=='__main__':
    e=new(None); ld(e,'u_sroom'); bagset(e,[0x14],[0x6f,0x70,0x71,0x72,0x71,0x72,0x83,0x66],400); O,N=routine(e); print(ds(O,N,60)); open('../out/R1_O.bin','wb').write(O); open('../out/R1_N.bin','wb').write(N)
