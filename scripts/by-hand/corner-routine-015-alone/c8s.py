"""many fights (HP refilled): when does save byte C8 change? logs formation, press style, level up, mushroom etc"""
import sys,random,time; seed=int(sys.argv[1]); random.seed(seed)
from nav import *
S=0x1F800; T0=time.time(); R=rom('JP'); e=emu('JP'); e.load(pickle.load(open('../out/lv_L.st','rb'))); e.step('',60)
base=e.save(); n=0
while time.time()-T0<48:
    e.load(base); forced=random.random()<.5
    for k in(0,4,3): e.wram[S+k*20+1]=e.wram[S+k*20+3]
    if forced:
        for k in(0,4): e.wram[S+k*20+10]=196; e.wram[S+k*20+11]=0
    f=0
    while not e.in_battle() and f<900: e.step(random.choice(['UL','U','L','UR','R','DL']),12); f+=12
    if not e.in_battle(): continue
    form=e.u16(e.iram,0x44); per=random.choice([9,14,23]); bb=random.random()<.5; t=0; x0=bytes(e.wram[S+0xC2:S+0xCF]); when=None; en=None; hit=0
    while (e.in_battle() or e.wram[0xB]!=0xC0 or ev(e)) and t<3600:
        e.step(('B' if bb and (t//60)%9==8 else 'A') if t%per<3 else '',1); t+=1
        if when is None and bytes(e.wram[S+0xC2:S+0xCF])!=x0: when=t
    n+=1; ok=t<3600; print(seed,'ok' if ok else 'cut',t,'per',per,'B' if bb else '-','lvup' if forced else '-','hp',e.wram[S+1],e.wram[S+81],e.wram[S+61],'coins',e.u16(e.wram,S+0xAF),'item',bytes(e.wram[S+0x8E:S+0x92]).hex(),bytes(e.wram[S+0xC2:S+0xCF]).hex(),when)
