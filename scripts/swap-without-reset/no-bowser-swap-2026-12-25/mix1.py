"""join two button-made saves at a cut, put them in slot 1 of an empty card, power on, load with buttons. usage: mix1.py TAG NEW WN OLD WO CUT(hex)"""
import sys,os,pickle
from lab import *
tag,n,wn,o,wo,cut=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6],16)
D=pickle.load(open(os.path.join(OUT,'mk_%s.pkl'%tag),'rb')); y,x=D[n][wn],D[o][wo]
ck=lambda d:((sum(d[:0x7FC])&0xFFFF)^0xFFFF)==(d[0x7FC]|d[0x7FD]<<8)
m=y[:cut]+x[cut:]; print('checksum',ck(m),'cuts that pass:',' '.join('%X'%c for c in range(0x3C3,0x455) if ck(y[:c]+x[c:])))
if not ck(m): sys.exit()
card=bytearray(b'\xff'*0x2000); card[:0x7FE]=m; card[0x7FE]=0; card[0x7FF]=0
e=emu(tag); ok=boot_checkpoint(e,bytes(card)); N='mix_%s_%03d_%03d'%(tag,n,o)
print('loads',ok,info(e)[1],'pos',e.pos(),'size',e.iram[0x32],'Swap %d Geno %d 706E.4 %d 7066 %02X 7067 %02X'%(e.flag(0x7062,2),e.flag(0x7083,6),e.flag(0x706E,4),e.ev(0x7066),e.ev(0x7067)))
shot(e,os.path.join(OUT,N+'.png')); pickle.dump(e.save(),open(os.path.join(OUT,N+'.st'),'wb'))
