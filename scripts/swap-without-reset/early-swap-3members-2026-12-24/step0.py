# FORCED: is anything behind the ev2448 trigger worth reaching? args: tag
import sys,pickle,os
from collections import deque
from lab import *
import smrpg_static as S
t=sys.argv[1]; R=S.Rom(ROMS[t]); R.cache_dir='.'; m=R.level_solidity(232); T=R.solid_tiles()
free=lambda i: m[i]!=0 and not T[m[i]&0x3FF]['solid'] and T[m[i]&0x3FF]['floor_px']==0
ctr=lambda x,y:(x*32+16*(y&1),y*8)
e=emu(t); e.load(pickle.load(open(os.path.join(OUT,t+'_L232.st'),'rb'))); e.step('',60); s=e.save()
def fl(): return '706E %02X 7066 %02X 7083 %02X party %s'%(e.ev(0x706E),e.ev(0x7066),e.ev(0x7083),bytes(e.iram[0x32:0x38]).hex())
print(t,'arrival',e.pos(),fl())
for c in ((15,39),(16,38),(15,37),(16,37)):
    e.load(s); e.setpos(*ctr(*c),0); f=None
    for k in range(40):
        e.step('',1)
        if e.iram[0x16C]&15: f=k; break
    print('  placed',c,ctr(*c),'script after',f,'event',e.u16(e.iram,0x16E) if f is not None else '')
a=S.cell_index(15,37); goal={S.cell_index(5,16),S.cell_index(5,15)}
bad={S.cell_index(15,39),S.cell_index(16,38)}|{S.cell_index(it['x'],it['y']) for g in R.npcs(232) for it in g['instances'] if it['xb7']}
Q=deque([a]); prev={a:None}; end=None
while Q:
    i=Q.popleft()
    if i in goal: end=i; break
    for j in S.neighbours(i).values():
        if j not in prev and (free(j) or j in goal) and j not in bad: prev[j]=i; Q.append(j)
path=[]; i=end
while i is not None: path.append(S.cell_xy(i)); i=prev[i]
path=path[::-1]; print('  path cells',len(path),path[:3],path[-2:])
e.load(s); e.setpos(*ctr(15,37),0); e.step('',5); stuck=0; evs=[]
for c in path[1:]:
    gx,gy=ctr(*c)
    for k in range(60):
        x,y,z=e.pos()
        if e.room()!=232 or (abs(x-gx)<=3 and abs(y-gy)<=2): break
        b=('L' if gx<x-1 else 'R' if gx>x+1 else '')+('U' if gy<y-1 else 'D' if gy>y+1 else ''); e.step(b,1)
        if e.iram[0x16C]&15:
            v=e.u16(e.iram,0x16E); 
            if v not in evs: evs.append(v); print('  script',v,'at',e.pos(),'room',e.room())
    else: stuck+=1
    if evs and evs[-1]==2437: break
for d in ('UL','L','U'):
    for k in range(40):
        if evs and evs[-1]==2437 or e.room()!=232: break
        e.step(d,1)
        if e.iram[0x16C]&15:
            v=e.u16(e.iram,0x16E)
            if v not in evs: evs.append(v); print('  script',v,'at',e.pos(),'room',e.room())
print('  at',e.pos(),'stuck',stuck,'room',e.room(),fl())
e.step('',400); print('  after 400 frames: room',e.room(),'70DE',e.ev(0x70DE),fl()); shot(e,os.path.join(OUT,t+'_step0_map.png')); pickle.dump(e.save(),open(os.path.join(OUT,t+'_step0_map.st'),'wb'))
