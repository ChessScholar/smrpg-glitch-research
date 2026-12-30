# FORCED: in a fight, set the Swap bit in the parked copy (7F:7062). Does it come back as the live flag after the fight? Control: no poke.
from lab import *
import glob,random,sys,time
T=time.time(); e=emu('JP'); fs=[f for f in sorted(glob.glob(os.path.join(STATES,'JP_00*b*_*.st'))+glob.glob(os.path.join(STATES,'JP_01[0-4]b*_*.st')))]; done=0
for f in fs:
    if time.time()-T>45 or done>=2: break
    s=pickle.load(open(f,'rb')); s=s if not isinstance(s,dict) else s.get('state',s); res=[]
    for poke in (1,0):
        e.load(s); e.step('',1)
        if e.wram[0xB]!=0xC2: break
        if poke: e.wram[0x17062]|=4
        for k in range(700):
            e.step('A',2); e.step('',6)
            if e.wram[0xB]==0xC0: break
        e.step('',120); res.append(('poke' if poke else 'control','back in field',e.wram[0xB]==0xC0,'3062=%02X'%e.bwram[0x3062],'lost flag',e.bwram[0x3040]&1,'party',bytes(e.iram[0x32:0x38]).hex()))
        if poke and e.wram[0xB]!=0xC0: break
        if poke:
            e.step('X',3); e.step('',130); res.append(('menu list',bytes(e.wram[0x91C:0x924]).hex(),'swap in menu',7 in bytes(e.wram[0x91C:0x924])))
    if len(res)==3: print(os.path.basename(f),res); done+=1
print('time',round(time.time()-T))
