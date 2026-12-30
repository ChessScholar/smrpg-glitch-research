# stage 2 preparation from a first hit. The hit file is made here by joining at CUT (same bytes as the real Reset gives); then buttons only.
from legB import *
from mk import ok
if __name__=='__main__':
    seed=int(sys.argv[1]); cut=int(sys.argv[2],16); c=bytearray(open('../out/B1.bin','rb').read()); O=bytes(c[:0x7FE]); N=bytes(c[0x800:0xFFE]); M=N[:cut]+O[cut:]; print('joined file passes the check',ok(M))
    c[0:0x7FE]=M; r=Legs(c,seed); e=r.e; t0=0
    # 1. copy the hit to slots 3 and 4 and 1
    for t in (2,3,0): r.load(0,'U'); print('hop',r.hop()); r.save(t); r.reset()
    open('../out/C%d_M.bin'%seed,'wb').write(r.card)
    N2=B(r,[('buy',9),('buy',0x64),('sell',0x2B)],1,0,'trc%d'%seed); M2=r.card[:0x7FE]
    print('diff M>N2',diff(N2,M2)); print('cuts that pass',windows(N2,M2)); open('../out/C%d.bin'%seed,'wb').write(r.card); print([r.card[i*0x800] for i in range(4)])
