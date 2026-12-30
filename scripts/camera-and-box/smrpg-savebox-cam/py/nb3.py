"""12D without ghosts (test only: stats edited so that the fights are won at once). are beaten ghosts gone, and does the routine work then?"""
from cam import *
import time
room=0x12D; e=new(); d,src=base_save(room); d=bytearray(d)
for c in range(5): d[c*20:c*20+20]=bytes([d[c*20],0xE7,3,0xE7,3])+bytes([255,255,255,255,255])+bytes(d[c*20+10:c*20+20])
enter(e,fixsum(d),room); T=time.time(); n=0; quiet=0; seq='RLRULDRLU'
i=0
while time.time()-T<48 and quiet<14:
    k=seq[i%len(seq)]; i+=1; hit=False
    for _ in range(170):
        e.step(k,1)
        if e.in_battle() or mode(e)!=0xC0: hit=True; break
        if e.room()!=room: break
    if e.room()!=room and not hit: print('left',k); break
    if hit:
        n+=1; quiet=0; f0=e.frame
        for j in range(16000):
            e.step('A' if j%14<3 else '',1)
            if j>200 and j%60==0 and mode(e)==0xC0 and not e.in_battle() and controllable(e): break
        print('fight',n,e.frame-f0,'%03X'%e.room(),e.pos(),flush=True)
        if n==3: break
    else: quiet+=1

hold(e,room,'U'); hold(e,room,'D'); print('at',e.pos()); s=e.save(); ok=False
for w in range(0,64,3):
    e.load(s); e.step('',w); e.step('L',3); e.step('LB',4)
    for i in range(80):
        e.step('L',1)
        if mode(e)!=0xC0: ok=True; break
    if ok: break
e.step('',80)
for i in range(5):
    e.step('B',5); e.step('',50)
    if mode(e)==0xC0: break
print('settle',settle(e),e.pos(),raw(e)); sv(e,'12D_start'); print('saved')
