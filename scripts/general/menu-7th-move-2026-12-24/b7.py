# what does an enemy hit do to a member who starts the fight at 0 HP? control: everyone at 1 HP. usage: b7.py TAG 0|1 rounds [key]
import random; from b5 import *
v=int(sys.argv[2]); rounds=int(sys.argv[3]); key=sys.argv[4] if len(sys.argv)>4 else 'B'
sp=openm(list(range(6))+[20],(1,1,1)); press(e,'A',2,60); press(e,'A',2,90) if v==0 else press(e,'B',2,60); quick(); rnd=random.Random(1)
for i in range(170):
    if e.in_battle(): break
    e.step(rnd.choice(('R','L','U','D','RD','RU','LD','LU')),rnd.choice((4,12,24,40))); e.step('',2)
assert e.in_battle(); T=lambda: w[0x750]|w[0x751]<<8
stt=lambda: [(chp(j),'%02X %02X'%(w[SPOT[j]],w[SPOT[j]+0x40])) for j in range(3)]
print(tag,'start HP',v,'copy (HP, flag byte +0, status +40), spots 1-3',stt()); last=None; n=0; e.step('',150)
for i in range(rounds):
    if w[0xB]!=0xC2: break
    press(e,key,2,20); press(e,key,2,40); q=stt()
    if q!=last: print('  press %d turn %04X %s'%(i,T(),q)); last=q; shot(e,'../out/h%d%d.png'%(v,min(n,7))); n+=1
    if n>9: break
e.step('',240); print('  end: menu %02X room %03X saved HP %s'%(w[0xB],e.room(),[hp(k)[0] for k in e.iram[0x33:0x36]])); shot(e,'../out/h%d9.png'%v); print('%.0fs'%(time.time()-T0))
