# does a status from the menu cast (Poison Gas, Terrorize, Mute, Sleepy Time on Geno) survive into the next fight?
import random; from b5 import *
for x in (13,12,10,8):
    openm(list(range(6))+[x],(100,100,100)); press(e,'A',2,60); press(e,'U',2,20); press(e,'A',2,90); m='%02X'%w[SPOT[1]+0x40]; quick(); rnd=random.Random(1)
    for i in range(170):
        if e.in_battle(): break
        e.step(rnd.choice(('R','L','U','D','RD','RU','LD','LU')),rnd.choice((4,12,24,40))); e.step('',2)
    e.step('',200); print(tag,'%-10s status in menu copy %s | fight %s, party spots HP/status'%(SP[x],m,e.in_battle()),[(chp(j),'%02X'%w[SPOT[j]+0x40]) for j in range(3)])
print('%.0fs'%(time.time()-T0))
