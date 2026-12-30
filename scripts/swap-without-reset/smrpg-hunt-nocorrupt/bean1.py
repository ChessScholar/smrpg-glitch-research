# FORCED start only (warp): save 025 party, room 379 next to the guard. touch him with buttons, look at the fight menu
from lab import *
from packs import rom_of
import pickle
e=emu('JP'); R=rom_of(e); s=state('JP',25); b=e.bwram
def warp(lv,x,y,z,start=s):
    e.load(start); p=0x200000+2*(3126-3072); off=0x200000+(R[p]|R[p+1]<<8); sv=bytes(R[off:off+8])
    for i,v in enumerate((0x68,lv&255,0x80|lv>>8,x,y,z,0xFE)): R[off+i]=v
    e.setpos(960,920,0); e.step('',20); e.step('B',12); 
    for k in range(400):
        e.step('',1)
        if e.room()==lv: break
    e.step('',150)
    for i,v in enumerate(sv): R[off+i]=v
if __name__=='__main__':
    ob=lambda k:tuple((b[0x2000+96*k+i]|b[0x2001+96*k+i]<<8)>>4 for i in (0,2,4))
    warp(379,8,56,0x4A); print(e.room(),e.pos(),'316C',e.iram[0x16C],[ (k,ob(k),'%02X'%b[0x2007+96*k]) for k in range(7,12)],'704A %02X'%e.ev(0x704A)); shot(e,'../out/bean0.png'); pickle.dump(e.save(),open('../out/bean0.st','wb'))
    for px,py in ((204,420),(180,420),(192,430),(210,410)):
        e.setpos(px,py,170); e.step('D',1); e.step('',30); print((px,py),'rests',e.pos())
        if e.pos()[2]>=140: break
    pickle.dump(e.save(),open('../out/bean0.st','wb'))
    for k in range(1):
        x,y,z=e.pos(); sx,sy,sz=ob(8); d=('L' if sx<x-3 else 'R' if sx>x+3 else '')+('U' if sy<y-3 else 'D' if sy>y+3 else ''); e.step(d,6)
        if e.wram[0xB]==0xC2: break
    for zz in (150,140,165,130):
        if e.wram[0xB]==0xC2: break
        e.setpos(200,414,zz); e.step('U',8); e.step('',30); print(zz,e.pos(),'t%02X e%d'%(e.iram[0x16C],e.iram[0x16E]|e.iram[0x16F]<<8),hex(e.wram[0xB]))
    print('fight',e.wram[0xB]==0xC2,k,e.pos()); 
    if e.wram[0xB]==0xC2:
        e.step('',260); pickle.dump(e.save(),open('../out/bean_f.st','wb')); shot(e,'../out/bean1.png'); e.step('B',2); e.step('',30); shot(e,'../out/bean2.png'); e.step('D',2); e.step('',12); shot(e,'../out/bean3.png')
