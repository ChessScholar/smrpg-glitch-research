# one emulator: does anything in normal play change the room-number table (7E:3000-37FF)? it decides which bits "object is here" commands touch
from lab import *
import random,time
T=time.time(); e=emu('JP'); random.seed(77); ref=None; n=0; hits=[]; used=0; mods=set()
order=list(range(55)); random.shuffle(order)
for i in order:
    if time.time()-T>42: break
    e.load(state('JP',i)); e.step('',5); t=bytes(e.wram[0x3000:0x3800]); ref=ref or t; used+=1
    if t!=ref: hits.append((i,'differs at start')); 
    for k in range(110):
        b=random.choice(['U','D','L','R','UL','UR','DL','DR','UB','RB','A','X','B','']); e.step(b,random.choice([2,8,16])); e.step('',2); n+=1; mods.add('%02X'%e.wram[0xB])
        if bytes(e.wram[0x3000:0x3800])!=t:
            z=bytes(e.wram[0x3000:0x3800]); d=[j for j in range(0x800) if z[j]!=t[j]]; m=e.wram[0xB]; hits.append((i,k,'%04X-%04X'%(0x3000+d[0],0x3000+d[-1]),len(d),'module %02X'%m)); break
print('states',used,'samples',n,'modules seen',sorted(mods)); print('table changed:',hits[:12])
