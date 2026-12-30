"""Booster Pass: touch enemies, win with A, until Mario is LV 6. usage lv2.py seed"""
import sys,time,random; seed=int(sys.argv[1]); random.seed(seed); T0=time.time()
from nav import *
S=0x1F800; R=rom('JP'); e=emu('JP'); e.load(pickle.load(open('../out/lv_L.st','rb'))); e.step('',60)
st=lambda:'room %d pos %s '%(e.room(),e.pos())+str({k:v for k,v in info(e)[0].items() if k in('Mario','Mallow','Geno')})+' coins %d fp %d ex %s'%(e.u16(e.wram,0x1F8AF),e.wram[0x1F8B1],[e.u16(e.wram,S+k*20+10) for k in(0,4,3)])
print(st()); pass
fights=0; log=[]
def fight():
    t=0; 
    while e.in_battle() or e.wram[0xB]!=0xC0 or ev(e):
        e.step('A' if t%10<3 else '',1); t+=1
        if t>9000: return False
    return True
home=e.save()
while time.time()-T0<50 and e.wram[S]<6 and fights<14:
    d=random.choice(['UL','U','L','UR','R','DL']); e.step(d+random.choice(['','Y']),random.randint(10,50))
    if e.in_battle() or ev(e):
        r=fight(); fights+=1; print('fight',fights,r,st()); e.step('',30)
    if e.wram[0xB]==0xC3 or e.room()==0: e.load(home)
shot(e,'../out/bp1_%d.png'%seed); print('end',st(),time.time()-T0); pickle.dump(e.save(),open('../out/lvdone_%d.st'%seed,'wb'))
