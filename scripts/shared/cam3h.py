import sys; sys.argv=['x','1','1','LUL'] if len(sys.argv)<2 else sys.argv
import cam1; from cam1 import *
def boot(card):
    for i,b in enumerate(card): e.bwram[i]=b
    e.lib.retro_reset(); e.step('',400)
    for i in range(6): press(e,'S',2,60)
def goslot(s):
    for _ in range(8):
        c=e.wram[0x92A]
        if c==s: return True
        press(e,('R' if s&1 else 'L') if (c^s)&1 else ('D' if s&2 else 'U'),4,30)
    print('cursor stuck at',e.wram[0x92A],'want',s); return False
def cs(d): d=bytearray(d); t=(sum(d[:0x7FC])&0xFFFF)^0xFFFF; d[0x7FC]=t&255; d[0x7FD]=t>>8; return bytes(d)
def hop(hold='U',tap=8):
    e.step(hold+'B',tap)
    for f in range(80):
        e.step(hold)
        if e.wram[0xB]==0xC3: e.step('',60); return True
    return False
def saveto(t):
    """save menu open: go to slot t and save (Yes if used)"""
    goslot(t); used=e.bwram[t*0x800]!=0xFF; press(e,'A',2,30)
    if used: press(e,'U',2,20); press(e,'A',2,30)
    e.step('',40); return bytes(e.bwram[t*0x800:t*0x800+0x7FE])
def play(d,k=243,t=3,hold='U'):
    """put file d alone on a card (slot 1), power on, load, hold U k frames, hop, save to slot t, return the new file"""
    m=bytearray(b'\xff'*0x2000); m[0:0x7FE]=d; m[0x7FE]=0; m[0x7FF]=CARD[0x7FF]; m[0xFFE]=CARD[0xFFE]; boot(m); goslot(0); e.step('A',2); e.step(hold,k); 
    return saveto(t) if hop(hold) else None
f=lambda q:('%02X %s %s'%(q[0x3D4],q[0x3D8:0x3DA].hex(),q[0x3E0:0x3E2].hex())) if q else None
CARD=open('../out/card.bin','rb').read()
