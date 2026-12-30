# spot 5 = 3rd enemy. mode 'real': JP save 13 after a real fight. mode 8 / 102: that enemy's ROM stats poked into the 3rd-enemy block before opening the menu (extra FORCED step)
import sys, os
from lab import *
t,mode=sys.argv[1],sys.argv[2]; e=emu(t); rom=open(ROMS[t],'rb').read(); w=lambda a:rom[0x390000+a]|rom[0x390001+a]<<8
e.load(state(t,os.path.join(STATES,'JP_013after.st')) if mode=='real' else state(t,11)); B=0xFA80
if mode!='real':
    k=int(mode); p=w(w(0)+2*k); blk=bytes([0xC0,k])+bytes(17)+rom[0x390000+p:0x390000+p+16]+b'\0'
    for i,c in enumerate(blk): e.wram[B+0x280+i]=c
pre=bytes(e.wram[B+0x280:B+0x2A4]); e.bwram[0x3062]|=4; e.step('X',2); e.step('',110)
for _ in range(12):
    if e.wram[0x91C+e.wram[0x928]]==7: break
    e.step('D',2); e.step('',14)
e.step('A',2); e.step('',110); print(t,mode,'live ids spots 0-10',[e.wram[B+1+0x80*s] for s in range(11)],'spot5 kept' if bytes(e.wram[B+0x280:B+0x2A4])==pre else 'spot5 CHANGED',flush=True)
if mode=='real': raise SystemExit
before=bytes(e.wram[S:S+0xB5])
e.step('D',2); e.step('',10); e.step('A',2); e.step('',12); e.step('R',2); e.step('',10)
while e.wram[0x92A]!=2: e.step('D',2); e.step('',8)
e.step('A',2); e.step('',40); jm=bytes(e.wram[8:16]).hex(); chg=None
for _ in range(3):
    e.step('B',2)
    for i in range(80):
        e.step('')
        if bytes(e.wram[8:12])!=bytes.fromhex(jm)[:4] and not chg: chg=bytes(e.wram[0:16]).hex()
    if e.wram[0xB]!=0xC3 and mode=='8': break
a=bytes(e.wram[S:S+0xB5]); print('  coins',before[0xAF]|before[0xB0]<<8,'->',a[0xAF]|a[0xB0]<<8,'FP',before[0xB1:0xB3].hex(),'->',a[0xB1:0xB3].hex(),'frog',before[0xB3],'->',a[0xB3],'key items',a[0xA0:0xAF].hex())

last=None
for r in range(4):
    f0=bytes(e.wram); q0=bytes(e.iram); e.step('',60); f1=bytes(e.wram); d=[i for i in range(0x20000) if f0[i]!=f1[i]]
    st=e.save()[0]; i=st.find(b'REG:'); reg=st[i+11:i+27].hex()
    print('  +%ds'%(r+1),'WRAM bytes changed',len(d),['%05X'%x for x in d[:6]],'PB %s PC %s S %s'%(reg[0:2],reg[28:32],reg[16:20]),flush=True)
shot(e,os.path.join(OUT,'enemy_%s_%s.png'%(t,mode)))
