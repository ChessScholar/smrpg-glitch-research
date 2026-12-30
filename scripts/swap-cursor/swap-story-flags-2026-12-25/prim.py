# BUTTONS ONLY from the card. mode swap: lowest member (Geno) <> spot 174; mode ctl: open and close the swap screen only. Then world map to Mushroom Way, walk out, compare story flags
from walk import *
t,mode=sys.argv[1],sys.argv[2]; T=time.time(); e=emu(t); e.load(pickle.load(open(os.path.join(OUT,'card_%s.st'%t),'rb')))
fl=lambda:bytes(e.bwram[0x3040:0x3100]); tb=lambda r:e.wram[0x3000+2*r]|e.wram[0x3001+2*r]<<8; loc=lambda:e.wram[0x9E5]
f0=fl(); print(t,mode,'Geno',bytes(e.wram[S+60:S+80]).hex(),'T[0CB]=%04X T[0CC]=%04X'%(tb(0xCB),tb(0xCC)),flush=True)
e.step('X',2); e.step('',110)
for _ in range(12):
    if e.wram[0x91C+e.wram[0x928]]==7: break
    e.step('D',2); e.step('',14)
e.step('A',2); e.step('',110)
if mode=='swap':
    e.step('D',2); e.step('',10); e.step('A',2); e.step('',12); e.step('R',2); e.step('',10); k=0
    while e.wram[0x92A]!=171 and k<260: e.step('D',2); e.step('',8); k+=1
    e.step('A',2); e.step('',40)
for _ in range(3):
    e.step('B',2); e.step('',70)
    if e.wram[0xB]!=0xC3: break
e.step('',60); print('  closed; party',party(e),'T[0CB]=%04X T[0CC]=%04X'%(tb(0xCB),tb(0xCC)),'flags changed',diff(f0,fl()),flush=True)
e.step('D',70); e.step('',120); goto(e,400,740)
if e.wram[0xB]!=0xC3: e.step('D',40); e.step('DL',30)
e.step('',240); print('  mode %02X loc'%e.wram[0xB],loc(),flush=True)
rom=open(ROMS[t],'rb').read(); go=lambda n: n<57 and bool(rom[0x3EF830+16*n+3]&0x40)
Q=[(e.save(),'')]; seen={loc()}; hit=None
def loc0(sv): e.load(sv); return loc()
while Q and not hit and time.time()-T<40:
    sv,p=Q.pop(0)
    for d in 'RULDA':
        if d=='A' and not go(loc0(sv)): continue
        e.load(sv); e.step(d,4); e.step('',170 if d=='A' else 70)
        for _ in range(6):
            a=loc(); e.step('',20)
            if loc()==a: break
        if loc() not in seen:
            seen.add(loc()); Q.append((e.save(),p+d))
            if loc()==9: hit=p+d; break
print('  map path to Mushroom Way',hit,'seen',sorted(seen),round(time.time()-T),'s',flush=True)
if not hit: shot(e,os.path.join(OUT,'pm_%s.png'%t)); raise SystemExit
e.step('A',3)
for i in range(40):
    e.step('',15)
    if e.wram[0xB]==0xC0 and controllable(e): break
print('  room %03X'%e.room(),e.pos(),'flags changed so far',diff(f0,fl()),flush=True); shot(e,os.path.join(OUT,'pr_%s_%s_in.png'%(t,mode))); pickle.dump(e.save(),open(os.path.join(OUT,'mw_%s_%s.st'%(t,mode)),'wb')); f1=fl(); o1=bytes(e.bwram[0x2D20:0x3040])
sv=e.save(); out=0
for d in ('DL','L','D','UL','DR','R','U','UR'):
    e.load(sv); e.step(d,50); e.step('',200)
    if e.wram[0xB]==0xC3: out=1; break
print('  walked out',d if out else 'NO','loc',loc(),'| flags changed',' '.join('%04X:%02X>%02X'%(0x7040+i,x,y) for i,(x,y) in enumerate(zip(f1,fl())) if x!=y) or 'nothing','| object area changed',' '.join('%04X:%02X>%02X'%(0x6D20+i,x,y) for i,(x,y) in enumerate(zip(o1,bytes(e.bwram[0x2D20:0x3040]))) if x!=y) or 'nothing',round(time.time()-T),'s'); pickle.dump(e.save(),open(os.path.join(OUT,'pr_%s_%s.st'%(t,mode)),'wb')); shot(e,os.path.join(OUT,'pr_%s_%s_out.png'%(t,mode)))
