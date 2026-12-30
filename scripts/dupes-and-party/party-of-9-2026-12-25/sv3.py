"""FORCED party, then buttons only: save on the block, console reset, load. All in this emulator's own memory. usage: sv3.py TAG SAVE PARTY"""
import os,sys
from lab import *
tag,sv,party=sys.argv[1],int(sys.argv[2]),[int(c) for c in sys.argv[3]]; n0='sv3_%s_%d_%s'%(tag,sv,sys.argv[3])
e=emu(tag); e.load(state(tag,sv)); e.step('',60)
e.iram[0x32]=len(party)
for i in range(12): e.iram[0x33+i]=party[i] if i<len(party) else 0
S0=bytes(e.wram[0x1F800:0x1FBC0]); sl=lambda:[bytes(e.bwram[s*0x800:s*0x800+0x7FE]) for s in range(4)]; a0=sl()
def ck(d): return ((sum(d[:0x7FC])&0xFFFF)^0xFFFF)==(d[0x7FC]|d[0x7FD]<<8)
def pr(k,h=2,w=45): e.step(k,h); e.step('',w)
e.step('',6); e.step('U',10); e.step('',4); e.step('B',10); e.step('BU',9); e.step('',250); shot(e,os.path.join(OUT,n0+'_a.png'))
print(n0,'after the hop: 0B=%02X'%e.wram[0xB])
for k in ('A','U','A','A','A','B','B'):
    pr(k,2,60); a=sl()
    if a!=a0: break
e.step('',60); a=sl(); ch=[s for s in range(4) if a[s]!=a0[s]]; print(' slots written',ch,'checksum ok',[ck(a[s]) for s in ch])
for s in ch: print('  slot',s,'3C0-3CF',a[s][0x3C0:0x3D0].hex(' '),'| stat block vs live:',[hex(i) for i in range(0x3C0) if a[s][i]!=e.wram[0x1F800+i]][:8])
shot(e,os.path.join(OUT,n0+'_b.png'))
if ch:
    # keep the battery memory, power cycle, then load with buttons
    mem=bytes(e.bwram[:0x2000]); e2=emu(tag); ok=boot_checkpoint(e2,mem); print(' reset and load:',ok,'size',e2.iram[0x32],'ids',list(e2.iram[0x33:0x3F]),info(e2)[1])
    z=bytes(e2.wram[0x1F800:0x1FBC0]); print(' changed vs before saving:',['%X:%02X>%02X'%(i,S0[i],z[i]) for i in range(0x3C0) if z[i]!=S0[i]][:12]); shot(e2,os.path.join(OUT,n0+'_c.png')); pickle.dump(e2.save(),open(os.path.join(OUT,n0+'.st'),'wb'))
