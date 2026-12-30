# FORCED (moves, FP, HP edited in the field, long before the fight). usage: fp4.py TAG case...   case = FP or FPc (control: no Poison Gas, Shocker is 6th on page 1)
# start: state 013; walk = seed 1. Mario and Geno defend, Mallow casts Shocker, then the party attacks until the fight is won.
import random,sys,time; from lab import *
T0=time.time(); tag=sys.argv[1]; e=emu(tag); w=e.wram; M=S+4*20
T=lambda: w[0x750]|w[0x751]<<8
def s(l): print('  %-8s turn %04X list %02X pos %02X row %02X | battle FP %3d saved FP %3d max %d'%(l,T(),w[0x72A],w[0x539],w[0x55C],w[0xFA0C],w[S+0xB1],w[S+0xB2]),flush=True)
def edit(fp,mv=(0,0x20,0xEC,1),mx=30,atk=None):
    for i,v in enumerate(mv): w[M+16+i]=v
    w[S+0xB1]=fp; w[S+0xB2]=mx
    for k in (0,3,4):
        for o,v in((1,0xE7),(2,3),(3,0xE7),(4,3))+(((6,atk),) if atk else ()): w[S+k*20+o]=v
def fight(n=13,seed=1):
    rnd=random.Random(seed)
    for i in range(260):
        if e.in_battle(): break
        e.step(rnd.choice(('R','L','U','D','RD','RU','LD','LU')),rnd.choice((4,12,24,40))); e.step('',2)
    assert e.in_battle()
def mallow():
    for f in range(900):
        e.step('',1)
        if T() in (0xFB80,0xFB00,0xFA80) and f>100: break
    e.step('',40)
    for k in range(20):
        if T()==0xFB00: e.step('',30); return True
        if T() in(0xFB80,0xFA80): press(e,'B',2,20); press(e,'B',2,60)
        else: e.step('',60)
    return False
def shocker(ctl,pre):
    press(e,'Y',2,40)
    if ctl:
        for _ in range(5): press(e,'D',2,14)
    else: press(e,'R',2,30)
    s('list'); shot(e,pre+'1.png'); press(e,'Y',2,30); press(e,'Y',2,30); s('cast'); shot(e,pre+'2.png'); e.step('',240); shot(e,pre+'3.png')
def win(n=420):
    for i in range(n):
        e.step('A',2); e.step('',12)
        if w[0xB]==0xC0: e.step('',90); return True
    return False
if __name__=='__main__':
    for c in sys.argv[2:]:
        ctl=c.endswith('c'); fp=int(c.rstrip('c')); pre='../out/%s_%s_'%(tag,c); print(tag,'FP',fp,'control' if ctl else ''); e.load(state(tag,13))
        edit(fp,(0,0,0xEC,1) if ctl else (0,0x20,0xEC,1)); fight(); print('  Mallow up:',mallow()); s('start'); shot(e,pre+'0.png')
        shocker(ctl,pre)
        if not ctl: print('  won:',win()); s('field'); shot(e,pre+'4.png'); pickle.dump(e.save(),open(pre+'field.pk','wb'))
        print('  %.0fs'%(time.time()-T0),flush=True)
