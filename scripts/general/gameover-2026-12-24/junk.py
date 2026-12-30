# FORCED: overwrite memory that Game Over's load leaves alone with junk, replay identical inputs, look for any change in play.
from lose import *
import sys,pickle,time,hashlib
def load_go(e,poke=True):
    """lose the fight; return savestate taken right before the save block is copied in"""
    slot=e.bwram[0x7FE]; sc=e.bwram[slot*0x800+0xAF]; f0=e.frame
    while e.frame-f0<20000 and not e.in_battle(): e.step(random.choice(['R','L','U','D','RD','RU','LD','LU']),random.choice((6,16,30)))
    if not e.in_battle(): return None
    f=e.frame; out=0
    while e.frame-f<9000:
        for k in range(5):
            a=S+k*20
            if not out: e.wram[a+7]=0; e.wram[a+9]=0
        if not e.in_battle() and not out: out=e.frame
        st=e.save(); e.step('B' if not out else 'A',2)
        for _ in range(24):
            if e.wram[S+0xAF]==sc and out: return st
            st=e.save() if out else st; e.step('',1)
        if out and e.frame-out>2500: return None
def prep(tag,n):
    e=emu(tag); e.load(state(tag,n)); random.seed(n)
    for k in range(5):
        a=S+k*20; e.wram[a+1]=1; e.wram[a+2]=0
    e.wram[S+0xAF]=0x77 if e.wram[S+0xAF]!=0x77 else 0x55
    return e,load_go(e)
def varying(tag):
    ref=None; V=None
    for n in range(0,54,3):
        import os
        if not os.path.exists(os.path.join(STATES,'%s_%03d.st'%(tag,n))): continue
        E.load(state(tag,n)); s=snap(E)
        if ref is None: ref=s; V=[bytearray(len(x)) for x in s]; continue
        for r in range(3):
            d=int.from_bytes(ref[r],'little')^int.from_bytes(s[r],'little'); V[r]=bytearray((int.from_bytes(V[r],'little')|d).to_bytes(len(V[r]),'little'))
    return V
def mem(e): return (e.wram,e.iram,e.bwram)
def digest(e): return (e.room(),e.in_battle(),e.pos(),bytes(e.wram[S:S+0x3C0]),bytes(e.bwram[0x3000:0x3100]),bytes(e.bwram[0x2D20:0x2ECC]))
def run(e,st,fill,seed,N,trace=None):
    """fill: dict/list of (r,i) -> xor-ed with junk"""
    e.load(st); m=mem(e)
    for r,i in fill: m[r][i]^=JUNK
    e.step('A',2); e.step('',24); D=[digest(e)]
    for i in range(18): press(e,'A',2,26); D.append(digest(e))
    if trace is not None: trace.append((snap(e),e.save()))
    rnd=random.Random(seed)
    for i in range(N):
        c=rnd.random()
        if c<.08: b,h=rnd.choice(('X','B','A')),2
        else: b,h=rnd.choice(('R','L','U','D','RD','RU','LD','LU','A','RB','LB')),rnd.choice((4,12,24))
        e.step(b,h); e.step('',rnd.choice((1,6,20))); D.append(digest(e))
    return D
def first(a,b):
    for i,(x,y) in enumerate(zip(a,b)):
        if x!=y: return i,[k for k in range(6) if x[k]!=y[k]]
def rng(ks,gap=16):
    o=[]
    for k in sorted(ks):
        if o and o[-1][0]==k[0] and k[1]-o[-1][2]<=gap: o[-1][2]=k[1]
        else: o.append([k[0],k[1],k[1]])
    return ' '.join('%s%05X-%05X'%('WIB'[x[0]],x[1],x[2]) for x in o)
JUNK=0x5A
