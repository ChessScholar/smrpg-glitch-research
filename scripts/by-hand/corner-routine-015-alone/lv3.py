"""FORCED shortcut (EXP edited to 196): one or more real fights, level up, back to town. which save bytes change? usage lv3.py seed nfights"""
import sys,time,random; seed,nf=int(sys.argv[1]),int(sys.argv[2]); random.seed(seed)
from nav import *
T0=time.time(); S=0x1F800; R=rom('JP'); e=emu('JP'); e.load(pickle.load(open('../out/lv_L.st','rb'))); e.step('',60)
b0=bytes(e.bwram[0x3000:0x3100]); s0=bytes(e.wram[S:S+0x100])
def fight():
    t=0
    while e.in_battle() or e.wram[0xB]!=0xC0 or ev(e):
        e.step(('A' if (t//60)%9<8 else 'B') if t%14<3 else '',1); t+=1
        if t>5000: shot(e,'../out/lv3_stuck%d.png'%seed); return False
    return True
if len(sys.argv)<4:
    for k in(0,4): e.wram[S+k*20+10]=196; e.wram[S+k*20+11]=0
home=e.save(); n=0
while time.time()-T0<45 and n<nf:
    d=random.choice(['UL','U','L','UR','R','DL']); e.step(d,random.randint(10,40))
    if e.in_battle() or ev(e):
        r=fight(); n+=1; e.step('',30); print('fight',n,r,'room',e.room(),e.pos(),info(e)); 
        if not r: break
    if e.wram[0xB]==0xC3: e.load(home)
b1=bytes(e.bwram[0x3000:0x3100]); s1=bytes(e.wram[S:S+0x100])
print('stat bytes',['%X:%02X>%02X'%(i,s0[i],s1[i]) for i in range(0x100) if s0[i]!=s1[i]])
print('3C8+ block (live 2000..), offset shown as save byte',['%X:%02X>%02X'%(i+0x3F0,b0[i],b1[i]) for i in range(0x100) if b0[i]!=b1[i]][:80])
pickle.dump(e.save(),open('../out/lv3_%d.st'%seed,'wb')); print(time.time()-T0)
