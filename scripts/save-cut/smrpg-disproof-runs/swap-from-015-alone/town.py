"""map/town -> item shop (look|trade) -> inn -> save. town.py IN KEY look|trade"""
from nav import *
import heapq,itertools
R=rom('JP'); e=emu('JP'); e.load(pickle.load(open('../out/'+sys.argv[1],'rb'))); e.step('',60)
def mv(d): e.step(d,3 if d=='A' else 6); e.step('',300 if d=='A' else 160); return e.wram[0x9E5]
if e.wram[0xB]==0xC3:
    for _ in range(4):
        if e.wram[0x9E5]==24: break
        mv('R')
    mv('A')
def srch(goal,stop,cap=1500):
    c=itertools.count(); r=e.room(); H=[(0,next(c),e.save(),[])]; seen=set(); n=0
    while H and n<cap:
        _,_,s,p=heapq.heappop(H)
        for d in('U','D','L','R','UL','UR','DL','DR'):
            e.load(s); e.step(d,16); n+=1
            if e.room()!=r or e.iram[0x115]:
                e.step('',150)
                if e.room()==stop: settle2(e); print('to',stop,e.pos()); return True
                continue
            if ev(e): continue
            x,y,z=e.pos(); q=(x//10,y//6,z//8)
            if q in seen: continue
            seen.add(q); heapq.heappush(H,(abs(x-goal[0])+2*abs(y-goal[1])+4*len(p),next(c),e.save(),p+[d]))
    sys.exit('not reached %d'%stop)
P=lambda k,w=30:(e.step(k,2),e.step('',w)); coins=lambda:e.u16(e.wram,0x1F8AF); gear=lambda:list(e.wram[0x1F864:0x1F882])
srch((272,560),336)
for t in range(150):
    x,y,z=e.pos(); e.step(('L' if x>435 else 'R' if x<429 else '')+('U' if y>131 else 'D' if y<125 else ''),2)
    if t%8==0:
        e.step('A',2); e.step('',4)
        if ev(e): break
for t in range(60):
    if e.wram[0xB]!=0xC0: break
    e.step('A',2); e.step('',20)
e.step('',90); c0=coins(); print('shop open %02X'%e.wram[0xB],'coins',c0)
if sys.argv[3]=='trade':
    P('A',60); P('D',14); P('A',50); print('bought',c0-coins(),coins())
    for _ in range(7): P('D',14)
    P('A',50); print('coins',coins()); P('B',60); P('D',20); P('D',20); P('A',60); g=gear(); i=g.index(0x2b)
    for _ in range(i): P('D',14)
    P('A',50)
    if gear()==g: P('A',50)
    print('sold',[hex(x) for x in set(g) if g.count(x)>gear().count(x)],'coins',coins(),[hex(x) for x in gear()[:7]],[hex(x) for x in e.wram[0x1F882:0x1F894]]); shot(e,'../out/trade.png')
for _ in range(8):
    if e.wram[0xB]==0xC0: break
    P('B',90)
settle2(e); srch((368,150),108); pickle.dump(e.save(),open('../out/tw_%s.st'%sys.argv[2],'wb'))
srch((496,672),337); pickle.dump(e.save(),open('../out/tw2_%s.st'%sys.argv[2],'wb'))
