from ma33 import *
from smrpg_static import cell_center
def chars(e):
    b=B(e); g=lambda k:(b[20*k],b[20*k+1]|b[20*k+2]<<8,b[20*k+3]|b[20*k+4]<<8,b[20*k+10]|b[20*k+11]<<8)
    return 'Mario LV%d HP%d/%d EXP%d'%g(0),'Mallow LV%d HP%d/%d EXP%d'%g(4),'coins',coins(e)
def fightA(e,shots=None):
    n=0
    while mode(e)==0xC2 and n<1200:
        pr(e,'A',2,14); n+=1
        if shots and n in shots: png(e,'h%d'%n)
    return n
if __name__=='__main__':
    e=new(None); ld(e,'d_map'); print(mv(e,'U')); pr(e,'A',3,400); print(st(e),chars(e))
    for k in range(3):
        for t in range(3):
            r=nav(e,lambda e:mode(e)==0xC2,None,maxn=500,jump=False)
            if r: break
        print('fight',bool(r),st(e)); 
        if not r: break
        c0=chars(e); e.step('',200); png(e,'h_%d'%k); n=fightA(e,(1,4,8,12) if k==0 else None); calm(e); print(n,c0,'->',chars(e),'%.0fs'%(time.time()-T))
    sv(e,'d_fought')
