# FORCED: stale backup 7E:E7E0 = 0x60.. before the load, then fight, open the item menu and cancel/use: does it ever reach the live items?
import junk; from tr import *
import time
tag=sys.argv[1]; t=time.time(); e,st=setup(tag,2)
def go(poke,sd):
    e.load(st)
    if poke:
        for i in range(30): e.wram[0xE7E0+i]=0x99
    e.step('A',2); e.step('',24)
    for i in range(18): press(e,'A',2,26)
    for o,v in((1,0xE7),(2,3),(3,0xE7),(4,3),(7,250)): e.wram[S+o]=v
    rnd=random.Random(1)
    while not e.in_battle(): e.step(rnd.choice(('R','L','U','D','RD','RU','LD','LU')),rnd.choice((4,12,24))); e.step('',2)
    e.step('',400); rnd=random.Random(sd); seen=set(); first=None; f=e.frame
    for i in range(110):
        e.step(rnd.choice('XXABBDU'),2); e.step('',rnd.choice((8,20,40)))
        seen.add(bytes(e.wram[S+0x82:S+0xA0])); b=bytes(e.wram[0xE7E0:0xE7FE])
        if first is None and b!=(b'\x99'*30): first=i
    return seen,first
for sd in range(1,9):
    if time.time()-t>48: break
    A,_=go(0,sd); B,f=go(1,sd); print(tag,sd,'item lists seen',len(A),'same' if A==B else 'DIFF','| stale value reached items:',any(0x99 in x for x in B),'| backup overwritten at press',f)
