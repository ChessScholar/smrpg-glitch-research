# how many frames do the by-hand parts take at least? (60.1 frames = 1 s)
from legs import *
c=open('../out/B1.bin','rb').read(); r=Legs(c,3); e=r.e
def cnt(f): 
    a=e.frame; f(); return e.frame-a
e.lib.retro_reset(); a=e.frame; n=None; last=None
for k in range(1500):
    e.step('S' if k%12<2 else '')
    m=(e.wram[0xB],e.wram[0x92A]); 
    if m!=last: last=m
    if e.wram[0xB]==0xC3: n=k; break
print('Reset -> file select, tapping Start:',n); e.step('',90); shot(e,'../out/t_fs.png')
r.poweron(); a=e.frame; r.nav(e.bwram[0x7FE]&3,0); e.step('A',2); k0=e.frame
while not(e.room()==INN and e.wram[0xB]==0xC0 and e.iram[0x180]==1): e.step('')
print('A -> can move:',e.frame-k0); e.step('U',245-(e.frame-k0) if e.frame-k0<245 else 0); r.LS=0; k0=e.frame; r.hop(); print('wait + jump + save menu open:',e.frame-k0)
r.poweron(); r.load(0); s=0; k0=e.frame; r.outside(); e.load(e.save()); r.tomap([(12,92)]); print('inn -> map, frames incl. my waits',e.frame-k0); k0=e.frame; r.mapto(26,['L']); print('map -> Tower',e.frame-k0)
k0=e.frame; r.scene(); print('scene',e.frame-k0); k0=e.frame; r.home(); print('Tower -> street',e.frame-k0)
