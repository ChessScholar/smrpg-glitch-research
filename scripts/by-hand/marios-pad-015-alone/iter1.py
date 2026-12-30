"""FORCED camera bytes in a save: load, hold Up, jump at landing+w, save. what camera comes out? rooms 67 (006), 16 (000), 76 (002), 337 (inn N)"""
import sys; which=sys.argv[1]; sys.argv=['x','1','1','LUL']
from cam3h import *
import glob
P=bytearray(open('../out/card_ON.bin','rb').read()[0x800:0xFFE] if which=='inn' else open(glob.glob(SAVES+'/%s *.srm'%which)[0],'rb').read()[:0x7FE]); sg=lambda v:v-65536 if v>32767 else v
x0,y0=sg(P[0x3D8]|P[0x3D9]<<8),sg(P[0x3E0]|P[0x3E1]<<8); print(which,'saved cam',x0/16,y0/16)
def run(c,press_at,dx=0):
    d=bytearray(P); v=(int(c*16))&0xFFFF; w=(x0+dx*16)&0xFFFF
    for i in(0x3E0,0x3E2,0x3E4,0x3E6): d[i]=v&255; d[i+1]=v>>8
    for i in(0x3D8,0x3DA,0x3DC,0x3DE): d[i]=w&255; d[i+1]=w>>8
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=cs(d); m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); z=99; n=0
    for f in range(400):      # wait for the floor
        e.step('U'); p=e.pos()
        if e.room() and e.wram[0xB]==0xC0 and f>80: 
            if p[2]==0: break
    g=(p,e.u16(e.bwram,0x2120)/16,sg(e.u16(e.bwram,0x2122))/16); e.step('U',press_at)
    if not hop('U'): return g,'miss'
    q=saveto(3); return g,'%02X'%q[0x3D4],sg(q[0x3D8]|q[0x3D9]<<8)/16,sg(q[0x3E0]|q[0x3E1]<<8)/16
base=y0/16
for dc in(-6,0,4,8,12,16): print('  saved y %+d ->'%dc,run(base+dc,7)); 
for w in(5,9,12,20,30): print('  wait',w,run(base+12,w))
for dx in(-20,20): print('  saved x %+d ->'%dx,run(base+12,7,dx))
