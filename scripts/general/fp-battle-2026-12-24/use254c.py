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

def items(): return bytes(w[S+0x82:S+0x82+8]).hex()

# FORCED. A: page 1 Thunderbolt (2 FP) at 254 in battle. B (from the field state after the won fight): menu HP Rain x3 on a hurt Mario, then a flower item
e.load(state(tag,13)); edit(8); fight(); mallow(); press(e,'Y',2,40); press(e,'R',2,30); press(e,'Y',2,30); press(e,'Y',2,30); s('wrapped'); e.step('',300); mallow()
press(e,'Y',2,40); press(e,'L',2,30)
for _ in range(3): press(e,'D',2,14)
shot(e,'../out/x0.png'); press(e,'Y',2,30); press(e,'Y',2,30); s('Thunder'); shot(e,'../out/x1.png')
e.load(pickle.load(open('../out/%s_8_field.pk'%tag,'rb'))); w[S+1]=100; w[S+2]=0
hp=lambda: '    Mario hp %d'%(w[S+1]|w[S+2]<<8)
press(e,'X',2,90); st=e.save()
press(e,'D',2,20); press(e,'D',2,20); press(e,'A',2,90); press(e,'D',2,20); press(e,'A',2,60)
for _ in range(4): press(e,'D',2,20)
press(e,'A',2,60); press(e,'U',2,20); shot(e,'../out/x3.png'); s('picked')
for i in range(3): press(e,'A',2,90); s('rain%d'%(i+1)); print(hp())
shot(e,'../out/x4.png')
e.load(st); press(e,'A',2,90); it=bytes(w[S+0x82:S+0x82+29]); fl=it.index(0x75); print('  flower slot',fl)
for _ in range(fl): press(e,'D',2,14)
shot(e,'../out/x5.png'); press(e,'A',2,60); press(e,'A',2,60); s('flower'); shot(e,'../out/x6.png'); print('  flowers left',bytes(w[S+0x82:S+0x82+29]).count(0x75),'was',it.count(0x75))
print('%.0fs'%(time.time()-T0))
