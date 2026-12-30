# replay of the room-table oddity: random menu runs from save 028 (and controls). Watches live 7E:3000-3FFF, parked 7F:5000-5FFF, and compares both after closing.
from lab import *
import random,sys,time
e=emu('JP'); T=time.time(); res={}
for nm in (28,11,5,50):
    s=state('JP',nm); live=park=after=runs=0; first=None
    for seed in range(int(sys.argv[1])):
        random.seed(nm*1000+seed); e.load(s); e.step('',2); ref=bytes(e.wram[0x3400:0x356F]); fl=bytes(e.bwram[0x3040:0x30A0]); full=bytes(e.wram[0x3000:0x4000]); e.step('X',3); e.step('',60)
        if e.wram[0xB]!=0xC3: continue
        runs+=1; p0=bytes(e.wram[0x15000:0x16000]); a=b=False; hist=[]
        for k in range(60):
            bt=random.choice(['A','A','A','U','D','L','R','B','X','Y','S','E']); hist.append(bt); e.step(bt,2); e.step('',10)
            if e.wram[0xB]!=0xC3: break
            if not a and bytes(e.wram[0x3400:0x356F])!=ref: a=True; first=first or (seed,k,''.join(hist),sum(x!=y for x,y in zip(ref,bytes(e.wram[0x3400:0x356F]))))
            if bytes(e.wram[0x15000:0x16000])!=p0: b=True
        for k in range(40):
            if e.wram[0xB]==0xC0: break
            e.step('B',2); e.step('',14)
        e.step('',90)
        live+=a; park+=b
        if e.wram[0xB]==0xC0 and e.room()==(s and e.room()) and bytes(e.wram[0x3400:0x356F])!=ref: after+=1
    print('save',nm,'runs',runs,'live table changed in menu',live,'parked copy changed',park,'table different after closing',after,'first',first)
print('sec',round(time.time()-T))
