# after a full run: walk into the Moleville inn, save over slot 1, power off, load. Buttons only from the end of run 3
from cut import *
from route import src
exec(src('walk.py',['goto'])); V={'U':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0),'UL':(-1,-.5),'UR':(1,-.5),'DL':(-1,.5),'DR':(1,.5)}
e=new(); e.load(pickle.load(open('../st/s1','rb'))); G=0x1F800
boot(e,[C1]); loadslot(e,0); e.step('',300); e.step('D',70); e.step('',150); q=e.pos(); print('door side',e.room(),q)
e.load(pickle.load(open('../st/end_3','rb'))); print('from',e.pos()); print(goto(e,q[0],q[1],lim=1500),e.pos())
for i in range(200):
    e.step('U',1)
    if e.room()==0x151: break
e.step('',150); print('to block',goto(e,48,117,tol=2,lim=600)); print('room %03X'%e.room(),e.pos()); f=hop(e,'U'); print('save menu',f)
if f is None:
    raise SystemExit
s=saveto(e,0); print('saved: Mario',s[12:15].hex(),'Bowser',s[52:55].hex(),'party',s[0x3C2:0x3C8].hex())
e.lib.retro_reset(); e.step('',400)
for i in range(6): pr(e,'S',2,60)
loadslot(e,0); e.step('',300); print('loaded: party',bytes(e.iram[0x32:0x38]).hex(),'Bowser',bytes(e.wram[G+40:G+60]).hex())
