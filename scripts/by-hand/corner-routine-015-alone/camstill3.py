"""corner re-save: does the picture scroll during the jump from the corner? good press (block starts down) vs bad press"""
import sys; sys.argv=['x','1','1','LUL']
src=open('camstill2.py').read().split("for name in(")[0]; exec(src)
import time,random; random.seed(5); T0=time.time(); b=open('../out/card_sloppy1.bin','rb').read(); P=b[0x800:0xFFE]
m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=P; m[0x7FE]=0; m[0x7FF]=0; m[0xFFE]=0; boot(m); goslot(0); e.step('A',2); e.step('',300)
e.step('D',70); e.step('',140)
for k in range(200):
    e.step('U')
    if e.room()==0x151: break
e.step('',150); e.step('U',10); e.step('',8)
for ch in 'LULU': e.step(ch,90); e.step('',6)
print('corner',e.pos()); s=e.save(); bh=lambda:e.u16(e.bwram,0x2364)
for wait in(3,0,6,16,26,34,44,54):
    e.load(s); k=0
    while bh()!=187 and k<200: e.step('U'); k+=1
    while bh()>=186 and k<300: e.step('U'); k+=1
    e.step('U',wait); K='U'; a=pic(); e.step('UB',6); mid=[]; 
    for f in range(60):
        K='U'
        if f in(6,12): mid.append(pic())
        else: e.step('U')
        if e.wram[0xB]==0xC3 or e.iram[0x180]!=1: break
    z=e.u16(e.bwram,0x2004)&255; c=pic(); e.step('',60); d=saveto(3) if e.wram[0xB]==0xC3 else None
    print('B',wait,'frames after the block starts down | mid jump:',shift(a,mid[-1]) if mid else '-','| at the block:',shift(a,c),'| saved',f(d) if d and callable(f) else (d and ('%02X'%d[0x3D4],d[0x3D8:0x3DA].hex(),d[0x3E0:0x3E2].hex())))
    if time.time()-T0>55: break
