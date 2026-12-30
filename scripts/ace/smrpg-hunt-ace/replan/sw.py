from fm import *
def cpu(e):
    raw=e.save()[0]; i=raw.find(b'REG:')+11; r=raw[i:i+16].hex(); return 'PB:%s PC:%s S:%s'%(r[0:2],r[28:32],r[16:20])
def openswap(e):
    e.step('X',2); e.step('',110)
    for _ in range(12):
        if e.wram[0x91C+e.wram[0x928]]==7: break
        e.step('D',2); e.step('',14)
    e.step('A',2); e.step('',110)
def cur(e): return bytes(e.wram[0x926:0x930]).hex()
def sw(e,spot,member=2):
    for _ in range(4):
        if e.wram[0x929]==member-1 : break
        e.step('D',2); e.step('',10)
    e.step('A',2); e.step('',12); e.step('R',2); e.step('',10); k=0
    while e.wram[0x92A]!=(spot-3)&0xFF and k<260: e.step('D',2); e.step('',8); k+=1
    e.step('A',2); e.step('',40); return k
