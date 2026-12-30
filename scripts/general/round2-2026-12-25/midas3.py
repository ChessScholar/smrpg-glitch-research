from lab import *
coins=lambda e:e.wram[S+0xAF]|e.wram[S+0xB0]<<8
e=emu('JP'); print(); e.load(state('JP',6)); shot(e,'../out/midas.png'); s=e.save(); 
ob=[e.u16(e.bwram,0x2000+0x60*13+i)/16 for i in (0,2,4)]; print('obj13',ob,bytes(e.bwram[0x2000+0x60*13+6:0x2000+0x60*13+0x34]).hex()); print('obj10',bytes(e.bwram[0x2000+0x60*10+6:0x2000+0x60*10+0x34]).hex())
hit=set()
for z in (0,32,64):
    for dx in range(-32,33,8):
        for dy in range(-24,25,8):
            e.load(s); e.setpos(int(ob[0])+dx,int(ob[1])+dy,z); e.step('',10)
            for d in 'RLUD':
                e.step(d,3); e.step('A',2); e.step('',4)
                if e.iram[0x16C]&1: hit.add((e.u16(e.iram,0x16E))); break
print('events started around it',hit)
