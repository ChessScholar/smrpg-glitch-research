# after hit 1 (real Reset): Tower door check, scene, trade, N2 in slot 2; hit copied to slots 3,4,1. arg: n
from legD import *
n=int(sys.argv[1]); I='../bz%d/img/run_'%n
r=Legs(open(I+'h1.bin','rb').read()[:0x2000],n+170); B(r,[('buy',9),('buy',0x64),('sell',0x2B)],1,0)
for t in (2,3,0): r.load(0,'U'); print('hop',r.hop()); r.save(t); r.reset()
c=r.card; print('cuts that pass',windows(c[0x800:0xFFE],c[:0x7FE])); open(I+'c2.bin','wb').write(c+b'\xff'*0x6000)
