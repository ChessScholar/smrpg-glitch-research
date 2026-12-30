import sys,random
from f2x import *
def mkparty(L,size,name='two_10184'):
    d=bytearray(open(f'../out/{name}.bin','rb').read()); d[0x3C2]=size
    for i in range(5): d[0x3C3+i]=L[i] if i<len(L) else 0
    return cs(d)
def allch(e):
    b=B(e); return {n:(b[20*k],b[20*k+10]|b[20*k+11]<<8) for k,n in enumerate(('Mario','Peach','Bowser','Geno','Mallow'))}
def findfight(e,tx=(569,740),seed=1):
    random.seed(seed); ob=lambda e:{k:tuple((e.bwram[0x2000+0x60*k+j]|e.bwram[0x2001+0x60*k+j]<<8)//16 for j in (0,2)) for k in range(5,24)}
    nav(e,lambda e:mode(e)==0xC2 or abs(e.pos()[0]-tx[0])+abs(e.pos()[1]-tx[1])<40,tx,maxn=900,jump=False)
    a=ob(e); e.step('',40); b=ob(e); mvd=[k for k in a if a[k]!=b[k]]; rk='U'
    for i in range(2500):
        if mode(e)==0xC2: return True
        c=ob(e); x0,y0,_=e.pos(); L=[(abs(c[k][0]-x0)+abs(c[k][1]-y0),k) for k in mvd]
        if not L: return False
        x,y=c[min(L)[1]]; k=('R' if x>x0+2 else 'L' if x<x0-2 else '')+('D' if y<y0-2 else 'U' if y>y0+2 else '')
        if i%90<60: e.step(k,1)
        else:
            if i%30==0: rk=random.choice('UDLR')
            e.step(rk,1)
    return False
def tomush(e):
    to(e,0x17); calm(e); r=nav(e,lambda e:mode(e)==0xC3,(704,992),maxn=1500,jump=False); e.step('',200); mv(e,'U'); pr(e,'A',3,400); return r
if __name__=='__main__':
    L=[int(x) for x in sys.argv[1].split(',')]; n=int(sys.argv[2]); e=new(None); boot(e,[mkparty(L,n)]); loadslot(e,0); e.step('',250)
    nm=sys.argv[1]+' size '+str(n); print(nm,'after load',bytes(e.iram[0x32:0x3E]).hex()); tomush(e)
    if findfight(e):
        a=allch(e); q=fightA(e); calm(e); b=allch(e); print(nm,'EXP gained',{k:b[k][1]-a[k][1] for k in a},bytes(e.iram[0x32:0x3E]).hex(),'%.0fs'%(time.time()-T)); sv(e,'d_p%d'%n)
        pr(e,'X',3,100); png(e,'menu%d'%n)
    else: print(nm,'no fight')
