from lab import *
import pickle,time
T=time.time(); e=emu('JP'); b=e.bwram; w=e.wram; s=pickle.load(open('../out/port0.st','rb'))
def fight(delay):
    e.load(s)
    for c in range(5): w[0x1F801+20*c]=1; w[0x1F802+20*c]=0
    e.step('',delay)
    for dx,dy in ((0,16),(-8,14),(8,20),(-16,10),(16,24),(0,24)):
        e.setpos(496+dx,147+dy,0); e.step('U',6); e.step('',6); e.step('A',3); 
        for k in range(200):
            e.step('',1)
            if w[0xB]==0xC2: return (dx,dy)
    return None
hp=lambda:[w[0x1F801+20*c]|w[0x1F802+20*c]<<8 for c in range(5)]
for d in (0,13,29):
    print('delay',d,'portrait touched from',fight(d),end=' | '); 
    if w[0xB]!=0xC2: print('no fight',e.pos()); continue
    fr=0; last=0
    while w[0xB]==0xC2 and fr<5000:
        for bt,n in (('B',30),('B',40)):        # defend every turn
            for q in range(n):
                if w[0xB]!=0xC2: break
                last=w[0x17040]; e.step(bt if q<2 else '',1); fr+=1
    e.step('',300); print('result %02X after %d frames'%(last&3,fr),'module %02X room %d'%(w[0xB],e.room()),e.pos(),'free %02X/%02X'%(e.iram[0x113],e.iram[0x112]),'thread %02X'%e.iram[0x16C],'HP',hp(),'7043 %02X 7024 %d'%(e.ev(0x7043),e.ev(0x7024)))
    x=e.pos(); e.step('DR',20); print('   walks',x,'->',e.pos()); shot(e,'../out/port_lost%d.png'%d); pickle.dump(e.save(),open('../out/port_lost%d.st'%d,'wb'))
print('%d s'%(time.time()-T))
