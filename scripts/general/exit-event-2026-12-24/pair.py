"""FORCED placement: put Mario on a shared cell on the ground / in the air and compare where he ends up. args: tag, save, list index"""
from t279 import *
import sys
C=[('kero',5,57,58,56),('kero',5,58,57,58),('kero',5,56,58,57),('mines',21,289,284,None),('marry',21,7,64,None),('tower',21,194,193,None)]
def src(L):
    return [(a,x['off']&0xFFFF) for a in range(510) for x in R.exits(a) if x['type']==0 and x['dest']==L]
def enter(e,L):
    p=src(L)[0][1]; e.iram[0x172]=p&255; e.iram[0x173]=p>>8; e.iram[0x115]=1; e.step('',300)
    for _ in range(12): press(e,'B',2,30)
def run(tag,save,L,dest,spots,wl=None):
    e=emu(tag); e.load(state(tag,save))
    if wl is not None: e.bwram[0x3055]=e.bwram[0x3055]&~2|wl*2
    enter(e,L); s=e.save(); print(tag,'L%d'%L,st(e),'7055 %02X'%e.ev(0x7055),flush=True)
    for x in R.exits(L):
        if x['dest']!=dest: continue
        for i in range(x['width']+1):
            y=x['y']+(i if x['f'] else -i); col=x['x']+((1 if x['f'] and x['y']&1 else 0)*(i>0)); 
            px=col*32+16+(16 if y&1 else 0); py=y*8
            for z in spots:
                e.load(s); before=bytes(e.bwram[0x3040:0x30A0]); e.setpos(px,py,x['z']*16+z); ev=0
                for f in range(40):
                    e.step('',1); ev|=e.iram[0x16C]&15
                    if e.room()!=L: break
                r=e.room(); e.step('',30); p0=e.pos(); e.step('',250)
                d=['%04X:%02X>%02X'%(0x7040+k,a,b) for k,(a,b) in enumerate(zip(before,bytes(e.bwram[0x3040:0x30A0]))) if a!=b]
                print('  cell%d z+%d left@%d ev%X -> L%d early%s final%s %s'%(i,z,f,ev,r,p0,e.pos(),d),flush=True)
if __name__=='__main__':
    g=sys.argv[1]
    if g=='k':
        for wl in (0,1): run('JP',5,58,57,(0,20,28),wl); run('JP',5,58,56,(0,20,28),wl)
    else:
        run("JP",21,193,197,(0,8,20))
