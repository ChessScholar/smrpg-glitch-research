"""every B frame around the good press: height and camera that end up in the save, at Mario's Pad. file alone on the card, slot 4 empty before"""
import sys; PART=int(sys.argv[1]); sys.argv=['x','1','1','LUL']
from cam3h import *
b=open('../out/card_pad.bin','rb').read(); fc=lambda q:((q[0x3D8]|q[0x3D9]<<8)/16,(q[0x3E0]|q[0x3E1]<<8)/16)
F=b[0:0x7FE] if PART%2==0 else b[0x800:0xFFE]
m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=F; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('U',228); s=e.save()
for n in range(230+PART//2*16,230+PART//2*16+16):
    e.load(s); e.step('U',n-228); L=set(); ok=hop('U'); blank=e.bwram[0x1800]==0xFF
    if ok: d=saveto(3); print('NO'[PART%2==0],'B at',n,'slot 4 empty before',blank,'height %02X'%d[0x3D4],'camera',fc(d),flush=True)
    else: print('NO'[PART%2==0],'B at',n,'miss',flush=True)
