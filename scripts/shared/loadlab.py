"""loadlab.py : load any made-up save file fast. A state sits on file select (slot 1 picked, sums already checked),
the slot is overwritten in memory, A is pressed. FORCED by nature."""
import os, sys, shutil, pickle
from paths import *
import lab, rx
FS=os.path.join(OUT,'load','fileselect_JP.st')
def srm(n):
    f=[x for x in os.listdir(SAVES) if x.startswith('%03d'%n)][0]
    return bytearray(open(os.path.join(SAVES,f),'rb').read()[:0x800])
def fix(d):
    c=(sum(d[:0x7FC])&0xFFFF)^0xFFFF; d[0x7FC]=c&255; d[0x7FD]=c>>8; return d
def new(w):
    dll=os.path.join(OUT,'load','core_%s.dll'%w)
    if not os.path.exists(dll): shutil.copy(CORE,dll)
    lab.CORE=dll; return lab.emu('JP')
def make_state(e):
    d=srm(0)+b'\xff'*0x1800; d[0x7FE]=0; d[0x7FF]=0
    for i in range(0x2000): e.bwram[i]=d[i]
    e.lib.retro_reset(); e.frame=0; e.step('',200)
    for i in range(40):
        lab.shot(e,os.path.join(OUT,'load','fs_%02d.png'%i)) if i in (6,10,14,18,22) else None
        e.step('S',2); e.step('',38)
        if e.wram[0x92A]==1 and e.wram[0x964]==0 and e.wram[0xB]==0xC3: break
    e.step('',30); return i
def put(e,d,st):
    e.load(st)
    for i in range(0x7FE): e.bwram[i]=d[i]
    e.step('A',2)
def go(e,d,st,limit=900):
    """-> frame when controllable or None"""
    put(e,d,st); e.step('',60)
    while e.frame-st[1]<limit:
        e.step('',20)
        if e.iram[0x30]|e.iram[0x31]<<8 and rx.controllable(e): return e.frame-st[1]
    return None
if __name__=='__main__':
    e=new('mk'); i=make_state(e); print('loops',i,'row',e.wram[0x92A],'col',e.wram[0x929],'bank',hex(e.wram[0xB]),'flags',e.wram[0x963],e.wram[0x964],e.wram[0x94E])
    lab.shot(e,os.path.join(OUT,'load','fs_now.png')); st=e.save(); pickle.dump(st,open(FS,'wb'))
    for n in (0,9,45):
        d=srm(n); f=go(e,d,st); print(n,'control after',f,'room %03X'%e.room(),'pos',e.pos(),'party',bytes(e.iram[0x32:0x38]).hex())
