# Bowser's join scene with a chosen party (party list FORCED, everything after is buttons). args: tag, members e.g. 043
import sys,os,pickle
from collections import deque
ok=lambda:None
sys.path.append('../../smrpg-hunt-early3/scripts')
from lab import *
import smrpg_static as S
t=sys.argv[1]; tut=False; R=S.Rom(ROMS[t]); R.cache_dir='../../smrpg-hunt-early3/scripts'; m=R.level_solidity(202); T=R.solid_tiles()
e=emu(t); e.load(pickle.load(open(os.path.join(OUT,sys.argv[2]),'rb')))
free=lambda i: m[i]!=0 and not T[m[i]&0x3FF]['solid']
ctr=lambda c:(c[0]*32+16*(c[1]&1),c[1]*8)
ev=lambda: e.iram[0x16C]&15
def party(): return bytes(e.iram[0x32:0x38]).hex()
def wait(n=4000):
    for k in range(n):
        if ev()==0 and e.iram[0x180]==1 and e.iram[0x115]==0: return k
        e.step('A' if k%24<2 else '',1)
    return None
def go(dst,stop=None):
    x,y,_=e.pos(); a=min((abs(ctr((cx,cy))[0]-x)+2*abs(ctr((cx,cy))[1]-y),S.cell_index(cx,cy)) for cy in range(106,122) for cx in range(0,12) if free(S.cell_index(cx,cy)))[1]
    Q=deque([a]); prev={a:None}; goal=S.cell_index(*dst)
    while Q:
        i=Q.popleft()
        if i==goal: break
        for j in S.neighbours(i).values():
            if j not in prev and free(j): prev[j]=i; Q.append(j)
    path=[]; i=goal
    while i is not None: path.append(S.cell_xy(i)); i=prev.get(i)
    for c in path[::-1]:
        gx,gy=ctr(c)
        for k in range(50):
            x,y,z=e.pos()
            if abs(x-gx)<=3 and abs(y-gy)<=2: break
            e.step(('L' if gx<x-1 else 'R' if gx>x+1 else '')+('U' if gy<y-1 else 'D' if gy>y+1 else ''),1)
            if ev(): return e.u16(e.iram,0x16E)
print(t,'party',party(),'wait',wait(),'at',e.pos())
r=go((7,112)); print('  at door',e.pos(),'event',r)
for d in ('U','R','UR'):
    if ev() or e.flag(0x7043,0): break
    e.step(d,12); e.step('A',3); e.step('',6)
print('  talked: event',e.u16(e.iram,0x16E),'running',ev())
for k in range(1200):
    if e.flag(0x7043,0) and ev()==0: break
    e.step('A' if k%20<2 else '',1)
print('  7043.0',e.flag(0x7043,0),'after',k); r=go((3,114)); print('  walking back: event',r,'at',e.pos())
f0=e.frame; jf=None; LOG=[]
for k in range(9000):
    if k%400==0: ok()
    e.step('A' if (k%24<2 and not e.flag(0x7062,2)) else '',1)
    LOG.append((e.frame-f0,e.flag(0x7062,2),e.iram[0x32]))
    if e.flag(0x7062,2): jf=e.frame-f0; break
print('  size changed at',[q for p,q in zip(LOG,LOG[1:]) if p[2]!=q[2] or p[1]!=q[1]]);print('  7062.2 set after',jf,'frames'); e.step('',200); print('  party after',party(),'active',e.iram[0x3F]); shot(e,os.path.join(OUT,'jn_%s_%s_q.png'%(t,'mix')))
e.step('A',3); e.step('',60)
if not tut: e.step('D',3); e.step('',20)
e.step('A',3); e.step('',30); tsz=set(); rows=set()
for k in range(9000):
    if k%400==0: ok()
    if e.wram[0xB]==0xC3: tsz.add(e.wram[0x925]); rows.add((e.wram[0x929],e.wram[0x92A]))
    if ev()==0 and e.iram[0x180]==1 and e.wram[0xB]!=0xC3: break
    e.step('A' if (tut and k%40<2) else '',1)
pickle.dump(e.save(),open(os.path.join(OUT,'joined_%s.st'%t),'wb'))
print('  tutorial' if tut else '  no tutorial','screen sizes',tsz,'cursor spots',sorted(rows)[:12])
e.step('',60); print('  scene over after',k,'ev',ev(),'free',controllable(e),'at',e.pos(),'party',party(),'7053 %02X 7062 %02X 7043 %02X'%(e.ev(0x7053),e.ev(0x7062),e.ev(0x7043)))
pickle.dump(e.save(),open(os.path.join(OUT,'jn_%s_%s%s.st'%(t,sys.argv[2],'t' if tut else '')),'wb')); shot(e,os.path.join(OUT,'jn_%s_%s_end.png'%(t,'mix')))

# buttons only from here: open the swap screen and send the cursor off the end
bag0=bytes(e.wram[0x1F800:0x1F8B5]); e.step('X',2); e.step('',110); lst=bytes(e.wram[0x91C:0x925]).hex()
for _ in range(12):
    if e.wram[0x91C+e.wram[0x928]]==7: break
    e.step('D',2); e.step('',14)
has=e.wram[0x91C+e.wram[0x928]]==7; e.step('A',2); e.step('',110)
print('  menu list',lst,'swap command',has,'size',e.wram[0x925],'col,row',e.wram[0x929],e.wram[0x92A]); shot(e,os.path.join(OUT,'jn_%s_%s_swap.png'%(t,'mix')))
if has:
    tr=[]
    for d in 'DD': e.step(d,2); e.step('',10); tr.append((e.wram[0x929],e.wram[0x92A]))
    e.step('A',2); e.step('',20); e.step('R',2); e.step('',12); tr.append((e.wram[0x929],e.wram[0x92A]))
    for i in range(172):
        e.step('D',2); e.step('',4)
        if i in (0,1,2,9,171): tr.append((e.wram[0x929],e.wram[0x92A]))
    e.step('A',2); e.step('',60); print('  cursor trail',tr,'party now',party())
    for _ in range(3): e.step('B',2); e.step('',90)
    e.step('',120); b1=bytes(e.wram[0x1F800:0x1F8B5]); print('  menu closed: free',controllable(e),'room',e.room(),'party',party(),'stat/bag bytes changed',sum(x!=y for x,y in zip(bag0,b1)),['%04X:%02X'%(0xF800+i,y) for i,(x,y) in enumerate(zip(bag0,b1)) if x!=y]); shot(e,os.path.join(OUT,'jn_%s_%s_after.png'%(t,'mix')))
