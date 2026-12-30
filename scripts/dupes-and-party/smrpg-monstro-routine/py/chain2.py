# the routine exactly as written for the player (small room walk for both saves, no second save of the new file). chain2.py <round> [slot 1 after a hit] [ids to sell first]
from rt2 import *
def smallroom(e):
    if e.room()!=0x144: assert nav(e,0x144,None,maxn=1500,jump=False); e.step('',200)
    assert nav(e,0x10B,(790,672),maxn=3000); e.step('',200); assert nav(e,0x144,None,maxn=1200,jump=False)
    for i in range(500):
        if mode(e)==0xC3: break
        e.step('DL',1)
    assert mode(e)==0xC3; e.step('',150)
def again(S,t=0):
    boot(e,[S]); loadslot(e); e.step('',200)
    for i in range(700):
        if mode(e)==0xC3: break
        e.step('U',1)
    e.step('',150); return saveto(e,t)
r_=int(sys.argv[1]); e=new(None)
if r_==1: ld(e,'u_sroom'); pre=[0x72]; assert openshop(e)
else: M=open(sys.argv[2],'rb').read(); boot(e,[M]); loadslot(e); e.step('',300); pre=[int(x,16) for x in sys.argv[3:]]; toshop(e)
print('coins on arrival',coins(e)); print('sold first',[(I[i][1],sellone(e,i),coins(e)) for i in pre]); print('bought',prep(e)); c0=coins(e); closeshop(e); smallroom(e); O=again(saveto(e,0))
boot(e,[O]); loadslot(e); e.step('',300); print('gifts',togift(e)); toshop(e); print('trade',trade(e),'coins at save 1 and save 2',c0,coins(e)); closeshop(e); smallroom(e); N=saveto(e,1); T=again(N,1)
print('stopping points that load',wins(T,O),'bytes that differ',ds(O,T,60)); c=bytearray(b'\xff'*0x8000); c[0:0x7FE]=O; c[0x800:0xFFE]=N; c[0x7FE]=0; c[0x7FF]=0; open('../bz/img/E%d.bin'%r_,'wb').write(c); pickle.dump(K,open(C,'wb'))
