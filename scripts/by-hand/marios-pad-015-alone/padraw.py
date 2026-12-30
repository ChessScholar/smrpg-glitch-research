"""no extra camera save: first save has camera y = c (164 to 182). load it, timed jump at frame n. height and camera in the new save"""
import sys; PART=int(sys.argv[1]); sys.argv=['x','1','1','LUL']
from cam3h import *
b=open('../out/card_pad.bin','rb').read(); fc=lambda q:((q[0x3D8]|q[0x3D9]<<8)/16,(q[0x3E0]|q[0x3E1]<<8)/16)
C=[[164,166.5],[169,171.19],[173.19,176.5],[178.38,182]][PART]
for c in C:
  for w in(0,1):
    F=bytearray(b[0:0x7FE] if w==0 else b[0x800:0xFFE]); v=int(c*16)
    for i in(0x3E0,0x3E2,0x3E4,0x3E6): F[i]=v&255; F[i+1]=v>>8
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=cs(F); m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('U',218); s=e.save(); o=[]
    for n in(222,224,226,227,228,229,230,231,232,233,234,235,237,241,245):
        e.load(s); e.step('U',n-218)
        if hop('U') and e.bwram[0x1800]==0xFF: d=saveto(3); o.append('%d:%02X %s'%(n,d[0x3D4],fc(d)[1])+('' if fc(d)[0]==48 else ' x%s'%fc(d)[0]))
        else: o.append('%d:miss'%n)
    print('ON'[w],'first camera',c,' | '.join(o),flush=True)
