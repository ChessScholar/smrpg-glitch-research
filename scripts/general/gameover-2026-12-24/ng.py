# New Game after a no-save Game Over (FORCED FF + lost fight) versus New Game from reset: compare what the game keeps.
import junk; from tr import *
import time
tag=sys.argv[1]; t=time.time()
def intro(e,label):
    """mash A 1 in 14 frames for a fixed time, then idle, return snapshots"""
    seen=[]
    for i in range(330):
        e.step('A',2); e.step('',12); r=e.room()
        if not seen or seen[-1][1]!=r: seen.append((i,r))
    e.step('',400); X=[]
    for _ in range(4): X.append(snap(e)); e.step('',53)
    print(label,'rooms',seen[-6:],'pos',e.pos(),'last slot %02X'%e.bwram[0x7fe]); return X
e=emu(tag); e.load(state(tag,2)); sv=bytes(e.bwram[:0x2000]); random.seed(2)
for k in range(5): e.wram[S+k*20+1]=1; e.wram[S+k*20+2]=0
e.bwram[0x7fe]=0xFF
while not e.in_battle(): e.step(random.choice(['R','L','U','D','RD','RU','LD','LU']),random.choice((6,16,30)))
while e.in_battle():
    for k in range(5): e.wram[S+k*20+7]=0; e.wram[S+k*20+9]=0
    e.step('B',2); e.step('',12)
# spoil what a long unsaved game could leave: map location, event memory, items
for i in range(0x3040,0x30E0): e.bwram[i]=0xA5
for i in range(0x3100,0x3180): pass
e.wram[0x9F0]=0x27
for i in range(0xB5,0x100): e.wram[S+i]=0x77
e.step('',200); A=intro(e,'after game over')
g=Emu(CORE.replace('snes9x_libretro','snes9x_b'),ROMS[tag],SYS)
for i in range(len(g.bwram)): g.bwram[i]=sv[i] if i<0x2000 else 0
g.bwram[0x7fe]=0xFF; g.lib.retro_reset(); g.step('',900); B=intro(g,'clean boot')
for nm,r,a,b in (('events',2,0x3000,0x3100),('saved map state',2,0x2D20,0x2ECC),('stats/items',0,S,S+0x3C0),('09F0',0,0x9F0,0x9F1)):
    print(nm,['%05X:%02X/%02X'%(i,A[0][r][i],B[0][r][i]) for i in range(a,b) if A[0][r][i]!=B[0][r][i] and all(x[r][i]==A[0][r][i] for x in A) and all(x[r][i]==B[0][r][i] for x in B)][:20])
print('t%.0f'%(time.time()-t))
