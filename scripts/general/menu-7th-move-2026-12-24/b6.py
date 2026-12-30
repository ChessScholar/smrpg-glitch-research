# step 3: whole party cast down to 0 HP in the menu (Geno Flash on HP 1 each), then leave, walk, start a fight. usage: b6.py TAG
import random; from b5 import *
sp=openm(list(range(6))+[20],(1,1,1)); press(e,'A',2,60); press(e,'A',2,90); print(tag,'cast',SP[sp],'menu copy HP',[chp(i) for i in range(3)]); shot(e,'../out/k0.png')
print(' left menu',quick()); act=list(e.iram[0x33:0x36]); f=lambda:[hp(k)[0] for k in act]; print(' field HP',f(),'walk',controllable(e)); shot(e,'../out/k1.png'); st=e.save()
r0=e.room(); done=False
for seed in range(1,7):
    e.load(st); rnd=random.Random(seed); rooms=set()
    for i in range(170):
        if e.in_battle(): done=True; break
        e.step(rnd.choice(('R','L','U','D','RD','RU','LD','LU')),rnd.choice((4,12,24,40))); e.step('',2); rooms.add(e.room())
    if done: break
print(' seed',seed,'fight',done,'after',e.frame,'rooms',rooms,'HP',f())
if done:
    T=lambda: w[0x750]|w[0x751]<<8; last=None
    for i in range(1500):
        e.step('',1); t=(T(),w[0xB])
        if t!=last: print('  f%d turn %04X menu %02X copy HP %s'%(i,t[0],t[1],[chp(j) for j in range(3)])); last=t
        if i in (120,300,600,900,1400): shot(e,'../out/k%d.png'%({120:2,300:3,600:4,900:5,1400:6}[i]))
        if w[0xB]!=0xC2 and i>200: break
    e.step('',120); shot(e,'../out/k7.png'); print(' end: menu %02X room %03X saved HP'%(w[0xB],e.room()),f())
print('%.0fs'%(time.time()-T0))
