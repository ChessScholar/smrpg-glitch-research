from lab import *
import random
def snap(e): return bytes(e.wram),bytes(e.iram),bytes(e.bwram)
def lose(tag,n,seed=1,poke=None,maxf=16000):
    e=emu(tag); e.load(state(tag,n)); random.seed(seed)
    f0=e.frame
    for k in range(5):
        a=S+k*20; e.wram[a+1]=1; e.wram[a+2]=0; e.wram[a+7]=0; e.wram[a+9]=0
    e.wram[S+0xAF]=0x77
    while not e.in_battle() and e.frame-f0<20000: e.step(random.choice(['R','L','U','D','RD','RU','LD','LU']),random.choice((6,16,30)))
    if not e.in_battle(): return None,'no fight'
    if poke: poke(e)
    f=e.frame; out=0
    while e.frame-f<maxf:
        if not e.in_battle() and not out: out=e.frame
        pre=snap(e)
        e.step('B' if e.in_battle() and not out else 'A',2); 
        for _ in range(24):
            if e.wram[S+0xAF]!=0x77 and out: break
            pre=snap(e); e.step('',1)
        if out and e.wram[S+0xAF]!=0x77: break
    else: return None,'never lost'
    e.lostf=e.frame-f
    ok=False
    for i in range(60):
        if i>3 and controllable(e): ok=True;break
        press(e,'A',2,26)
    return (e,pre),'ok' if ok else 'stuck'
def fresh(tag,sav):
    e=Emu(CORE.replace('snes9x_libretro','snes9x_b'),ROMS[tag],SYS); e.tag=tag; ok=boot_checkpoint(e,sav[:0x2000]+bytes(len(e.bwram)-0x2000)); return e,ok
