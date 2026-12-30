"""buttons-only walking parts in headless Snes9x. card in -> card out"""
import sys,random,pickle,heapq,itertools
from t4 import *
from nav import *
R_=rom('JP'); INN=337
def ri(a,b): return random.randint(a,b)
class Run:
    def __init__(s,card,seed=1): random.seed(seed); s.e=emu('JP'); s.card=bytes(card); s.LS=None; s.log=[]; s.poweron()
    def P(s,k,w=30,h=3): s.e.step(k,h); s.e.step('',w)
    def coins(s): return s.e.u16(s.e.wram,0x1F8AF)
    def party(s): return s.e.iram[0x32],bytes(s.e.iram[0x33:0x39]).hex()
    def say(s,*a): print(*a,flush=True)
    def poweron(s):
        e=s.e
        for i,b in enumerate(s.card): e.bwram[i]=b
        e.lib.retro_reset(); e.step('',400)
        for i in range(6): e.step('S',2); e.step('',60)
    def reset(s): s.card=bytes(s.e.bwram[:0x2000]); s.poweron()
    def goslot(s,t):
        for _ in range(10):
            c=s.e.wram[0x92A]
            if c==t: return True
            s.P(('R' if t&1 else 'L') if (c^t)&1 else ('D' if t&2 else 'U'),30,4)
    def nav(s,a,b):
        if (a^b)&1: s.P('R' if b&1 else 'L',30,3)
        if (a^b)&2: s.P('D' if b&2 else 'U',30,3)
    def load(s,t,hold='',n=245): s.nav(s.e.bwram[0x7FE]&3,t); s.e.step('A',2); s.e.step(hold,n); s.LS=t; s.say(' load slot',t+1,'room',s.e.room(),s.party(),'coins',s.coins(),'swap',s.e.flag(0x7062,2))
    def corner(s):
        e=s.e
        for t in range(6):
            e.step('D',70); e.step('',ri(120,150))
            for k in range(200):
                e.step('U')
                if e.room()==INN: break
            e.step('',ri(130,170)); e.step('U',ri(7,16)); e.step('',ri(2,15))
            for ch in 'LULU': e.step(ch,ri(75,120)); e.step('',ri(0,12))
            if e.pos()[:2]==(32,104): return t+1
    def hop(s):
        """a person watches the block: B when it starts down from its top (187 -> 185), plus 0-6 frames"""
        e=s.e; n=0; z=lambda:e.u16(e.bwram,0x2364)
        while z()!=187 and n<200: e.step('U'); n+=1
        while z()>=186 and n<260: e.step('U'); n+=1
        e.step('U',ri(1,6)); e.step('UB',8)
        for f in range(90):
            e.step('U')
            if e.wram[0xB]==0xC3: e.step('',170); return True
        return False
    def save(s,t):
        e=s.e; s.nav(s.LS,t); used=e.bwram[t*0x800]!=0xFF; s.P('A',30)
        if used: s.P('U',20); s.P('A',30)
        e.step('',120); d=bytes(e.bwram[t*0x800:t*0x800+0x7FE]); s.say(' saved slot',t+1,'3D4 %02X cam %s %s'%(d[0x3D4],d[0x3D8:0x3DA].hex(),d[0x3E0:0x3E2].hex()),'party',d[0x3C2:0x3C8].hex()); return d
    def srch(s,goal,stop,cap=1800):
        e=s.e; c=itertools.count(); r=e.room(); H=[(0,next(c),e.save())]; seen=set(); n=0
        while H and n<cap:
            _,_,q=heapq.heappop(H)
            for d in ('U','D','L','R','UL','UR','DL','DR'):
                e.load(q); e.step(d,16); n+=1
                if e.room()!=r or e.iram[0x115]:
                    e.step('',150)
                    if e.room()==stop: e.step('',60); return True
                    continue
                x,y,z=e.pos(); k=(x//10,y//6,z//8)
                if k in seen: continue
                seen.add(k); heapq.heappush(H,(abs(x-goal[0])+2*abs(y-goal[1]),next(c),e.save()))
        s.say('not reached',stop,'at',e.room()); return False
    onmap=lambda s: s.e.wram[0xB]==0xC3 and s.e.room()!=INN
    def outside(s):
        if s.e.room()==INN: s.e.step('D',70); s.e.step('',150)
        s.say(' outside, room',s.e.room(),s.e.pos())
