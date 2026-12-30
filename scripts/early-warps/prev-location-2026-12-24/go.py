# FORCED: HP 1 and defense 0 poked before the fight so it is lost. Does 7E:09F0 survive Game Over + Continue?
from lab import *
import random,sys,time
tag,n,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
e=emu(tag); e.load(state(tag,n)); random.seed(seed); t=time.time()
for k in range(5):
    a=S+k*20; e.wram[a+1]=1; e.wram[a+2]=0; e.wram[a+7]=0; e.wram[a+9]=0
e.wram[0x9F0]=0xA5; e.wram[S+0xAF]=0x77
while not e.in_battle() and time.time()-t<20: e.step(random.choice(['R','L','U','D','RD','RU','LD','LU']),random.choice((6,16,30)))
print(tag,n,'battle',e.in_battle(),'room',e.room()); f=e.frame; lost=None; prev=None
while time.time()-t<45 and e.frame-f<16000:
    e.step('B' if e.in_battle() and lost is None else ('S' if (e.frame//30)%3==0 else 'A'),2); e.step('',24)
    if not e.in_battle() and lost is None: lost=e.frame; print('fight over after',lost-f)
    s=(e.in_battle(),e.room(),e.wram[0x9F0],e.wram[S+1],e.wram[S+0xAF])
    if s!=prev: print(e.frame-f,'bat %s room %d 09F0 %02X hp %d coins %02X'%s); prev=s
    if lost and e.frame-lost>3000: break
shot(e,'../out/go_%s%d.png'%(tag,n))
