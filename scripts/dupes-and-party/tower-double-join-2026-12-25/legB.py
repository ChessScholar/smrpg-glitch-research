# from the O card: load slot 1 -> Tower scene -> back -> trade -> corner -> save slot 2 (N) -> reset
from legs import *
def B(r,ops,dst=1,src=0,pic=None):
    e=r.e; r.load(src); ok=r.tower(); r.home(); print(' street',e.room()); r.trade(ops,pic); r.srch((496,672),337); c=r.corner(); h=r.hop(); print(' corner',c,'hop',h); d=r.save(dst); r.reset(); return d
def diff(N,O):
    L=[i for i in range(0x3C0,0x7FC) if N[i]!=O[i]]
    return '%d bytes: '%len(L)+' '.join('%03X:%02X>%02X'%(i,O[i],N[i]) for i in L[:40])
def windows(N,O):
    a=b=0; L=[]; st=None
    for c in range(1,0x7FC):
        a+=N[c-1]; b+=O[c-1]; good=(a-b)&0xFFFF==0
        if good and st is None: st=c
        if not good and st is not None: L.append('%03X-%03X (%d)'%(st,c-1,c-st)); st=None
    return L
if __name__=='__main__':
    seed=int(sys.argv[1]); c=open('../out/A%d_O.bin'%seed,'rb').read(); r=Legs(c,seed+50); N=B(r,[('buy',0x2A),('buy',0x64),('sell',0x25)],1,0,'tr%d'%seed); O=c[:0x7FE]
    print('diff O>N',diff(N,O)); print('cuts that pass',windows(N,O)); open('../out/B%d.bin'%seed,'wb').write(r.card); print([r.card[i*0x800] for i in range(4)])
