# FORCED position only: save 005 (Mario + Mallow, room 301), Mario put on the pipe top, tap Down, then room 401 by normal play. saves the start state for the pit search
from lab import *
import pickle
e=emu('JP'); s=state('JP',5); e.load(s); e.step('',30); print(e.room(),e.pos())
e.setpos(264,803,260); e.step('',40); print('on pipe',e.pos()); e.step('D',4); 
for k in range(60):
    e.step('',10)
    if e.room()!=301: break
print('room',e.room(),k); 
for k in range(30): e.step('',10); 
print(e.room(),e.pos(),'7043',hex(e.ev(0x7043)),'316C',hex(e.iram[0x16C]))
pickle.dump(e.save(),open('../out/pit401.st','wb')); shot(e,'../out/pit401.png')
for k in range(35):
    o=0x2000+0x60*k; b=e.bwram
    x,y,z=(b[o]|b[o+1]<<8)>>4,(b[o+2]|b[o+3]<<8)>>4,(b[o+4]|b[o+5]<<8)>>4
    pres=b[o+7]&0x80
    if x or y: print(k,x,y,z,'b7 %02X'%b[o+7])
