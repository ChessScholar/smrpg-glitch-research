"""worst first save (Mario touching the block, camera too high): load, hold Down n frames, Up+B, save. then the normal timed load+jump. does the camera come out at 48/164?"""
import sys; sys.argv=['x','1','1','LUL']
from cam3h import *
import random; random.seed(4)
fc=lambda q:((q[0x3D8]|q[0x3D9]<<8)/16,(q[0x3E0]|q[0x3E1]<<8)/16)
b=open('../out/card_pad.bin','rb').read(); P=bytearray(b[0x800:0xFFE]); v=int(158*16)
for i in(0x3E0,0x3E2,0x3E4,0x3E6): P[i]=v&255; P[i+1]=v>>8
P=cs(P)
def lod(P,b,n):
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=P; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step(b,n)
lod(P,'',300); s=e.save(); print('start',e.pos(),fc(P))
for n in(0,2,3,4,5,6,8,10,12,14,16,18,20,24):
    o=[]
    for lead in(0,4,10,16):           # Up held for some frames before B
        e.load(s); e.step('D',n) if n else None; e.step('',6); y=e.pos()[1]; e.step('U',lead) if lead else None
        if hop('U'):
            d=saveto(3); o.append('%d:%s'%(lead,fc(d)[1]))
        else: o.append('%d:miss'%lead)
    print('Down',n,'y',y,o)
lod(cs(d),'U',243) if d else None; print('then normal jump',hop('U') and fc(saveto(3)))
e.load(pickle.load(open('../out/pad_N.st','rb'))); e.step('UL',150); e.step('L',110)
for k in range(140):
    x,y,z=e.pos()
    if abs(x-160)<=1 and abs(y-294)<=1: break
    e.step(('L' if x>161 else 'R' if x<159 else '')+('U' if y>295 else 'D' if y<293 else ''))
e.step('U',1); e.step('',10); print('good spot',e.pos()); shot(e,'../out/g_p2.png'); print(hop('U'))
