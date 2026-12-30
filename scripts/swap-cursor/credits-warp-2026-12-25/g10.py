# miscounts on the credits route: args k (which menu) then d1,d2 pairs
from nav import *
G=os.path.join(OUT,'guide'); K=int(sys.argv[1]); e=emu('JP'); T=time.time(); st=pickle.load(open(os.path.join(G,'x%d.st'%K),'rb')); N={1:(209,-41),2:(210,-42),3:(154,69)}[K]
def p(k,n=1,w=8):
    for _ in range(n): e.step(k,2); e.step('',w)
for a in sys.argv[2:]:
    d1,d2=[int(x) for x in a.split(',')]; e.load(st); openswap(e); p('R'); p('D',N[0]+d1); p('L',1,12); p('A',1,14); p('R',1,12); m=N[1]+d2; p('U' if m<0 else 'D',abs(m)); p('A',1,45); closem(e); r=e.room(); e.step('',90)
    print('menu %d first count %+d, second row %+d (spots %d and %d): room %03X'%(K,d1,d2,N[0]+d1+1,N[0]+d1+m+3,e.room()),'free',controllable(e),'T38-3A %04X %04X %04X'%(tb(e,0x38),tb(e,0x39),tb(e,0x3A)),flush=True)
print(round(time.time()-T))
