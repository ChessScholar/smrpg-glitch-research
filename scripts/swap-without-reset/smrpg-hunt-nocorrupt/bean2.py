# running from the beanstalk guard with buttons. result bit, is he gone, are the vines (objects 10,11) there, and after leaving and coming back
from bean1 import *
import random,time,sys
T=time.time(); f=pickle.load(open('../out/bean_f.st','rb')); mode=sys.argv[1]
pres=lambda:{k:('%02X'%b[0x2007+96*k]) for k in (8,9,10,11)}
bits=lambda lv:None
done=0
for t in range(12):
    if done>=3 or time.time()-T>40: break
    e.load(f); e.step('',t*7+1); last=0; fr=0; tries=0
    if mode=='win':
        for q in range(8):
            o=0xFC11+0x80*q
            if e.wram[o-0x11]&0x80==0: e.wram[o]=1; e.wram[o+1]=0     # FORCED only in the control: enemies at 1 HP
    while e.wram[0xB]==0xC2 and fr<6000:
        for bt,w in ([('B',30),('D',12),('B',40)] if mode=='run' else [('A',20),('A',30)]):
            for q in range(w):
                if e.wram[0xB]!=0xC2: break
                last=e.wram[0x17040]; e.step(bt if q<2 else '',1); fr+=1
        tries+=1
    e.step('',4)
    a='result %02X now 7040=%02X 704A=%02X'%(last&3,e.ev(0x7040),e.ev(0x704A))
    if last&3!=(2 if mode=='run' else 0): print(t,'fight left after',fr,a,'room',e.room()); continue
    e.step('',400); done+=1; p=pres(); shot(e,'../out/bean_%s%d.png'%(mode,done)); room,pos=e.room(),e.pos()
    st=e.save(); objs=bytes(b[0x2D20+379//2*1:0x2D20+379//2+8]).hex()
    # leave and come back through a warp (room change), state kept
    warp_from=st; pickle.dump(st,open('../out/bean_%s%d.st'%(mode,done),'wb'))
    print(t,'fight left after',fr,a,'| room',room,pos,'free %02X'%e.iram[0x113],'objects',p)
print('%d s'%(time.time()-T))
