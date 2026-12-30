# buttons-only parts between the real Resets. full.py C RUN : hit1 card -> check at the Tower, scene, trade, N2 in slot 2, then spares of the hit. full.py D RUN : hit2 card -> end
from legD import *
part,run=sys.argv[1],int(sys.argv[2]); I='../bz/img/run%d_'%run
if part=='C':
    r=Legs(open(I+'hit1.bin','rb').read()[:0x2000],run+70); B(r,[('buy',9),('buy',0x64),('sell',0x2B)],1,0)
    for t in (2,3,0): r.load(0,'U'); print('hop',r.hop()); r.save(t); r.reset()
    c=r.card; print('cuts that pass',windows(c[0x800:0xFFE],c[:0x7FE])); open(I+'c2.bin','wb').write(c+b'\xff'*0x6000)
else:
    r=Legs(open(I+'hit2.bin','rb').read()[:0x2000],run+90); print('END OK',final(r,'run%d'%run)); open(I+'end.bin','wb').write(r.card)
